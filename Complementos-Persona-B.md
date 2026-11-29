# Complementos de Persona B (Josué Calderón)

Contenido que completa la parte de Persona B en el informe: inspección formal, ficha M-AF-01, defectos DEF-B16 a DEF-B18 y filas de la matriz para la revisión WCAG. Preparado el 2026-11-29 sobre SynapSeed en el commit `ec14b12`. Antes de entregar, Josué y el equipo deben revisarlo y confirmarlo, y subirlo al repo en `docs/inspeccion-formal.md`, `docs/gqm-metricas.md`, `docs/defectos.md` y `docs/matriz-trazabilidad.md`.

## Inspección formal

### Datos de la inspección

| Dato | Valor |
|------|-------|
| Objeto | Backend de SynapSeed, capas `app/api/v1` (routers), `app/services`, `app/repositories`, `app/models` y `app/schemas` |
| Requerimiento | RNF-02, criterio 3 (separación en capas); define el criterio verificable que pedía el hallazgo RR-B05 de la revisión de requerimientos |
| Fecha | 2026-11-29 |
| Moderación | Josué Calderón (Persona B): planifica, conduce y decide la clasificación |
| Lectura | Ben Farz (Persona A): recorre el código siguiendo la lista de verificación |
| Registro | Kevin Alanis (Persona C): anota cada hallazgo con archivo y línea |
| Autoría | Equipo de desarrollo de SynapSeed; no participa, el código se inspecciona fijado en `ec14b12` |
| Proceso | Planificación (alcance y lista de verificación), revisión individual del código, consolidación de hallazgos con archivo y línea, y clasificación por severidad (Mayor o Menor) |

### Lista de verificación

| ID | Regla |
|----|-------|
| L1 | Los routers solo manejan HTTP y delegan la lógica de negocio en un servicio; no instancian repositorios ni ejecutan SQL |
| L2 | Las conversiones y el mapeo de datos de dominio no viven en los routers |
| L3 | Toda entrada se valida con un esquema de Pydantic declarado en `app/schemas` |
| L4 | Ninguna función supera la complejidad cognitiva permitida por el proyecto (15, regla de SonarQube) |
| L5 | Los imports van al inicio del módulo; un import dentro de una función indica acoplamiento circular |

### Hallazgos

| ID | Archivo y línea | Regla | Hallazgo | Severidad | Defecto |
|----|-----------------|-------|----------|-----------|---------|
| IF-01 | `app/services/` (solo `auth_service.py` y `llm_client.py`); `app/api/v1/zones.py:191, 217, 244, 283, 311`; `app/api/v1/catalogs.py:20, 77, 114, 159`; `app/api/v1/recommendations.py:34, 88, 119, 217, 291` | L1 | No existe capa de servicios para zonas, catálogos ni recomendaciones: los routers instancian los repositorios y contienen la lógica de negocio | Mayor | DEF-B18 |
| IF-02 | `app/api/v1/zones.py:16-182` (diccionarios en las líneas 16, 26 y 34, funciones de conversión de la 51 a la 155 y `clean_payload` en la 157) | L2 | El router de zonas contiene las tablas y funciones que convierten ubicación, humedad y temperatura entre texto y número | Mayor | DEF-B18 |
| IF-03 | `app/api/v1/zones.py:239` y `:277`; `app/schemas/` no tiene esquema de zona | L3 | `create_zone` y `update_zone` reciben `payload: dict` sin esquema, así que FastAPI no valida campos ni tipos; es la causa de DEF-A08 | Mayor | DEF-A08 |
| IF-04 | `app/api/v1/recommendations.py:114` (`detail`), `:212` (`providers`) y `:276` (`stream`) | L4 | Complejidad cognitiva de 31, 22 y 19 en funciones de router, por encima de 15; arman la tabla comparativa y el stream dentro del router | Mayor | DEF-B18 |
| IF-05 | `app/api/v1/catalogs.py:19, 76`; `app/api/v1/recommendations.py:68, 137, 281-283` | L5 | Imports dentro de funciones de router para repositorios, tareas y sesión; señal de dependencias circulares entre capas | Menor | DEF-B18 |
| IF-06 | `app/api/v1/health.py:23` | L1 | El health check ejecuta `SELECT 1` directamente desde el router | Menor | Sin defecto: aceptable en una comprobación de infraestructura |

### Resultado

6 hallazgos: 4 Mayores y 2 Menores. Lo que sí cumple: el flujo de autenticación delega en `auth_service.py`, y ni los repositorios ni los modelos importan routers o servicios, así que no hay dependencias invertidas. Con el criterio L1 a L5, la separación en capas de RNF-02 (criterio 3) no se cumple en zonas, catálogos y recomendaciones: CP-RNF02-03 pasa de Bloqueado a Fallido y se registra DEF-B18.

## Ficha M-AF-01

Responsable: Josué Calderón (Persona B), con datos de las tres áreas.

