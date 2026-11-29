# ===
# Imports
# ---
import json
import os
import random
import urllib.error
import urllib.request

import psycopg2
import pytest

# ===
# Constantes
# ---
DEFAULT_DB_URL = "postgresql://qa:qa@127.0.0.1:5433/synapseed_qa"
REQUEST_TIMEOUT_SECONDS = 30
TEST_ID_PREFIX = "2"


# ===
# Cliente HTTP
# ---
# Respuesta simplificada para las peticiones de prueba a la API
class ApiResponse:
    def __init__(self, status, body):
        self.status = status
        self.body = body


# Cliente JSON que conserva las respuestas HTTP de error
class ApiClient:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")

    # Envia una peticion HTTP y decodifica el cuerpo JSON cuando es posible
    def call(self, method, path, body=None, token=None):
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
            with urllib.request.urlopen(
                request,
                timeout=REQUEST_TIMEOUT_SECONDS,
            ) as response:
                return ApiResponse(response.status, parse_body(response.read()))
        except urllib.error.HTTPError as error:
            return ApiResponse(error.code, parse_body(error.read()))


# Convierte el cuerpo JSON y conserva como texto las respuestas que no sean JSON
def parse_body(raw):
    text = raw.decode("utf-8")
    if not text:
        return None
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return text


# ===
# Datos sinteticos
# ---
# Genera una cedula de prueba unica con el prefijo acordado para Persona B
def new_identification():
    suffix = str(random.SystemRandom().randrange(100000000)).zfill(8)
    return TEST_ID_PREFIX + suffix


# Construye datos de registro para una cuenta sintetica
def new_user_data():
    identification = new_identification()
    return {
        "email": "qa.b." + identification + "@example.com",
        "full_name": "Persona QA B " + identification,
        "identification": identification,
        "phone": "88880000",
        "password": "QaB-" + identification,
    }


# Construye datos de zona con opciones documentadas en el asistente
def new_zone_payload(name=None):
    if name is None:
        name = "Zona QA B " + new_identification()
    return {
        "name": name,
        "soil_type": "Franco",
        "humidity": "Media",
        "temperature": "20°C - 25°C",
        "water_quality": "Buena",
        "location": "Cartago, Costa Rica",
    }


# ===
# Fixtures
# ---
# Abre una conexion de lectura a la base QA local
@pytest.fixture(scope="session")
def qa_db():
    connection = psycopg2.connect(os.environ.get("QA_DB_URL", DEFAULT_DB_URL))
    yield connection
    connection.close()


# Crea una cuenta sintetica nueva y devuelve sus credenciales
@pytest.fixture
def make_session(api_base_url):
    client = ApiClient(api_base_url)

    # Registra una persona nueva e inicia sesion para la prueba
    def create_session():
        data = new_user_data()
        registration = client.call("POST", "/auth/register", data)
        if registration.status != 201:
            raise RuntimeError("Registro sintetico fallo: " + str(registration.status))
        credentials = {
            "identification": data["identification"],
            "password": data["password"],
        }
        login = client.call("POST", "/auth/login", credentials)
        if login.status != 200:
            raise RuntimeError("Login sintetico fallo: " + str(login.status))
        data["token"] = login.body["access_token"]
        return data

    return create_session


# Entrega un cliente HTTP que usa la URL QA configurada para la suite
@pytest.fixture
def api_client(api_base_url):
    return ApiClient(api_base_url)


# Entrega una fabrica de zonas sinteticas para cada prueba
@pytest.fixture
def make_zone_payload():
    return new_zone_payload
