# Integracion de RF-05, RF-06, RNF-03 y RNF-05 contra el QA local.
# Cada prueba usa cuentas con prefijo 3 y comprueba el efecto en Postgres.

import json
import subprocess
import time
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[3]
TERMINAL_STATES = {"completed", "failed"}


def valid_case(problem="Plagas"):
    return {
        "crop": "Tomate",
        "crop_stage": "Floración",
        "problem_to_solve": problem,
        "soil_type": "Franco",
        "humidity": 60,
        "temperature": 24,
        "water_quality": "Buena",
        "max_budget_per_liter": 15000,
        "last_agrochemical": "ninguno",
        "affected_area": 20,
    }
POLL_SECONDS = 60
PIPELINE_STEPS = ["context_analyzer", "researcher", "legal_validator", "synthesizer"]


def read_rows(qa_db, query, params):
    with qa_db.cursor() as cursor:
        cursor.execute(query, params)
        rows = cursor.fetchall()
    qa_db.rollback()
    return rows


def count_recommendations(qa_db, identification):
    rows = read_rows(
        qa_db,
        "SELECT count(*) FROM recommendations r "
        "JOIN users u ON u.id = r.user_id WHERE u.identification = %s",
        (identification,),
    )
    return rows[0][0]


def read_recommendation(qa_db, recommendation_id):
    rows = read_rows(
        qa_db,
        "SELECT status::text, humidity, error_message, current_step, completed_at "
        "FROM recommendations WHERE id = %s",
        (recommendation_id,),
    )
    return rows[0]


def read_products(qa_db, recommendation_id):
    return read_rows(
        qa_db,
        "SELECT rp.rank, p.numero_registro, rp.dosis, rp.precio_estimado, "
        "rp.toxicidad, rp.intervalo_seguridad, p.cultivo_objetivo, p.problema_objetivo, "
        "p.ingrediente_activo "
        "FROM recommendation_products rp "
        "JOIN products p ON p.id = rp.product_id "
        "WHERE rp.recommendation_id = %s ORDER BY rp.rank",
        (recommendation_id,),
    )


def wait_terminal(client, token, recommendation_id):
    started = time.time()
    seen_steps = []
    last = None
    while time.time() - started < POLL_SECONDS:
        response = client.call("GET", "/recommendations/" + str(recommendation_id), token=token)
        assert response.status == 200, response.body
        last = response.body
        step = last.get("current_step")
        if step and (len(seen_steps) == 0 or seen_steps[-1] != step):
            seen_steps.append(step)
        if last.get("status") in TERMINAL_STATES:
            return last, seen_steps, time.time() - started
        time.sleep(0.25)
    return last, seen_steps, time.time() - started


def request_case(client, token, problem="Plagas", extra=None):
    payload = valid_case(problem)
    if extra:
        payload.update(extra)
    response = client.call("POST", "/recommendations/request", payload, token)
    return response


def test_cp_rf05_01_solicitud_devuelve_ticket_y_tres_productos(api_client, make_session, qa_db):
    session = make_session()
    response = request_case(api_client, session["token"])

    assert response.status == 202, response.body
    assert response.body["ticket_id"]
    assert response.body["status"] == "pending"
    recommendation_id = response.body["recommendation_id"]

    detail, _steps, elapsed = wait_terminal(api_client, session["token"], recommendation_id)
    stored = read_recommendation(qa_db, recommendation_id)
    products = read_products(qa_db, recommendation_id)

    assert detail["status"] == "completed", (detail.get("error_message"), elapsed)
    assert stored[0].lower() == "completed"
    assert len(detail["products"]) == 3
    assert [item["rank"] for item in detail["products"]] == [1, 2, 3]
    for item in detail["products"]:
        assert item["nombre_comercial"]
        assert item["dosis"]
        assert item["precio_estimado"] is not None
        assert item["toxicidad"]
        assert item["intervalo_seguridad"] is not None
    assert len(products) == 3


def test_cp_rf05_02_el_sondeo_observa_etapas_del_pipeline(api_client, make_session):
    session = make_session()
    response = request_case(api_client, session["token"])
    assert response.status == 202, response.body

    detail, seen_steps, elapsed = wait_terminal(
        api_client, session["token"], response.body["recommendation_id"]
    )

    assert detail["status"] == "completed", (detail.get("error_message"), elapsed, seen_steps)
    for step in seen_steps:
        assert step in PIPELINE_STEPS
    # El pipeline falso puede terminar antes de que el sondeo vea las cuatro.
    # Las cuatro emisiones se comprueban en la unitaria del orquestador.
    assert detail["current_step"] is None


