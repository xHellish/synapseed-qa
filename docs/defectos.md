# Registro de defectos

Consolida: Kevin Alanis (Persona C). Cada quien registra los defectos que encuentra en su propia sección, con IDs `DEF-A01`, `DEF-B01` o `DEF-C01` según la persona, para que los números no choquen. La severidad la decide quien prueba; la prioridad es una propuesta para quien decide sobre el producto.

Todos los defectos se observaron en el commit `ec14b12` de SynapSeed. Los del ambiente QA local se reproducen con `env/docker-compose.qa.yml` y datos sintéticos.

## Escalas

| Severidad | Criterio |
|-----------|----------|
| Crítica | Compromete cuentas o datos de otras personas, o impide usar el sistema, sin contorno |
| Alta | Falla un requisito de seguridad, rendimiento o una función principal con impacto real, o el contorno no está al alcance de quien usa el sistema |
| Media | Falla parcial con contorno, o un problema que hoy no causa daño pero lo facilita |
| Baja | Impacto mínimo: calidad interna, mensajes o documentación |

| Prioridad | Criterio |
|-----------|----------|
| Alta | Corregir antes de poner el sistema en manos de personas usuarias |
| Media | Corregir en la siguiente versión |
| Baja | Corregir cuando haya capacidad |

## Resumen

| ID | Título | Severidad | Prioridad | Estado | Caso que lo encontró | Responsable |
|----|--------|-----------|-----------|--------|----------------------|-------------|
| DEF-A01 | Restablecimiento de contraseña sin verificación permite tomar cualquier cuenta | Crítica | Alta | Abierto | CP-RNF01-01 (SEC-01) | Ben Farz |
| DEF-A02 | Los errores 500 exponen el traceback y rutas internas | Alta | Alta | Abierto | CP-RNF01-05 (SEC-05) | Ben Farz |
| DEF-A03 | El login no limita los intentos fallidos | Alta | Alta | Abierto | CP-RNF01-06 (SEC-06) | Ben Farz |
| DEF-A13 | Con el secreto JWT por defecto o el de `.env.example`, cualquiera fabrica tokens válidos | Alta | Alta | Abierto | CP-RNF01-07 | Ben Farz |
| DEF-A14 | La imagen de producción del frontend responde 502 a todas las llamadas a la API | Alta | Alta | Abierto | CP-RNF01-08 (SEC-08) | Ben Farz |
| DEF-A04 | Una instalación desde cero falla por enums incompatibles | Alta | Media | Abierto | Construcción del ambiente QA | Ben Farz |
| DEF-A05 | El seed no carga productos porque sus CSV no están en el repo | Alta | Media | Abierto | Construcción del ambiente QA | Ben Farz |
| DEF-A06 | El bcrypt del login bloquea todo el backend | Alta | Media | Abierto | CP-RNF04-01 (PERF-01) | Ben Farz |
| DEF-A07 | Con varias personas, las recomendaciones superan los 50 s documentados | Alta | Media | Abierto | CP-RNF04-02 (PERF-02) | Ben Farz |
| DEF-A08 | Zonas no valida la entrada: acepta campos extra y responde 500 a tipos incorrectos | Media | Media | Abierto | CP-RNF01-04 (SEC-04) | Ben Farz |
| DEF-A15 | Ni el frontend ni la API envían cabeceras de seguridad | Media | Media | Abierto | CP-RNF01-08 (SEC-08) | Ben Farz |
| DEF-A17 | El tiempo de respuesta del login revela qué cédulas están registradas | Media | Media | Abierto | CP-RNF01-09 (SEC-09) | Ben Farz |
| DEF-A09 | El health check responde "ok" con Redis caído | Media | Media | Abierto | Prueba de humo de la API y verificación con Redis detenido | Ben Farz |
| DEF-A10 | El stream de progreso de una recomendación no exige token | Media | Baja | Abierto | CP-RNF01-03 (SEC-03) | Ben Farz |
| DEF-A11 | Un token inválido responde 503 con detalles de configuración | Baja | Baja | Abierto | CP-RNF01-02 (SEC-02) | Ben Farz |
| DEF-A16 | La documentación de la API queda expuesta en producción y carga scripts de un CDN sin SRI | Baja | Baja | Abierto | CP-RNF01-08 (SEC-08) | Ben Farz |
| DEF-A12 | El registro está definido en dos esquemas con reglas distintas | Baja | Baja | Abierto | CP-RF01-07 | Ben Farz |
| DEF-B01 | Falta el catálogo de agroquímicos documentado | Alta | Alta | Abierto | CP-RF04-04 | Josué Calderón |
| DEF-B02 | El catálogo de problemas no devuelve categorías | Media | Media | Abierto | CP-RF04-02 | Josué Calderón |
| DEF-B03 | Dos archivos de prueba backend no se recolectan con la configuración del proyecto | Media | Media | Abierto | Verificación inicial (hallazgo 1) | Josué Calderón |
| DEF-B04 | Una prueba del mapper espera un valor incompatible con su contrato | Baja | Baja | Abierto | Verificación inicial (hallazgo 2) | Josué Calderón |
| DEF-B05 | El frontend no fija dependencias para instalaciones reproducibles | Media | Media | Abierto | Verificación inicial (hallazgo 5) | Josué Calderón |
| DEF-B06 | La dependencia transitiva de Celery impide iniciar el worker | Alta | Alta | Abierto | Verificación inicial (hallazgo 6) | Josué Calderón |
| DEF-B07 | El modelo de embeddings configurado no está disponible | Alta | Alta | Abierto | Verificación inicial (hallazgo 7) | Josué Calderón |
| DEF-B08 | El comentario de embeddings contradice el modelo configurado | Baja | Baja | Abierto | Verificación inicial (hallazgo 8) | Josué Calderón |
| DEF-B09 | Embeddings de dimensión incorrecta se truncan o rellenan en silencio | Alta | Media | Abierto | Verificación inicial (hallazgo 9) | Josué Calderón |
| DEF-B10 | La configuración documenta una base local que Compose no proporciona | Media | Media | Abierto | Verificación inicial (hallazgo 10) | Josué Calderón |
| DEF-B11 | La columna de tiempo de procesamiento de la Spec no existe en el modelo | Media | Media | Abierto | Verificación inicial (hallazgo 18) | Josué Calderón |
| DEF-B12 | Los nombres de columnas de producto no coinciden con la Spec | Media | Media | Abierto | Verificación inicial (hallazgo 24) | Josué Calderón |
| DEF-B13 | Los controles de selección no exponen sus etiquetas como nombres accesibles | Alta | Alta | Abierto | Revisión manual WCAG (WCAG-B01) | Josué Calderón |
| DEF-B14 | El texto blanco de acciones principales no alcanza el contraste mínimo AA | Media | Media | Abierto | Revisión manual WCAG (WCAG-B02) | Josué Calderón |
| DEF-B15 | El asistente no expone semánticamente el paso actual | Media | Media | Abierto | Revisión manual WCAG (WCAG-B03) | Josué Calderón |
| DEF-B16 | La cobertura del backend es 52.73%, bajo el 80% que fija el proyecto | Media | Media | Abierto | CP-RNF02-01 | Josué Calderón |
| DEF-B17 | El backend no cumple las reglas de Ruff que configura el propio proyecto | Baja | Baja | Abierto | CP-RNF02-02 | Josué Calderón |
| DEF-B18 | Zonas, catálogos y recomendaciones no tienen capa de servicios: los routers contienen la lógica de negocio | Media | Media | Abierto | CP-RNF02-03 (inspección formal) | Josué Calderón |
| DEF-C01 | Reenviar un ticket ya completado vuelve a procesarlo | Alta | Media | Abierto | CP-RNF03-06 | Kevin Alanis |
| DEF-C02 | Una humedad no reconocida se guarda como 60 y la solicitud se acepta | Media | Media | Abierto | CP-RF05-04 | Kevin Alanis |
| DEF-C03 | La interfaz no ofrece un historial para reabrir una recomendación | Alta | Alta | Abierto | CP-RF06-04 | Kevin Alanis |

