# Revisión WCAG 2.2 nivel AA

Responsable: Persona B. Fecha: 2026-11-29.

## Alcance y método

Se revisaron tres pantallas de la aplicación QA local, con una cuenta sintética:

| Pantalla | Ruta |
|----------|------|
| Gestión de zonas, estado vacío | `/zones` |
| Añadir zona o finca | `/zones/new` |
| Paso 1 del asistente, catálogos y datos del caso | `/cases/wizard/step-1` |

La revisión incluyó navegación por teclado con Tab, Enter y Escape, y la inspección del árbol de accesibilidad del navegador. Se comprobó el contraste del texto de los botones principales a partir de los colores definidos por la interfaz. Axe DevTools y Lighthouse no se ejecutaron porque no estaban disponibles en esta sesión; no se instalaron herramientas nuevas. Tampoco se hizo una evaluación con lector de pantalla, por lo que esta revisión manual no certifica conformidad WCAG completa.

## Incumplimientos

| ID | Pantalla | Criterio WCAG | Nivel | Descripción | Herramienta | Evidencia |
|----|----------|---------------|-------|-------------|-------------|-----------|
| WCAG-B01 | Añadir zona y paso 1 del asistente | 1.3.1 Información y relaciones; 4.1.2 Nombre, función, valor | A | Los controles de selección muestran etiquetas visibles, pero el árbol de accesibilidad expone los combobox sin nombre accesible. Esto afecta campos como Temperatura, Humedad, Tipo de suelo, Calidad del agua, Finca y Cultivo. | Inspección manual del árbol de accesibilidad y teclado | [Registro manual](../reports/manual/accesibilidad-wcag-persona-b.txt), observación 1 |
| WCAG-B02 | Gestión de zonas, Añadir zona y paso 1 del asistente | 1.4.3 Contraste mínimo | AA | Los botones principales y el número del paso actual usan texto blanco sobre `#16A34A`, con contraste calculado de 3.30:1. Para texto normal se requiere al menos 4.5:1. El texto observado tiene 16 px. | Inspección de estilos y cálculo de contraste | [Registro manual](../reports/manual/accesibilidad-wcag-persona-b.txt), observación 2 |
| WCAG-B03 | Paso 1 del asistente | 1.3.1 Información y relaciones | A | El paso actual se distingue visualmente, pero el árbol de accesibilidad presenta los cuatro pasos como texto genérico y no expone cuál es el paso actual. | Inspección manual del árbol de accesibilidad | [Registro manual](../reports/manual/accesibilidad-wcag-persona-b.txt), observación 3 |

## Comprobaciones manuales

- En las tres pantallas se pudo avanzar con teclado por los controles interactivos observados. El foco fue visible en el botón «Añadir zona».
- En el formulario de zona, los campos de texto tienen nombre accesible. Al intentar guardar el formulario vacío, el foco se movió a «Nombre» y aparecieron mensajes de validación visibles junto a los campos.
- En el asistente, el combobox «Finca» se abrió con Enter, expuso la opción «Sin finca (ingresar datos manualmente)» y se cerró con Escape.
- La pantalla de gestión de zonas expuso una tabla con encabezados y el mensaje de estado vacío.

## Límites de la revisión

Los hallazgos son observaciones manuales de estas tres pantallas en el ambiente QA local; no se generalizan a todas las páginas ni a todos los criterios WCAG 2.2 AA. Se requiere completar la evaluación automatizada con axe DevTools y Lighthouse, y la revisión con lector de pantalla, antes de afirmar conformidad integral. Por acuerdo del equipo, los tres hallazgos se registran como Adecuación funcional en [el registro de defectos](defectos.md): DEF-B13, DEF-B14 y DEF-B15.
