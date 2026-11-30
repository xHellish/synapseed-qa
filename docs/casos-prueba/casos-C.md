# Casos de prueba - Kevin Alanis (Persona C)

Cada caso usa los 15 campos. El resultado esperado sale de `docs/requisitos.md` y de la Spec antes de ejecutar. Los obtenidos de esta sección corresponden a la corrida del 2026-11-29 contra el ambiente QA local (`127.0.0.1`, LLM falso, cuentas con prefijo 3).

Evidencia: `reports/pytest/recomendacion.txt`, `reports/pytest/recomendacion-unit.txt`, `reports/pytest/recomendacion-encolado.txt`, `reports/e2e/recomendacion.txt` y `reports/postman/recomendacion.txt`. Las sesiones humanas están en `docs/registro-sesion-c.md`, con fecha 27 de noviembre de 2026. La cobertura de las unitarias está en `reports/coverage/recomendacion-unit.txt`: 458/574 sentencias (80%) en los módulos de agentes, repositorios y esquemas que esas pruebas ejercitan.

## Resumen

| ID | Nombre | Requerimiento | Técnica de diseño | Nivel | Estado |
|----|--------|---------------|-------------------|-------|--------|
| CP-RF05-01 | Solicitud con ticket y tres productos | RF-05 (1, 3, 4) | Partición de equivalencia, clase válida | Integración | Aprobado |
| CP-RF05-02 | Cuatro etapas del pipeline | RF-05 (2) | Transición de estados del pipeline | Unitaria e integración | Aprobado |
| CP-RF05-03 | Cultivo demasiado corto | RF-05 (5) | Valores límite: cultivo de un carácter | Integración | Aprobado |
| CP-RF05-04 | Humedad no reconocida | RF-05 (5) | Partición de equivalencia, clase inválida | Unitaria e integración | Fallido (DEF-C02) |
| CP-RF05-05 | Aislamiento entre cuentas | RF-05 (6) | Partición por propietario | Integración | Aprobado |
| CP-RF05-06 | Recomendación por la interfaz | RF-05 (3, 4) | Caso de uso de punta a punta | E2E | Aprobado |
| CP-RF06-01 | Contacto de proveedores | RF-06 (1) | Verificación de efecto en base de datos | Integración | Aprobado |
| CP-RF06-02 | Historial propio y detalle por API | RF-06 (3, 4) | Partición por propietario | Integración | Aprobado |
| CP-RF06-03 | Enlace mailto sin enviar correo | RF-06 (2) | Caso de uso de punta a punta | E2E | Aprobado |
| CP-RF06-04 | Reabrir el detalle desde la interfaz | RF-06 (4) | Caso de uso de punta a punta | E2E | Fallido (DEF-C03) |
| CP-RNF03-01 | Una solicitud válida termina | RNF-03 (1, 4) | Transición de estados hasta un estado final | Integración | Aprobado |
| CP-RNF03-02 | Corte del encolado | RNF-03 (1) | Inyección de fallos: broker pausado | Integración | Aprobado, con límite de observación |
| CP-RNF03-03 | Error inducido del LLM | RNF-03 (2) | Inyección de fallos: error del LLM | Integración | Aprobado |
| CP-RNF03-04 | JSON inválido inducido | RNF-03 (2) | Inyección de fallos: JSON inválido | Integración | Aprobado |
| CP-RNF03-05 | Recuperación con una solicitud nueva | RNF-03 (1) | Recuperación después de un fallo inducido | Integración | Aprobado |
| CP-RNF03-06 | No reprocesar un ticket completado | RNF-03 (3) | Transición de estados: reenvío de un ticket terminado | Integración | Fallido (DEF-C01) |
| CP-RNF05-01 | Regla de sustancia prohibida | RNF-05 (2) | Partición: ingrediente prohibido y permitido | Unitaria | Aprobado |
| CP-RNF05-02 | Exclusión y datos de seguridad persistidos | RNF-05 (1, 2) | Partición: producto prohibido, cancelado y permitido | Integración | Aprobado |
| CP-RNF05-03 | Pertinencia de los fixtures sintéticos | RNF-05 (3) | Partición por coincidencia de cultivo y problema | Unitaria | Aprobado para fixtures; productos reales sin evaluar |