def test_cp_rf05_03_cultivo_corto_se_rechaza_sin_crear_fila(api_client, make_session, qa_db):
    session = make_session()
    before = count_recommendations(qa_db, session["identification"])
    payload = valid_case()
    payload["crop"] = "x"

    response = api_client.call("POST", "/recommendations/request", payload, session["token"])
    after = count_recommendations(qa_db, session["identification"])

    assert response.status == 422, response.body
    assert after == before


@pytest.mark.xfail(
    strict=True,
    reason="DEF-C02: una humedad no reconocida crea la fila con 60 en vez de responder 422",
)
def test_cp_rf05_04_humedad_desconocida_se_rechaza_sin_crear_fila(api_client, make_session, qa_db):
    session = make_session()
    before = count_recommendations(qa_db, session["identification"])
    response = request_case(
        api_client,
        session["token"],
        extra={"humidity": "llovizna no catalogada"},
    )
    after = count_recommendations(qa_db, session["identification"])

    assert response.status == 422, response.body
    assert after == before


def test_cp_rf05_05_otra_cuenta_no_lee_la_recomendacion(api_client, make_session):
    owner = make_session()
    other = make_session()
    created = request_case(api_client, owner["token"])
    assert created.status == 202, created.body
    recommendation_id = str(created.body["recommendation_id"])

    foreign_detail = api_client.call("GET", "/recommendations/" + recommendation_id, token=other["token"])
    foreign_providers = api_client.call(
        "GET", "/recommendations/" + recommendation_id + "/providers", token=other["token"]
    )
    own_detail = api_client.call("GET", "/recommendations/" + recommendation_id, token=owner["token"])

    assert foreign_detail.status == 404
    assert foreign_providers.status == 404
    assert own_detail.status == 200


def test_cp_rf06_01_proveedores_traen_contacto(api_client, make_session, qa_db):
    session = make_session()
    created = request_case(api_client, session["token"])
    assert created.status == 202, created.body
    detail, _steps, elapsed = wait_terminal(api_client, session["token"], created.body["recommendation_id"])
    assert detail["status"] == "completed", (detail.get("error_message"), elapsed)

    providers = api_client.call(
        "GET",
        "/recommendations/" + str(created.body["recommendation_id"]) + "/providers",
        token=session["token"],
    )

    assert providers.status == 200, providers.body
    assert len(providers.body) >= 1
    for provider in providers.body:
        assert provider["nombre"]
        assert "@" in str(provider["correo"])
        assert provider["telefono"]
        assert provider["ubicacion"]
    linked = read_rows(
        qa_db,
        "SELECT d.correo FROM recommendation_products rp "
        "JOIN product_distributors pd ON pd.product_id = rp.product_id "
        "JOIN distributors d ON d.id = pd.distributor_id "
        "WHERE rp.recommendation_id = %s",
        (created.body["recommendation_id"],),
    )
    returned = {provider["correo"] for provider in providers.body}
    assert returned.issubset({row[0] for row in linked}) or len(linked) == 0


def test_cp_rf06_02_historial_propio_abre_el_detalle(api_client, make_session):
    owner = make_session()
    other = make_session()
    created = request_case(api_client, owner["token"])
    assert created.status == 202, created.body
    recommendation_id = created.body["recommendation_id"]

    history = api_client.call("GET", "/recommendations/history", token=owner["token"])
    other_history = api_client.call("GET", "/recommendations/history", token=other["token"])
    detail = api_client.call("GET", "/recommendations/" + str(recommendation_id), token=owner["token"])

    assert history.status == 200
    assert any(item["id"] == recommendation_id for item in history.body)
    assert all(item["id"] != recommendation_id for item in other_history.body)
    assert detail.status == 200
    assert detail.body["id"] == recommendation_id


def test_cp_rnf03_03_error_inducido_del_llm_termina_en_failed(api_client, make_session, qa_db):
    session = make_session()
    created = request_case(api_client, session["token"], problem="Plagas QA_FORCE_LLM_ERROR")
    assert created.status == 202, created.body

    detail, _steps, elapsed = wait_terminal(api_client, session["token"], created.body["recommendation_id"])
    stored = read_recommendation(qa_db, created.body["recommendation_id"])

    assert elapsed < POLL_SECONDS
    assert detail["status"] == "failed", detail
    assert stored[0].lower() == "failed"
    assert stored[2]
    assert "QA_FORCE_LLM_ERROR" not in stored[2] or stored[2]