## Defectos de Ben Farz (Persona A)

### DEF-A01

| Campo | Valor |
|-------|-------|
| Título | Restablecimiento de contraseña sin verificación permite tomar cualquier cuenta |
| Descripción | `POST /api/v1/auth/reset-password` es público y, en modo de autenticación local (sin Supabase configurado), cambia la contraseña de cualquier cuenta con solo la cédula y el correo, sin token, enlace ni código enviado al correo. La pantalla de login ofrece este flujo (`LoginPage.tsx`), y el modo local es el que queda activo si se copia `.env.example` sin llenar Supabase. La cédula y el correo no son secretos, así que cualquier persona que los conozca toma la cuenta |
| Característica 25010 | Seguridad (autenticidad, integridad, resistencia) |
| Severidad | Crítica |
| Prioridad | Alta |
| Pasos para reproducir | 1. Levantar el ambiente QA local. 2. Registrar una cuenta (víctima). 3. Sin token, enviar `POST /auth/reset-password` con la cédula y el correo de la víctima y `new_password` elegida por el atacante. 4. Iniciar sesión con la cédula de la víctima y esa contraseña. 5. Intentar iniciar sesión con la contraseña original |
| Resultado esperado | El restablecimiento exige una prueba de control de la cuenta y, sin ella, la contraseña no cambia (RNF-01, criterio 2) |
| Resultado actual | El paso 3 responde 204, el paso 4 entrega un token y el paso 5 responde 401: la cuenta queda en manos del atacante |
| Evidencia | `test_cp_rnf01_01_reset_sin_verificacion_no_toma_la_cuenta` en `reports/pytest/auth-seguridad.txt`; `tests/auth-seguridad/security/verificaciones.md` |
| Estado | Abierto |
| Responsable | Ben Farz |
| Caso de prueba que lo encontró | CP-RNF01-01 (SEC-01). Hallazgo 27 |

### DEF-A02

| Campo | Valor |
|-------|-------|
| Título | Los errores 500 exponen el traceback y rutas internas |
| Descripción | `app/config.py` define `debug: bool = True` por defecto, `.env.example` trae `DEBUG=true` y FastAPI se crea con `debug=settings.debug`. Cualquier excepción no controlada devuelve el traceback de Python en texto plano, con rutas del servidor y librerías instaladas. Se observó primero en `POST /recommendations/request` con la configuración de Supabase y se reproduce en el ambiente local con `POST /zones` |
| Característica 25010 | Seguridad (confidencialidad) |
| Severidad | Alta |
| Prioridad | Alta |
| Pasos para reproducir | 1. Iniciar sesión con un usuario sintético. 2. Enviar `POST /api/v1/zones` con el cuerpo `{"name": 123}`. 3. Leer el cuerpo de la respuesta |
| Resultado esperado | 500 con un mensaje genérico, sin trazas ni rutas internas (RNF-01, criterio 7) |
| Resultado actual | 500 con `Traceback (most recent call last)`, rutas como `/usr/local/lib/python3.12/site-packages/starlette/...` y el código que falló |
| Evidencia | `test_cp_rnf01_05_error_500_sin_traceback` en `reports/pytest/auth-seguridad.txt` |
| Estado | Abierto |
| Responsable | Ben Farz |
| Caso de prueba que lo encontró | CP-RNF01-05 (SEC-05). Hallazgo 14 |

### DEF-A03

| Campo | Valor |
|-------|-------|
| Título | El login no limita los intentos fallidos |
| Descripción | Ningún middleware ni dependencia limita las peticiones al login: no hay espera progresiva, bloqueo temporal ni respuesta 429. Una contraseña se puede adivinar a la velocidad que permita el servidor. Agrava DEF-A01, porque tampoco limita el restablecimiento |
| Característica 25010 | Seguridad (autenticidad, resistencia) |
| Severidad | Alta |
| Prioridad | Alta |
| Pasos para reproducir | 1. Registrar una cuenta. 2. Enviar 30 `POST /auth/login` seguidos con su cédula y contraseñas incorrectas distintas. 3. Iniciar sesión con la contraseña correcta |
| Resultado esperado | Antes del intento 30 aparece una espera, un bloqueo temporal o una respuesta 429 (RNF-01, criterio 8, derivado de OWASP ASVS 4.0, requisito 2.2.1) |
| Resultado actual | Los 30 intentos responden 401, a unos 4 por segundo, y luego la contraseña correcta funciona sin restricción |
| Evidencia | `test_cp_rnf01_06_login_limita_intentos_fallidos` en `reports/pytest/auth-seguridad.txt` |
| Estado | Abierto |
| Responsable | Ben Farz |
| Caso de prueba que lo encontró | CP-RNF01-06 (SEC-06). Hallazgo 30 |

### DEF-A04

| Campo | Valor |
|-------|-------|
| Título | Una instalación desde cero falla por enums incompatibles |
| Descripción | `alembic/versions/001_initial_schema.py` crea los tipos `product_category`, `product_status`, `toxic_band`, `recommendation_status`, `audit_action` y `regulationtype` con etiquetas en minúscula. Los modelos usan `SQLEnum` sin `values_callable`, así que escriben el nombre del miembro en mayúscula. En una base creada con las migraciones, el seed y cualquier escritura de productos, recomendaciones o auditoría fallan. La base de Supabase tiene las etiquetas en mayúscula, así que no se creó con estas migraciones |
| Característica 25010 | Flexibilidad (instalabilidad); Mantenibilidad (modificabilidad) |
| Severidad | Alta |
| Prioridad | Media |
| Pasos para reproducir | 1. Crear una base Postgres vacía. 2. Ejecutar `alembic upgrade head` contra ella. 3. Consultar `SELECT enum_range(NULL::regulationtype)`. 4. Ejecutar `SELECT 'DECRETO'::regulationtype`, el valor que escribe el ORM. 5. Alternativamente, correr `python -m app.db.seed` |
| Resultado esperado | Las migraciones crean el mismo esquema que esperan los modelos, y el sistema funciona instalado desde cero |
| Resultado actual | El paso 3 devuelve `{decreto,ley,...}`; el paso 4 falla con `invalid input value for enum regulationtype: "DECRETO"`, el mismo error del seed |
| Evidencia | `reports/manual/def-enums-migraciones.txt`; contorno en `env/align_enums.py` |
| Estado | Abierto |
| Responsable | Ben Farz |
| Caso de prueba que lo encontró | Construcción del ambiente QA local (2026-11-26). Hallazgo 26 |

### DEF-A05

| Campo | Valor |
|-------|-------|
| Título | El seed no carga productos porque sus CSV no están en el repo |
| Descripción | `app/db/seed.py` lee `output/plaguicidas.csv`, `output/fertilizantes.csv` y `output/lmr.csv`, pero la carpeta `output/` no existe y el repositorio no versiona ningún CSV. En una instalación nueva el seed termina sin error y sin productos, y el asistente no puede recomendar nada |
| Característica 25010 | Flexibilidad (instalabilidad); Adecuación funcional (completitud) |
| Severidad | Alta |
| Prioridad | Media |
| Pasos para reproducir | 1. Clonar SynapSeed en el commit `ec14b12`. 2. Buscar la carpeta `output/` y los archivos `.csv` versionados (`git ls-files '*.csv'`). 3. Correr el seed en una base nueva y contar los productos |
| Resultado esperado | El repositorio incluye los datos del catálogo, o documenta cómo obtenerlos, y el seed falla con un mensaje claro si faltan |
| Resultado actual | No existe `output/`, hay 0 archivos `.csv` versionados y el seed termina "exitosamente" con 0 productos |
| Evidencia | `reports/manual/def-seed-sin-csv.txt`; contorno en `env/seed_synthetic.py` |
| Estado | Abierto |
| Responsable | Ben Farz |
| Caso de prueba que lo encontró | Construcción del ambiente QA local (2026-11-26). Hallazgo 25 |