## CP-RF05-01

| Campo | Valor |
|-------|-------|
| ID | CP-RF05-01 |
| Nombre | Solicitud con ticket y tres productos |
| Objetivo | Comprobar que una solicitud válida responde de inmediato y, al terminar, guarda exactamente tres productos con rangos 1, 2 y 3 y sus datos comparativos |
| Requerimiento asociado | RF-05, criterios 1, 3 y 4 |
| Tipo y nivel de prueba | Funcional, integración (API y base de datos) |
| Prioridad | Alta |
| Característica 25010 que evidencia | Adecuación funcional |
| Precondiciones | Ambiente QA local arriba y seed sintético cargado |
| Datos de prueba | Cuenta nueva con prefijo 3. Caso: Tomate, Floración, Plagas, suelo Franco, humedad 60, 24 °C, agua Buena, presupuesto 15000 |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf05_01_solicitud_devuelve_ticket_y_tres_productos` |
| Resultado esperado | HTTP 202 con `ticket_id` y estado `pending`, sin esperar al pipeline. El detalle y la fila terminan en `completed` con tres productos, rangos 1 a 3, nombre, dosis, precio, toxicidad e intervalo de seguridad |
| Resultado obtenido | 202 con ticket. La fila quedó `completed` con tres productos y esos datos |
| Estado | Aprobado |
| Evidencia | `reports/pytest/recomendacion.txt` |
| Responsable | Kevin Alanis |

## CP-RF05-02

| Campo | Valor |
|-------|-------|
| ID | CP-RF05-02 |
| Nombre | Cuatro etapas del pipeline |
| Objetivo | Comprobar que el avance recorre analizador, investigador, validador y sintetizador |
| Requerimiento asociado | RF-05, criterio 2 |
| Tipo y nivel de prueba | Funcional, unitaria del orquestador y sondeo de integración |
| Prioridad | Alta |
| Característica 25010 que evidencia | Adecuación funcional |
| Precondiciones | Para el sondeo, el mismo ambiente de CP-RF05-01 |
| Datos de prueba | Dobles de prueba en la unitaria. En el sondeo, el mismo caso Tomate/Plagas |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf05_02_el_orquestador_emite_cuatro_etapas` y `test_cp_rf05_02_el_sondeo_observa_etapas_del_pipeline` |
| Resultado esperado | El orquestador emite `context_analyzer`, `researcher`, `legal_validator` y `synthesizer`, que la interfaz nombra como análisis, búsqueda, validación y generación. Al completar, `current_step` queda vacío |
| Resultado obtenido | La unitaria emitió las cuatro etapas en ese orden. El sondeo de hasta 60 s terminó en `completed` con `current_step` vacío. Las etapas intermedias pueden no alcanzar a verse porque el LLM falso responde enseguida; eso no contradice la unitaria |
| Estado | Aprobado |
| Evidencia | `reports/pytest/recomendacion-unit.txt` y `reports/pytest/recomendacion.txt` |
| Responsable | Kevin Alanis |

## CP-RF05-03

