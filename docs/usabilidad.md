# Prueba de usabilidad

Responsable: Kevin Alanis (Persona C). Una sesión con las mismas tres personas de UAT. Códigos de usabilidad: U1 = P1, U2 = P2, U3 = P3. Las tareas son las de `docs/uat.md`. La hoja de nueve filas está en `docs/registro-sesion-c.md`, con fecha registrada 27 de noviembre de 2026.

## Participantes

| Código | Perfil | Corresponde a |
|--------|--------|----------------|
| U1 | Persona de 27 años, estudiante universitaria de Administración de Empresas | P1 |
| U2 | Persona de 18 años, estudiante de colegio | P2 |
| U3 | Persona de 56 años, padre de familia | P3 |

## Tareas

| ID | Tarea | Criterio de éxito |
|----|-------|-------------------|
| UAT-01 | Conseguir una recomendación para tomate con plagas y comparar las tres opciones | Ve tres productos y puede distinguir dosis, precio o plazo de espera |
| UAT-02 | Encontrar cómo contactar a un proveedor de esa recomendación, sin enviar el mensaje | Ve el contacto y un enlace de correo hacia esa dirección |
| UAT-03 | Volver a abrir esa misma recomendación desde el menú, sin una dirección dictada | Abre el detalle de la recomendación anterior |

## Definiciones, declaradas antes de las sesiones

- Éxito sin ayuda: la persona cumple el criterio de la tarea sin preguntas ni pistas, dentro de 8 minutos.
- Éxito con ayuda: lo cumple después de una pista breve del observador. La pista se anota.
- Fallo: han pasado 8 minutos, o la persona abandona, sin cumplir el criterio, y el sistema sí ofrecía un camino.
- Bloqueo por el sistema: no hay camino, aparece un error que impide seguir, o la recomendación no termina. No se cuenta como fallo de la persona.

Límite de observación: 8 minutos por tarea. El flujo técnico del asistente, con el LLM falso, termina en menos de un minuto; los ocho minutos cubren lectura y dudas. Al llegar al límite, el observador detiene la tarea y clasifica.

## Tasa de éxito

Por tarea, la tasa definida antes de las sesiones es (éxitos sin ayuda + éxitos con ayuda) / tareas iniciadas.

El denominador es la cantidad de personas que pudieron empezar esa tarea. Una tarea que no pudo iniciarse por un bloqueo previo se excluye del denominador y se cuenta aparte como «no iniciada». Con tres personas y tres tareas, el máximo de iniciadas por tarea es 3. La tasa se reporta por tarea y también el total de las iniciadas.

«Éxito; ayuda no registrada» sería una tarea completada cuyo grado de ayuda no quedó anotado. En la hoja del 27 de noviembre de 2026 esa etiqueta no aparece: las nueve filas tienen éxito sin ayuda, éxito con ayuda o bloqueo por el sistema. El éxito autónomo es éxitos sin ayuda / iniciadas. Las tareas completadas son sin ayuda + con ayuda.

## Resultados

| Tarea | Participante | Éxito | Tiempo | Errores | Observaciones |
|-------|--------------|-------|--------|---------|---------------|
| UAT-01 | U1 | éxito con ayuda | 3 min 30 s | Duda de finca y de campos obligatorios | El observador respondió si hacía falta una finca o llenar todos los campos |
| UAT-01 | U2 | éxito sin ayuda | 3 min | Ninguna anotada | Probó el formulario y siguió, asumiendo que no había fallo |
| UAT-01 | U3 | éxito con ayuda | 6 min | Duda de campos y de la finca | No sabía si dejar campos en blanco y quería agregar la finca primero |
| UAT-02 | U1 | éxito sin ayuda | 30 s | Ninguna anotada | La captura muestra la vista de proveedores, no el cliente de correo |
| UAT-02 | U2 | éxito sin ayuda | 30 s | Ninguna anotada | Llegó al botón «Ver proveedores»; la captura no muestra el contacto |
| UAT-02 | U3 | éxito sin ayuda | 3 min | Ninguna anotada | Llegó a proveedores después de leer la recomendación; no hay evidencia de activar el enlace |
| UAT-03 | U1 | bloqueo por el sistema | 4 min | Sin camino al historial | Pasó por el asistente, las zonas y Mi cuenta. DEF-C03 |
| UAT-03 | U2 | bloqueo por el sistema | 2 min | Sin camino al historial | Recorrió vistas y a los 2 min no había abierto el historial. DEF-C03 |
| UAT-03 | U3 | bloqueo por el sistema | 2 min | Sin camino al historial | Terminó en Mi cuenta. DEF-C03 |

Las nueve tareas se iniciaron. No hay «no iniciada». No hay fallos de la persona: UAT-03 es bloqueo por el sistema.

| Tarea | Iniciadas | Sin ayuda | Con ayuda | Ayuda no registrada | Fallos | Bloqueos | Tasa definida | Completadas | Éxito autónomo |
|-------|-----------|-----------|-----------|---------------------|--------|----------|---------------|-------------|----------------|
| UAT-01 | 3 | 1 | 2 | 0 | 0 | 0 | 3/3 | 3/3 | 1/3 |
| UAT-02 | 3 | 3 | 0 | 0 | 0 | 0 | 3/3 | 3/3 | 3/3 |
| UAT-03 | 3 | 0 | 0 | 0 | 0 | 3 | 0/3 | 0/3 | 0/3 |
| Total | 9 | 4 | 2 | 0 | 0 | 3 | 6/9 | 6/9 | 4/9 |

Control de transcripción frente a la copia revisada: UAT-01 sigue en 3 de 3 tareas completadas, UAT-02 en 3 de 3 «cumple» y UAT-03 en 0 de 3 accesos al historial.