### DEF-A06

| Campo | Valor |
|-------|-------|
| Título | El bcrypt del login bloquea todo el backend |
| Descripción | `authenticate_user` y `register_user` son funciones `async`, pero llaman a `verify_password` y `get_password_hash` (passlib con bcrypt) de forma síncrona, sin `run_in_threadpool`. Cada login ocupa el event loop unos 250 ms y, mientras tanto, el proceso no atiende ninguna otra petición. Afecta el modo de autenticación local y el respaldo con hash local; en modo Supabase el login es una llamada HTTP asíncrona |
| Característica 25010 | Eficiencia de desempeño (comportamiento temporal, capacidad) |
| Severidad | Alta |
| Prioridad | Media |
| Pasos para reproducir | 1. Medir `GET /catalogs/crops` sin carga. 2. Lanzar 10 hilos que hagan login sin parar. 3. Medir de nuevo `GET /catalogs/crops`, que no usa bcrypt ni token. Automatizado en `tests/auth-seguridad/performance/event_loop_check.py` |
| Resultado esperado | Las lecturas mantienen su tiempo aunque haya logins en curso; p95 de lecturas menor a 500 ms y del login menor a 1000 ms con 20 sesiones (umbrales de RNF-04 en `plan-calidad.md`) |
| Resultado actual | El catálogo pasa de una mediana de 10.4 ms a 2403 ms durante 10 logins, casi 10 x 250 ms. En PERF-01, con 20 usuarios, p95 del login de 5120 ms y de lecturas de 2060 ms |
| Evidencia | `reports/k6/perf-01-diagnostico.txt`, `reports/k6/perf-01.txt`, `tests/auth-seguridad/performance/resultados.md` |
| Estado | Abierto |
| Responsable | Ben Farz |
| Caso de prueba que lo encontró | CP-RNF04-01 (PERF-01). Hallazgo 31 |

### DEF-A07

| Campo | Valor |
|-------|-------|
| Título | Con varias personas, las recomendaciones superan los 50 s documentados |
| Descripción | La Spec (línea 201) y `Dockerfile.worker` fijan el worker de Celery con `--concurrency=1`, así que el pipeline procesa una recomendación a la vez y cada solicitud espera a las anteriores. La meta de 10 a 50 s del MVP solo se cumple con una persona. Es una contradicción entre dos decisiones de la Spec más que un error de código |
| Característica 25010 | Eficiencia de desempeño (capacidad, comportamiento temporal) |
| Severidad | Alta |
| Prioridad | Media |
| Pasos para reproducir | 1. Levantar el LLM falso con `FAKE_LLM_DELAY_MS=3000` (`up -d --force-recreate fake-llm`). 2. Correr `run_k6.sh recommendation_load.js perf-02-rampa-delay-3000`: escalones de 2, 5 y 10 usuarios que piden recomendaciones seguidas. 3. Leer `recommendation_total_ms` total y por escalón |
| Resultado esperado | p95 del tiempo de solicitud a resultado de 50 s o menos (RNF-04, criterio 1) |
| Resultado actual | Una recomendación sola tarda 10.5 s. El p95 sube de 19.4 s con 2 usuarios a 49.0 s con 5 y a 93 s con 10 (92 s en total). La primera versión con carga fija dio el mismo resultado (p95 de 94 s). Con el LLM real (103 s medidos, hallazgo 21) la décima persona esperaría más de 15 minutos |
| Evidencia | `reports/k6/perf-02-rampa-delay-3000.txt` y `.json`, `reports/k6/perf-02-delay-3000.txt`; `tests/auth-seguridad/performance/resultados.md` |
| Estado | Abierto |
| Responsable | Ben Farz |
| Caso de prueba que lo encontró | CP-RNF04-02 (PERF-02). Hallazgo 32 |

### DEF-A08

| Campo | Valor |
|-------|-------|
| Título | Zonas no valida la entrada: acepta campos extra y responde 500 a tipos incorrectos |
| Descripción | `POST` y `PUT /api/v1/zones` reciben `payload: dict` en lugar de un schema de Pydantic. `clean_payload` copia solo los campos conocidos, así que `user_id` y los campos extra no llegan a la base, pero se aceptan sin aviso. Los tipos no se validan: un nombre numérico falla en `.strip()` y una latitud de texto falla en asyncpg, y ambos terminan en 500 con traceback (ver DEF-A02) |
| Característica 25010 | Seguridad (integridad); Fiabilidad (tolerancia a fallos) |
| Severidad | Media |
| Prioridad | Media |
| Pasos para reproducir | 1. Iniciar sesión. 2. `POST /zones` con una zona válida más `"extra_field": "x"`. 3. `POST /zones` con `"name": 123`. 4. `POST /zones` con `"latitude": "texto"` |
| Resultado esperado | 422 en los tres casos, con el campo que falla (RF-03, criterio 5; RNF-01, criterio 5) |
| Resultado actual | Paso 2: 201. Pasos 3 y 4: 500 con traceback |
| Evidencia | `test_cp_rnf01_04_entrada_invalida_en_zona_se_rechaza` en `reports/pytest/auth-seguridad.txt` |
| Estado | Abierto |
| Responsable | Ben Farz |
| Caso de prueba que lo encontró | CP-RNF01-04 (SEC-04). Hallazgo 15 |

### DEF-A09

| Campo | Valor |
|-------|-------|
| Título | El health check responde "ok" con Redis caído |
| Descripción | `GET /api/v1/health` solo verifica la base de datos; Redis y el LLM aparecen siempre como `"pending"`. La Spec lo define como "DB + Redis + LLM API". Con Redis caído el health dice `"ok"`, así que un orquestador o un monitor no detectan que el sistema no puede encolar recomendaciones |
| Característica 25010 | Fiabilidad (disponibilidad); Mantenibilidad (analizabilidad) |
| Severidad | Media |
| Prioridad | Media |
| Pasos para reproducir | 1. Con el ambiente QA arriba, consultar `GET /health` y pedir una recomendación. 2. Detener Redis (`docker compose -f env/docker-compose.qa.yml stop redis`). 3. Repetir ambas peticiones. 4. Volver a levantar Redis |
| Resultado esperado | Con Redis caído, el health check informa `"redis": "error"` y un estado distinto de `"ok"` |
| Resultado actual | El health responde 200 con `"status": "ok"` y `"redis": "pending"` antes, durante y después de la caída, mientras la solicitud de recomendación responde 500 con traceback |
| Evidencia | `reports/manual/def-health-sin-redis.txt` |
| Estado | Abierto |
| Responsable | Ben Farz |
| Caso de prueba que lo encontró | Prueba de humo de la API (2026-11-24) y verificación con Redis detenido (2026-11-27). Hallazgo 20 |

### DEF-A10

