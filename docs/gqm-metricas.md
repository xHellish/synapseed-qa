# GQM y fichas de métricas (ISO/IEC 25023)

Responsable: Persona B, con aportes de A y C para sus características. Mínimo una ficha por característica seleccionada.

Plantilla de objetivo (Basili): Analizar `<objeto>` con el propósito de `<propósito>` con respecto a `<enfoque de calidad>` desde el punto de vista de `<rol>` en el contexto de `<contexto>`. Cada objetivo lleva de dos a cuatro preguntas.

## Adecuación funcional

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

**Resultado medido (2026-11-29), parcial, solo A y B:** 6 de 7 requerimientos de Ben Farz y Josué Calderón tienen al menos un caso aprobado (RF-01, RF-02, RF-03, RF-04, RNF-01 y RNF-04); RNF-02 no tiene ninguno (DEF-B03, B16, B17 y B18). X = 0.86. Ese cálculo se conserva.

**Aporte de Kevin Alanis, misma fórmula, 2026-11-29:** RF-05, RF-06, RNF-03 y RNF-05 tienen al menos un caso aprobado. Sumados a los anteriores, A = 10 y B = 11. X = 10 / 11 = 0.91, **parcial**: sigue sin caso aprobado RNF-02, así que no es aceptación total. Los cuatro requerimientos de C sí tienen caso aprobado. DEF-C01, DEF-C02 y DEF-C03 no sacan a su requerimiento del numerador, porque cada uno conserva otro caso aprobado. UAT-03 queda en Fallido sobre el mismo DEF-C03 y no cambia A ni B. X no es la proporción de funcionalidad correcta: es la proporción de requerimientos con al menos un caso aprobado.

## Mantenibilidad

**Objetivo:** Analizar el código de SynapSeed con el propósito de evaluar y priorizar la deuda técnica estimada con respecto a la mantenibilidad, desde el punto de vista del equipo de QA y de mantenimiento, en el contexto de esta auditoría y usando la versión fijada del submódulo.

**Preguntas:**

1. ¿Qué proporción del esfuerzo estimado de desarrollo representa la deuda técnica detectada por SonarQube?
2. ¿Qué esfuerzo absoluto estima SonarQube para corregir esa deuda y qué prioridad de pago se debe asignar según los umbrales?

**Ficha M-MA-01**

| Campo | Valor |
|-------|-------|
| Característica de ISO/IEC 25010:2023 que mide | Mantenibilidad |
| Objetivo de la métrica (pregunta GQM que responde) | Responder la pregunta 1: cuantificar qué proporción del esfuerzo estimado de desarrollo representa la deuda técnica detectada |
| Fórmula | Razón de deuda técnica (%) = deuda técnica estimada / esfuerzo de desarrollo estimado × 100. Se registra la razón calculada por SonarQube y su estimación absoluta de deuda |
| Unidad de medida y escala | Porcentaje, escala de razón desde 0% en adelante; un valor menor indica menor proporción de deuda. El esfuerzo absoluto complementario se registra en horas y minutos |
| Herramienta de medición | SonarQube Community con el analizador SonarScanner CLI, ejecutados con Docker y la configuración versionada del proyecto |
| Método de recolección | Analizar el submódulo fijado con `sonar-project.properties`; después de que SonarQube procese el análisis, registrar la razón, la calificación de mantenibilidad y el esfuerzo estimado del panel. Guardar la salida del scanner y capturas del panel en `reports/sonar/` |
| Frecuencia de medición | Una medición de línea base para la auditoría y una nueva medición por versión candidata o después de cambios de mantenibilidad, manteniendo el mismo alcance y configuración para comparar resultados |
| Justificación de por qué esta métrica y no otra | La razón normaliza la deuda estimada respecto del tamaño/esfuerzo estimado del sistema, por lo que es más comparable que contar code smells. El esfuerzo absoluto ayuda a priorizar el pago. Es una estimación automatizada, no tiempo real de corrección; no sustituye las mediciones de cobertura, Ruff ni la inspección de capas de RNF-02 |
| Umbral de aceptación total | ≤ 5% (calificación A de mantenibilidad de SonarQube) |
| Umbral de aceptación parcial | > 5% y ≤ 20% (calificaciones B o C); registrar y priorizar un plan de pago |
| Umbral de rechazo | > 20% (calificaciones D o E); requiere un plan de reducción antes de aceptar esta métrica |
| Decisión que cambia según el resultado | Aceptar este indicador si es ≤ 5%; si supera 5%, priorizar deuda según esfuerzo e impacto y repetir la medición. Los rangos siguen la escala de mantenibilidad de SonarQube y son criterios operativos del proyecto, no umbrales de ISO/IEC 25010. Línea base del 2026-11-29: 0.2% (A), con 3 h 52 min estimadas, por lo que este indicador cumple. Esto no implica que RNF-02 completo cumpla: sus criterios de cobertura, Ruff, separación en capas y ejecución de la suite se evalúan por separado |

