# ===
# Imports
# ---
import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock

import pytest
from fastapi import HTTPException

from app.api.v1 import catalogs, zones


# ===
# RF-03
# ---
# La creacion asocia la zona con el usuario autenticado y no con el campo enviado
def test_cp_rf03_01_create_zone_uses_authenticated_owner(monkeypatch):
    zone_repository = Mock()
    zone_repository.exists_name_for_user = AsyncMock(return_value=False)
    zone_repository.create_zone = AsyncMock(
        return_value=SimpleNamespace(id=31, name="Zona unitaria")
    )
    audit_repository = Mock()
    audit_repository.log = AsyncMock()
    monkeypatch.setattr(zones, "ZoneRepository", Mock(return_value=zone_repository))
    monkeypatch.setattr(zones, "AuditRepository", Mock(return_value=audit_repository))

    payload = {
        "name": "Zona unitaria",
        "soil_type": "Franco",
        "humidity": "Media",
        "temperature": "20°C - 25°C",
        "water_quality": "Buena",
        "location": "Cartago, Costa Rica",
        "user_id": 999,
    }

    response = asyncio.run(
        zones.create_zone(
            payload=payload,
            current_user={"id": 17},
            db=object(),
        )
    )

    assert response["id"] == 31
    zone_repository.create_zone.assert_awaited_once()
    create_args = zone_repository.create_zone.await_args.args
    assert create_args[0] == 17
    assert "user_id" not in create_args[1]
    audit_repository.log.assert_awaited_once()


# Un usuario ajeno no debe superar el filtro de propiedad al editar una zona
def test_cp_rf03_05_foreign_zone_is_rejected_by_owner_filter(monkeypatch):
    zone_repository = Mock()
    zone_repository.get_by_id_and_user = AsyncMock(return_value=None)
    monkeypatch.setattr(zones, "ZoneRepository", Mock(return_value=zone_repository))

    with pytest.raises(HTTPException) as error:
        asyncio.run(
            zones.update_zone(
                zone_id=51,
                payload={"name": "Cambio no autorizado"},
                current_user={"id": 17},
                db=object(),
            )
        )

    assert error.value.status_code == 404
    zone_repository.get_by_id_and_user.assert_awaited_once_with(51, 17)


# El mapeo de humedad acepta valores y etiquetas documentadas
def test_cp_rf03_01_humidity_mapping_accepts_documented_values():
    assert zones.map_humidity_to_val("Media") == 60.0
    assert zones.map_humidity_to_val(40) == 40.0
    assert zones.map_humidity_to_val("valor invalido") is None


# ===
# RF-04
# ---
# El catalogo de cultivos consulta el repositorio cuando no hay datos en cache
def test_cp_rf04_01_crops_use_repository_double(monkeypatch):
    from app.repositories import lmr_repository

    catalog_repository = Mock()
    catalog_repository.get_unique_crops = AsyncMock(
        return_value=[{"id": "qa-crop", "name": "Cultivo sintetico"}]
    )
    monkeypatch.setattr(catalogs, "_crops_cache", None)
    monkeypatch.setattr(
        lmr_repository,
        "LmrRepository",
        Mock(return_value=catalog_repository),
    )

    result = asyncio.run(catalogs.list_crops(db=object()))

    assert result == [{"id": "qa-crop", "name": "Cultivo sintetico"}]
    catalog_repository.get_unique_crops.assert_awaited_once()


# La respuesta de problemas debe incluir una categoria identificable
@pytest.mark.xfail(
    strict=True,
    reason="DEF-B02, RF-04 criterio 2: los problemas deben venir categorizados",
)
def test_cp_rf04_02_problem_catalog_has_categories():
    result = asyncio.run(catalogs.list_problems())

    assert result
    for problem in result:
        assert "category" in problem
