# Casos de prueba - Josué Calderón (Persona B)

Cada caso usa los 15 campos acordados. Los resultados esperados se basan en `docs/requisitos.md` y `synapseed/Docs/Spec_validada.md`, antes de observar la ejecución. Cuando la Spec no define dominios o límites, no se inventan valores límite; se registra la ambigüedad y se prueban los criterios especificados.

Ejecución del 2026-11-28: `synapseed\src\backend\.venv\Scripts\python -m pytest tests\zonas-catalogos -v -rxX` obtuvo 13 aprobadas y 5 XFAIL. La prueba E2E CP-RF03-09 pasó con Playwright. Evidencia: `reports/pytest/zonas-catalogos.txt` y `reports/e2e/zonas-catalogos.txt`. Los XFAIL son defectos confirmados DEF-A08, DEF-B01 y DEF-B02.

## Resumen

| ID | Nombre | Requerimiento | Técnica | Nivel | Estado |
|----|--------|---------------|---------|-------|--------|
| CP-RF03-01 | Crear y listar zona propia | RF-03 (1) | Camino feliz; persistencia | Integración | Pasa |
| CP-RF03-02 | Actualizar zona propia | RF-03 (2) | Camino feliz; persistencia | Integración | Pasa |
| CP-RF03-03 | Eliminar zona propia | RF-03 (2) | Camino feliz; persistencia | Integración | Pasa |
| CP-RF03-04 | Listar únicamente zonas propias | RF-03 (3) | Partición de equivalencia | Integración | Pasa |
| CP-RF03-05 | Impedir acceso y cambios a zona ajena | RF-03 (4) | Partición por propietario | Integración | Pasa |
| CP-RF03-06 | Rechazar nombre ausente | RF-03 (5) | Frontera: requerido/ausente | Integración | Pasa |
| CP-RF03-07 | Rechazar campo extra | RF-03 (5), RNF-01 (5) | Partición: permitido/desconocido | Integración | Falla (DEF-A08) |
| CP-RF03-08 | Rechazar tipo inválido | RF-03 (5), RNF-01 (5) | Partición de equivalencia | Integración | Falla (DEF-A08) |
| CP-RF03-09 | Guardar zona desde la interfaz | RF-03 (1) | Flujo de usuario | E2E | Pasa |
| CP-RF04-01 | Consultar catálogos enumerados | RF-04 (1) | Camino feliz; lista vacía | Integración | Pasa |
| CP-RF04-02 | Recibir problemas categorizados | RF-04 (2) | Verificación de estructura | Integración | Falla (DEF-B02) |
| CP-RF04-03 | Consultar opciones ambientales del asistente | RF-04 (3) | Verificación de opciones | Integración | Pasa |
| CP-RF04-04 | Consultar catálogo de agroquímicos | RF-04 (1, 4) | Camino feliz | Integración | Falla (DEF-B01) |
| CP-RF04-05 | Consultar catálogos sin perfil | RF-04 (4) | Partición: con/sin perfil | Integración | Pasa |

## CP-RF03-01

| Campo | Valor |
|-------|-------|
| ID | CP-RF03-01 |
| Nombre | Crear y listar zona propia |
| Objetivo | Comprobar que una zona válida se crea, se lista y queda persistida para su propietaria |
| Requerimiento asociado | RF-03, criterio 1 |
| Tipo y nivel de prueba | Funcional, integración (API y base de datos) |
| Prioridad | Alta |
| Característica 25010 que evidencia | Adecuación funcional (corrección funcional) |
| Precondiciones | Ambiente QA local arriba; cuenta sintética nueva con sesión |
| Datos de prueba | Cédula sintética de nueve dígitos con prefijo 2; nombre único; campos de zona tomados de las opciones documentadas en el asistente |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf03_01_create_zone_persists` en `tests/zonas-catalogos/integration/test_zones_api.py` |
| Resultado esperado | La API acepta la creación; la zona aparece en el listado de esa cuenta y en la base con su propietaria y los datos enviados |
| Resultado obtenido | La API creó la zona; la fila guardada tiene los datos y la propietaria esperados |
| Estado | Pasa |
| Evidencia | `reports/pytest/zonas-catalogos.txt` |
| Responsable | Josué Calderón |

## CP-RF03-02

| Campo | Valor |
|-------|-------|
| ID | CP-RF03-02 |
| Nombre | Actualizar zona propia |
| Objetivo | Comprobar que actualizar una zona propia persiste sus datos |
| Requerimiento asociado | RF-03, criterio 2 |
| Tipo y nivel de prueba | Funcional, integración (API y base de datos) |
| Prioridad | Alta |
| Característica 25010 que evidencia | Adecuación funcional (corrección funcional) |
| Precondiciones | Ambiente QA local arriba; cuenta sintética con zona propia |
| Datos de prueba | Zona propia y nombre actualizado único |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf03_02_update_zone_persists` en `tests/zonas-catalogos/integration/test_zones_api.py` |
| Resultado esperado | La actualización se acepta y la fila persistida refleja el nombre y demás valores actualizados |
| Resultado obtenido | La fila persistida refleja el nombre y suelo actualizados |
| Estado | Pasa |
| Evidencia | `reports/pytest/zonas-catalogos.txt` |
| Responsable | Josué Calderón |

