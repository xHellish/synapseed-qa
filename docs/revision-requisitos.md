# Acta de revisión de requerimientos (ISO/IEC/IEEE 29148:2018)

Responsable: Persona B.

| Dato | Valor |
|------|-------|
| Fecha | 2026-11-28 |
| Participantes y rol | Persona B (Josué Calderón), revisor. La Spec no identifica otros participantes |
| Documentos revisados | `synapseed/Docs/Spec_validada.md`, secciones 2 a 7 y 10; `docs/requisitos.md`, RF-03, RF-04 y RNF-02; `docs/verificacion-inicial.md`, hallazgos 1, 15 y prueba de humo |

## Hallazgos

Característica 29148: ambigüedad, completitud, consistencia, trazabilidad, correctitud o verificabilidad.

| ID | Requerimiento | Característica 29148 | Hallazgo | Severidad |
|----|---------------|----------------------|----------|-----------|
| RR-B01 | RF-03 | Completitud, verificabilidad | La Spec enumera los campos de zona, pero no define para cada uno si es obligatorio, su tipo, límites, valores permitidos ni longitud. La indicación general de validar con Pydantic y Zod (sección 5) no permite derivar casos positivos, negativos ni de frontera reproducibles. | Alta |
| RR-B02 | RF-03 | Completitud, consistencia | La sección 4 indica que el listado contiene las zonas del usuario y que los endpoints requieren autenticación, pero no establece expresamente que la propiedad se derive de la identidad autenticada ni qué debe ocurrir al consultar, actualizar o eliminar una zona ajena. El hallazgo 15 registra que se aceptó `user_id` como campo extra en una creación, pero no determina si ese valor altera la propiedad. La protección de las operaciones por identificador queda sin criterio verificable. | Alta |
| RR-B03 | RF-04 | Completitud, verificabilidad | La sección 4 enumera seis rutas de catálogos, pero no define el esquema de respuesta, los valores esperados ni si una lista vacía es válida. Por eso, el criterio de `docs/requisitos.md` que exige listas no vacías no se puede comprobar solo con la Spec. | Media |
| RR-B04 | RF-04 | Consistencia, completitud, trazabilidad | La sección 7 requiere dropdowns para humedad, temperatura, calidad del agua y área afectada. La tabla de catálogos de la sección 4 no identifica una fuente de opciones para esos campos. Además, indica que los problemas son categorizados, pero no define categorías ni la estructura de esa clasificación. La prueba de humo en `docs/verificacion-inicial.md` informa ocho catálogos, mientras la Spec enumera seis; no detalla los ocho endpoints para conciliarlos. | Alta |
| RR-B05 | RNF-02 | Trazabilidad, verificabilidad | La sección 10 fija cobertura de al menos 80%, pero no indica alcance, métrica ni exclusiones. La separación por capas aparece como estructura de carpetas en la sección 2, sin criterio observable para determinar conformidad. Los criterios de Ruff y ejecución de la suite que constan en `docs/requisitos.md` tampoco se vinculan a una regla concreta de aceptación en la Spec. El hallazgo 1 de `docs/verificacion-inicial.md` aporta evidencia de que pytest no recolecta toda la suite sin cambiar la configuración de advertencias, caso pertinente al criterio RNF-02.4. | Media |

## Requerimientos reescritos

Las reescrituras explicitan el comportamiento observable solicitado. Los dominios de campos, valores de catálogos y códigos HTTP que no están definidos en la Spec quedan pendientes de decisión; no se presuponen en los resultados esperados de las pruebas.

| ID | Texto original | Texto reescrito |
|----|----------------|-----------------|
| RF-03 | El sistema permite CRUD de zonas/fincas con nombre, suelo, humedad, temperatura, calidad del agua y ubicación. | Una persona autenticada puede crear, listar, actualizar y eliminar sus zonas, con nombre, tipo de suelo, humedad, temperatura, calidad del agua y ubicación. La API determina la persona propietaria a partir de la identidad autenticada. Una petición no puede revelar ni modificar zonas de otra persona. Al crear o actualizar, la API valida los campos y rechaza campos ausentes, inválidos o no reconocidos sin guardar cambios. Al seleccionar una zona propia en el asistente, se precargan suelo, humedad, temperatura y calidad del agua, y se omite el paso de contexto ambiental; al seleccionar «Ninguna», se presenta ese paso. |
| RF-04 | El sistema ofrece catálogos del asistente y los usa como listas desplegables. | La API ofrece opciones para cultivos, etapas de cultivo, tipos de suelo, problemas, agroquímicos conocidos y rangos de presupuesto por litro. Cada catálogo entrega una lista con estructura y valores documentados; los problemas incluyen una categoría identificable. Los catálogos no dependen de datos particulares de la persona usuaria. El asistente presenta los campos como listas desplegables, no como texto libre. La Spec debe identificar la fuente de opciones de humedad, temperatura, calidad del agua y área afectada, así como definir si pertenecen a estos catálogos u otra fuente. |
| RNF-02 | El backend tiene cobertura mínima de 80%, cumple Ruff y mantiene capas separadas. | La cobertura de pruebas del backend es de al menos 80%, medida con un alcance y una métrica que deben quedar definidos en la configuración del proyecto. El backend cumple las reglas de análisis y formato de Ruff configuradas por el proyecto. La organización del backend mantiene responsabilidades distinguibles entre routers, servicios, repositorios y modelos, con un criterio de revisión que permita verificar esa separación. |
