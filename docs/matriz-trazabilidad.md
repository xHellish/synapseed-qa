# Matriz de trazabilidad

Consolida: Persona C. Cada quien llena las filas de sus requerimientos. Persona A registra una fila por prueba; si un caso se ejecuta con un script o una herramienta (k6, ZAP), la columna Prueba automatizada lleva ese script. Resultado: Aprobado, Fallido, Bloqueado o No ejecutado.

| Requerimiento | Característica 25010 | Caso de prueba | Tipo y nivel | Prueba automatizada | Resultado | Defecto | Responsable |
|---------------|----------------------|----------------|--------------|---------------------|-----------|---------|-------------|
| RF-01 (1) | Adecuación funcional | CP-RF01-01 | Funcional, integración (API) | `test_cp_rf01_01_registro_valido` | Aprobado |  | Ben Farz |
| RF-01 (1) | Adecuación funcional | CP-RF01-01 | Funcional, integración (API con Postman) | Postman: `CP-RF01-01 Registro valido` | Aprobado |  | Ben Farz |
| RF-01 (2) | Adecuación funcional | CP-RF01-02 | Funcional negativa, integración (API) | `test_cp_rf01_02_cedula_duplicada` | Aprobado |  | Ben Farz |
| RF-01 (2) | Adecuación funcional | CP-RF01-02 | Funcional negativa, integración (API con Postman) | Postman: `CP-RF01-02 Registro con cedula duplicada` | Aprobado |  | Ben Farz |
| RF-01 (3) | Adecuación funcional | CP-RF01-03 | Funcional de frontera, unitaria | `test_cp_rf01_03_cedula_formato_y_limites` | Aprobado |  | Ben Farz |
| RF-01 (3) | Adecuación funcional | CP-RF01-03 | Funcional negativa, unitaria | `test_cp_rf01_03_cedula_mensaje_de_error` | Aprobado |  | Ben Farz |
| RF-01 (3) | Adecuación funcional | CP-RF01-03 | Funcional de frontera, unitaria | `test_cp_rf01_03_cedula_con_guiones_se_normaliza` | Aprobado |  | Ben Farz |
| RF-01 (3) | Adecuación funcional | CP-RF01-03 | Funcional de frontera, integración (API) | `test_cp_rf01_03_cedula_invalida_en_api` | Aprobado |  | Ben Farz |
| RF-01 (3) | Adecuación funcional | CP-RF01-03 | Funcional de frontera, integración (API con Postman) | Postman: `CP-RF01-03 Registro con cedula de 8 digitos` | Aprobado |  | Ben Farz |
| RF-01 (4) | Adecuación funcional | CP-RF01-04 | Funcional negativa, unitaria | `test_cp_rf01_04_correo_invalido` | Aprobado |  | Ben Farz |
| RF-01 (4) | Adecuación funcional | CP-RF01-04 | Funcional negativa, integración (API) | `test_cp_rf01_04_correo_invalido_en_api` | Aprobado |  | Ben Farz |
| RF-01 (4) | Adecuación funcional | CP-RF01-04 | Funcional negativa, integración (API con Postman) | Postman: `CP-RF01-04 Registro con correo invalido` | Aprobado |  | Ben Farz |
| RF-01 (5); RNF-01 (3) | Seguridad | CP-RF01-05 | Seguridad, integración (API y base de datos) | `test_cp_rf01_05_contrasena_guardada_con_bcrypt` | Aprobado |  | Ben Farz |
| RF-01 (5); RNF-01 (3) | Seguridad | CP-RF01-05 | Seguridad, unitaria | `test_cp_rf01_05_hash_bcrypt_y_verificacion` | Aprobado |  | Ben Farz |
| RF-01 (6) | Adecuación funcional | CP-RF01-06 | Funcional negativa, unitaria | `test_cp_rf01_06_campo_obligatorio_ausente` | Aprobado |  | Ben Farz |
| RF-01 (6) | Adecuación funcional | CP-RF01-06 | Funcional negativa, integración (API) | `test_cp_rf01_06_campo_obligatorio_ausente_en_api` | Aprobado |  | Ben Farz |
| RF-01 (6) | Adecuación funcional | CP-RF01-06 | Funcional negativa, integración (API con Postman) | Postman: `CP-RF01-06 Registro sin telefono` | Aprobado |  | Ben Farz |
| RF-01 (3, 6) | Mantenibilidad; Adecuación funcional | CP-RF01-07 | Funcional de frontera, unitaria | `test_cp_rf01_07_esquemas_de_registro_consistentes` (xfail) | Fallido | DEF-A12 | Ben Farz |
| RF-01 (1) | Adecuación funcional | CP-RF01-08 | Funcional, sistema (E2E) | Playwright: `CP-RF01-08 registro por la interfaz y redireccion al login` | Aprobado |  | Ben Farz |
| RF-02 (1) | Adecuación funcional | CP-RF02-01 | Funcional, integración (API) | `test_cp_rf02_01_login_valido` | Aprobado |  | Ben Farz |
| RF-02 (1) | Adecuación funcional | CP-RF02-01 | Funcional, integración (API con Postman) | Postman: `CP-RF02-01 Login valido` | Aprobado |  | Ben Farz |
| RF-02 (2) | Seguridad | CP-RF02-02 | Seguridad, integración (API) | `test_cp_rf02_02_expiracion_del_jwt` | Aprobado |  | Ben Farz |
| RF-02 (2) | Seguridad | CP-RF02-02 | Seguridad, unitaria | `test_cp_rf02_02_token_expira_segun_configuracion` | Aprobado |  | Ben Farz |
| RF-02 (2) | Seguridad | CP-RF02-02 | Seguridad negativa, unitaria | `test_cp_rf02_02_token_vencido_se_rechaza` | Aprobado |  | Ben Farz |
| RF-02 (3) | Seguridad | CP-RF02-03 | Seguridad negativa, integración (API) | `test_cp_rf02_03_mismo_rechazo_para_contrasena_y_cedula` | Aprobado |  | Ben Farz |
| RF-02 (3) | Seguridad | CP-RF02-03 | Seguridad negativa, integración (API con Postman) | Postman: `CP-RF02-03 Login con contrasena incorrecta` y `CP-RF02-03 Login con cedula inexistente` | Aprobado |  | Ben Farz |
| RF-02 (4) | Adecuación funcional | CP-RF02-04 | Funcional negativa, unitaria | `test_cp_rf02_04_login_con_correo_se_rechaza` | Aprobado |  | Ben Farz |
| RF-02 (4) | Adecuación funcional | CP-RF02-04 | Funcional negativa, integración (API) | `test_cp_rf02_04_login_con_correo_no_autentica` | Aprobado |  | Ben Farz |
| RF-02 (4) | Adecuación funcional | CP-RF02-04 | Funcional negativa, integración (API con Postman) | Postman: `CP-RF02-04 Login con correo en vez de cedula` | Aprobado |  | Ben Farz |
| RF-02 (5); RNF-01 (1) | Seguridad | CP-RF02-05 | Funcional y seguridad, integración (API) | `test_cp_rf02_05_perfil_propio_con_y_sin_token` | Aprobado |  | Ben Farz |
| RF-02 (5); RNF-01 (1) | Seguridad | CP-RF02-05 | Funcional y seguridad, integración (API con Postman) | Postman: `CP-RF02-05 Perfil propio con token` y `CP-RF02-05 Perfil sin token` | Aprobado |  | Ben Farz |
| RF-02 (1, 5) | Adecuación funcional | CP-RF02-06 | Funcional, sistema (E2E) | Playwright: `CP-RF02-06 login por la interfaz entra a la zona protegida` | Aprobado |  | Ben Farz |
| RF-02 (3, 5) | Seguridad | CP-RF02-07 | Funcional y seguridad, sistema (E2E) | Playwright: `CP-RF02-07 sin sesion o con contrasena incorrecta no se entra a rutas protegidas` | Aprobado |  | Ben Farz |
| RNF-01 (2) | Seguridad | CP-RNF01-01 (SEC-01) | Seguridad, sistema (API) | `test_cp_rnf01_01_reset_sin_verificacion_no_toma_la_cuenta` (xfail) | Fallido | DEF-A01 | Ben Farz |
| RNF-01 (2) | Seguridad | CP-RNF01-01 (SEC-01) | Seguridad, sistema (API con Postman) | Postman: `CP-RNF01-01 Reset de contrasena sin verificacion (DEF-A01)` | Fallido | DEF-A01 | Ben Farz |
| RNF-01 (2) | Seguridad | CP-RNF01-01 (SEC-01) | Seguridad negativa, sistema (API) | `test_cp_rnf01_01_reset_con_datos_erroneos_no_revela_la_cuenta` | Aprobado |  | Ben Farz |
| RNF-01 (2) | Seguridad | CP-RNF01-01 (SEC-01) | Seguridad, unitaria (precondición del ataque) | `test_cp_rnf01_01_env_example_activa_autenticacion_local` | Aprobado |  | Ben Farz |
| RNF-01 (1, 7) | Seguridad | CP-RNF01-02 (SEC-02) | Seguridad, sistema (API) | `test_cp_rnf01_02_token_manipulado_no_da_acceso` | Aprobado |  | Ben Farz |
| RNF-01 (1, 7) | Seguridad | CP-RNF01-02 (SEC-02) | Seguridad, sistema (API) | `test_cp_rnf01_02_token_manipulado_responde_401` (xfail) | Fallido | DEF-A11 | Ben Farz |
| RNF-01 (1, 7) | Seguridad | CP-RNF01-02 (SEC-02) | Seguridad, sistema (API con Postman) | Postman: `CP-RNF01-02 Perfil con token alterado (DEF-A11)` | Fallido | DEF-A11 | Ben Farz |
| RNF-01 (1) | Seguridad | CP-RNF01-02 (SEC-02) | Seguridad negativa, unitaria | `test_cp_rnf01_02_token_con_secreto_ajeno_se_rechaza` | Aprobado |  | Ben Farz |
| RNF-01 (1, 2) | Seguridad | CP-RNF01-03 (SEC-03) | Seguridad, sistema (API) | `test_cp_rnf01_03_zona_ajena_inaccesible` | Aprobado |  | Ben Farz |
| RNF-01 (1, 2) | Seguridad | CP-RNF01-03 (SEC-03) | Seguridad, sistema (API) | `test_cp_rnf01_03_recomendacion_ajena_inaccesible` | Aprobado |  | Ben Farz |
| RNF-01 (1, 2) | Seguridad | CP-RNF01-03 (SEC-03) | Seguridad, sistema (API) | `test_cp_rnf01_03_stream_de_progreso_exige_token` (xfail) | Fallido | DEF-A10 | Ben Farz |
| RNF-01 (5) | Seguridad | CP-RNF01-04 (SEC-04) | Seguridad, sistema (API) | `test_cp_rnf01_04_user_id_del_cuerpo_se_ignora` | Aprobado |  | Ben Farz |
| RNF-01 (5); RF-03 (5) | Seguridad | CP-RNF01-04 (SEC-04) | Seguridad, sistema (API) | `test_cp_rnf01_04_entrada_invalida_en_zona_se_rechaza` (xfail) | Fallido | DEF-A08 | Ben Farz |
| RNF-01 (5) | Seguridad | CP-RNF01-04 (SEC-04) | Seguridad, estática (revisión automatizada del código del frontend) | `test_cp_rnf01_04_frontend_no_inserta_html_crudo` | Aprobado |  | Ben Farz |
| RNF-01 (7) | Seguridad | CP-RNF01-05 (SEC-05) | Seguridad, sistema (API) | `test_cp_rnf01_05_error_500_sin_traceback` (xfail) | Fallido | DEF-A02 | Ben Farz |
| RNF-01 (8) | Seguridad | CP-RNF01-06 (SEC-06) | Seguridad, sistema (API) | `test_cp_rnf01_06_login_limita_intentos_fallidos` (xfail) | Fallido | DEF-A03 | Ben Farz |
| RNF-01 (1, 6) | Seguridad | CP-RNF01-07 (SEC-07) | Seguridad, unitaria | `test_cp_rnf01_07_produccion_rechaza_secreto_publico` (xfail) | Fallido | DEF-A13 | Ben Farz |
| RNF-01 (1, 6) | Seguridad | CP-RNF01-07 (SEC-07) | Seguridad, unitaria (reproduce el mecanismo del defecto) | `test_cp_rnf01_07_secreto_por_defecto_permite_fabricar_tokens` | Fallido | DEF-A13 | Ben Farz |
| RNF-01 (1, 6) | Seguridad | CP-RNF01-07 (SEC-07) | Seguridad, sistema (backend temporal) | Script: `security/forge_token_check.py` | Fallido | DEF-A13 | Ben Farz |
| RNF-01 (5, 7) | Seguridad | CP-RNF01-08 (SEC-08) | Seguridad, sistema (escaneo pasivo con OWASP ZAP) | Script: `security/run_zap.sh` | Fallido | DEF-A14, DEF-A15, DEF-A16 | Ben Farz |
| RNF-01 (1); RF-02 (3) | Seguridad | CP-RNF01-09 (SEC-09) | Seguridad, sistema (API) | Script: `security/login_timing_check.py` | Fallido | DEF-A17 | Ben Farz |
| RNF-04 (3) | Eficiencia de desempeño | CP-RNF04-01 (PERF-01) | Rendimiento (carga), sistema (API) | k6: `performance/auth_read_load.js` | Fallido | DEF-A06 | Ben Farz |
| RNF-04 (3) | Eficiencia de desempeño | CP-RNF04-01 (PERF-01) | Rendimiento (diagnóstico), sistema (API) | Script: `performance/event_loop_check.py` | Fallido | DEF-A06 | Ben Farz |
| RNF-04 (1, 2); RNF-03 (1) | Eficiencia de desempeño | CP-RNF04-02 (PERF-02) | Rendimiento (carga creciente, LLM a 0 ms), sistema (API y cola) | k6: `performance/recommendation_load.js` (`perf-02-rampa-delay-0`) | Aprobado |  | Ben Farz |
| RNF-04 (1, 2); RNF-03 (1) | Eficiencia de desempeño | CP-RNF04-02 (PERF-02) | Rendimiento (carga creciente, LLM a 3000 ms), sistema (API y cola) | k6: `performance/recommendation_load.js` (`perf-02-rampa-delay-3000`) | Fallido | DEF-A07 | Ben Farz |
| RF-03 (1) | Adecuación funcional (corrección funcional) | CP-RF03-01 | Funcional, unitaria e integración | `test_cp_rf03_01_create_zone_persists`; `test_cp_rf03_01_create_zone_uses_authenticated_owner`; `test_cp_rf03_01_humidity_mapping_accepts_documented_values` | Aprobado |  | Josué Calderón |
| RF-03 (2) | Adecuación funcional (corrección funcional) | CP-RF03-02 | Funcional, integración | `test_cp_rf03_02_update_zone_persists` | Aprobado |  | Josué Calderón |
| RF-03 (2) | Adecuación funcional (corrección funcional) | CP-RF03-03 | Funcional, integración | `test_cp_rf03_03_delete_zone_persists` | Aprobado |  | Josué Calderón |
| RF-03 (3) | Seguridad (confidencialidad) | CP-RF03-04 | Funcional, integración | `test_cp_rf03_04_list_only_own_zones` | Aprobado |  | Josué Calderón |
| RF-03 (4) | Seguridad (confidencialidad, integridad) | CP-RF03-05 | Funcional, integración | `test_cp_rf03_05_foreign_zone_cannot_be_read_or_changed`; `test_cp_rf03_05_foreign_zone_is_rejected_by_owner_filter` | Aprobado |  | Josué Calderón |
| RF-03 (5) | Adecuación funcional (corrección funcional) | CP-RF03-06 | Funcional, integración | `test_cp_rf03_06_missing_name_is_rejected` | Aprobado |  | Josué Calderón |
| RF-03 (5), RNF-01 (5) | Seguridad (integridad) | CP-RF03-07 | Funcional negativa, integración | `test_cp_rf03_07_extra_field_is_rejected` | Fallido | DEF-A08 | Josué Calderón |
| RF-03 (5), RNF-01 (5) | Adecuación funcional (corrección funcional) | CP-RF03-08 | Funcional negativa, integración | `test_cp_rf03_08_invalid_name_type_is_rejected` | Fallido | DEF-A08 | Josué Calderón |
| RF-03 (1) | Adecuación funcional (corrección funcional) | CP-RF03-09 | Funcional, E2E | `CP-RF03-09 crear zona propia desde la interfaz` | Aprobado |  | Josué Calderón |
| RF-04 (1) | Adecuación funcional (completitud funcional) | CP-RF04-01 | Funcional, integración | `test_cp_rf04_01_documented_catalogs_available`; `test_cp_rf04_01_crops_use_repository_double` | Aprobado |  | Josué Calderón |
| RF-04 (2) | Adecuación funcional (completitud funcional) | CP-RF04-02 | Funcional, integración y unitaria | `test_cp_rf04_02_problems_have_categories`; `test_cp_rf04_02_problem_catalog_has_categories` | Fallido | DEF-B02 | Josué Calderón |
| RF-04 (3) | Adecuación funcional (completitud funcional) | CP-RF04-03 | Funcional, integración | `test_cp_rf04_03_environmental_options_available` | Aprobado |  | Josué Calderón |
| RF-04 (1, 4) | Adecuación funcional (completitud funcional) | CP-RF04-04 | Funcional negativa, integración | `test_cp_rf04_04_agrochemicals_catalog_documented` | Fallido | DEF-B01 | Josué Calderón |
| RF-04 (4) | Adecuación funcional (completitud funcional) | CP-RF04-05 | Funcional, integración | `test_cp_rf04_05_catalogs_do_not_depend_on_user_profile` | Aprobado |  | Josué Calderón |
| RNF-02 (1) | Mantenibilidad (capacidad de ser probado) | CP-RNF02-01 | No funcional, sistema | `pytest --cov=app --cov-report=term` en QA local | Fallido | DEF-B16 | Josué Calderón |
| RNF-02 (2) | Mantenibilidad (analizabilidad, modificabilidad) | CP-RNF02-02 | No funcional, sistema | `ruff check` y `ruff format --check` sobre `app` | Fallido | DEF-B17 | Josué Calderón |
| RNF-02 (3) | Mantenibilidad (analizabilidad, modificabilidad) | CP-RNF02-03 | No funcional, sistema | Inspección formal del 2026-11-29 (lista L1 a L5) | Fallido | DEF-B18 | Josué Calderón |
| RNF-02 (4) | Mantenibilidad (capacidad de ser probado) | CP-RNF02-04 | No funcional, sistema | `python -m pytest` sin sobrescribir configuración | Fallido | DEF-B03 | Josué Calderón |
| RF-03 (1); RF-04 (3) | Adecuación funcional (accesibilidad) | WCAG-B01 | Accesibilidad, sistema (revisión manual) | Revisión manual del árbol de accesibilidad: nombre de los combobox | Fallido | DEF-B13 | Josué Calderón |
| RF-03 (1); RF-04 (3) | Adecuación funcional (accesibilidad) | WCAG-B02 | Accesibilidad, sistema (revisión manual) | Cálculo de contraste de los botones principales | Fallido | DEF-B14 | Josué Calderón |
| RF-04 (3) | Adecuación funcional (accesibilidad) | WCAG-B03 | Accesibilidad, sistema (revisión manual) | Revisión manual del indicador de pasos del asistente | Fallido | DEF-B15 | Josué Calderón |
| RF-05 (1, 3, 4) | Adecuación funcional | CP-RF05-01 | Funcional, integración (API y base) | `test_cp_rf05_01_solicitud_devuelve_ticket_y_tres_productos` | Aprobado |  | Kevin Alanis |
| RF-05 (2) | Adecuación funcional | CP-RF05-02 | Funcional, unitaria | `test_cp_rf05_02_el_orquestador_emite_cuatro_etapas` | Aprobado |  | Kevin Alanis |
| RF-05 (2) | Adecuación funcional | CP-RF05-02 | Funcional, integración (sondeo) | `test_cp_rf05_02_el_sondeo_observa_etapas_del_pipeline` | Aprobado |  | Kevin Alanis |
| RF-05 (5) | Adecuación funcional | CP-RF05-03 | Funcional negativa, integración | `test_cp_rf05_03_cultivo_corto_se_rechaza_sin_crear_fila` | Aprobado |  | Kevin Alanis |
| RF-05 (5) | Adecuación funcional | CP-RF05-04 | Funcional negativa, unitaria | `test_cp_rf05_04_humedad_desconocida_se_rechaza_en_el_modelo` (xfail) | Fallido | DEF-C02 | Kevin Alanis |
| RF-05 (5) | Adecuación funcional | CP-RF05-04 | Funcional negativa, integración | `test_cp_rf05_04_humedad_desconocida_se_rechaza_sin_crear_fila` (xfail) | Fallido | DEF-C02 | Kevin Alanis |
| RF-05 (6) | Adecuación funcional | CP-RF05-05 | Funcional negativa, integración | `test_cp_rf05_05_otra_cuenta_no_lee_la_recomendacion` | Aprobado |  | Kevin Alanis |
| RF-05 (3, 4) | Adecuación funcional | CP-RF05-06 | Funcional, sistema (E2E) | Playwright: `CP-RF05-06 solicitar recomendacion y ver tres productos` | Aprobado |  | Kevin Alanis |
| RF-06 (2) | Adecuación funcional | CP-RF06-03 | Funcional, sistema (E2E) | Playwright: `CP-RF06-03 el contacto abre mailto sin enviar correo` | Aprobado |  | Kevin Alanis |
| RF-06 (4) | Adecuación funcional | CP-RF06-04 | Funcional, sistema (E2E) | Playwright: `CP-RF06-04 desde la interfaz se reabre una recomendacion del historial` | Fallido | DEF-C03 | Kevin Alanis |
| RF-06 (1) | Adecuación funcional | CP-RF06-01 | Funcional, integración | `test_cp_rf06_01_proveedores_traen_contacto` | Aprobado |  | Kevin Alanis |
| RF-06 (3, 4) | Adecuación funcional | CP-RF06-02 | Funcional, integración | `test_cp_rf06_02_historial_propio_abre_el_detalle` | Aprobado |  | Kevin Alanis |
| RNF-03 (1, 4) | Fiabilidad | CP-RNF03-01 | Fiabilidad, integración | `test_cp_rf05_01_solicitud_devuelve_ticket_y_tres_productos` | Aprobado |  | Kevin Alanis |
| RNF-03 (1) | Fiabilidad | CP-RNF03-02 | Fiabilidad, integración (broker pausado 15 s) | `test_cp_rnf03_02_fallo_al_encolar_deja_estado_terminal` | Aprobado |  | Kevin Alanis |
| RNF-03 (2) | Fiabilidad | CP-RNF03-03 | Fiabilidad, integración | `test_cp_rnf03_03_error_inducido_del_llm_termina_en_failed` | Aprobado |  | Kevin Alanis |
| RNF-03 (2) | Fiabilidad | CP-RNF03-04 | Fiabilidad, integración | `test_cp_rnf03_04_json_invalido_inducido_termina_en_failed` | Aprobado |  | Kevin Alanis |
| RNF-03 (1) | Fiabilidad | CP-RNF03-05 | Fiabilidad, integración | `test_cp_rnf03_05_despues_de_un_fallo_una_solicitud_nueva_completa` | Aprobado |  | Kevin Alanis |
| RNF-03 (3) | Fiabilidad | CP-RNF03-06 | Fiabilidad, integración | `test_cp_rnf03_06_un_ticket_completado_no_cambia_al_reenviarlo` (xfail) | Fallido | DEF-C01 | Kevin Alanis |
| RNF-05 (2) | Adecuación funcional | CP-RNF05-01 | Funcional, unitaria | `test_cp_rnf05_01_regla_descarta_prohibido_y_deja_pasar_permitido` | Aprobado |  | Kevin Alanis |
| RNF-05 (1, 2) | Adecuación funcional | CP-RNF05-02 | Funcional, integración | `test_cp_rnf05_02_excluye_prohibido_y_cancelado_y_conserva_datos` | Aprobado |  | Kevin Alanis |
| RNF-05 (3) | Adecuación funcional | CP-RNF05-03 | Funcional, unitaria | `test_cp_rnf05_03_pertinencia_prioriza_el_fixture_del_cultivo_y_problema` | Aprobado |  | Kevin Alanis |
| RF-05 | Adecuación funcional | UAT-01 | Aceptación, manual | Sesión humana en `docs/registro-sesion-c.md` | Aprobado |  | Kevin Alanis |
| RF-06 (1, 2) | Adecuación funcional | UAT-02 | Aceptación, manual | Sesión humana en `docs/registro-sesion-c.md`. La captura de P2 llega al botón de proveedores; P1 y P3 llegan a la vista de contacto. Ninguna muestra el correo abierto | Aprobado |  | Kevin Alanis |
| RF-06 (3, 4) | Adecuación funcional | UAT-03 | Aceptación, manual | Sesión humana en `docs/registro-sesion-c.md`. 0 de 3 abrieron el historial desde el menú | Fallido | DEF-C03 | Kevin Alanis |
