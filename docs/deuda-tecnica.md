# Mantenibilidad y deuda técnica

Responsable: Persona B.

## Alcance y evidencia

SonarQube analizó el código configurado en `sonar-project.properties`: `synapseed/src/backend/app` y `synapseed/src/frontend/src`. La corrida se realizó el 29 de noviembre de 2026 con SonarQube Community 9.9.8 y SonarScanner CLI 8.5.0. El análisis se publicó con éxito y el Quality Gate indicó `Passed`.

Evidencia: [salida del scanner](../reports/sonar/scanner.txt), [resumen general](../reports/sonar/OverviewSonarSynapseed.png), [métricas de mantenibilidad](../reports/sonar/MeasuresSonarSynapseed.png), [ejemplos de hallazgos](../reports/sonar/IssuesSonarSynapseed.png), [Ruff check](../reports/ruff/persona-b-ruff-check.txt) y [Ruff format check](../reports/ruff/persona-b-ruff-format-check.txt).

## Resultados de las herramientas

| Indicador | Valor | Herramienta |
|-----------|-------|-------------|
| Deuda técnica estimada | 3 h 52 min | SonarQube |
| Razón de deuda técnica | 0.2 % | SonarQube |
| Code smells | 20 | SonarQube |
| Duplicación | 0.0 %; 0 bloques duplicados | SonarQube |
| Complejidad ciclomática | 590 | SonarQube |
| Complejidad cognitiva | 549 | SonarQube |
| Hallazgos de lint | 151; 34 archivos requieren formato y 33 ya están formateados | Ruff |
| Dependencias obsoletas o sin fijar | No medido en esta revisión | No ejecutado |
| Bugs / vulnerabilidades | 1 bug / 0 vulnerabilidades | SonarQube |
| Security Hotspots | 1, con 0 % revisado | SonarQube |
| Quality Gate | Passed | SonarQube |

## Interpretación

La calificación de mantenibilidad de SonarQube es A y la razón de deuda es 0.2 %. Aun así, el análisis identificó 20 code smells, complejidad ciclomática agregada de 590 y complejidad cognitiva agregada de 549. En los hallazgos visibles hay funciones con complejidad cognitiva de 19 a 39, por encima del máximo de 15 indicado por esas reglas, y un literal repetido cinco veces. El esfuerzo individual que muestra SonarQube es una estimación automatizada, no una medición del tiempo real de corrección.

El Quality Gate aprobado solo indica que se cumplieron sus condiciones configuradas; no significa que el código esté libre de hallazgos. SonarQube también reportó un bug con calificación de fiabilidad C y un Security Hotspot todavía sin revisar. El hotspot no se considera una vulnerabilidad confirmada hasta que una persona lo evalúe.

La cobertura de SonarQube aparece como 0.0 % y sin pruebas unitarias importadas. No se configuró la importación de un reporte de cobertura en `sonar-project.properties`, por lo que este valor no representa la cobertura real de pytest. La corrida independiente de pytest del backend reportó 52.73 %; su evidencia está en [persona-b-rnf02-coverage-retry.txt](../reports/pytest/persona-b-rnf02-coverage-retry.txt). Son métricas con alcances distintos: SonarQube analiza backend y frontend, mientras ese reporte de pytest corresponde al backend.

Los resultados requieren cautela: el scanner informó que el analizador Python no tiene soporte explícito para 3.12 y usó 3.10; también registró errores al analizar TypeScript por opciones de `tsconfig` no reconocidas (`moduleResolution`, `allowImportingTsExtensions` y `noUncheckedSideEffectImports`). Además, faltó información de blame para varios archivos. Aunque el análisis fue publicado, estos límites pueden afectar especialmente el análisis TypeScript y las funciones basadas en historial.

## Propuesta priorizada de pago

Las acciones son recomendaciones para el equipo mantenedor de SynapSeed. No se modificó el submódulo auditado.

| Prioridad | Deuda | Esfuerzo estimado | Beneficio |
|-----------|-------|-------------------|-----------|
| Alta | Refactorizar primero las funciones con complejidad cognitiva más alta (39, 31, 22, 21 y 19) y validar su comportamiento con pruebas | SonarQube estima entre 9 y 29 min para los hallazgos visibles; confirmar el esfuerzo real con el equipo | Reduce complejidad, facilita pruebas y mejora la comprensión del flujo |
| Media | Reemplazar el literal repetido `no especificado` por una constante compartida, luego de verificar que conserve el significado en sus usos | SonarQube estima 10 min para el hallazgo visible; confirmar el esfuerzo real | Evita divergencias y concentra el cambio futuro en un solo lugar |
| Media | Revisar los 151 hallazgos de Ruff y priorizar correcciones por impacto; revisar formato por separado | Por estimar luego de clasificar los hallazgos | Reduce inconsistencias de estilo y facilita mantenimiento del backend |
| Baja | Completar una auditoría de dependencias y medirlas con una herramienta aprobada por el equipo | Por estimar; no se ejecutó en esta revisión | Identifica dependencias obsoletas o sin fijar sin confundirlas con hallazgos de código |

Antes de comparar nuevas mediciones de SonarQube, conviene resolver o documentar la compatibilidad del analizador TypeScript y configurar la importación de cobertura. Cualquier cambio de configuración o herramienta debe acordarse con el equipo; no forma parte de este análisis.
