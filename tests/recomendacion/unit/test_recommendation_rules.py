# Reglas aisladas de RF-05, RNF-05 y las cuatro etapas del pipeline.
# No usan la base ni el LLM falso del ambiente.

import pytest

from app.agents.legal_validator_agent import _rule_based_discard
from app.agents.orchestrator import AgentOrchestrator
from app.repositories.product_repository import (
    FakeProductRepository,
    ProductRecord,
    _score_product,
)
from app.repositories.regulation_repository import FakeRegulationRepository, RegulationRecord
from app.schemas.agent_context import ContextAnalysisOutput
from app.schemas.agent_products import ProductCandidate
from app.schemas.common import RecommendationRequest
from app.schemas.farmer_input import FarmerContextInput


def test_cp_rf05_04_humedad_catalogada_y_numerica_se_aceptan():
    known = RecommendationRequest(
        crop="Tomate",
        crop_stage="Floración",
        problem_to_solve="Plagas",
        soil_type="Franco",
        humidity="media",
        temperature=24,
        water_quality="Buena",
        max_budget_per_liter=15000,
    )
    numeric = RecommendationRequest(
        crop="Tomate",
        crop_stage="Floración",
        problem_to_solve="Plagas",
        soil_type="Franco",
        humidity="55",
        temperature=24,
        water_quality="Buena",
        max_budget_per_liter=15000,
    )

    assert known.humidity == 60.0
    assert numeric.humidity == 55.0


@pytest.mark.xfail(
    strict=True,
    reason="DEF-C02: una humedad no reconocida se convierte en 60 en vez de rechazarse",
)
def test_cp_rf05_04_humedad_desconocida_se_rechaza_en_el_modelo():
    with pytest.raises(ValueError):
        RecommendationRequest(
            crop="Tomate",
            crop_stage="Floración",
            problem_to_solve="Plagas",
            soil_type="Franco",
            humidity="llovizna no catalogada",
            temperature=24,
            water_quality="Buena",
            max_budget_per_liter=15000,
        )


def test_cp_rf05_03_humedad_numerica_fuera_de_rango_se_rechaza():
    with pytest.raises(ValueError):
        RecommendationRequest(
            crop="Tomate",
            crop_stage="Floración",
            problem_to_solve="Plagas",
            soil_type="Franco",
            humidity=-1,
            temperature=24,
            water_quality="Buena",
            max_budget_per_liter=15000,
        )


def test_cp_rnf05_01_regla_descarta_prohibido_y_deja_pasar_permitido():
    regulation = RegulationRecord(
        id=1,
        numero="Lista Prohibida SFE",
        titulo="Sustancias prohibidas",
        tipo="lista_prohibida",
        resumen="Lista sintetica",
        sustancias_afectadas="Endosulfán, DDT",
        cultivos_afectados="Todos",
    )
    prohibited = ProductCandidate(
        product_id=1,
        nombre_comercial="Producto Prohibido Tomate",
        ingrediente_activo="endosulfán",
        categoria="plaguicida",
        numero_registro="QA-PROHIBIDO-1",
        score_relevancia=0.9,
        razon_relevancia="coincide con tomate",
    )
    allowed = ProductCandidate(
        product_id=2,
        nombre_comercial="Sinteqaciprotrina Tomate",
        ingrediente_activo="qaciprotrina",
        categoria="plaguicida",
        numero_registro="QA-PERMITIDO",
        score_relevancia=0.8,
        razon_relevancia="coincide con tomate",
    )

    discarded = _rule_based_discard(prohibited, [regulation])
    kept = _rule_based_discard(allowed, [regulation])

    assert discarded is not None
    assert "endosulfán" in discarded.motivo_de_descarte
    assert kept is None


