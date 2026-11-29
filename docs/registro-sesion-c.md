# Hoja de registro de las sesiones

Observador: Kevin Alanis. Fecha de la sesión: 27 noviembre 2026. Ambiente: http://127.0.0.1:5173. Límite: 8 minutos por tarea.

P1 = U1, P2 = U2, P3 = U3. Esta preparación técnica no es una sesión humana.

Las contraseñas no están en este archivo. Cédulas: P1 `311000001`, P2 `311000002`, P3 `311000003`.

Recomendación de respaldo, ya en `completed`, por si UAT-01 se bloquea. El observador abre esa dirección, anota «se usó respaldo» y no se la dicta a la persona:

| Persona | Respaldo |
|---------|----------|
| P1 | http://127.0.0.1:5173/recommendations/30 |
| P2 | http://127.0.0.1:5173/recommendations/31 |
| P3 | http://127.0.0.1:5173/recommendations/32 |

Para usarla hay que haber iniciado sesión con esa cuenta. UAT-02 puede continuar desde esa pantalla. UAT-03 sigue pidiendo que la persona encuentre la recomendación desde el menú, sin la dirección.

Ninguna de las nueve filas anota «se usó respaldo».

Resultado funcional: cumple, no cumple o bloqueo. Resultado de usabilidad: éxito sin ayuda, éxito con ayuda, éxito; ayuda no registrada, fallo, bloqueo por el sistema, o no iniciada.

Fecha definitiva de las sesiones: 27 de noviembre de 2026.

P1/UAT-03 tiene tres capturas. Las otras ocho filas tienen una.

| Participante | Escenario | Resultado funcional observado | Resultado de usabilidad | Duración   | Ayuda o dificultad observada                                                                                                                                                                                                      | Evidencia                                                                                                                                                                                  |
| ------------ | --------- | ----------------------------- | ----------------------- | ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| P1 / U1      | UAT-01    | cumple                        | éxito con ayuda         | 3 min 30 s | Respondí a la pregunta de si necesitaba una finca asociada o si debería rellenar todos los campos                                                                                                                                 | [p1-uat-01.png](../reports/manual/persona-c/p1-uat-01.png)                                                                                                                                 |
| P1 / U1      | UAT-02    | cumple                        | éxito sin ayuda         | 30 s       | ninguna                                                                                                                                                                                                                           | [p1-uat-02.png](../reports/manual/persona-c/p1-uat-02.png)                                                                                                                                 |
| P1 / U1      | UAT-03    | no cumple                     | bloqueo por el sistema  | 4 min      | La interfaz no muestra un camino al historial por lo que el usuario no pudo buscarlo ni acceder.                                                                                                                                  | [p1-uat-03.png](../reports/manual/persona-c/p1-uat-03.png), [p1-uat-03-2.png](../reports/manual/persona-c/p1-uat-03-2.png), [p1-uat-03-3.png](../reports/manual/persona-c/p1-uat-03-3.png) |
| P2 / U2      | UAT-01    | cumple                        | éxito sin ayuda         | 3 min      | Ninguna dificultado, el usuario solo testeo cosas y le dio siguiente asuminendo que no había fallo.                                                                                                                               | [p2-uat-01.png](../reports/manual/persona-c/p2-uat-01.png)                                                                                                                                 |
| P2 / U2      | UAT-02    | cumple                        | éxito sin ayuda         | 30 s       | fue hasta encontrar el boton de proveedores                                                                                                                                                                                       | [p2-uat-02.png](../reports/manual/persona-c/p2-uat-02.png)                                                                                                                                 |
| P2 / U2      | UAT-03    | no cumple                     | bloqueo por el sistema  | 2 min      | Igual que el anterior, la interfaz no tiene la funcionalidad implementada pero este usuario lo encontró más rapido ya que solo iba saltando entre vistas mas rapido. El intento terminó a los 2 minutos sin acceder al historial. | [p2-uat-03.png](../reports/manual/persona-c/p2-uat-03.png)                                                                                                                                 |
| P3 / U3      | UAT-01    | cumple                        | éxito con ayuda         | 6 min      | Se le tuvo que ayudar a buscar los campos porque no estaba seguro de como llenarlos o si dejarlos en blanco, queria agregar finca primero por eso le tomo más tiempo                                                              | [p3-uat-01.png](../reports/manual/persona-c/p3-uat-01.png)                                                                                                                                 |
| P3 / U3      | UAT-02    | cumple                        | éxito sin ayuda         | 3 min      | Se puso a leer toda la info, penso que los proveedores venian en la misma recomendacion.                                                                                                                                          | [p3-uat-02.png](../reports/manual/persona-c/p3-uat-02.png)                                                                                                                                 |
| P3 / U3      | UAT-03    | no cumple                     | bloqueo por el sistema  | 2 min      | de nuevo no encontro la funcion porque no existe en la interfaz                                                                                                                                                                   | [p3-uat-03.png](../reports/manual/persona-c/p3-uat-03.png)                                                                                                                                 |