## Seguridad

Responsable: Ben Farz (Persona A).

**Objetivo:** Analizar la autenticación y el control de acceso de SynapSeed (API y frontend) con el propósito de evaluarlos con respecto a la confidencialidad, autenticidad, integridad y resistencia desde el punto de vista de la persona agricultora dueña de su cuenta en el contexto del ambiente QA local con datos sintéticos.

**Preguntas:**

1. ¿Puede una persona acceder a la cuenta o a los datos de otra, o actuar en su nombre? (SEC-01, SEC-02, SEC-03, SEC-07; M-SE-01)
2. ¿Resiste el login los ataques automatizados de adivinación y de enumeración de cuentas? (SEC-06, SEC-09; M-SE-01)
3. ¿Expone el sistema detalles internos o una configuración insegura? (SEC-04, SEC-05, SEC-08; M-SE-01)
4. ¿Cuántos defectos de seguridad quedan abiertos y de qué severidad? (M-SE-02)

**Ficha M-SE-01**

| Campo | Valor |
|-------|-------|
| Característica de ISO/IEC 25010:2023 que mide | Seguridad (confidencialidad, autenticidad, integridad, resistencia) |
| Objetivo de la métrica (pregunta GQM que responde) | Preguntas 1, 2 y 3: qué proporción de los controles de seguridad verificados funciona como exige RNF-01 |
| Fórmula | X = A / B, donde A = verificaciones de seguridad (SEC-nn) aprobadas sin defecto y B = verificaciones ejecutadas. Una verificación que pasa con defecto cuenta como no aprobada |
| Unidad de medida y escala | Proporción de 0 a 1, escala de razón |
| Herramienta de medición | pytest (`tests/auth-seguridad/security/`), scripts de verificación (`forge_token_check.py`, `login_timing_check.py`) y OWASP ZAP en modo pasivo |
| Método de recolección | Se corre cada verificación contra el ambiente QA local y se registra su resultado en `tests/auth-seguridad/security/verificaciones.md`; A y B se cuentan de esa tabla |
| Frecuencia de medición | En cada corrida de regresión de seguridad, y siempre antes de una liberación o después de corregir un defecto de seguridad |
| Justificación de por qué esta métrica y no otra | Cada verificación es un control concreto de RNF-01 atado a una categoría del OWASP Top 10, así que la proporción dice cuánto del requerimiento se cumple. Contar vulnerabilidades de un escáner no sirve aquí: los defectos graves (DEF-A01, DEF-A13) son de lógica y ningún escáner pasivo los ve |
| Umbral de aceptación total | X = 1: todas las verificaciones aprobadas |
| Umbral de aceptación parcial | X de 0.67 o más, y ninguna verificación fallida de autenticación o control de acceso (OWASP A01 o A07) |
| Umbral de rechazo | X menor que 0.67, o cualquier verificación fallida de autenticación o control de acceso |
| Decisión que cambia según el resultado | Total: Seguridad no impide liberar. Parcial: liberar con condiciones, con las fallas documentadas y plan de corrección. Rechazo: no liberar hasta corregir y repetir las verificaciones fallidas |

