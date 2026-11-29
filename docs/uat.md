# Pruebas de aceptación (UAT)

Responsable: Kevin Alanis (Persona C). Tres escenarios con tres personas externas al equipo de desarrollo. Las personas se identifican con un código (P1, P2, P3), nunca por su nombre. La corrida técnica del equipo no cuenta como sesión. La fuente de estos resultados es `docs/registro-sesion-c.md`, fecha registrada 27 de noviembre de 2026.

Ambiente: QA local ya levantado, http://127.0.0.1:5173. Cada persona entra con su propia cuenta sintética. Las contraseñas no están en el repositorio: se entregan al observador fuera de Git. Si UAT-01 no puede terminar, el observador abre la recomendación de respaldo de esa cuenta y lo anota en la hoja. La persona participante no recibe la dirección directa.

Correspondencia con usabilidad: P1 = U1, P2 = U2, P3 = U3. La hoja única está en `docs/registro-sesion-c.md`.

## Participantes

| Código | Perfil                                                                   | Relación con el equipo |
| ------ | ------------------------------------------------------------------------ | ---------------------- |
| P1     | Persona de 27 años estudiante universitaria de Adminstración de Empresas | Externa                |
| P2     | Persona de 18 años estudiante colegio                                    | Externa                |
| P3     | Persona de 56 años padre de familia                                      | Externa                |

## Cómo observar

El observador lee en voz alta solo el objetivo. No nombra pantallas, botones ni el orden de los campos. Puede responder una pregunta con una pista breve y debe anotarla como ayuda. Límite de cada tarea: 8 minutos. Si el sistema no deja avanzar (error, espera sin resultado o ausencia de un camino), se marca bloqueo y se detiene esa tarea.

## Escenarios

### UAT-01

| Campo | Valor |
|-------|-------|
| Requerimiento | RF-05 |
| Objetivo que se lee a la persona | Quiere una recomendación de productos para un cultivo de tomate con plagas, y quiere poder comparar las tres opciones que le ofrezca el sistema. |
| Precondiciones para el observador | Cuenta de la persona iniciada en http://127.0.0.1:5173/login. El sistema está en el menú posterior al ingreso. No hace falta una finca previa: la persona puede describir el caso sin elegir una finca. |
| Resultado esperado para el observador | La persona obtiene tres productos distinguibles y puede comparar datos de cada uno, entre ellos dosis, precio y plazo de espera. |
| Resultado por participante | P1: cumple, 3 min 30 s, éxito con ayuda. P2: cumple, 3 min, éxito sin ayuda. P3: cumple, 6 min, éxito con ayuda. 3 de 3 tareas completadas. |
| Comentarios | P1 preguntó si hacía falta una finca o si debía llenar todos los campos, y el observador respondió. P3 no sabía si dejar campos en blanco y quería agregar la finca primero; el observador le ayudó a ubicar los campos. P2 no tiene una ayuda anotada: probó el formulario y siguió. Ninguna fila anota «se usó respaldo». Las capturas muestran tres tarjetas en `/recommendations/35`, `/recommendations/36` y `/recommendations/37`; en el recorte no se leen dosis, precio ni plazo, y el nombre visible del producto trae Café, Banano o Piña. El veredicto funcional queda el que anotó el observador. Evidencia: [p1-uat-01.png](../reports/manual/persona-c/p1-uat-01.png), [p2-uat-01.png](../reports/manual/persona-c/p2-uat-01.png), [p3-uat-01.png](../reports/manual/persona-c/p3-uat-01.png). |

### UAT-02

| Campo | Valor |
|-------|-------|
| Requerimiento | RF-06, criterios 1 y 2 |
| Objetivo que se lee a la persona | Ya tiene una recomendación. Quiere saber a quién escribir para conseguir uno de esos productos, sin enviar el mensaje. |
| Precondiciones para el observador | Existe una recomendación completada de esa cuenta. Si UAT-01 terminó, se usa esa. Si quedó bloqueada, el observador abre la recomendación de respaldo indicada en la hoja y anota «se usó respaldo». |
| Resultado esperado para el observador | La persona llega a ver nombre, correo, teléfono y lugar de un proveedor, y un enlace que abre el correo hacia esa dirección. El observador comprueba que no se envió ningún mensaje. |
| Resultado por participante | P1: cumple, 30 s, éxito sin ayuda. P2: cumple, 30 s, éxito sin ayuda. P3: cumple, 3 min, éxito sin ayuda. 3 de 3 marcadas «cumple». |
| Comentarios | Se separa localizar un proveedor de activar el contacto. P1 y P3 llegaron a la vista de proveedores: se ven nombre, teléfono, correo y el botón «Enviar correo»; la captura no muestra el cliente de correo abierto. P2 se quedó en la tabla comparativa, con el botón «Ver proveedores»; la observación dice que llegó hasta ese botón. El veredicto «cumple» es el del observador. CP-RF06-03 demuestra el `mailto` en una prueba automatizada y no se atribuye a estas personas. No se usó respaldo. Evidencia: [p1-uat-02.png](../reports/manual/persona-c/p1-uat-02.png), [p2-uat-02.png](../reports/manual/persona-c/p2-uat-02.png), [p3-uat-02.png](../reports/manual/persona-c/p3-uat-02.png). |

### UAT-03

| Campo | Valor |
|-------|-------|
| Requerimiento | RF-06, criterios 3 y 4 |
| Objetivo que se lee a la persona | Más tarde quiere volver a encontrar la misma recomendación y abrirla de nuevo, sin que le dicten una dirección. |
| Precondiciones para el observador | La misma recomendación de UAT-01 o, si aquella se bloqueó, la de respaldo. La persona no recibe el número ni la dirección. |
| Resultado esperado para el observador | Partiendo del menú, la persona encuentra su recomendación y abre el mismo detalle. Hoy la interfaz no muestra un historial; si no existe un camino, el resultado de la sesión es fallo o bloqueo, no un éxito. |
| Resultado por participante | P1: no cumple, 4 min, bloqueo por el sistema. P2: no cumple, 2 min, bloqueo por el sistema. P3: no cumple, 2 min, bloqueo por el sistema. 0 de 3 accedieron al historial. |
| Comentarios | Los tres tiempos son de intentos que terminaron bloqueados. P1 pasó por el asistente, Gestión de zona y Mi cuenta. P2 recorrió vistas y a los 2 min seguía sin historial; la captura queda en el paso 1 del asistente. P3 terminó en Mi cuenta. El menú visible es Mi cuenta, Gestión de zona y Gestión de caso. Es la misma ausencia de camino que DEF-C03: esta evidencia es de navegación humana y la de la API está en CP-RF06-02. Evidencia: [p1-uat-03.png](../reports/manual/persona-c/p1-uat-03.png), [p1-uat-03-2.png](../reports/manual/persona-c/p1-uat-03-2.png), [p1-uat-03-3.png](../reports/manual/persona-c/p1-uat-03-3.png), [p2-uat-03.png](../reports/manual/persona-c/p2-uat-03.png), [p3-uat-03.png](../reports/manual/persona-c/p3-uat-03.png). |