| Campo | Valor |
|-------|-------|
| Título | El stream de progreso de una recomendación no exige token |
| Descripción | `GET /api/v1/recommendations/stream/{ticket_id}` no usa `get_current_user`: sin token entrega el estado, el paso actual y el mensaje de error de la recomendación de cualquier persona. El `ticket_id` es un UUID y es difícil de adivinar, lo que baja el riesgo, pero es el único endpoint con datos de una persona que no exige autenticación |
| Característica 25010 | Seguridad (confidencialidad) |
| Severidad | Media |
| Prioridad | Baja |
| Pasos para reproducir | 1. Con una sesión, pedir una recomendación y anotar el `ticket_id`. 2. Sin encabezado `Authorization`, consultar `GET /recommendations/stream/{ticket_id}` |
| Resultado esperado | 401 sin token (RNF-01, criterio 1) |
| Resultado actual | 200 con el evento `status` de la recomendación |
| Evidencia | `test_cp_rnf01_03_stream_de_progreso_exige_token` en `reports/pytest/auth-seguridad.txt` |
| Estado | Abierto |
| Responsable | Ben Farz |
| Caso de prueba que lo encontró | CP-RNF01-03 (SEC-03). Hallazgo 28 |

### DEF-A11

| Campo | Valor |
|-------|-------|
| Título | Un token inválido responde 503 con detalles de configuración |
| Descripción | En modo de autenticación local, cuando un token no pasa la validación local, `resolve_user_from_token` lo reenvía a la validación de Supabase, que no está configurada. La respuesta es 503 con el mensaje "SUPABASE_URL y SUPABASE_ANON_KEY deben estar configurados". El acceso se niega correctamente, pero el código dice "servicio no disponible" y el mensaje revela la configuración interna |
| Característica 25010 | Seguridad (confidencialidad); Compatibilidad (interoperabilidad) |
| Severidad | Baja |
| Prioridad | Baja |
| Pasos para reproducir | 1. Iniciar sesión y tomar el token. 2. Alterarlo de cualquiera de estas formas: `alg: none`, otro `sub` con la firma original, firma con otro secreto, `abc.def.ghi`. 3. Consultar `GET /users/me` con el token alterado |
| Resultado esperado | 401 "Token inválido o expirado", sin nombres de variables de configuración (RNF-01, criterios 1 y 7) |
| Resultado actual | 503 "SUPABASE_URL y SUPABASE_ANON_KEY deben estar configurados" en los 5 tipos de token |
| Evidencia | `test_cp_rnf01_02_token_manipulado_responde_401` en `reports/pytest/auth-seguridad.txt` |
| Estado | Abierto |
| Responsable | Ben Farz |
| Caso de prueba que lo encontró | CP-RNF01-02 (SEC-02). Hallazgo 29 |

### DEF-A12

| Campo | Valor |
|-------|-------|
| Título | El registro está definido en dos esquemas con reglas distintas |
| Descripción | `app/schemas/auth.py` (`RegisterRequest`: cédula de 5 o más caracteres, contraseña de 6 o más) y `app/schemas/user.py` (`UserRegister`: cédula de 9 a 12 dígitos, contraseña de 8 o más) definen el mismo registro. El router usa `UserRegister`, así que hoy rige la regla más estricta, pero hay dos fuentes de verdad y quien use la otra aceptará datos inválidos |
| Característica 25010 | Mantenibilidad (analizabilidad, modificabilidad) |
| Severidad | Baja |
| Prioridad | Baja |
| Pasos para reproducir | 1. Validar con ambos esquemas una cédula de 5 dígitos, una de 8, una contraseña de 6 caracteres y una de 7. 2. Comparar los resultados |
| Resultado esperado | Una sola definición del registro, o ambas con las mismas reglas |
| Resultado actual | Los 4 valores se aceptan en `RegisterRequest` y se rechazan en `UserRegister` |
| Evidencia | `test_cp_rf01_07_esquemas_de_registro_consistentes` (4 `XFAIL`) en `reports/pytest/auth-seguridad.txt` |
| Estado | Abierto |
| Responsable | Ben Farz |
| Caso de prueba que lo encontró | CP-RF01-07. Hallazgo 17 |

### DEF-A13

| Campo | Valor |
|-------|-------|
| Título | Con el secreto JWT por defecto o el de `.env.example`, cualquiera fabrica tokens válidos |
| Descripción | `app/config.py` define `jwt_secret: str = "change-me-in-production"` y `.env.example` publica `JWT_SECRET` con otro valor fijo. La configuración no valida el secreto: el backend arranca igual en `production` con cualquiera de los dos. `resolve_user_from_token` intenta primero validar el token como JWT local en cualquier modo, también con Supabase configurado, así que con un secreto público cualquier persona firma un token con `sub` igual al id de otra y entra a su cuenta sin contraseña. El comentario de `.env.example` pide generar un valor aleatorio, pero nada lo exige |
| Característica 25010 | Seguridad (autenticidad, confidencialidad, integridad) |
| Severidad | Alta |
| Prioridad | Alta |
| Pasos para reproducir | 1. Con el ambiente QA arriba, levantar un backend temporal con el `JWT_SECRET` de `.env.example` (comando en `tests/auth-seguridad/security/forge_token_check.py`). 2. Correr `forge_token_check.py`: firma un token para el id 1 con ese secreto, sin login. 3. Consultar `GET /users/me` y `GET /zones` con ese token. 4. Validar `Settings(app_env="production", jwt_secret=<secreto público>)` |
| Resultado esperado | El backend no arranca en producción con un secreto conocido, y un token que no emitió el servidor no da acceso (RNF-01, criterios 1 y 6) |
| Resultado actual | Paso 3: 200 con el perfil y las zonas del usuario 900000001. Paso 4: la configuración se acepta sin error. Con el secreto aleatorio del ambiente QA, el mismo token no da acceso |
| Evidencia | `reports/manual/def-jwt-secreto-publico.txt`; `test_cp_rnf01_07_produccion_rechaza_secreto_publico` (2 `XFAIL`) y `test_cp_rnf01_07_secreto_por_defecto_permite_fabricar_tokens` en `reports/pytest/auth-seguridad.txt` |
| Estado | Abierto |
| Responsable | Ben Farz |
| Caso de prueba que lo encontró | CP-RNF01-07. Hallazgo 33 |

### DEF-A14

| Campo | Valor |
|-------|-------|
| Título | La imagen de producción del frontend responde 502 a todas las llamadas a la API |
| Descripción | El frontend llama a la API con 15 rutas relativas (`/api/v1/...`). En desarrollo funcionan porque el servidor de Vite las reenvía al backend (`vite.config.ts`, `proxy`). La etapa `prod` de `src/frontend/Dockerfile` sirve la aplicación con nginx y una configuración que contiene `location /api/ { return 502; }`, sin reenvío al backend. Desplegada con esa imagen, la interfaz carga pero ninguna función responde: ni registro, ni login, ni recomendaciones |
| Característica 25010 | Adecuación funcional (completitud funcional); Fiabilidad (disponibilidad) |
| Severidad | Alta |
| Prioridad | Alta |
| Pasos para reproducir | 1. Con el ambiente QA arriba, construir `docker build --target prod -t synapseed-qa-frontend-prod synapseed/src/frontend`. 2. Correr `docker run -d --rm -p 127.0.0.1:8080:80 synapseed-qa-frontend-prod`. 3. Pedir `GET /`, `GET /api/v1/health` y `POST /api/v1/auth/login` a `http://127.0.0.1:8080` |
| Resultado esperado | La imagen de producción reenvía `/api/` al backend, o el frontend usa una URL de API configurable, y el login responde 200 o 401 según las credenciales |
| Resultado actual | `GET /` responde 200, pero `GET /api/v1/health` y `POST /api/v1/auth/login` responden 502 |
| Evidencia | `reports/manual/def-frontend-prod-sin-api.txt` |
| Estado | Abierto |
| Responsable | Ben Farz |
| Caso de prueba que lo encontró | CP-RNF01-08 (SEC-08), al revisar si las alertas de ZAP del frontend aplicaban a producción. Hallazgo 34 |

