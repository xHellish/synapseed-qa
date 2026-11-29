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