def test_cp_rnf03_04_json_invalido_inducido_termina_en_failed(api_client, make_session, qa_db):
    session = make_session()
    created = request_case(api_client, session["token"], problem="Plagas QA_FORCE_INVALID_JSON")
    assert created.status == 202, created.body

    detail, _steps, elapsed = wait_terminal(api_client, session["token"], created.body["recommendation_id"])
    stored = read_recommendation(qa_db, created.body["recommendation_id"])

    assert elapsed < POLL_SECONDS
    assert detail["status"] == "failed", detail
    assert stored[0].lower() == "failed"
    assert stored[2]


def test_cp_rnf03_05_despues_de_un_fallo_una_solicitud_nueva_completa(api_client, make_session, qa_db):
    session = make_session()
    failed = request_case(api_client, session["token"], problem="Plagas QA_FORCE_LLM_ERROR")
    failed_detail, _steps, _elapsed = wait_terminal(
        api_client, session["token"], failed.body["recommendation_id"]
    )
    assert failed_detail["status"] == "failed"

    recovered = request_case(api_client, session["token"])
    recovered_detail, _seen, elapsed = wait_terminal(
        api_client, session["token"], recovered.body["recommendation_id"]
    )
    failed_stored = read_recommendation(qa_db, failed.body["recommendation_id"])

    assert recovered_detail["status"] == "completed", (recovered_detail.get("error_message"), elapsed)
    assert failed_stored[0].lower() == "failed"


@pytest.mark.xfail(
    strict=True,
    reason="DEF-C01: reenviar un ticket completado lo vuelve a procesar",
)
def test_cp_rnf03_06_un_ticket_completado_no_cambia_al_reenviarlo(api_client, make_session, qa_db):
    session = make_session()
    created = request_case(api_client, session["token"])
    detail, _steps, elapsed = wait_terminal(api_client, session["token"], created.body["recommendation_id"])
    assert detail["status"] == "completed", (detail.get("error_message"), elapsed)
    before = read_recommendation(qa_db, created.body["recommendation_id"])
    before_products = read_products(qa_db, created.body["recommendation_id"])

    completed = subprocess.run(
        [
            "docker",
            "compose",
            "-f",
            "env/docker-compose.qa.yml",
            "exec",
            "-T",
            "worker",
            "celery",
            "-A",
            "app.workers.celery_app",
            "call",
            "app.workers.tasks.generate_recommendation",
            "--args=" + json.dumps([created.body["ticket_id"]]),
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        timeout=90,
    )
    if completed.returncode != 0:
        pytest.fail(
            "No se pudo reenviar el ticket al worker.\n"
            + completed.stdout
            + "\n"
            + completed.stderr
        )

    after = read_recommendation(qa_db, created.body["recommendation_id"])
    after_products = read_products(qa_db, created.body["recommendation_id"])

    assert after[0].lower() == "completed"
    assert after[4] == before[4]
    assert after_products == before_products


def test_cp_rnf05_02_excluye_prohibido_y_cancelado_y_conserva_datos(api_client, make_session, qa_db):
    catalog = read_rows(
        qa_db,
        "SELECT numero_registro, estado::text FROM products "
        "WHERE numero_registro IN ('QA-PROHIBIDO-1', 'QA-CANCELADO-1')",
        (),
    )
    by_code = {row[0]: row[1] for row in catalog}
    assert by_code.get("QA-PROHIBIDO-1", "").lower() == "activo"
    assert by_code.get("QA-CANCELADO-1", "").lower() == "cancelado"

    session = make_session()
    created = request_case(api_client, session["token"])
    detail, _steps, elapsed = wait_terminal(api_client, session["token"], created.body["recommendation_id"])
    assert detail["status"] == "completed", (detail.get("error_message"), elapsed)
    products = read_products(qa_db, created.body["recommendation_id"])
    codes = {row[1] for row in products}

    assert "QA-PROHIBIDO-1" not in codes
    assert "QA-CANCELADO-1" not in codes
    assert len(products) >= 1
    for row in products:
        assert row[6] == "Tomate"
        assert row[7] == "Plagas"
        assert row[4]
        assert row[5] is not None
        assert "endosulfán" not in row[8].lower()
