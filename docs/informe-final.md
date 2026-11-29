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

### Persona C: recomendación, fiabilidad y protección de quien aplica

Kevin Alanis. Ambiente QA local en `127.0.0.1`, LLM falso y datos sintéticos. Cuentas técnicas de prefijo 3. Las sesiones humanas usan P1 `311000001`, P2 `311000002` y P3 `311000003`. No se modificó el submódulo. k6, ZAP, WCAG y la inspección formal siguen como los entregaron Ben Farz y Josué Calderón. La fecha definitiva de las sesiones es el 27 de noviembre de 2026.

#### Veredictos

| Requerimiento | Veredicto | Qué se observó | Limitación | Evidencia |
|---------------|-----------|----------------|------------|-----------|
| RF-05 | Parcial | Una solicitud nueva devuelve ticket y tres productos, el pipeline muestra cuatro etapas y la interfaz E2E muestra dosis y plazo. Las tres personas completaron UAT-01. Una humedad no catalogada se acepta como 60 | LLM falso. Las capturas de UAT-01 no muestran dosis, precio ni plazo, y el nombre visible del producto trae otro cultivo. P1 y P3 necesitaron ayuda con la finca y los campos | `docs/casos-prueba/casos-C.md`, `docs/uat.md`, `reports/pytest/recomendacion.txt` |
| RF-06 | Parcial | La API devuelve contacto e historial propio. El E2E ve el `mailto` y no lo envía. Las tres personas tienen «cumple» en UAT-02. Nadie reabrió una recomendación desde el menú | UAT-02 no acredita que la persona activara el enlace: P2 solo llega al botón «Ver proveedores»; P1 y P3 llegan a la vista de contacto. El `mailto` de CP-RF06-03 es evidencia técnica, no de la sesión | `reports/e2e/recomendacion.txt`, `docs/registro-sesion-c.md` |
| RNF-03 | Parcial | Las solicitudes nuevas de la muestra terminan en 60 s, también después de un fallo inducido. Un corte de Redis de 15 s deja la fila `pending` y, al reanudar, pasa a `completed` | Reenviar un ticket ya `completed` lo vuelve a poner en `processing` (DEF-C01). El corte de 15 s no prueba una fila pendiente indefinida | `reports/pytest/recomendacion.txt`, `reports/pytest/recomendacion-encolado.txt` |
| RNF-05 | Parcial | La regla descarta el producto prohibido del fixture, la API no devuelve el prohibido ni el cancelado, y el orden de los fixtures favorece el cultivo y el problema del caso | La pertinencia de productos reales, incluido el hallazgo 22, no se evaluó | `reports/pytest/recomendacion-unit.txt`, `reports/pytest/recomendacion.txt` |

#### Resultados de prueba

Las unitarias y la integración no se suman: son archivos distintos. El encolado es la misma prueba `test_cp_rnf03_02` descrita en `reports/pytest/recomendacion-encolado.txt` y contada una vez dentro de las 11 aprobadas. No se vuelve a contar la primera corrida de integración, anterior al xfail.

| Frente | Aprobadas | Fallidas | XFAIL | Omitidas | Bloqueadas | Evidencia |
|--------|-----------|----------|-------|----------|------------|-----------|
| Unitarias | 5 | 0 | 1 (DEF-C02) | 0 | 0 | `reports/pytest/recomendacion-unit.txt` |
| Integración, incluido el encolado | 11 | 0 | 2 (DEF-C01 y DEF-C02) | 0 | 0 | `reports/pytest/recomendacion.txt` |
| E2E | 2 (CP-RF05-06 y CP-RF06-03) | 1 (CP-RF06-04, DEF-C03) | 0 | 0 | 0 | `reports/e2e/recomendacion.txt` |
| API Postman | 6 solicitudes, 6 aserciones | 0 | 0 | 0 | 0 | `reports/postman/recomendacion.txt`. Salida 0. Cuenta sintética distinta de las de sesión |
| Cobertura de unitarias de C | 5 | 0 | 1 (DEF-C02) | 0 | 0 | 458/574 (80%) en los archivos filtrados. `reports/coverage/recomendacion-unit.txt` |
| Sesiones humanas | 6 tareas completadas | 0 | 0 | 0 | 3 bloqueos en UAT-03 | `docs/usabilidad.md` |

#### Defectos

No se abre un defecto nuevo para las sesiones.