## CP-RF03-03

| Campo | Valor |
|-------|-------|
| ID | CP-RF03-03 |
| Nombre | Eliminar zona propia |
| Objetivo | Comprobar que eliminar una zona propia la quita del listado y de la base |
| Requerimiento asociado | RF-03, criterio 2 |
| Tipo y nivel de prueba | Funcional, integración (API y base de datos) |
| Prioridad | Alta |
| Característica 25010 que evidencia | Adecuación funcional (corrección funcional) |
| Precondiciones | Ambiente QA local arriba; cuenta sintética con zona propia |
| Datos de prueba | ID de zona creado por la cuenta de prueba |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf03_03_delete_zone_persists` en `tests/zonas-catalogos/integration/test_zones_api.py` |
| Resultado esperado | La API acepta la eliminación y no queda fila con ese ID ni zona en el listado |
| Resultado obtenido | La zona se eliminó de la base |
| Estado | Pasa |
| Evidencia | `reports/pytest/zonas-catalogos.txt` |
| Responsable | Josué Calderón |

## CP-RF03-04

| Campo | Valor |
|-------|-------|
| ID | CP-RF03-04 |
| Nombre | Listar únicamente zonas propias |
| Objetivo | Verificar que la lista no expone las zonas de otra persona |
| Requerimiento asociado | RF-03, criterio 3 |
| Tipo y nivel de prueba | Funcional, integración (API y base de datos) |
| Prioridad | Alta |
| Característica 25010 que evidencia | Seguridad (confidencialidad) |
| Precondiciones | Ambiente QA local arriba; dos cuentas sintéticas independientes con zona propia |
| Datos de prueba | Una zona con nombre distinto por cuenta; cédulas sintéticas con prefijo 2 |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf03_04_list_only_own_zones` en `tests/zonas-catalogos/integration/test_zones_api.py` |
| Resultado esperado | Cada listado contiene la zona de su cuenta y no revela la zona de la otra |
| Resultado obtenido | Los listados contienen solo las zonas propias |
| Estado | Pasa |
| Evidencia | `reports/pytest/zonas-catalogos.txt` |
| Responsable | Josué Calderón |

## CP-RF03-05

| Campo | Valor |
|-------|-------|
| ID | CP-RF03-05 |
| Nombre | Impedir acceso y cambios a zona ajena |
| Objetivo | Verificar que una persona no puede ver, editar ni eliminar la zona de otra |
| Requerimiento asociado | RF-03, criterio 4 |
| Tipo y nivel de prueba | Funcional negativa, integración (API y base de datos) |
| Prioridad | Alta |
| Característica 25010 que evidencia | Seguridad (confidencialidad, integridad) |
| Precondiciones | Ambiente QA local arriba; dos cuentas sintéticas y zona propiedad de la cuenta A |
| Datos de prueba | ID de la zona de A y token de B |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf03_05_foreign_zone_cannot_be_read_or_changed` en `tests/zonas-catalogos/integration/test_zones_api.py` |
| Resultado esperado | B no obtiene los datos de la zona y no puede actualizarla ni eliminarla; los datos permanecen iguales y A conserva acceso |
| Resultado obtenido | La cuenta B recibe 404 en lectura, actualización y eliminación; la zona queda intacta y accesible para A |
| Estado | Pasa |
| Evidencia | `reports/pytest/zonas-catalogos.txt` |
| Responsable | Josué Calderón |

## CP-RF03-06

| Campo | Valor |
|-------|-------|
| ID | CP-RF03-06 |
| Nombre | Rechazar nombre ausente |
| Objetivo | Verificar el límite de presencia del campo requerido `name` |
| Requerimiento asociado | RF-03, criterio 5 |
| Tipo y nivel de prueba | Funcional negativa, frontera, integración (API y base de datos) |
| Prioridad | Alta |
| Característica 25010 que evidencia | Adecuación funcional (corrección funcional) |
| Precondiciones | Ambiente QA local arriba; cuenta sintética con sesión |
| Datos de prueba | Solicitud de creación con los campos de zona salvo `name` |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf03_06_missing_name_is_rejected` en `tests/zonas-catalogos/integration/test_zones_api.py` |
| Resultado esperado | La solicitud se rechaza y no crea una fila de zona |
| Resultado obtenido | La API respondió 422 y no creó una fila |
| Estado | Pasa |
| Evidencia | `reports/pytest/zonas-catalogos.txt` |
| Responsable | Josué Calderón |