**Objetivo:** Analizar los requerimientos auditados de SynapSeed con el propósito de evaluar su cumplimiento con respecto a la completitud y corrección funcional desde el punto de vista de la persona agricultora en el contexto del ambiente QA local con datos sintéticos.

**Preguntas:**

1. ¿Qué proporción de los requerimientos auditados tiene al menos un caso de prueba aprobado?
2. ¿Qué requerimientos no tienen ningún caso aprobado y qué defectos lo explican?

**Ficha M-AF-01**

| Campo | Valor |
|-------|-------|
| Característica de ISO/IEC 25010:2023 que mide | Adecuación funcional (completitud y corrección funcional) |
| Objetivo de la métrica (pregunta GQM que responde) | Preguntas 1 y 2 |
| Fórmula | X = A / B, donde A = requerimientos con al menos un caso aprobado y B = requerimientos auditados con casos ejecutados |
| Unidad de medida y escala | Proporción de 0 a 1 (o porcentaje), escala de razón |
| Herramienta de medición | Matriz de trazabilidad (`docs/matriz-trazabilidad.md`) |
| Método de recolección | Por cada requerimiento se revisa la columna Resultado de sus filas en la matriz; cuenta si al menos una fila está Aprobada |
| Frecuencia de medición | Al cierre de cada ciclo de pruebas y antes de la decisión de liberación |
| Justificación de por qué esta métrica y no otra | Es la métrica que sugiere el enunciado para Adecuación funcional y sale directamente de la matriz, así que es verificable. Se complementa con los defectos por requerimiento, porque un caso aprobado no excluye defectos en el mismo requerimiento |
| Umbral de aceptación total | X = 1: todos los requerimientos tienen al menos un caso aprobado |
| Umbral de aceptación parcial | X de 0.8 o más, y ningún requerimiento funcional sin caso aprobado |
| Umbral de rechazo | X menor que 0.8, o algún requerimiento funcional sin caso aprobado (coincide con el criterio de No liberar del plan) |
| Decisión que cambia según el resultado | Total: Adecuación funcional no impide liberar. Parcial: liberar con condiciones, con los requerimientos sin caso aprobado documentados en defectos con plan de corrección. Rechazo: no liberar |

**Resultado medido (2026-11-29), parcial:** 6 de 7 requerimientos de Ben Farz y Josué Calderón tienen al menos un caso aprobado (RF-01, RF-02, RF-03, RF-04, RNF-01 y RNF-04); RNF-02 no tiene ninguno (DEF-B03, B16, B17 y B18). X = 0.86, **parcial**, porque los 4 requerimientos funcionales evaluados tienen caso aprobado. Falta sumar RF-05, RF-06, RNF-03 y RNF-05 (Kevin Alanis). Los umbrales se fijaron el 2026-11-29 al completar la ficha; el de rechazo coincide con el criterio de No liberar declarado antes en el plan.

## Defectos DEF-B16 a DEF-B18

| ID | Título | Severidad | Prioridad | Estado | Caso que lo encontró | Responsable |
|----|--------|-----------|-----------|--------|----------------------|-------------|
| DEF-B16 | La cobertura del backend es 52.73%, bajo el 80% que fija el proyecto | Media | Media | Abierto | CP-RNF02-01 | Josué Calderón |
| DEF-B17 | El backend no cumple las reglas de Ruff que configura el propio proyecto | Baja | Baja | Abierto | CP-RNF02-02 | Josué Calderón |
| DEF-B18 | Zonas, catálogos y recomendaciones no tienen capa de servicios: los routers contienen la lógica de negocio | Media | Media | Abierto | CP-RNF02-03 (inspección formal) | Josué Calderón |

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
| Evidencia | Inspección formal del 2026-11-29 (Anexo L); `reports/sonar/IssuesSonarSynapseed.png` |
| Estado | Abierto |
| Responsable | Josué Calderón |
| Caso de prueba que lo encontró | CP-RNF02-03 (inspección formal) |

## Filas de la matriz

Filas de la revisión WCAG, que hasta ahora no tenían requerimiento asociado en la matriz.

| Requerimiento | Característica 25010 | Caso de prueba | Tipo y nivel | Prueba automatizada | Resultado | Defecto | Responsable |
|---------------|----------------------|----------------|--------------|---------------------|-----------|---------|-------------|
| RF-03 (1); RF-04 (3) | Adecuación funcional (accesibilidad) | WCAG-B01 | Accesibilidad, sistema (revisión manual) | Revisión manual del árbol de accesibilidad: nombre de los combobox | Fallido | DEF-B13 | Josué Calderón |
| RF-03 (1); RF-04 (3) | Adecuación funcional (accesibilidad) | WCAG-B02 | Accesibilidad, sistema (revisión manual) | Cálculo de contraste de los botones principales | Fallido | DEF-B14 | Josué Calderón |
| RF-04 (3) | Adecuación funcional (accesibilidad) | WCAG-B03 | Accesibilidad, sistema (revisión manual) | Revisión manual del indicador de pasos del asistente | Fallido | DEF-B15 | Josué Calderón |