| Campo | Valor |
|-------|-------|
| ID | CP-RF05-03 |
| Nombre | Cultivo demasiado corto |
| Objetivo | Rechazar una entrada inválida documentada antes de crear la recomendación |
| Requerimiento asociado | RF-05, criterio 5 |
| Tipo y nivel de prueba | Funcional negativa, integración |
| Prioridad | Alta |
| Característica 25010 que evidencia | Adecuación funcional |
| Precondiciones | Cuenta sintética con prefijo 3 |
| Datos de prueba | El mismo caso con `crop` de un carácter. El esquema exige al menos dos |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf05_03_cultivo_corto_se_rechaza_sin_crear_fila` |
| Resultado esperado | HTTP 422 y la misma cantidad de filas de esa persona |
| Resultado obtenido | 422 y el conteo no cambió |
| Estado | Aprobado |
| Evidencia | `reports/pytest/recomendacion.txt` |
| Responsable | Kevin Alanis |

## CP-RF05-04

| Campo | Valor |
|-------|-------|
| ID | CP-RF05-04 |
| Nombre | Humedad no reconocida |
| Objetivo | Separar el modelo, la respuesta HTTP y la fila cuando la humedad no está en el catálogo ni es un número |
| Requerimiento asociado | RF-05, criterio 5. El catálogo documentado en el asistente es Muy baja, Baja, Media, Alta y Muy alta |
| Tipo y nivel de prueba | Funcional negativa, unitaria e integración |
| Prioridad | Alta |
| Característica 25010 que evidencia | Adecuación funcional |
| Precondiciones | Cuenta sintética con prefijo 3 |
| Datos de prueba | Humedad `llovizna no catalogada`. Controles aparte: `media` vale 60 y `55` se conserva. Un número negativo se rechaza |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf05_04_humedad_desconocida_se_rechaza_en_el_modelo` y `test_cp_rf05_04_humedad_desconocida_se_rechaza_sin_crear_fila` |
| Resultado esperado | El modelo rechaza el texto y la API responde 422 sin crear fila |
| Resultado obtenido | El modelo devuelve 60. La API responde 202 y la fila guarda humedad 60. `media`, `55` y el negativo se comportan como se esperaba |
| Estado | Fallido (DEF-C02) |
| Evidencia | `reports/pytest/recomendacion-unit.txt` y `reports/pytest/recomendacion.txt` |
| Responsable | Kevin Alanis |

## CP-RF05-05

| Campo | Valor |
|-------|-------|
| ID | CP-RF05-05 |
| Nombre | Aislamiento entre dos cuentas |
| Objetivo | Impedir que una persona lea la recomendación de otra |
| Requerimiento asociado | RF-05, criterio 6 |
| Tipo y nivel de prueba | Funcional negativa, integración |
| Prioridad | Alta |
| Característica 25010 que evidencia | Adecuación funcional |
| Precondiciones | Dos cuentas nuevas con prefijo 3 |
| Datos de prueba | Una solicitud de la primera cuenta |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf05_05_otra_cuenta_no_lee_la_recomendacion` |
| Resultado esperado | La otra cuenta recibe 404 en el detalle y en proveedores. La dueña recibe 200 |
| Resultado obtenido | 404, 404 y 200, en ese orden |
| Estado | Aprobado |
| Evidencia | `reports/pytest/recomendacion.txt` |
| Responsable | Kevin Alanis |

## CP-RF05-06

| Campo | Valor |
|-------|-------|
| ID | CP-RF05-06 |
| Nombre | Recomendación por la interfaz |
| Objetivo | Recorrer el asistente real y ver tres productos con dosis, plazo de espera y tabla comparativa |
| Requerimiento asociado | RF-05, criterios 3 y 4 |
| Tipo y nivel de prueba | Funcional, sistema (E2E) |
| Prioridad | Alta |
| Característica 25010 que evidencia | Adecuación funcional |
| Precondiciones | Frontend en http://127.0.0.1:5173 y una finca sintética de la cuenta |
| Datos de prueba | Cuenta E2E con prefijo 3. Finca, Tomate, Floración, Plagas y presupuesto 15000 |
| Pasos, o nombre de la prueba automatizada | Playwright `CP-RF05-06 solicitar recomendacion y ver tres productos` |
| Resultado esperado | La pantalla muestra tres dosis, tres plazos de espera y el título Tabla comparativa |
| Resultado obtenido | La pantalla mostró tres dosis, tres plazos de espera y la tabla comparativa |
| Estado | Aprobado |
| Evidencia | `reports/e2e/recomendacion.txt` |
| Responsable | Kevin Alanis |

## CP-RF06-01

| Campo | Valor |
|-------|-------|
| ID | CP-RF06-01 |
| Nombre | Contacto de proveedores |
| Objetivo | Ver nombre, correo, teléfono y ubicación de quien distribuye los productos recomendados |
| Requerimiento asociado | RF-06, criterio 1 |
| Tipo y nivel de prueba | Funcional, integración con efecto en la asociación producto-distribuidor |
| Prioridad | Alta |
| Característica 25010 que evidencia | Adecuación funcional |
| Precondiciones | Recomendación de Tomate/Plagas en `completed` y vínculos del seed |
| Datos de prueba | Distribuidores sintéticos del seed |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf06_01_proveedores_traen_contacto` |
| Resultado esperado | La lista trae al menos un proveedor con los cuatro datos, y el correo coincide con un distribuidor vinculado en la base |
| Resultado obtenido | La lista trajo contacto completo y los correos estaban vinculados |
| Estado | Aprobado |
| Evidencia | `reports/pytest/recomendacion.txt` |
| Responsable | Kevin Alanis |