## CP-RF03-07

| Campo | Valor |
|-------|-------|
| ID | CP-RF03-07 |
| Nombre | Rechazar campo extra |
| Objetivo | Verificar que un campo ajeno al contrato no se acepta silenciosamente |
| Requerimiento asociado | RF-03, criterio 5; RNF-01, criterio 5 |
| Tipo y nivel de prueba | Funcional negativa, integración (API y base de datos) |
| Prioridad | Media |
| Característica 25010 que evidencia | Seguridad (integridad) |
| Precondiciones | Ambiente QA local arriba; cuenta sintética con sesión |
| Datos de prueba | Zona válida con `extra_field` adicional |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf03_07_extra_field_is_rejected` en `tests/zonas-catalogos/integration/test_zones_api.py` |
| Resultado esperado | La API rechaza la solicitud y no crea una fila; los campos desconocidos deben rechazarse según `docs/requisitos.md` |
| Resultado obtenido | La API aceptó la solicitud con campo extra y creó la zona |
| Estado | Falla (XFAIL, DEF-A08; hallazgo 15) |
| Evidencia | `reports/pytest/zonas-catalogos.txt`; defecto relacionado registrado como DEF-A08 |
| Responsable | Josué Calderón |

## CP-RF03-08

| Campo | Valor |
|-------|-------|
| ID | CP-RF03-08 |
| Nombre | Rechazar tipo inválido |
| Objetivo | Verificar que un valor con tipo incompatible se rechaza como entrada inválida, no como error interno |
| Requerimiento asociado | RF-03, criterio 5; RNF-01, criterio 5 |
| Tipo y nivel de prueba | Funcional negativa, integración (API y base de datos) |
| Prioridad | Media |
| Característica 25010 que evidencia | Adecuación funcional (corrección funcional) |
| Precondiciones | Ambiente QA local arriba; cuenta sintética con sesión |
| Datos de prueba | Campo `name` numérico y demás campos válidos |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf03_08_invalid_name_type_is_rejected` en `tests/zonas-catalogos/integration/test_zones_api.py` |
| Resultado esperado | Rechazo de entrada y ausencia de cambios en base de datos; no se devuelve un error interno 5xx |
| Resultado obtenido | La API produjo un error 500 en vez de rechazar el tipo como entrada inválida |
| Estado | Falla (XFAIL, DEF-A08; hallazgo 15) |
| Evidencia | `reports/pytest/zonas-catalogos.txt`; defecto relacionado registrado como DEF-A08 |
| Responsable | Josué Calderón |

## CP-RF03-09

| Campo | Valor |
|-------|-------|
| ID | CP-RF03-09 |
| Nombre | Guardar zona desde la interfaz |
| Objetivo | Verificar que el flujo de la interfaz permite crear una zona y verla en el listado |
| Requerimiento asociado | RF-03, criterio 1 |
| Tipo y nivel de prueba | Funcional, E2E (Playwright) |
| Prioridad | Media |
| Característica 25010 que evidencia | Adecuación funcional (corrección funcional) |
| Precondiciones | Ambiente QA local arriba; cuenta sintética nueva; frontend disponible |
| Datos de prueba | Nombre único, ubicación sintética y opciones válidas para los campos select |
| Pasos, o nombre de la prueba automatizada | `test("CP-RF03-09 crear zona")` en `tests/zonas-catalogos/e2e/zones.spec.js` |
| Resultado esperado | La interfaz guarda la zona, vuelve al listado y muestra el nombre ingresado |
| Resultado obtenido | La zona se creó desde la interfaz, se volvió al listado y el nombre apareció |
| Estado | Pasa |
| Evidencia | `reports/e2e/zonas-catalogos.txt` |
| Responsable | Josué Calderón |

## CP-RF04-01

