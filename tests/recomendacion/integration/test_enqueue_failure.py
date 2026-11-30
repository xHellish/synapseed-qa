# Fallo de encolado, corrido aparte para no dejar Redis pausado durante el resto.
# Por defecto no se ejecuta: pausa Redis del ambiente compartido.

import os
import subprocess
import time
from pathlib import Path

import pytest
import urllib.error

REPO_ROOT = Path(__file__).resolve().parents[3]
COMPOSE = ["docker", "compose", "-f", "env/docker-compose.qa.yml"]


def compose(*args):
    return subprocess.run(
        COMPOSE + list(args),
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        timeout=60,
    )


# Se omite salvo que QA local permita pausar Redis.
if os.environ.get("QA_ALLOW_REDIS_PAUSE") != "1":
    pytest.skip(
        "CP-RNF03-02 pauses Redis and runs only when QA_ALLOW_REDIS_PAUSE=1",
        allow_module_level=True,
    )


def test_cp_rnf03_02_fallo_al_encolar_deja_estado_terminal(api_client, make_session, qa_db):
    session = make_session()
    paused = compose("pause", "redis")
    if paused.returncode != 0:
        raise AssertionError("No se pudo pausar Redis: " + paused.stderr)

    response = None
    timed_out = False
    try:
        try:
            response = api_client.call(
                "POST",
                "/recommendations/request",
                {
                    "crop": "Tomate",
                    "crop_stage": "Floración",
                    "problem_to_solve": "Plagas",
                    "soil_type": "Franco",
                    "humidity": 60,
                    "temperature": 24,
                    "water_quality": "Buena",
                    "max_budget_per_liter": 15000,
                },
                session["token"],
                timeout=15,
            )
        except (TimeoutError, urllib.error.URLError):
            timed_out = True
    finally:
        restored = compose("unpause", "redis")
        if restored.returncode != 0:
            detail = restored.stderr or restored.stdout
            raise AssertionError("No se pudo reanudar Redis: " + detail)

    with qa_db.cursor() as cursor:
        cursor.execute(
            "SELECT r.id, r.status::text, r.error_message FROM recommendations r "
            "JOIN users u ON u.id = r.user_id WHERE u.identification = %s "
            "ORDER BY r.id DESC LIMIT 1",
            (session["identification"],),
        )
        row = cursor.fetchone()
    qa_db.rollback()

    assert row is not None, "La solicitud no dejo fila"
    recommendation_id = row[0]
    # A los 15 s, con la cola detenida, se anota lo observado. No prueba que siga asi para siempre.
    observed_during_outage = (row[1].lower(), row[2], timed_out, getattr(response, "status", None))

    deadline = time.time() + 45
    status = row[1].lower()
    error_message = row[2]
    while time.time() < deadline:
        with qa_db.cursor() as cursor:
            cursor.execute(
                "SELECT status::text, error_message FROM recommendations WHERE id = %s",
                (recommendation_id,),
            )
            status, error_message = cursor.fetchone()
        qa_db.rollback()
        status = status.lower()
        if status in {"failed", "completed"}:
            break
        time.sleep(1)

    print("Observado durante el corte:", observed_during_outage, "estado posterior:", status)
    assert status in {"failed", "completed"}, (observed_during_outage, status, error_message)
    if status == "failed":
        assert error_message

    deadline = time.time() + 30
    while time.time() < deadline:
        health = api_client.call("GET", "/health", timeout=5)
        if health.status == 200:
            return
        time.sleep(1)
