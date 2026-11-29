# Informe final de auditoría de calidad - SynapSeed

Edita: Persona B. Cada quien escribe la parte de sus requerimientos y frentes.

## Portada

## Introducción

## Objetivos

## Descripción del sistema

## Alcance y justificación

## Metodología y modelo de calidad

## Plan de pruebas

## Herramientas utilizadas

## Casos de prueba

## Matriz de trazabilidad

## Gestión de defectos

## Resultados de ejecución

### Persona B: zonas, catálogos y mantenibilidad

La revisión de RF-03, RF-04 y RNF-02 quedó registrada en `docs/revision-requisitos.md` con cinco observaciones ISO/IEC/IEEE 29148:2018 y reescrituras verificables. La evidencia de ejecución funcional se obtuvo solo contra el ambiente QA local con base desechable, LLM falso y datos sintéticos.

| Frente | Resultado |
|--------|-----------|
| RF-03 y RF-04, pytest | 13 aprobadas y 5 XFAIL en `tests/zonas-catalogos`; los XFAIL corresponden a DEF-A08, DEF-B01 y DEF-B02 |
| RF-03, E2E | CP-RF03-09 aprobó en Playwright |
| Ruff, `app` backend | 151 hallazgos de lint; 133 son corregibles automáticamente |
| Ruff format, `app` backend | 34 archivos necesitan formato; 33 ya cumplen |
| RNF-02, cobertura backend | 52.73%, inferior al 80% requerido; con el filtro documentado, 20 pruebas pasan y 2 fallan |
| Suite del backend auditado | Sin sobrescribir filtros, la recolección falla en dos archivos por `DeprecationWarning` de AnyIO |
| Suite del frontend auditado | 3 de 4 pruebas pasan; una aserción espera "Excelente" y el mapper devuelve "Sí" |
| Postman CLI, RF-03/RF-04 | 9 solicitudes; 7 aserciones pasan y 2 fallan por DEF-B02 y DEF-B01 |

La evidencia está en `reports/pytest/zonas-catalogos.txt`, `reports/e2e/zonas-catalogos.txt`, `reports/postman/zonas-catalogos-cli.txt`, `reports/pytest/persona-b-rnf02-suite-retry.txt`, `reports/pytest/persona-b-rnf02-coverage-retry.txt`, `reports/ruff/persona-b-ruff-check.txt`, `reports/ruff/persona-b-ruff-format-check.txt`, `reports/pytest/persona-b-rnf02-backend-collection.txt` y `reports/pytest/persona-b-rnf02-frontend-tests.txt`. La colección se ejecutó desde el formato local exportado por Postman Desktop en `tests/zonas-catalogos/api/SynapSeed QA - Zonas y catalogos/`; los datos de ejecución no se enviaron a Postman.

Se registraron los defectos DEF-B01 a DEF-B12 en `docs/defectos.md`. Los campos extra y el tipo inválido en zonas se reportan como DEF-A08, sin duplicar el defecto de Persona A. No se corrigió el código del submódulo auditado.

La inspección formal del 2026-11-29 registró 6 hallazgos, 4 Mayores y 2 Menores (detalle en `docs/inspeccion-formal.md`), y se registraron DEF-B16 a DEF-B18.

## Métricas y su interpretación

## Evaluación de deuda técnica

## Análisis de riesgos

## Análisis de resultados

## Conclusiones y recomendaciones

## Anexos y evidencia
