# GQM y fichas de métricas (ISO/IEC 25023)

Responsable: Persona B, con aportes de A y C para sus características. Mínimo una ficha por característica seleccionada.

Plantilla de objetivo (Basili): Analizar `<objeto>` con el propósito de `<propósito>` con respecto a `<enfoque de calidad>` desde el punto de vista de `<rol>` en el contexto de `<contexto>`. Cada objetivo lleva de dos a cuatro preguntas.

## Adecuación funcional

**Objetivo:**

**Preguntas:**

1.
2.

**Ficha M-AF-01**

| Campo | Valor |
|-------|-------|
| Característica de ISO/IEC 25010:2023 que mide | Adecuación funcional |
| Objetivo de la métrica (pregunta GQM que responde) | |
| Fórmula | |
| Unidad de medida y escala | |
| Herramienta de medición | |
| Método de recolección | |
| Frecuencia de medición | |
| Justificación de por qué esta métrica y no otra | |
| Umbral de aceptación total | |
| Umbral de aceptación parcial | |
| Umbral de rechazo | |
| Decisión que cambia según el resultado | |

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

**Objetivo:**

**Preguntas:**

1.
2.

**Ficha M-SE-01**

| Campo | Valor |
|-------|-------|
| Característica de ISO/IEC 25010:2023 que mide | Seguridad |
| Objetivo de la métrica (pregunta GQM que responde) | |
| Fórmula | |
| Unidad de medida y escala | |
| Herramienta de medición | |
| Método de recolección | |
| Frecuencia de medición | |
| Justificación de por qué esta métrica y no otra | |
| Umbral de aceptación total | |
| Umbral de aceptación parcial | |
| Umbral de rechazo | |
| Decisión que cambia según el resultado | |

## Fiabilidad

**Objetivo:**

**Preguntas:**

1.
2.

**Ficha M-FI-01**

| Campo | Valor |
|-------|-------|
| Característica de ISO/IEC 25010:2023 que mide | Fiabilidad |
| Objetivo de la métrica (pregunta GQM que responde) | |
| Fórmula | |
| Unidad de medida y escala | |
| Herramienta de medición | |
| Método de recolección | |
| Frecuencia de medición | |
| Justificación de por qué esta métrica y no otra | |
| Umbral de aceptación total | |
| Umbral de aceptación parcial | |
| Umbral de rechazo | |
| Decisión que cambia según el resultado | |

## Quinta característica

**Objetivo:**

**Preguntas:**

1.
2.

**Ficha M-XX-01**

| Campo | Valor |
|-------|-------|
| Característica de ISO/IEC 25010:2023 que mide | Quinta característica |
| Objetivo de la métrica (pregunta GQM que responde) | |
| Fórmula | |
| Unidad de medida y escala | |
| Herramienta de medición | |
| Método de recolección | |
| Frecuencia de medición | |
| Justificación de por qué esta métrica y no otra | |
| Umbral de aceptación total | |
| Umbral de aceptación parcial | |
| Umbral de rechazo | |
| Decisión que cambia según el resultado | |