**Resultado medido (2026-11-27):** X = 0 / 9 = 0. Siete verificaciones fallan (SEC-04 y SEC-08 en parte) y dos pasan con defecto (SEC-02 y SEC-03). Fallan controles de autenticación (SEC-01, SEC-06, SEC-07, SEC-09). **Rechazo.**

**Ficha M-SE-02**

| Campo | Valor |
|-------|-------|
| Característica de ISO/IEC 25010:2023 que mide | Seguridad |
| Objetivo de la métrica (pregunta GQM que responde) | Pregunta 4: cuántos defectos de seguridad quedan abiertos y qué tan graves son |
| Fórmula | N(s) = cantidad de defectos abiertos cuya característica principal es Seguridad, para cada severidad s (Crítica, Alta, Media, Baja) |
| Unidad de medida y escala | Conteo de defectos por severidad, escala absoluta |
| Herramienta de medición | Registro de defectos (`docs/defectos.md`) |
| Método de recolección | Se filtran los defectos con estado Abierto y característica principal Seguridad, y se cuentan por severidad |
| Frecuencia de medición | Al cierre de cada ciclo de pruebas y antes de cada decisión de liberación |
| Justificación de por qué esta métrica y no otra | El criterio de liberación del plan se expresa en defectos abiertos por severidad, así que esta métrica alimenta la decisión directamente. Es el ejemplo de métrica que da el enunciado para Seguridad (hallazgos por severidad) |
| Umbral de aceptación total | 0 Críticos y 0 Altos abiertos |
| Umbral de aceptación parcial | 0 Críticos; los Altos abiertos tienen contorno documentado y plan de corrección |
| Umbral de rechazo | 1 o más Críticos abiertos |
| Decisión que cambia según el resultado | Igual que los criterios de liberación del plan: total, liberar; parcial, liberar con condiciones; rechazo, no liberar |

**Resultado medido (2026-11-27):** 10 defectos de seguridad abiertos: 1 Crítico (DEF-A01), 3 Altos (DEF-A02, DEF-A03, DEF-A13), 4 Medios (DEF-A08, DEF-A10, DEF-A15, DEF-A17) y 2 Bajos (DEF-A11, DEF-A16). **Rechazo.**

Nota: los umbrales de M-SE-02 son los criterios de liberación del plan. Los de M-SE-01 se fijaron el 2026-11-28 al completar esta ficha, después de ejecutar; por eso no cambian ningún veredicto: el rechazo de Seguridad ya sale de M-SE-02.

## Fiabilidad

Responsable de la medición: Kevin Alanis (Persona C). Los umbrales de esta ficha quedan fijados para la corrida y no se mueven al ver el número.

**Objetivo:** Analizar las solicitudes de recomendación de SynapSeed con el propósito de evaluar si terminan y si un fallo inducido queda registrado, con respecto a la fiabilidad, desde el punto de vista de la persona agricultora que espera una respuesta, en el ambiente QA local con LLM falso y datos sintéticos.

**Preguntas:**

1. De las solicitudes de la muestra, ¿qué proporción llega a `completed` o `failed` en 60 segundos? (M-FI-01)
2. Cuando el fallo lo provoca el LLM falso, ¿la fila queda en `failed` con un mensaje persistido, distinto del marcador que provocó el error? (M-FI-01)

La idempotencia de un ticket ya completado se registra aparte, en CP-RNF03-06, porque no es la misma pregunta.

**Ficha M-FI-01**