def test_cp_rnf05_03_pertinencia_prioriza_el_fixture_del_cultivo_y_problema():
    context = ContextAnalysisOutput(
        cultivo="Tomate",
        problema_detectado="Plagas",
        condiciones_agronomicas={"tipo_suelo": "Franco"},
        severidad_estimada="media",
        resumen_para_rag="Cultivo de Tomate con problema de Plagas",
        confianza=0.8,
        tipo_proteccion_necesaria="insecticida",
        categoria_producto_sugerida="plaguicida",
    )
    matching = ProductRecord(
        id=1,
        numero_registro="QA-000",
        nombre_comercial="Sinteqaciprotrina Tomate",
        ingrediente_activo="qaciprotrina",
        categoria="plaguicida",
        cultivo_objetivo="Tomate",
        problema_objetivo="Plagas",
        precio_referencia_por_litro=5000.0,
        banda_toxicologica="verde",
        dosis_recomendada="1 L/ha",
        intervalo_seguridad_dias=7,
    )
    other = ProductRecord(
        id=2,
        numero_registro="QA-110",
        nombre_comercial="Sinteqabendazol Papa",
        ingrediente_activo="qabendazol",
        categoria="plaguicida",
        cultivo_objetivo="Papa",
        problema_objetivo="Hongos",
        precio_referencia_por_litro=5000.0,
        banda_toxicologica="azul",
        dosis_recomendada="1 L/ha",
        intervalo_seguridad_dias=7,
    )

    matching_score, _reason = _score_product(matching, context)
    other_score, _other_reason = _score_product(other, context)

    assert matching_score > other_score


class ScriptedLLM:
    async def complete_json(self, *, system_prompt, user_prompt, response_model):
        name = response_model.__name__
        if name == "ContextAnalysisOutput":
            return response_model.model_validate(
                {
                    "cultivo": "Tomate",
                    "problema_detectado": "Plagas",
                    "condiciones_agronomicas": {"tipo_suelo": "Franco"},
                    "severidad_estimada": "media",
                    "resumen_para_rag": "Cultivo de Tomate con problema de Plagas",
                    "confianza": 0.8,
                    "tipo_proteccion_necesaria": "insecticida",
                    "categoria_producto_sugerida": "plaguicida",
                }
            )
        if name == "_LegalLLMReview":
            return response_model.model_validate(
                {
                    "productos_validos_ids": [2],
                    "descartes": [],
                    "nivel_riesgo_legal": "bajo",
                    "confianza": 0.8,
                }
            )
        if name == "_SynthesisLLMResponse":
            return response_model.model_validate(
                {
                    "items": [
                        {
                            "product_id": 2,
                            "justificacion": "Permitido para el caso sintetico.",
                            "recomendacion_uso_general": "Aplicar segun la etiqueta.",
                        }
                    ]
                }
            )
        raise AssertionError("Modelo no esperado: " + name)


@pytest.mark.asyncio
async def test_cp_rf05_02_el_orquestador_emite_cuatro_etapas():
    steps = []

    async def record(step):
        steps.append(step)

    allowed = ProductRecord(
        id=2,
        numero_registro="QA-PERMITIDO",
        nombre_comercial="Sinteqaciprotrina Tomate",
        ingrediente_activo="qaciprotrina",
        categoria="plaguicida",
        cultivo_objetivo="Tomate",
        problema_objetivo="Plagas",
        precio_referencia_por_litro=5000.0,
        banda_toxicologica="verde",
        dosis_recomendada="1 L/ha",
        intervalo_seguridad_dias=7,
    )
    prohibited = ProductRecord(
        id=1,
        numero_registro="QA-PROHIBIDO-1",
        nombre_comercial="Producto Prohibido Tomate",
        ingrediente_activo="endosulfán",
        categoria="plaguicida",
        cultivo_objetivo="Tomate",
        problema_objetivo="Plagas",
        precio_referencia_por_litro=3000.0,
        banda_toxicologica="roja",
        dosis_recomendada="1 L/ha",
        intervalo_seguridad_dias=30,
    )
    orchestrator = AgentOrchestrator(
        llm=ScriptedLLM(),
        product_repo=FakeProductRepository([allowed, prohibited]),
        regulation_repo=FakeRegulationRepository(
            [
                RegulationRecord(
                    id=1,
                    numero="Lista Prohibida SFE",
                    titulo="Sustancias prohibidas",
                    tipo="lista_prohibida",
                    resumen="Lista sintetica",
                    sustancias_afectadas="Endosulfán, DDT",
                    cultivos_afectados="Todos",
                )
            ]
        ),
    )
    farmer = FarmerContextInput(
        crop="Tomate",
        crop_stage="Floración",
        problem="Plagas",
        problem_category="Plagas",
        soil_type="Franco",
        humidity=60,
        temperature=24,
        water_quality="Buena",
    )

    result = await orchestrator.run(farmer, on_step_complete=record)
    discarded_ids = {item.producto.product_id for item in result.legal_validation.productos_descartados}
    recommended_ids = {item.product_id for item in result.synthesis.recomendaciones}

    assert steps == ["context_analyzer", "researcher", "legal_validator", "synthesizer"]
    assert 1 in discarded_ids
    assert 2 in recommended_ids
    assert 1 not in recommended_ids