### DEF-A15

| Campo | Valor |
|-------|-------|
| Título | Ni el frontend ni la API envían cabeceras de seguridad |
| Descripción | Ninguna respuesta incluye `Content-Security-Policy`, `X-Frame-Options` o `frame-ancestors`, `X-Content-Type-Options`, `Permissions-Policy` ni las cabeceras `Cross-Origin-*`. Ocurre en el servidor de desarrollo, en el nginx de producción (solo envía `Server: nginx/1.27.5`) y en las respuestas de FastAPI, que no tiene middleware de cabeceras. Sin ellas, la aplicación se puede incrustar en un sitio ajeno para engañar a la persona (clickjacking) y una inyección de script no tiene una segunda barrera |
| Característica 25010 | Seguridad (integridad, confidencialidad) |
| Severidad | Media |
| Prioridad | Media |
| Pasos para reproducir | 1. Correr `bash tests/auth-seguridad/security/run_zap.sh http://127.0.0.1:5173 zap-frontend` y `... http://127.0.0.1:8000/docs zap-api`. 2. Revisar las alertas 10038, 10020, 10021, 10063 y 90004. 3. Confirmar en producción con `curl -D - http://127.0.0.1:8080/` sobre la imagen de DEF-A14, y en la API con `GET /api/v1/catalogs/crops` |
| Resultado esperado | Las respuestas incluyen al menos CSP, protección contra clickjacking y `X-Content-Type-Options: nosniff` (RNF-01, criterio 5) |
| Resultado actual | ZAP reporta las 5 cabeceras ausentes en la interfaz y en la API (riesgo medio para CSP y clickjacking); nginx de producción y FastAPI no envían ninguna |
| Evidencia | `reports/zap/zap-frontend.html` y `.json`, `reports/zap/zap-api.html` y `.json`; `reports/manual/def-frontend-prod-sin-api.txt` (cabeceras de producción) |
| Estado | Abierto |
| Responsable | Ben Farz |
| Caso de prueba que lo encontró | CP-RNF01-08 (SEC-08). Hallazgo 35 |

### DEF-A16

| Campo | Valor |
|-------|-------|
| Título | La documentación de la API queda expuesta en producción y carga scripts de un CDN sin SRI |
| Descripción | `app/main.py` crea la aplicación con `docs_url="/docs"`, `redoc_url="/redoc"` y `openapi_url="/openapi.json"` sin depender del ambiente, así que la documentación interactiva y el esquema completo de la API quedan públicos también en producción. Swagger UI carga JavaScript y CSS de `cdn.jsdelivr.net` sin atributo `integrity`, de modo que un archivo alterado en el CDN se ejecutaría en el origen de la API |
| Característica 25010 | Seguridad (confidencialidad, integridad) |
| Severidad | Baja |
| Prioridad | Baja |
| Pasos para reproducir | 1. Correr `bash tests/auth-seguridad/security/run_zap.sh http://127.0.0.1:8000/docs zap-api`. 2. Revisar las alertas 90003 y 10017. 3. Leer `create_app` en `app/main.py` |
| Resultado esperado | La documentación se desactiva fuera de desarrollo, o sus recursos se sirven localmente o con SRI |
| Resultado actual | `/docs` responde 200 sin condición de ambiente y sus scripts externos no tienen `integrity` |
| Evidencia | `reports/zap/zap-api.html` y `.json` |
| Estado | Abierto |
| Responsable | Ben Farz |
| Caso de prueba que lo encontró | CP-RNF01-08 (SEC-08). Hallazgo 36 |

### DEF-A17

| Campo | Valor |
|-------|-------|
| Título | El tiempo de respuesta del login revela qué cédulas están registradas |
| Descripción | El login responde igual (401, "Cédula o contraseña incorrectos") ante una contraseña incorrecta y ante una cédula inexistente, pero `authenticate_user` responde de inmediato cuando la cédula no existe y solo calcula bcrypt cuando existe. La diferencia de tiempo, de más de 200 ms, permite saber si una cédula tiene cuenta. Combinado con DEF-A03 (sin límite de intentos) y DEF-A01 (reset con cédula y correo), facilita elegir víctimas |
| Característica 25010 | Seguridad (confidencialidad) |
| Severidad | Media |
| Prioridad | Media |
| Pasos para reproducir | 1. Con el ambiente QA arriba, correr `tests/auth-seguridad/security/login_timing_check.py`. 2. Comparar los tiempos de la cédula registrada 900000001 y de la inexistente 500000000, ambas con contraseña incorrecta |
| Resultado esperado | Tiempos que se superponen, por ejemplo calculando un hash de relleno cuando la cédula no existe (RNF-01, criterio 1; complementa RF-02, criterio 3) |
| Resultado actual | Cédula registrada: de 234 a 339 ms (mediana 244 ms). Cédula inexistente: de 8 a 28 ms (mediana 10 ms). Mismo código y mismo cuerpo |
| Evidencia | `reports/manual/def-login-enumeracion-tiempo.txt`; también visible en `reports/postman/auth-seguridad.txt` (252 ms contra 15 ms) |
| Estado | Abierto |
| Responsable | Ben Farz |
| Caso de prueba que lo encontró | CP-RNF01-09 (SEC-09), a partir de la corrida de Postman. Hallazgo 37 |

## Defectos de Josué Calderón (Persona B)

### DEF-B01

| Campo | Valor |
|-------|-------|
| Título | Falta el catálogo de agroquímicos documentado |
| Descripción | La sección 4 de la Spec validada define `GET /api/v1/catalogs/agrochemicals` para el campo de último agroquímico usado. La ruta no está implementada en `app/api/v1/catalogs.py`, por lo que la API no ofrece el catálogo que requiere RF-04 |
| Característica 25010 | Adecuación funcional (completitud funcional) |
| Severidad | Alta |
| Prioridad | Alta |
| Pasos para reproducir | 1. Levantar el ambiente QA local. 2. Enviar `GET http://127.0.0.1:8000/api/v1/catalogs/agrochemicals` sin datos de perfil. |
| Resultado esperado | La ruta responde una lista de agroquímicos conocidos para el dropdown del asistente, como define RF-04 |
| Resultado actual | La API responde 404 porque no existe la ruta |
| Evidencia | `tests/zonas-catalogos/integration/test_zones_catalogs_api.py::test_cp_rf04_04_agrochemicals_catalog_documented`; `reports/pytest/zonas-catalogos.txt` |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | CP-RF04-04 |

### DEF-B02

| Campo | Valor |
|-------|-------|
| Título | El catálogo de problemas no devuelve categorías |
| Descripción | La Spec validada, sección 4, exige que los problemas del catálogo estén categorizados. `GET /api/v1/catalogs/problems` devuelve objetos con `id` y `name`, sin un campo de categoría que permita agrupar las opciones |
| Característica 25010 | Adecuación funcional (completitud funcional) |
| Severidad | Media |
| Prioridad | Media |
| Pasos para reproducir | 1. Levantar el ambiente QA local. 2. Enviar `GET http://127.0.0.1:8000/api/v1/catalogs/problems`. 3. Revisar los campos de cada elemento |
| Resultado esperado | Cada problema identifica su categoría, de acuerdo con RF-04 |
| Resultado actual | La respuesta contiene problemas sin campo de categoría |
| Evidencia | `tests/zonas-catalogos/integration/test_zones_catalogs_api.py::test_cp_rf04_02_problems_have_categories`; `reports/pytest/zonas-catalogos.txt` |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | CP-RF04-02 |

### DEF-B03

