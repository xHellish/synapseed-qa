# Matriz de trazabilidad

Consolida: Persona C. Cada quien llena las filas de sus requerimientos. Resultado: Aprobado, Fallido, Bloqueado o No ejecutado.

| Requerimiento | Característica 25010 | Caso de prueba | Tipo y nivel | Prueba automatizada | Resultado | Defecto | Responsable |
|---------------|----------------------|----------------|--------------|---------------------|-----------|---------|-------------|
| RF-03 (1) | Adecuación funcional (corrección funcional) | CP-RF03-01 | Funcional, unitaria e integración | `test_cp_rf03_01_create_zone_persists`; `test_cp_rf03_01_create_zone_uses_authenticated_owner`; `test_cp_rf03_01_humidity_mapping_accepts_documented_values` | Aprobado | Sin defecto | Josué Calderón |
| RF-03 (2) | Adecuación funcional (corrección funcional) | CP-RF03-02 | Funcional, integración | `test_cp_rf03_02_update_zone_persists` | Aprobado | Sin defecto | Josué Calderón |
| RF-03 (2) | Adecuación funcional (corrección funcional) | CP-RF03-03 | Funcional, integración | `test_cp_rf03_03_delete_zone_persists` | Aprobado | Sin defecto | Josué Calderón |
| RF-03 (3) | Seguridad (confidencialidad) | CP-RF03-04 | Funcional, integración | `test_cp_rf03_04_list_only_own_zones` | Aprobado | Sin defecto | Josué Calderón |
| RF-03 (4) | Seguridad (confidencialidad, integridad) | CP-RF03-05 | Funcional, integración | `test_cp_rf03_05_foreign_zone_cannot_be_read_or_changed`; `test_cp_rf03_05_foreign_zone_is_rejected_by_owner_filter` | Aprobado | Sin defecto | Josué Calderón |
| RF-03 (5) | Adecuación funcional (corrección funcional) | CP-RF03-06 | Funcional, integración | `test_cp_rf03_06_missing_name_is_rejected` | Aprobado | Sin defecto | Josué Calderón |
| RF-03 (5), RNF-01 (5) | Seguridad (integridad) | CP-RF03-07 | Funcional negativa, integración | `test_cp_rf03_07_extra_field_is_rejected` | Fallido (XFAIL) | DEF-A08 | Josué Calderón |
| RF-03 (5), RNF-01 (5) | Adecuación funcional (corrección funcional) | CP-RF03-08 | Funcional negativa, integración | `test_cp_rf03_08_invalid_name_type_is_rejected` | Fallido (XFAIL) | DEF-A08 | Josué Calderón |
| RF-03 (1) | Adecuación funcional (corrección funcional) | CP-RF03-09 | Funcional, E2E | `CP-RF03-09 crear zona propia desde la interfaz` | Aprobado | Sin defecto | Josué Calderón |
| RF-04 (1) | Adecuación funcional (completitud funcional) | CP-RF04-01 | Funcional, integración | `test_cp_rf04_01_documented_catalogs_available`; `test_cp_rf04_01_crops_use_repository_double` | Aprobado | Sin defecto | Josué Calderón |
| RF-04 (2) | Adecuación funcional (completitud funcional) | CP-RF04-02 | Funcional, integración y unitaria | `test_cp_rf04_02_problems_have_categories`; `test_cp_rf04_02_problem_catalog_has_categories` | Fallido (XFAIL) | DEF-B02 | Josué Calderón |
| RF-04 (3) | Adecuación funcional (completitud funcional) | CP-RF04-03 | Funcional, integración | `test_cp_rf04_03_environmental_options_available` | Aprobado | Sin defecto | Josué Calderón |
| RF-04 (1, 4) | Adecuación funcional (completitud funcional) | CP-RF04-04 | Funcional negativa, integración | `test_cp_rf04_04_agrochemicals_catalog_documented` | Fallido (XFAIL) | DEF-B01 | Josué Calderón |
| RF-04 (4) | Adecuación funcional (completitud funcional) | CP-RF04-05 | Funcional, integración | `test_cp_rf04_05_catalogs_do_not_depend_on_user_profile` | Aprobado | Sin defecto | Josué Calderón |
| RNF-02 (1) | Mantenibilidad (capacidad de ser probado) | CP-RNF02-01 | No funcional, sistema | `pytest --cov=app --cov-report=term` en QA local | Fallido | Cobertura 52.73%, menor al 80% requerido | Josué Calderón |
| RNF-02 (2) | Mantenibilidad (analizabilidad, modificabilidad) | CP-RNF02-02 | No funcional, sistema | `ruff check` y `ruff format --check` sobre `app` | Fallido | 151 hallazgos de lint y 34 archivos requieren formato; sin ID formal | Josué Calderón |
| RNF-02 (3) | Mantenibilidad (analizabilidad, modificabilidad) | CP-RNF02-03 | No funcional, sistema | Inspección estática de routers, servicios, repositorios y modelos | Bloqueado | RR-B05: criterio de separación sin definición observable | Josué Calderón |
| RNF-02 (4) | Mantenibilidad (capacidad de ser probado) | CP-RNF02-04 | No funcional, sistema | `python -m pytest` sin sobrescribir configuración | Fallido | DEF-B03: dos errores de colección por `DeprecationWarning` de AnyIO; con filtro, dos pruebas fallan durante ejecución | Josué Calderón |