| Campo | Valor |
|-------|-------|
| ID | CP-RF04-01 |
| Nombre | Consultar catálogos enumerados |
| Objetivo | Comprobar que las opciones documentadas existen y que las listas exigidas por los requisitos no están vacías |
| Requerimiento asociado | RF-04, criterio 1 |
| Tipo y nivel de prueba | Funcional, integración (API) |
| Prioridad | Alta |
| Característica 25010 que evidencia | Adecuación funcional (completitud funcional) |
| Precondiciones | Ambiente QA local arriba |
| Datos de prueba | GET a cultivos, etapas, suelos, problemas, agroquímicos y presupuestos |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf04_01_documented_catalogs_available` en `tests/zonas-catalogos/integration/test_catalogs_api.py` |
| Resultado esperado | Cada ruta definida en la Spec responde una lista no vacía, según el criterio documentado en `docs/requisitos.md` |
| Resultado obtenido | Cultivos, etapas, suelos, problemas y presupuestos devolvieron listas no vacías; el endpoint de agroquímicos se valida en CP-RF04-04 |
| Estado | Pasa |
| Evidencia | `reports/pytest/zonas-catalogos.txt` |
| Responsable | Josué Calderón |

## CP-RF04-02

| Campo | Valor |
|-------|-------|
| ID | CP-RF04-02 |
| Nombre | Recibir problemas categorizados |
| Objetivo | Verificar que cada opción del catálogo de problemas identifica su categoría |
| Requerimiento asociado | RF-04, criterio 2 |
| Tipo y nivel de prueba | Funcional, integración (API) |
| Prioridad | Media |
| Característica 25010 que evidencia | Adecuación funcional (completitud funcional) |
| Precondiciones | Ambiente QA local arriba |
| Datos de prueba | GET `/catalogs/problems` |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf04_02_problems_have_categories` en `tests/zonas-catalogos/integration/test_catalogs_api.py` |
| Resultado esperado | La lista no está vacía y cada elemento incluye una categoría identificable |
| Resultado obtenido | Los problemas responden con `id` y `name`, sin categoría |
| Estado | Falla (XFAIL, DEF-B02) |
| Evidencia | `reports/pytest/zonas-catalogos.txt` |
| Responsable | Josué Calderón |

## CP-RF04-03

| Campo | Valor |
|-------|-------|
| ID | CP-RF04-03 |
| Nombre | Consultar opciones ambientales del asistente |
| Objetivo | Comprobar que los campos ambientales del asistente disponen de opciones seleccionables |
| Requerimiento asociado | RF-04, criterio 3 |
| Tipo y nivel de prueba | Funcional, integración (API) |
| Prioridad | Media |
| Característica 25010 que evidencia | Adecuación funcional (completitud funcional) |
| Precondiciones | Ambiente QA local arriba |
| Datos de prueba | GET a las rutas de humedad, temperatura y calidad del agua implementadas |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf04_03_environmental_options_available` en `tests/zonas-catalogos/integration/test_catalogs_api.py` |
| Resultado esperado | Cada campo tiene una lista de opciones utilizable; se registra que la Spec no identifica las rutas de estas opciones |
| Resultado obtenido | Humedad, temperatura y calidad del agua devolvieron listas no vacías |
| Estado | Pasa |
| Evidencia | `reports/pytest/zonas-catalogos.txt` |
| Responsable | Josué Calderón |

## CP-RF04-04

| Campo | Valor |
|-------|-------|
| ID | CP-RF04-04 |
| Nombre | Catálogo de agroquímicos documentado |
| Objetivo | Comprobar la disponibilidad del catálogo solicitado por la Spec |
| Requerimiento asociado | RF-04, criterios 1 y 4 |
| Tipo y nivel de prueba | Funcional, integración (API) |
| Prioridad | Alta |
| Característica 25010 que evidencia | Adecuación funcional (completitud funcional) |
| Precondiciones | Ambiente QA local arriba |
| Datos de prueba | GET `/catalogs/agrochemicals` sin datos de perfil |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf04_04_agrochemicals_catalog_documented` en `tests/zonas-catalogos/integration/test_catalogs_api.py` |
| Resultado esperado | La ruta responde una lista de agroquímicos conocidos como especifica la sección 4 |
| Resultado obtenido | La ruta responde 404; no está implementada |
| Estado | Falla (XFAIL, DEF-B01) |
| Evidencia | `reports/pytest/zonas-catalogos.txt` |
| Responsable | Josué Calderón |

## CP-RF04-05

| Campo | Valor |
|-------|-------|
| ID | CP-RF04-05 |
| Nombre | Consultar catálogos sin perfil |
| Objetivo | Verificar que la consulta de opciones no depende de datos particulares de una cuenta |
| Requerimiento asociado | RF-04, criterio 4 |
| Tipo y nivel de prueba | Funcional, integración (API) |
| Prioridad | Media |
| Característica 25010 que evidencia | Adecuación funcional (completitud funcional) |
| Precondiciones | Ambiente QA local arriba; no se crea ni consulta perfil alguno |
| Datos de prueba | Peticiones GET a catálogos sin token, cuerpo ni parámetros de usuario |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf04_05_catalogs_do_not_depend_on_user_profile` en `tests/zonas-catalogos/integration/test_catalogs_api.py` |
| Resultado esperado | Las opciones se obtienen sin proporcionar datos del perfil; la Spec no define si se requiere autenticación |
| Resultado obtenido | El catálogo de tipos de suelo respondió sin token ni datos de perfil |
| Estado | Pasa |
| Evidencia | `reports/pytest/zonas-catalogos.txt` |
| Responsable | Josué Calderón |
