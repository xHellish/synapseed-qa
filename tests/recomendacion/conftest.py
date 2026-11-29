# Cuentas y acceso a la base del area de recomendacion.
# Las cedulas nuevas empiezan en 3. No se guardan contrasenas fijas.

import json
import os
import random
import urllib.error
import urllib.request

import psycopg2
import pytest

DEFAULT_DB_URL = "postgresql://qa:qa@127.0.0.1:5433/synapseed_qa"
REQUEST_TIMEOUT_SECONDS = 30
TEST_ID_PREFIX = "3"


class ApiResponse:
    def __init__(self, status, body):
        self.status = status
        self.body = body


class ApiClient:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")

    def call(self, method, path, body=None, token=None, timeout=REQUEST_TIMEOUT_SECONDS):
        headers = {"Content-Type": "application/json"}
        if token is not None:
            headers["Authorization"] = "Bearer " + token
        data = None
        if body is not None:
            data = json.dumps(body).encode("utf-8")
        request = urllib.request.Request(
            self.base_url + path,
            data=data,
            headers=headers,
            method=method,
        )
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return ApiResponse(response.status, parse_body(response.read()))
        except urllib.error.HTTPError as error:
            return ApiResponse(error.code, parse_body(error.read()))


def parse_body(raw):
    text = raw.decode("utf-8")
    if text == "":
        return None
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return text


def new_identification():
    digits = TEST_ID_PREFIX
    while len(digits) < 9:
        digits = digits + str(random.randint(0, 9))
    return digits


def new_user_data():
    identification = new_identification()
    return {
        "identification": identification,
        "full_name": "Persona QA C " + identification,
        "email": "qa.c." + identification + "@example.com",
        "phone": "88880000",
        "password": "QaC-" + identification,
    }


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


@pytest.fixture(scope="session")
def qa_db():
    try:
        connection = psycopg2.connect(os.environ.get("QA_DB_URL", DEFAULT_DB_URL))
    except psycopg2.OperationalError as error:
        pytest.skip("Postgres QA no disponible: " + str(error))
    yield connection
    connection.close()


@pytest.fixture
def api_client(api_base_url):
    return ApiClient(api_base_url)


@pytest.fixture
def make_session(api_base_url):
    client = ApiClient(api_base_url)

    def create_session():
        data = new_user_data()
        registration = client.call("POST", "/auth/register", data)
        if registration.status != 201:
            raise RuntimeError("Registro sintetico fallo: " + str(registration.status) + " " + str(registration.body))
        login = client.call(
            "POST",
            "/auth/login",
            {"identification": data["identification"], "password": data["password"]},
        )
        if login.status != 200:
            raise RuntimeError("Login sintetico fallo: " + str(login.status))
        data["token"] = login.body["access_token"]
        data["user_id"] = login.body.get("user", {}).get("id")
        return data

    return create_session