| ID | Caso | Qué falla | Evidencia |
|----|------|-----------|-----------|
| DEF-C01 | CP-RNF03-06 | Reenviar una recomendación `completed` la deja en `processing` | XFAIL en `reports/pytest/recomendacion.txt` |
| DEF-C02 | CP-RF05-04 | `llovizna no catalogada` se guarda como 60 y la API responde 202. Es el hallazgo 16, no DEF-A09 | XFAIL unitario e integración |
| DEF-C03 | CP-RF06-04 y UAT-03 | El menú no tiene historial. La API sí lista y abre el detalle (CP-RF06-02). P1, P2 y P3 recorrieron la interfaz y no abrieron una recomendación anterior | `reports/e2e/recomendacion.txt` y las capturas `p1-uat-03.png`, `p1-uat-03-2.png`, `p1-uat-03-3.png`, `p2-uat-03.png`, `p3-uat-03.png` |

#### M-FI-01

Fórmula: X = A / B. A = solicitudes nuevas de la muestra que llegan a `completed` o `failed` en 60 s. B = solicitudes nuevas de la muestra. Un `failed` sin `error_message` entra en B y no en A.

En la corrida del 2026-11-29, A = B y X = 1. Aceptación total de esta ficha. El alcance son las solicitudes nuevas de CP-RF05-01, CP-RNF03-03, CP-RNF03-04, CP-RNF03-05 y CP-RNF03-02, con cuentas de prefijo 3. Los dos fallos inducidos del LLM quedaron en `failed` con mensaje. A los 15 s del corte de Redis la fila seguía `pending` y sin mensaje; después de reanudar Redis quedó `completed`, así que esa solicitud sí entra en A.

DEF-C01 no baja X. La ficha pregunta si una solicitud nueva termina. CP-RNF03-06 reenvía un ticket que ya estaba `completed`. Puede cumplirse la terminación de lo nuevo y fallar la idempotencia del reenvío.

#### M-AF-01

Fórmula: X = A / B. A = requerimientos con al menos un caso aprobado. B = requerimientos con casos ejecutados. No mide el porcentaje de funcionalidad correcta.

Medición parcial previa de A y B, 2026-11-29: A = 6, B = 7, X = 0.86. RNF-02 no tiene caso aprobado. Esa medición se conserva.

Consolidado, misma fórmula, al sumar RF-05, RF-06, RNF-03 y RNF-05: A = 10, B = 11, X = 10/11 = 0.91. Sigue parcial porque RNF-02 no tiene caso aprobado. Cada requerimiento de C conserva al menos un caso aprobado aunque DEF-C01, DEF-C02 o DEF-C03 estén abiertos. UAT-03 no cambia el numerador.

#### Sesiones, conclusiones y pendientes

En UAT-01 las tres personas completaron la tarea: P2 sin ayuda y P1 y P3 con ayuda por las dudas de finca y de campos. En UAT-02 las tres están en éxito sin ayuda y el observador marcó 3 de 3 «cumple»; la captura de P2 llega al botón de proveedores y las de P1 y P3 a la vista de contacto, sin mostrar el correo abierto. En UAT-03 hubo 0 de 3 accesos al historial. La tasa definida antes de las sesiones es 6/9, igual que las tareas completadas. El éxito autónomo es 4/9. El detalle está en `docs/usabilidad.md`.

Recomendaciones, solo con esta evidencia:

1. Agregar en el menú un camino al historial propio. Cierra DEF-C03, el E2E CP-RF06-04 y UAT-03.
2. No volver a procesar un ticket que ya está `completed`. Cierra DEF-C01 sin tocar M-FI-01.
3. Rechazar con 422 una humedad que no esté en el catálogo ni sea numérica. Cierra DEF-C02.
4. Dejar explícito en el formulario que la finca no es obligatoria y cuáles campos pueden quedar vacíos. Sale de las ayudas anotadas en UAT-01.

Postman quedó en 6/6 aserciones y la cobertura de estas unitarias en 458/574. El 41% del árbol completo `/app/app` de esa misma corrida no es esta cifra: incluye módulos que las seis pruebas solo importan. Tampoco sustituye el 52.73% de backend de RNF-02.

Pendiente real de las capturas: los once PNG de `reports/manual/persona-c/` conservan el tamaño con el que se extrajeron, así que la barra de marcadores del navegador sigue visible. Hay que recortarla antes de compartir el commit. DEF-C01, DEF-C02 y DEF-C03 siguen abiertos. El PDF lo regenera Josué desde el repo.

## Métricas y su interpretación

## Evaluación de deuda técnica

## Análisis de riesgos

## Análisis de resultados

## Conclusiones y recomendaciones

## Anexos y evidencia
