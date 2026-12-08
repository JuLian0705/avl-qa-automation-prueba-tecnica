# Bitácora de uso de IA

## Herramientas utilizadas
Usé **Claude** como guía. Yo ejecuté los pasos en mi equipo y comprobé los resultados.

| Tarea | Cómo me ayudó la IA | Qué hice yo |
|---|---|---|
| Entender la prueba | Explicó los entregables y propuso un orden | Organicé mi plan de trabajo |
| Configurar el entorno | Me guio con Android Studio, el emulador, `ANDROID_HOME`, `adb` y Maestro | Instalé todo y lo comprobé con `adb devices` y `maestro --version` |
| Elegir la herramienta móvil | Comparó Maestro y Appium | Elegí Maestro |
| Crear el repositorio | Propuso los archivos según la estructura de la prueba | Creé las carpetas y los archivos |
| Datos de la API | Sugirió un usuario de prueba | Lo busqué en la documentación de DummyJSON |
| Diseñar los casos de prueba | Propuso los 10 casos, sus pasos y la prioridad, y corrigió mi redacción | Exploré la app, confirmé mensajes, ajusté los pasos y redacté la explicación de las prioridades |
| Investigar el cierre de la app | Interpretó el log y ubicó el error en el código público | Reproduje el error, saqué el log con `adb logcat` y documenté el hallazgo |
| Automatizar el login (TC-01) | Propuso el flujo en YAML y los selectores | Lo escribí para entender el código, lo ejecuté desde PowerShell, el emulador y corregí los errores de sintaxis con su ayuda |
| Automatizar la app (TC-01 a TC-06) | Propuso los flujos en YAML, los subflujos y los selectores, y me ayudó a interpretar los errores | Los escribí para entender el código, los ejecuté en el emulador desde la powershell y corregí los errores de sintaxis y selectores |


## Prompts que me ayudaron

### Prompt 1
> "¿Por qué elegimos Maestro en vez de Appium?"

**Resultado:** una comparación de instalación, lenguaje y manejo de esperas.
Me sirvió para justificar la herramienta en el README.

### Prompt 2
> "¿Maestro va combinado con Pytest? No entiendo muy bien la prueba, explícamela."

**Resultado:** entendí que son dos suites separadas: Maestro prueba la app
y Pytest prueba la API.

### Prompt 3
> "¿Por qué hay un error cuando abro la Sauce Labs Backpack y se cierra?" (luego compartí el log de `adb logcat`)

**Resultado:** la IA interpretó el log y ubicó la causa: un error intencional en el
código de la app. Con eso documenté el hallazgo H-02 y elegí un producto que no falla.

### Prompt 4
> "¿Qué otro error es?" (compartí la salida de Maestro)

**Resultado:** entendí la diferencia entre buscar un elemento por `id` y por texto.
Corregí el selector de "Log In" y la prueba TC-01 pasó.

## Corrección de errores de la IA
- **Qué pasó:** la IA me dio una fórmula para contar los casos en Excel y el resultado era 11, pero son 10.
- **Cómo se detectó:** al volver a revisar el Excel, el total no coincidía con los casos.
- **Causa:** la fórmula contaba toda la columna, incluido el título "Execution".
- **Corrección:** limité el rango a las filas de los casos (J3:J44).