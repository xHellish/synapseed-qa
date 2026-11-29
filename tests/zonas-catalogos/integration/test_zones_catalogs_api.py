# ===
# Imports
# ---
import uuid

import pytest


# ===
# Utilidades
# ---
# Lee una zona y su propietario directamente de la base QA
def read_zone(qa_db, zone_id):
    with qa_db.cursor() as cursor:
        cursor.execute(
            "SELECT id, user_id, name, soil_type FROM zones WHERE id = %s",
            (zone_id,),
        )
        row = cursor.fetchone()
    qa_db.rollback()
    return row


# ===
# RF-03
# ---
# La creacion debe guardar la zona en la base con el propietario autenticado
def test_cp_rf03_01_create_zone_persists(
    api_client, make_session, make_zone_payload, qa_db
):
    client = api_client
    session = make_session()
    payload = make_zone_payload()

    response = client.call("POST", "/zones", payload, session["token"])

    assert response.status == 201, response.body
    with qa_db.cursor() as cursor:
        cursor.execute(
            "SELECT z.id, z.name, z.soil_type, u.identification "
            "FROM zones z JOIN users u ON u.id = z.user_id WHERE z.id = %s",
            (response.body["id"],),
        )
        row = cursor.fetchone()
    qa_db.rollback()
    assert row is not None
    assert row[1] == payload["name"]
    assert row[2] == payload["soil_type"]
    assert row[3] == session["identification"]

    listed = client.call("GET", "/zones", token=session["token"])
    assert listed.status == 200, listed.body
    listed_ids = []
    for zone in listed.body:
        listed_ids.append(zone["id"])
    assert response.body["id"] in listed_ids


# La actualizacion debe cambiar la fila que queda persistida
def test_cp_rf03_02_update_zone_persists(
    api_client, make_session, make_zone_payload, qa_db
):
    client = api_client
    session = make_session()
    original = make_zone_payload()
    created = client.call("POST", "/zones", original, session["token"])
    assert created.status == 201, created.body

    updated = make_zone_payload("Actualizada " + uuid.uuid4().hex)
    response = client.call(
        "PUT",
        "/zones/" + str(created.body["id"]),
        updated,
        session["token"],
    )

    assert response.status == 200, response.body
    row = read_zone(qa_db, created.body["id"])
    assert row is not None
    assert row[2] == updated["name"]
    assert row[3] == updated["soil_type"]


# La eliminacion debe quitar la fila de la base de datos
def test_cp_rf03_03_delete_zone_persists(
    api_client, make_session, make_zone_payload, qa_db
):
    client = api_client
    session = make_session()
    created = client.call(
        "POST",
        "/zones",
        make_zone_payload(),
        session["token"],
    )
    assert created.status == 201, created.body

    response = client.call(
        "DELETE",
        "/zones/" + str(created.body["id"]),
        token=session["token"],
    )

    assert response.status == 200, response.body
    assert read_zone(qa_db, created.body["id"]) is None


# El listado solo debe incluir zonas de la cuenta autenticada
def test_cp_rf03_04_list_only_own_zones(api_client, make_session, make_zone_payload):
    client = api_client
    first = make_session()
    second = make_session()
    first_zone = client.call(
        "POST",
        "/zones",
        make_zone_payload(),
        first["token"],
    )
    second_zone = client.call(
        "POST",
        "/zones",
        make_zone_payload(),
        second["token"],
    )
    assert first_zone.status == 201, first_zone.body
    assert second_zone.status == 201, second_zone.body

    first_list = client.call("GET", "/zones", token=first["token"])
    second_list = client.call("GET", "/zones", token=second["token"])
    assert first_list.status == 200, first_list.body
    assert second_list.status == 200, second_list.body
    first_ids = []
    for zone in first_list.body:
        first_ids.append(zone["id"])
    second_ids = []
    for zone in second_list.body:
        second_ids.append(zone["id"])
    assert first_zone.body["id"] in first_ids
    assert second_zone.body["id"] not in first_ids
    assert second_zone.body["id"] in second_ids
    assert first_zone.body["id"] not in second_ids


# Una cuenta ajena no debe leer, actualizar ni borrar la zona de su propietaria
def test_cp_rf03_05_foreign_zone_cannot_be_read_or_changed(
    api_client, make_session, make_zone_payload, qa_db
):
    client = api_client
    owner = make_session()
    other = make_session()
    payload = make_zone_payload()
    created = client.call("POST", "/zones", payload, owner["token"])
    assert created.status == 201, created.body
    zone_id = created.body["id"]
    before = read_zone(qa_db, zone_id)

    detail = client.call(
        "GET",
        "/zones/" + str(zone_id),
        token=other["token"],
    )
    update = client.call(
        "PUT",
        "/zones/" + str(zone_id),
        make_zone_payload("No autorizado " + uuid.uuid4().hex),
        other["token"],
    )
    delete = client.call(
        "DELETE",
        "/zones/" + str(zone_id),
        token=other["token"],
    )

    assert detail.status == 404, detail.body
    assert update.status == 404, update.body
    assert delete.status == 404, delete.body
    assert read_zone(qa_db, zone_id) == before
    owner_detail = client.call(
        "GET",
        "/zones/" + str(zone_id),
        token=owner["token"],
    )
    assert owner_detail.status == 200, owner_detail.body