| Campo | Valor |
|-------|-------|
| Característica de ISO/IEC 25010:2023 que mide | Fiabilidad (ausencia de fallos, tolerancia a fallos, recuperabilidad) |
| Objetivo de la métrica (pregunta GQM que responde) | Preguntas 1 y 2 |
| Fórmula | X = A / B. A = solicitudes de la muestra que llegan a `completed` o `failed` en 60 s. B = solicitudes nuevas de la muestra. Una solicitud cuyo pipeline falla y no guarda `error_message` cuenta en B y no en A |
| Unidad de medida y escala | Proporción de 0 a 1, escala de razón. Población: solicitudes sintéticas de esta corrida, con cuentas de prefijo 3, en el QA local |
| Herramienta de medición | pytest contra `http://127.0.0.1:8000/api/v1` y lectura de Postgres en `127.0.0.1:5433` |
| Método de recolección | CP-RF05-01, CP-RNF03-03, CP-RNF03-04, CP-RNF03-05 y CP-RNF03-02. El marcador `QA_FORCE_LLM_ERROR` o `QA_FORCE_INVALID_JSON` es el fallo provocado. Que la fila no llegue a un estado terminal, o que un `failed` no tenga mensaje, es falla del sistema al manejarlo |
| Frecuencia de medición | En cada corrida de fiabilidad y antes de la decisión de liberación |
| Justificación de por qué esta métrica y no otra | El plan ya pide el porcentaje que termina en un estado final y el tiempo hasta `failed`. Sesenta segundos cubren el LLM falso, que responde en segundos, y dejan margen sin esperar una corrida infinita. Un corte de 15 s solo acredita ese tiempo |
| Umbral de aceptación total | X = 1, y todo `failed` inducido tiene `error_message` |
| Umbral de aceptación parcial | X de 0.8 o más, con el faltante explicado y sin una solicitud nueva todavía en `pending` o `processing` a los 60 s |
| Umbral de rechazo | X menor que 0.8, o alguna solicitud nueva sigue sin estado terminal a los 60 s |
| Decisión que cambia según el resultado | Total: la fiabilidad de terminación no impide liberar. Parcial: liberar con condiciones y el caso documentado. Rechazo: no liberar hasta corregir el cierre del pipeline. DEF-C01 se decide por el criterio de idempotencia, no por esta proporción |

**Resultado medido (2026-11-29):** las solicitudes nuevas de la muestra terminaron dentro de 60 s. Los dos fallos inducidos del LLM quedaron en `failed` con mensaje persistido. En el corte de Redis, a los 15 s la fila seguía `pending` y sin mensaje; al reanudar Redis pasó a `completed`. X = 1. **Aceptación total de esta ficha.** Eso no absuelve DEF-C01: reenviar un ticket ya `completed` lo volvió a poner en `processing`.

## Eficiencia de desempeño

Responsable: Ben Farz (Persona A).

**Objetivo:** Analizar el backend y el pipeline de recomendaciones de SynapSeed con el propósito de evaluarlos con respecto al comportamiento temporal y la capacidad desde el punto de vista de la persona agricultora que espera una respuesta en el contexto de un piloto regional (decenas de sesiones a la vez) sobre el ambiente QA local con un LLM falso.

**Preguntas:**

1. ¿Entrega el sistema una recomendación dentro de los 50 s documentados cuando varias personas la piden a la vez? (M-ED-01)
2. ¿A partir de qué cantidad de personas simultáneas deja de cumplirse ese tiempo? (M-ED-01, por escalón)
3. ¿Responden las operaciones interactivas (perfil, catálogos, zonas) de forma inmediata con 20 sesiones simultáneas? (M-ED-02)

**Ficha M-ED-01**