## CP-RF06-02

| Campo | Valor |
|-------|-------|
| ID | CP-RF06-02 |
| Nombre | Historial propio y detalle por API |
| Objetivo | El historial muestra solo lo de la persona autenticada y desde ahí se abre su detalle |
| Requerimiento asociado | RF-06, criterios 3 y 4 |
| Tipo y nivel de prueba | Funcional, integración |
| Prioridad | Alta |
| Característica 25010 que evidencia | Adecuación funcional |
| Precondiciones | Dos cuentas con prefijo 3 y una solicitud de la primera |
| Datos de prueba | Identificador devuelto por la solicitud |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf06_02_historial_propio_abre_el_detalle` |
| Resultado esperado | El historial de la dueña contiene ese id, el de la otra cuenta no, y el detalle de la dueña responde 200 con el mismo id |
| Resultado obtenido | Así ocurrió |
| Estado | Aprobado |
| Evidencia | `reports/pytest/recomendacion.txt` |
| Responsable | Kevin Alanis |

## CP-RF06-03

| Campo | Valor |
|-------|-------|
| ID | CP-RF06-03 |
| Nombre | Enlace mailto sin enviar correo |
| Objetivo | Comprobar que el contacto abre el cliente de correo hacia el proveedor y que la prueba no envía el mensaje |
| Requerimiento asociado | RF-06, criterio 2 |
| Tipo y nivel de prueba | Funcional, sistema (E2E) |
| Prioridad | Media |
| Característica 25010 que evidencia | Adecuación funcional |
| Precondiciones | Una recomendación ya `completed` de una cuenta con prefijo 3 |
| Datos de prueba | La dirección `mailto:` que renderiza la pantalla de proveedores |
| Pasos, o nombre de la prueba automatizada | Playwright `CP-RF06-03 el contacto abre mailto sin enviar correo` |
| Resultado esperado | Hay un enlace `mailto:` con un correo y la prueba no lo activa |
| Resultado obtenido | El enlace `mailto:` estaba visible, incluía un correo y la prueba no lo activó |
| Estado | Aprobado |
| Evidencia | `reports/e2e/recomendacion.txt` |
| Responsable | Kevin Alanis |

## CP-RF06-04

| Campo | Valor |
|-------|-------|
| ID | CP-RF06-04 |
| Nombre | Reabrir el detalle desde la interfaz |
| Objetivo | Encontrar en el menú un camino al historial que abra una recomendación anterior |
| Requerimiento asociado | RF-06, criterio 4 |
| Tipo y nivel de prueba | Funcional, sistema (E2E) |
| Prioridad | Alta |
| Característica 25010 que evidencia | Adecuación funcional |
| Precondiciones | Sesión iniciada en la interfaz |
| Datos de prueba | Cuenta E2E con prefijo 3 |
| Pasos, o nombre de la prueba automatizada | Playwright `CP-RF06-04 desde la interfaz se reabre una recomendacion del historial` |
| Resultado esperado | Existe un enlace de historial, recomendaciones anteriores o mis casos |
| Resultado obtenido | Después de iniciar sesión, el menú no tiene un enlace de historial, recomendaciones anteriores o mis casos. En las sesiones, P1, P2 y P3 tampoco abrieron una recomendación anterior desde el menú |
| Estado | Fallido (DEF-C03) |
| Evidencia | `reports/e2e/recomendacion.txt`, [recomendacion-cp-rf06-04-fallo.png](../../reports/e2e/recomendacion-cp-rf06-04-fallo.png) y `docs/registro-sesion-c.md` (UAT-03) |
| Responsable | Kevin Alanis |

## CP-RNF03-01

| Campo | Valor |
|-------|-------|
| ID | CP-RNF03-01 |
| Nombre | Una solicitud válida termina |
| Objetivo | La solicitud normal llega a un estado terminal y el pipeline actualiza la fila |
| Requerimiento asociado | RNF-03, criterios 1 y 4 |
| Tipo y nivel de prueba | Fiabilidad, integración |
| Prioridad | Alta |
| Característica 25010 que evidencia | Fiabilidad |
| Precondiciones | Las de CP-RF05-01 |
| Datos de prueba | Caso Tomate/Plagas sin marcador de fallo |
| Pasos, o nombre de la prueba automatizada | `test_cp_rf05_01_solicitud_devuelve_ticket_y_tres_productos` |
| Resultado esperado | La fila pasa de `pending` a `completed` dentro de 60 s |
| Resultado obtenido | Terminó en `completed` dentro del plazo |
| Estado | Aprobado |
| Evidencia | `reports/pytest/recomendacion.txt` |
| Responsable | Kevin Alanis |

## CP-RNF03-02

| Campo | Valor |
|-------|-------|
| ID | CP-RNF03-02 |
| Nombre | Corte del encolado |
| Objetivo | Ver qué pasa con la fila si Redis no acepta la tarea, y no confundir el corte con una permanencia eterna |
| Requerimiento asociado | RNF-03, criterio 1 |
| Tipo y nivel de prueba | Fiabilidad, integración con el broker pausado |
| Prioridad | Alta |
| Característica 25010 que evidencia | Fiabilidad |
| Precondiciones | QA local arriba. La prueba pausa solo el servicio `redis` y lo reanuda |
| Datos de prueba | Caso Tomate/Plagas. Plazo del cliente: 15 s. Plazo posterior, con Redis arriba: 45 s |
| Pasos, o nombre de la prueba automatizada | `test_cp_rnf03_02_fallo_al_encolar_deja_estado_terminal` |
| Resultado esperado | La fila llega a `completed` o `failed`. Si falla, guarda mensaje |
| Resultado obtenido | A los 15 s, con Redis pausado, la fila estaba `pending`, sin `error_message`, y el cliente agotó el tiempo. Al reanudar Redis pasó a `completed`. Eso acredita los 15 s observados, no que se quede en `pending` para siempre |
| Estado | Aprobado |
| Evidencia | `reports/pytest/recomendacion-encolado.txt` |
| Responsable | Kevin Alanis |

## CP-RNF03-03

| Campo | Valor |
|-------|-------|
| ID | CP-RNF03-03 |
| Nombre | Error inducido del LLM |
| Objetivo | Distinguir el 500 provocado del manejo del sistema |
| Requerimiento asociado | RNF-03, criterio 2 |
| Tipo y nivel de prueba | Fiabilidad, integración |
| Prioridad | Alta |
| Característica 25010 que evidencia | Fiabilidad |
| Precondiciones | LLM falso. El marcador `QA_FORCE_LLM_ERROR` hace que el falso responda 500 |
| Datos de prueba | Problema `Plagas QA_FORCE_LLM_ERROR` |
| Pasos, o nombre de la prueba automatizada | `test_cp_rnf03_03_error_inducido_del_llm_termina_en_failed` |
| Resultado esperado | El error lo provoca el marcador. El sistema debe pasar la fila a `failed` y persistir `error_message` dentro de 60 s |
| Resultado obtenido | Terminó en `failed` con mensaje persistido, dentro del plazo |
| Estado | Aprobado |
| Evidencia | `reports/pytest/recomendacion.txt` |
| Responsable | Kevin Alanis |

## CP-RNF03-04

| Campo | Valor |
|-------|-------|
| ID | CP-RNF03-04 |
| Nombre | JSON inválido inducido |
| Objetivo | El falso responde 200 con texto que no es JSON. El sistema debe cerrar la recomendación |
| Requerimiento asociado | RNF-03, criterio 2 |
| Tipo y nivel de prueba | Fiabilidad, integración |
| Prioridad | Alta |
| Característica 25010 que evidencia | Fiabilidad |
| Precondiciones | Marcador `QA_FORCE_INVALID_JSON` |
| Datos de prueba | Problema `Plagas QA_FORCE_INVALID_JSON` |
| Pasos, o nombre de la prueba automatizada | `test_cp_rnf03_04_json_invalido_inducido_termina_en_failed` |
| Resultado esperado | Fila `failed` con `error_message` dentro de 60 s |
| Resultado obtenido | Así ocurrió |
| Estado | Aprobado |
| Evidencia | `reports/pytest/recomendacion.txt` |
| Responsable | Kevin Alanis |

## CP-RNF03-05

| Campo | Valor |
|-------|-------|
| ID | CP-RNF03-05 |
| Nombre | Recuperación con una solicitud nueva |
| Objetivo | Después de un fallo inducido, una solicitud sin marcador termina, y la fallida sigue fallida |
| Requerimiento asociado | RNF-03, criterio 1 |
| Tipo y nivel de prueba | Fiabilidad, integración |
| Prioridad | Alta |
| Característica 25010 que evidencia | Fiabilidad |
| Precondiciones | La misma cuenta ejecuta primero el marcador de error y después un caso normal |
| Datos de prueba | `QA_FORCE_LLM_ERROR` y luego Tomate/Plagas |
| Pasos, o nombre de la prueba automatizada | `test_cp_rnf03_05_despues_de_un_fallo_una_solicitud_nueva_completa` |
| Resultado esperado | La segunda queda `completed`. La primera sigue `failed` |
| Resultado obtenido | Así ocurrió |
| Estado | Aprobado |
| Evidencia | `reports/pytest/recomendacion.txt` |
| Responsable | Kevin Alanis |

## CP-RNF03-06

| Campo | Valor |
|-------|-------|
| ID | CP-RNF03-06 |
| Nombre | No reprocesar un ticket completado |
| Objetivo | Reenviar la tarea de un ticket que ya terminó no debe sacarlo de `completed` |
| Requerimiento asociado | RNF-03, criterio 3 |
| Tipo y nivel de prueba | Fiabilidad, integración contra el worker |
| Prioridad | Alta |
| Característica 25010 que evidencia | Fiabilidad |
| Precondiciones | Una recomendación `completed`. Luego `celery call` de la misma tarea dentro del worker |
| Datos de prueba | El `ticket_id` de esa recomendación |
| Pasos, o nombre de la prueba automatizada | `test_cp_rnf03_06_un_ticket_completado_no_cambia_al_reenviarlo` |
| Resultado esperado | El estado sigue `completed` y no cambian `completed_at` ni los productos |
| Resultado obtenido | Al reenviar la tarea, la fila pasó a `processing` |
| Estado | Fallido (DEF-C01) |
| Evidencia | `reports/pytest/recomendacion.txt` |
| Responsable | Kevin Alanis |

## CP-RNF05-01

| Campo | Valor |
|-------|-------|
| ID | CP-RNF05-01 |
| Nombre | Regla de sustancia prohibida |
| Objetivo | El candidato prohibido llega a la regla legal y un ingrediente permitido pasa |
| Requerimiento asociado | RNF-05, criterio 2 |
| Tipo y nivel de prueba | Funcional, unitaria |
| Prioridad | Alta |
| Característica 25010 que evidencia | Adecuación funcional (corrección) |
| Precondiciones | Ninguna de ambiente. La regla es `_rule_based_discard` |
| Datos de prueba | Ingrediente `endosulfán` frente a una regulación que lo nombra, y `qaciprotrina`, que no está en esa lista |
| Pasos, o nombre de la prueba automatizada | `test_cp_rnf05_01_regla_descarta_prohibido_y_deja_pasar_permitido` y, en el orquestador, `test_cp_rf05_02_el_orquestador_emite_cuatro_etapas` |
| Resultado esperado | El prohibido se descarta con motivo que cita el ingrediente. El permitido no se descarta y puede quedar recomendado |
| Resultado obtenido | La regla descartó `endosulfán` y dejó pasar `qaciprotrina`. El orquestador recomendó el permitido y no el prohibido |
| Estado | Aprobado |
| Evidencia | `reports/pytest/recomendacion-unit.txt` |
| Responsable | Kevin Alanis |

## CP-RNF05-02

| Campo | Valor |
|-------|-------|
| ID | CP-RNF05-02 |
| Nombre | Exclusión y datos de seguridad persistidos |
| Objetivo | En una recomendación real del QA, no aparecen el prohibido ni el cancelado, y los productos guardados traen toxicidad e intervalo |
| Requerimiento asociado | RNF-05, criterios 1 y 2 |
| Tipo y nivel de prueba | Funcional, integración con efecto persistido |
| Prioridad | Alta |
| Característica 25010 que evidencia | Adecuación funcional |
| Precondiciones | Seed con `QA-PROHIBIDO-1` activo y `QA-CANCELADO-1` cancelado |
| Datos de prueba | Tomate y Plagas, para que ambos productos especiales sean candidatos de búsqueda si el estado lo permite |
| Pasos, o nombre de la prueba automatizada | `test_cp_rnf05_02_excluye_prohibido_y_cancelado_y_conserva_datos` |
| Resultado esperado | Ningún producto recomendado tiene esos registros ni el ingrediente endosulfán. Los recomendados son de Tomate y Plagas y traen toxicidad e intervalo. El cancelado ni siquiera entra a la validación legal porque la búsqueda solo toma activos; el prohibido sí está activo y la regla de CP-RNF05-01 lo descarta |
| Resultado obtenido | La recomendación completada excluyó ambos registros, conservó toxicidad e intervalo, y los productos eran de Tomate y Plagas |
| Estado | Aprobado |
| Evidencia | `reports/pytest/recomendacion.txt` |
| Responsable | Kevin Alanis |

## CP-RNF05-03

| Campo | Valor |
|-------|-------|
| ID | CP-RNF05-03 |
| Nombre | Pertinencia de los fixtures sintéticos |
| Objetivo | El puntaje prioriza el producto cuyo cultivo y problema coinciden con el caso |
| Requerimiento asociado | RNF-05, criterio 3 |
| Tipo y nivel de prueba | Funcional, unitaria de la heurística de búsqueda |
| Prioridad | Media |
| Característica 25010 que evidencia | Adecuación funcional (pertinencia) |
| Precondiciones | Ninguna de ambiente |
| Datos de prueba | Un producto Tomate/Plagas y otro Papa/Hongos, contra un contexto Tomate/Plagas |
| Pasos, o nombre de la prueba automatizada | `test_cp_rnf05_03_pertinencia_prioriza_el_fixture_del_cultivo_y_problema` |
| Resultado esperado | El fixture coincidente puntúa más. Esto no valida la pertinencia agronómica de productos reales ni el hallazgo 22 |
| Resultado obtenido | El fixture de Tomate/Plagas puntuó más que el de Papa/Hongos |
| Estado | Aprobado para los fixtures sintéticos |
| Evidencia | `reports/pytest/recomendacion-unit.txt` |
| Responsable | Kevin Alanis |