# La API debe rechazar el nombre ausente y dejar la tabla sin nuevas filas
def test_cp_rf03_06_missing_name_is_rejected(
    api_client, make_session, make_zone_payload, qa_db
):
    client = api_client
    session = make_session()
    payload = make_zone_payload()
    del payload["name"]

    response = client.call("POST", "/zones", payload, session["token"])

    assert response.status == 422, response.body
    with qa_db.cursor() as cursor:
        cursor.execute(
            "SELECT COUNT(*) FROM zones WHERE user_id = "
            "(SELECT id FROM users WHERE identification = %s)",
            (session["identification"],),
        )
        count = cursor.fetchone()[0]
    qa_db.rollback()
    assert count == 0


# Un campo no incluido en el contrato debe rechazarse sin efecto en la base
@pytest.mark.xfail(
    strict=True,
    reason="DEF-A08, hallazgo 15: zonas acepta campos extra en el payload",
)
def test_cp_rf03_07_extra_field_is_rejected(
    api_client, make_session, make_zone_payload, qa_db
):
    client = api_client
    session = make_session()
    payload = make_zone_payload()
    payload["extra_field"] = "dato sintetico"

    response = client.call("POST", "/zones", payload, session["token"])

    assert response.status == 422, response.body
    with qa_db.cursor() as cursor:
        cursor.execute(
            "SELECT COUNT(*) FROM zones WHERE user_id = "
            "(SELECT id FROM users WHERE identification = %s)",
            (session["identification"],),
        )
        count = cursor.fetchone()[0]
    qa_db.rollback()
    assert count == 0


# Un tipo incompatible debe rechazarse como entrada inválida y no como error interno
@pytest.mark.xfail(
    strict=True,
    reason="DEF-A08, hallazgo 15: zonas no valida el tipo del nombre",
)
def test_cp_rf03_08_invalid_name_type_is_rejected(
    api_client, make_session, make_zone_payload, qa_db
):
    client = api_client
    session = make_session()
    payload = make_zone_payload()
    payload["name"] = 123

    response = client.call("POST", "/zones", payload, session["token"])

    assert response.status == 422, response.body
    with qa_db.cursor() as cursor:
        cursor.execute(
            "SELECT COUNT(*) FROM zones WHERE user_id = "
            "(SELECT id FROM users WHERE identification = %s)",
            (session["identification"],),
        )
        count = cursor.fetchone()[0]
    qa_db.rollback()
    assert count == 0


# ===
# RF-04
# ---
# Los catálogos principales deben responder listas utilizables sin vaciarse
def test_cp_rf04_01_documented_catalogs_available(api_client):
    client = api_client
    paths = [
        "/catalogs/crops",
        "/catalogs/crop-stages",
        "/catalogs/soil-types",
        "/catalogs/problems",
        "/catalogs/budgets",
    ]
    for path in paths:
        response = client.call("GET", path)
        assert response.status == 200, (path, response.body)
        assert isinstance(response.body, list), path
        assert len(response.body) > 0, path


# Cada problema debe incluir la categoria que exige la especificacion
@pytest.mark.xfail(
    strict=True,
    reason="DEF-B02, RF-04 criterio 2: problemas sin atributo de categoria",
)
def test_cp_rf04_02_problems_have_categories(api_client):
    client = api_client
    response = client.call("GET", "/catalogs/problems")

    assert response.status == 200, response.body
    assert response.body
    for problem in response.body:
        assert "category" in problem


# Las opciones ambientales definidas por la aplicacion deben ser listas no vacias
def test_cp_rf04_03_environmental_options_available(api_client):
    client = api_client
    paths = [
        "/catalogs/humidity",
        "/catalogs/temperature",
        "/catalogs/water-quality",
    ]
    for path in paths:
        response = client.call("GET", path)
        assert response.status == 200, (path, response.body)
        assert isinstance(response.body, list), path
        assert len(response.body) > 0, path


# La ruta para agroquimicos conocida debe existir segun la tabla de la Spec
@pytest.mark.xfail(
    strict=True,
    reason="DEF-B01, Spec seccion 4: no esta disponible /catalogs/agrochemicals",
)
def test_cp_rf04_04_agrochemicals_catalog_documented(api_client):
    client = api_client
    response = client.call("GET", "/catalogs/agrochemicals")

    assert response.status == 200, response.body
    assert isinstance(response.body, list)
    assert len(response.body) > 0


# Los catalogos documentados deben poder consultarse sin token ni perfil de usuario
def test_cp_rf04_05_catalogs_do_not_depend_on_user_profile(api_client):
    client = api_client
    response = client.call("GET", "/catalogs/soil-types")

    assert response.status == 200, response.body
    assert response.body