| Campo | Valor |
|-------|-------|
| Título | Dos archivos de prueba backend no se recolectan con la configuración del proyecto |
| Descripción | `pyproject.toml` convierte advertencias en errores y no fija la versión de AnyIO. AnyIO 4.16.0 emite una advertencia de deprecación al importar `fastapi.testclient`, lo que interrumpe la recolección de `tests/api/v1/test_recommendations.py` y `tests/test_api_endpoints.py` |
| Característica 25010 | Mantenibilidad (capacidad de ser probado) |
| Severidad | Media |
| Prioridad | Media |
| Pasos para reproducir | Desde `synapseed/src/backend`, ejecutar `.venv\Scripts\python -m pytest --collect-only -q` sin opciones para cambiar el filtro de advertencias |
| Resultado esperado | Pytest recolecta la suite con la configuración declarada por el proyecto |
| Resultado actual | La recolección termina con dos errores por `DeprecationWarning` de `anyio.abc.BlockingPortal` |
| Evidencia | `reports/pytest/persona-b-rnf02-backend-collection.txt`; `pyproject.toml` |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | Verificación inicial, hallazgo 1 |

### DEF-B04

| Campo | Valor |
|-------|-------|
| Título | Una prueba del mapper espera un valor incompatible con su contrato |
| Descripción | `recommendationMapper.test.ts` espera `compatibility: "Excelente"`, pero el mapper produce `"Sí"` cuando el cultivo objetivo coincide. El mapper expresa esa propiedad como compatibilidad sí/no y la Spec no define la etiqueta "Excelente"; la discrepancia está en la aserción de la prueba, no hay evidencia de un defecto en el comportamiento del sistema |
| Característica 25010 | Mantenibilidad (capacidad de ser probado) |
| Severidad | Baja |
| Prioridad | Baja |
| Pasos para reproducir | Ejecutar `npm test` en el frontend, o la suite con `docker compose -f env/docker-compose.qa.yml exec -T frontend npm test` |
| Resultado esperado | La prueba verifica el comportamiento definido por el mapper y por la Spec, sin imponer una etiqueta no especificada |
| Resultado actual | Vitest reporta 1 prueba fallida de 4: esperaba "Excelente" y recibió "Sí" |
| Evidencia | `reports/pytest/persona-b-rnf02-frontend-tests.txt`; `src/features/wizard/recommendationMapper.test.ts`; `src/features/wizard/recommendationMapper.ts` |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | Verificación inicial, hallazgo 2 |

### DEF-B05

| Campo | Valor |
|-------|-------|
| Título | El frontend no fija dependencias para instalaciones reproducibles |
| Descripción | `src/frontend/package.json` declara rangos de versión, pero no se versiona `package-lock.json`. Una instalación nueva puede resolver versiones transitivas distintas y producir resultados diferentes entre máquinas |
| Característica 25010 | Mantenibilidad (modificabilidad, capacidad de ser probado) |
| Severidad | Media |
| Prioridad | Media |
| Pasos para reproducir | Revisar los archivos versionados de `synapseed/src/frontend`; comparar las dependencias declaradas con la ausencia de `package-lock.json` |
| Resultado esperado | El repositorio conserva un lockfile compatible con el gestor y su instalación reproducible |
| Resultado actual | No hay lockfile versionado; las versiones transitivas no quedan fijadas |
| Evidencia | `synapseed/src/frontend/package.json`; verificación inicial, hallazgo 5 |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | Verificación inicial, hallazgo 5 |

### DEF-B06

| Campo | Valor |
|-------|-------|
| Título | La dependencia transitiva de Celery impide iniciar el worker |
| Descripción | El backend fija `redis==5.2.1`, pero deja `kombu` sin versión directa. La resolución observada instaló Kombu 5.7.0, incompatible con esa versión de Redis; el worker entra en reinicios y no procesa recomendaciones. El compose QA necesita fijar temporalmente Kombu para aislar el resto de la auditoría |
| Característica 25010 | Fiabilidad (disponibilidad, tolerancia a fallos) |
| Severidad | Alta |
| Prioridad | Alta |
| Pasos para reproducir | El hallazgo se observó en la verificación inicial de la configuración original. No se repitió contra servicios de terceros; el ambiente QA evita esos servicios y contiene un ajuste de dependencias para mantenerlo operativo |
| Resultado esperado | Las dependencias instaladas permiten iniciar Celery y procesar las tareas en la configuración documentada |
| Resultado actual | Kombu 5.7.0 rechaza Redis 5.2.1 con `VersionMismatch`; el worker no inicia |
| Evidencia | `docs/verificacion-inicial.md`, hallazgo 6; `synapseed/src/backend/pyproject.toml`; `synapseed/src/backend/Dockerfile.worker`; `env/docker-compose.qa.yml` |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | Verificación inicial, hallazgo 6 |

### DEF-B07

| Campo | Valor |
|-------|-------|
| Título | El modelo de embeddings configurado no está disponible |
| Descripción | La configuración establece `models/text-embedding-004`; la verificación inicial encontró que el modelo ya no estaba disponible en la API de Gemini consultada. El seed omite los embeddings si la validación del cliente falla, dejando productos sin vectores para la búsqueda semántica. Este hallazgo se basa en la verificación inicial; no se repitió ninguna llamada a servicios externos |
| Característica 25010 | Adecuación funcional (corrección funcional) |
| Severidad | Alta |
| Prioridad | Alta |
| Pasos para reproducir | Revisar `app/config.py` y la evidencia del seed descrita en la verificación inicial; no ejecutar llamadas a Gemini |
| Resultado esperado | El modelo configurado permite generar embeddings de productos para la búsqueda semántica |
| Resultado actual | La configuración apunta a un modelo reportado como retirado; el seed carga productos sin embeddings |
| Evidencia | `synapseed/src/backend/app/config.py`; `synapseed/src/backend/app/db/seed.py`; `docs/verificacion-inicial.md`, hallazgo 7 |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | Verificación inicial, hallazgo 7 |

### DEF-B08

| Campo | Valor |
|-------|-------|
| Título | El comentario de embeddings contradice el modelo configurado |
| Descripción | El comentario de `get_embedding()` indica `gemini-embedding-001, 768 dims`, mientras `app/config.py` configura `models/text-embedding-004`. La documentación cercana al código puede inducir a revisar o configurar el modelo equivocado |
| Característica 25010 | Mantenibilidad (analizabilidad) |
| Severidad | Baja |
| Prioridad | Baja |
| Pasos para reproducir | Comparar el docstring de `get_embedding()` en `app/db/seed.py` con `google_embedding_model` en `app/config.py` |
| Resultado esperado | El comentario describe fielmente la configuración efectiva |
| Resultado actual | El nombre del modelo difiere entre comentario y configuración |
| Evidencia | `synapseed/src/backend/app/db/seed.py`; `synapseed/src/backend/app/config.py`; verificación inicial, hallazgo 8 |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | Verificación inicial, hallazgo 8 |

### DEF-B09

| Campo | Valor |
|-------|-------|
| Título | Embeddings de dimensión incorrecta se truncan o rellenan en silencio |
| Descripción | `get_embedding()` recorta vectores mayores que 768 y rellena con ceros los menores, sin registrar una advertencia o rechazar el vector. El resultado tiene la longitud requerida por la base, pero puede dejar de representar correctamente el texto |
| Característica 25010 | Adecuación funcional (corrección funcional) |
| Severidad | Alta |
| Prioridad | Media |
| Pasos para reproducir | Revisar las ramas de dimensión de `get_embedding()`; la función modifica cualquier vector que no mida 768 |
| Resultado esperado | Una dimensión inesperada se informa y se maneja explícitamente; no se transforma en un vector aparentemente válido sin evidencia |
| Resultado actual | La función trunca o agrega ceros y devuelve el resultado sin advertir |
| Evidencia | `synapseed/src/backend/app/db/seed.py`; verificación inicial, hallazgo 9 |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | Verificación inicial, hallazgo 9 |

