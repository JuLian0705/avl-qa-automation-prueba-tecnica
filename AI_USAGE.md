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

## Prompts que me ayudaron

### Prompt 1
> "¿Por qué elegimos Maestro en vez de Appium?"

**Resultado:** una comparación de instalación, lenguaje y manejo de esperas.
Me sirvió para justificar la herramienta en el README.

### Prompt 2
> "¿Maestro va combinado con Pytest? No entiendo muy bien la prueba, explícamela."

**Resultado:** entendí que son dos suites separadas: Maestro prueba la app
y Pytest prueba la API.

## Corrección de errores de la IA
_Pendiente: se documenta durante la automatización._