| Campo | Valor |
|-------|-------|
| Característica de ISO/IEC 25010:2023 que mide | Eficiencia de desempeño (comportamiento temporal, capacidad) |
| Objetivo de la métrica (pregunta GQM que responde) | Preguntas 1 y 2: el tiempo de entrega de una recomendación al aumentar la cantidad de personas |
| Fórmula | T(N) = percentil 95 del tiempo desde `POST /recommendations/request` hasta que la recomendación llega a un estado final, con N usuarios virtuales simultáneos (N = 2, 5 y 10) |
| Unidad de medida y escala | Segundos, escala de razón |
| Herramienta de medición | k6 1.0 (`tests/auth-seguridad/performance/recommendation_load.js`), métrica `recommendation_total_ms{load:N}` |
| Método de recolección | Escenario PERF-02 por escalones de 1 min con el LLM falso a 0 ms y a 3000 ms por llamada; k6 reporta el p95 por escalón en `reports/k6/`. La corrida de referencia es la de 3000 ms, la más cercana a un proveedor real |
| Frecuencia de medición | Antes de cada liberación y después de cualquier cambio en el worker, la cola o el pipeline |
| Justificación de por qué esta métrica y no otra | El tiempo de entrega es lo que la persona espera y lo único que la documentación fija (MVP: 10 a 50 s). El p95 descarta los casos raros sin esconder la cola de espera, y medirlo por escalón muestra dónde se degrada. Es el ejemplo de métrica que da el enunciado (p95 con N personas concurrentes) |
| Umbral de aceptación total | T(N) de 50 s o menos con 2, 5 y 10 usuarios |
| Umbral de aceptación parcial | T(N) de 50 s o menos con 2 y 5 usuarios, pero más de 50 s con 10 |
| Umbral de rechazo | T(N) mayor que 50 s con 5 usuarios o menos |
| Decisión que cambia según el resultado | Total: el desempeño del pipeline no impide liberar. Parcial: liberar con condiciones, limitando el piloto a 5 sesiones simultáneas y planificando más workers. Rechazo: no liberar hasta rediseñar la cola |

**Resultado medido (2026-11-27):** con el LLM a 3000 ms, T(2) = 19.4 s, T(5) = 49.0 s y T(10) = 93 s. Con el LLM a 0 ms, 2.2, 3.4 y 5.1 s. **Parcial**: cumple con 5 personas, al límite, y con 10 casi duplica el umbral porque el worker procesa una recomendación a la vez (DEF-A07). Con el LLM real, que tardó 103 s con una sola persona, no se cumpliría ni sin carga.

**Ficha M-ED-02**

| Campo | Valor |
|-------|-------|
| Característica de ISO/IEC 25010:2023 que mide | Eficiencia de desempeño (comportamiento temporal) |
| Objetivo de la métrica (pregunta GQM que responde) | Pregunta 3: si las lecturas interactivas siguen siendo inmediatas con varias sesiones a la vez |
| Fórmula | L = percentil 95 del tiempo de respuesta de las lecturas autenticadas (`/users/me`, catálogo de cultivos y `/zones`) con 20 usuarios virtuales simultáneos |
| Unidad de medida y escala | Milisegundos, escala de razón |
| Herramienta de medición | k6 1.0 (`tests/auth-seguridad/performance/auth_read_load.js`) |
| Método de recolección | Escenario PERF-01: rampa de 30 s hasta 20 usuarios, 1 min sostenido; cada iteración hace login y tres lecturas con 1 s de pausa. k6 reporta el p95 de las lecturas en `reports/k6/perf-01.txt` |
| Frecuencia de medición | Antes de cada liberación y después de cambios en la autenticación o en el servidor de aplicaciones |
| Justificación de por qué esta métrica y no otra | Las lecturas son lo que la persona hace todo el tiempo en la interfaz, y deben sentirse inmediatas. Se mide con login concurrente porque es la carga real de un piloto: varias personas entrando a la vez. El login se mide aparte en PERF-01 con más margen, porque bcrypt es lento a propósito |
| Umbral de aceptación total | L menor que 500 ms |
| Umbral de aceptación parcial | L de 500 a 1000 ms |
| Umbral de rechazo | L mayor que 1000 ms |
| Decisión que cambia según el resultado | Total: no impide liberar. Parcial: liberar con condiciones y plan de optimización. Rechazo: no liberar hasta corregir la causa y repetir PERF-01 |

**Resultado medido (2026-11-26):** L = 2060 ms (mediana 318 ms); sin carga, una lectura tarda unos 5 ms. **Rechazo.** La causa se aisló con un experimento: el catálogo pasa de 10.4 ms a 2403 ms durante 10 logins simultáneos porque bcrypt bloquea el event loop (DEF-A06).

Nota: el umbral total de las dos fichas es el declarado en el plan el 2026-11-26, antes de la primera corrida de k6. Los niveles parcial y de rechazo se agregaron el 2026-11-28 al completar las fichas; no cambian el veredicto del plan, que ya marcaba ambos escenarios como no cumplidos.