### DEF-B10

| Campo | Valor |
|-------|-------|
| Título | La configuración documenta una base local que Compose no proporciona |
| Descripción | `synapseed/.env.example` incluye una URL comentada de PostgreSQL local en `localhost:5432`, pero `synapseed/docker-compose.yml` define Redis, backend, worker y frontend, sin servicio PostgreSQL. Quien use esa alternativa no obtiene la base descrita al levantar el compose |
| Característica 25010 | Mantenibilidad (modificabilidad) |
| Severidad | Media |
| Prioridad | Media |
| Pasos para reproducir | Revisar la URL local comentada en `.env.example` y los servicios declarados en `docker-compose.yml` |
| Resultado esperado | La alternativa local documentada corresponde a un servicio de base de datos que se puede levantar con la configuración descrita |
| Resultado actual | No se declara servicio PostgreSQL en el compose original |
| Evidencia | `synapseed/.env.example`; `synapseed/docker-compose.yml`; verificación inicial, hallazgo 10 |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | Verificación inicial, hallazgo 10 |

### DEF-B11

| Campo | Valor |
|-------|-------|
| Título | La columna de tiempo de procesamiento de la Spec no existe en el modelo |
| Descripción | La tabla `recommendations` de `Docs/database/schema.dbml` y la Spec describen `processing_time_ms`; el modelo SQLAlchemy `Recommendation` no declara ese campo. La estructura implementada no permite persistir o exponer el dato de tiempo como está documentado |
| Característica 25010 | Adecuación funcional (completitud funcional) |
| Severidad | Media |
| Prioridad | Media |
| Pasos para reproducir | Comparar el campo `processing_time_ms` del DBML con las columnas de `app/models/recommendation.py` |
| Resultado esperado | El modelo persistente implementa los campos declarados en el modelo de datos validado |
| Resultado actual | No existe `processing_time_ms` en el modelo ni en la tabla generada por las migraciones |
| Evidencia | `synapseed/Docs/Spec_validada.md`; `synapseed/Docs/database/schema.dbml`; `synapseed/src/backend/app/models/recommendation.py`; verificación inicial, hallazgo 18 |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | Verificación inicial, hallazgo 18 |

### DEF-B12

| Campo | Valor |
|-------|-------|
| Título | Los nombres de columnas de producto no coinciden con la Spec |
| Descripción | La Spec y el DBML documentan nombres como `name`, `active_ingredient` y `toxicity_band`; el modelo implementado usa `nombre_comercial`, `ingrediente_activo` y `banda_toxicologica`. Esta divergencia entre contrato de datos y persistencia dificulta el análisis y puede romper consumidores que usen los nombres documentados |
| Característica 25010 | Mantenibilidad (analizabilidad) |
| Severidad | Media |
| Prioridad | Media |
| Pasos para reproducir | Comparar las columnas `Product` de `Docs/Spec_validada.md` y `Docs/database/schema.dbml` con `app/models/product.py` |
| Resultado esperado | Los nombres del modelo y del contrato documentado coinciden o existe un mapeo explícito |
| Resultado actual | Los nombres documentados e implementados difieren y no se describe un mapeo en la Spec |
| Evidencia | `synapseed/Docs/Spec_validada.md`; `synapseed/Docs/database/schema.dbml`; `synapseed/src/backend/app/models/product.py`; verificación inicial, hallazgo 24 |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | Verificación inicial, hallazgo 24 |

### DEF-B13

| Campo | Valor |
|-------|-------|
| Título | Los controles de selección no exponen sus etiquetas como nombres accesibles |
| Descripción | En «Añadir zona» y el paso 1 del asistente, los controles de selección muestran etiquetas visibles, pero el árbol de accesibilidad expone los combobox sin nombre accesible. Esto afecta campos como Temperatura, Humedad, Tipo de suelo, Calidad del agua, Finca y Cultivo, por lo que las personas que usan tecnologías de asistencia no pueden identificar correctamente esos controles |
| Característica 25010 | Adecuación funcional (corrección funcional) |
| Severidad | Alta |
| Prioridad | Alta |
| Pasos para reproducir | 1. Iniciar sesión con una cuenta sintética en el ambiente QA local. 2. Abrir `/zones/new` o `/cases/wizard/step-1`. 3. Inspeccionar el árbol de accesibilidad de los controles de selección |
| Resultado esperado | Cada control de selección expone un nombre accesible que corresponde con su etiqueta visible |
| Resultado actual | Los combobox examinados no exponen nombre accesible en el árbol de accesibilidad |
| Evidencia | `docs/accesibilidad-wcag.md`, WCAG-B01; `reports/manual/accesibilidad-wcag-persona-b.txt`, observación 1 |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | Revisión manual WCAG, WCAG-B01 |

### DEF-B14

| Campo | Valor |
|-------|-------|
| Título | El texto blanco de acciones principales no alcanza el contraste mínimo AA |
| Descripción | En Gestión de zonas, Añadir zona y el paso 1 del asistente, se observó texto blanco sobre el color `#16A34A`, con una relación de contraste calculada de 3.30:1. El texto observado tiene 16 px y no alcanza el mínimo de 4.5:1 requerido para texto normal |
| Característica 25010 | Adecuación funcional (corrección funcional) |
| Severidad | Media |
| Prioridad | Media |
| Pasos para reproducir | 1. Abrir `/zones`, `/zones/new` o `/cases/wizard/step-1` en el ambiente QA local. 2. Comprobar el color del texto y el fondo de los botones principales o del número del paso actual. 3. Calcular su relación de contraste |
| Resultado esperado | El texto normal presenta una relación de contraste de al menos 4.5:1 respecto del fondo |
| Resultado actual | El texto blanco sobre `#16A34A` presenta una relación de contraste de 3.30:1 |
| Evidencia | `docs/accesibilidad-wcag.md`, WCAG-B02; `reports/manual/accesibilidad-wcag-persona-b.txt`, observación 2 |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | Revisión manual WCAG, WCAG-B02 |

### DEF-B15

| Campo | Valor |
|-------|-------|
| Título | El asistente no expone semánticamente el paso actual |
| Descripción | En el paso 1 del asistente, el paso actual se distingue visualmente, pero el árbol de accesibilidad presenta los cuatro pasos como texto genérico y no expone cuál está activo. Las personas que usan tecnologías de asistencia no reciben la misma información de progreso que ofrece la presentación visual |
| Característica 25010 | Adecuación funcional (corrección funcional) |
| Severidad | Media |
| Prioridad | Media |
| Pasos para reproducir | 1. Iniciar sesión con una cuenta sintética en el ambiente QA local. 2. Abrir `/cases/wizard/step-1`. 3. Inspeccionar el árbol de accesibilidad del indicador de pasos |
| Resultado esperado | El indicador expone semánticamente cuál de los cuatro pasos es el actual |
| Resultado actual | Los cuatro pasos se exponen como texto genérico y no se indica semánticamente el paso actual |
| Evidencia | `docs/accesibilidad-wcag.md`, WCAG-B03; `reports/manual/accesibilidad-wcag-persona-b.txt`, observación 3 |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | Revisión manual WCAG, WCAG-B03 |

### DEF-B16

| Campo | Valor |
|-------|-------|
| Título | La cobertura del backend es 52.73%, bajo el 80% que fija el proyecto |
| Descripción | `pyproject.toml` fija `fail_under = 80` y la suite del backend alcanza 52.73%. Los módulos con más lógica son los menos probados: `app/api/v1/zones.py` 17%, `app/api/v1/recommendations.py` 20%, `app/workers/tasks.py` 0% y `app/db/seed.py` 0%, así que un cambio en ellos puede romper funcionalidad sin que la suite lo detecte |
| Característica 25010 | Mantenibilidad (capacidad de ser probado) |
| Severidad | Media |
| Prioridad | Media |
| Pasos para reproducir | 1. Con el ambiente QA arriba, ejecutar en el contenedor backend `python -m pytest --cov=app --cov-report=term -o "filterwarnings=ignore::DeprecationWarning"`. 2. Leer el total de cobertura |
| Resultado esperado | Cobertura total de 80% o más (RNF-02, criterio 1) |
| Resultado actual | 52.73%; además, 2 de 22 pruebas fallan |
| Evidencia | `reports/pytest/persona-b-rnf02-coverage-retry.txt` |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | CP-RNF02-01 |

### DEF-B17

| Campo | Valor |
|-------|-------|
| Título | El backend no cumple las reglas de Ruff que configura el propio proyecto |
| Descripción | `ruff check` sobre `app` reporta 151 hallazgos de las reglas configuradas en `pyproject.toml` (133 corregibles automáticamente) y `ruff format --check` indica 34 archivos fuera de formato |
| Característica 25010 | Mantenibilidad (analizabilidad, modificabilidad) |
| Severidad | Baja |
| Prioridad | Baja |
| Pasos para reproducir | 1. Desde la raíz, ejecutar `synapseed\src\backend\.venv\Scripts\ruff check synapseed\src\backend\app`. 2. Ejecutar `ruff format --check` sobre la misma carpeta |
| Resultado esperado | Sin hallazgos de lint y todos los archivos con formato (RNF-02, criterio 2) |
| Resultado actual | 151 hallazgos de lint y 34 archivos que requieren formato |
| Evidencia | `reports/ruff/persona-b-ruff-check.txt`; `reports/ruff/persona-b-ruff-format-check.txt` |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | CP-RNF02-02 |

### DEF-B18

| Campo | Valor |
|-------|-------|
| Título | Zonas, catálogos y recomendaciones no tienen capa de servicios: los routers contienen la lógica de negocio |
| Descripción | `app/services` solo tiene `auth_service.py` y `llm_client.py`. Los routers de zonas, catálogos y recomendaciones instancian repositorios, convierten datos de dominio y arman respuestas complejas, con funciones de complejidad cognitiva de hasta 31. Esto dificulta probar la lógica sin HTTP y facilitó DEF-A08, porque la zona se recibe como `dict` sin esquema |
| Característica 25010 | Mantenibilidad (modularidad, modificabilidad) |
| Severidad | Media |
| Prioridad | Media |
| Pasos para reproducir | 1. Abrir `app/api/v1/zones.py` y comprobar que las líneas 191, 217, 244, 283 y 311 instancian `ZoneRepository` y que las líneas 16 a 182 contienen las conversiones. 2. Repetir en `catalogs.py` y `recommendations.py` (inspección formal, hallazgos IF-01, IF-02, IF-04 e IF-05) |
| Resultado esperado | Routers que solo manejan HTTP y delegan en servicios, con entrada validada por esquemas (RNF-02, criterio 3) |
| Resultado actual | Tres de los cinco routers de negocio no tienen servicio y contienen lógica y acceso a repositorios |
| Evidencia | `docs/inspeccion-formal.md`; `reports/sonar/IssuesSonarSynapseed.png` |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | CP-RNF02-03 (inspección formal) |

## Defectos de Kevin Alanis (Persona C)

### DEF-C01

| Campo | Valor |
|-------|-------|
| Título | Reenviar un ticket ya completado vuelve a procesarlo |
| Descripción | `generate_recommendation` no mira si la recomendación ya está en `completed`. Al invocar otra vez la misma tarea, la fila sale de ese estado y pasa a `processing`. El requisito pide que una recomendación completada no se vuelva a procesar |
| Característica 25010 | Fiabilidad (madurez) |
| Severidad | Alta |
| Prioridad | Media |
| Pasos para reproducir | 1. Con el QA local, crear una recomendación de Tomate/Plagas y esperar `completed`. 2. En el worker, ejecutar `celery -A app.workers.celery_app call app.workers.tasks.generate_recommendation` con ese `ticket_id`. 3. Leer el estado en Postgres |
| Resultado esperado | El estado sigue `completed` y no cambian `completed_at` ni los productos (RNF-03, criterio 3) |
| Resultado actual | La fila pasó a `processing` |
| Evidencia | `reports/pytest/recomendacion.txt`, XFAIL de `test_cp_rnf03_06_un_ticket_completado_no_cambia_al_reenviarlo` |
| Estado | Abierto |
| Responsable | Kevin Alanis |
| Caso de prueba que lo encontró | CP-RNF03-06 |

### DEF-C02

| Campo | Valor |
|-------|-------|
| Título | Una humedad no reconocida se guarda como 60 y la solicitud se acepta |
| Descripción | `RecommendationRequest.coerce_humidity` convierte un texto que no está en el catálogo ni es numérico en 60. La API responde 202 y crea la fila con esa humedad. Es el hallazgo 16, confirmado en el QA local. No es DEF-A09 |
| Característica 25010 | Adecuación funcional (corrección funcional) |
| Severidad | Media |
| Prioridad | Media |
| Pasos para reproducir | 1. Con una cuenta sintética, enviar `POST /api/v1/recommendations/request` con el caso de Tomate/Plagas y `humidity` igual a `llovizna no catalogada`. 2. Leer la columna `humidity` de la fila creada. 3. Validar el mismo valor con `RecommendationRequest` |
| Resultado esperado | HTTP 422 y ninguna fila nueva (RF-05, criterio 5) |
| Resultado actual | El modelo produce 60, la API responde 202 y la fila guarda 60 |
| Evidencia | `reports/pytest/recomendacion-unit.txt` y `reports/pytest/recomendacion.txt`, XFAIL de las dos pruebas `test_cp_rf05_04_humedad_desconocida_*` |
| Estado | Abierto |
| Responsable | Kevin Alanis |
| Caso de prueba que lo encontró | CP-RF05-04 |

### DEF-C03

| Campo | Valor |
|-------|-------|
| Título | La interfaz no ofrece un historial para reabrir una recomendación |
| Descripción | El menú solo tiene Mi cuenta, Gestión de zona y Gestión de caso. No hay una pantalla ni un enlace para volver a una recomendación ya hecha. La API sí lista el historial propio y abre el detalle (CP-RF06-02). El hueco está en la interfaz. En UAT-03, P1, P2 y P3 recorrieron la interfaz y no abrieron el historial; esa evidencia es de navegación humana y no duplica este defecto |
| Característica 25010 | Adecuación funcional (completitud funcional) |
| Severidad | Alta |
| Prioridad | Alta |
| Pasos para reproducir | 1. Entrar a http://127.0.0.1:5173/login con una cuenta sintética. 2. Revisar el menú lateral. 3. Buscar un enlace de historial, recomendaciones anteriores o mis casos |
| Resultado esperado | Desde el menú se puede abrir el detalle de una recomendación anterior (RF-06, criterio 4) |
| Resultado actual | Ese enlace no existe. La prueba E2E no lo encuentra |
| Evidencia | `reports/e2e/recomendacion.txt` y [recomendacion-cp-rf06-04-fallo.png](../reports/e2e/recomendacion-cp-rf06-04-fallo.png). Sesiones: `docs/registro-sesion-c.md`, filas UAT-03, y `reports/manual/persona-c/p1-uat-03.png`, `p1-uat-03-2.png`, `p1-uat-03-3.png`, `p2-uat-03.png`, `p3-uat-03.png` |
| Estado | Abierto |
| Responsable | Kevin Alanis |
| Caso de prueba que lo encontró | CP-RF06-04 |
