# Automatización QA: My Demo App y DummyJSON

[![Pruebas de API](https://github.com/JuLian0705/avl-qa-automation-prueba-tecnica/actions/workflows/api-tests.yml/badge.svg)](https://github.com/JuLian0705/avl-qa-automation-prueba-tecnica/actions/workflows/api-tests.yml)

**Autor:** Jhonatan Julián Moreno Sabogal

Automatización de pruebas de la app Android **My Demo App** (SauceLabs) y de la API pública **DummyJSON**. No están conectadas entre sí: son dos suites independientes.

| Suite | Herramienta | Casos | Resultado |
|---|---|---|---|
| 📱 App móvil | Maestro | TC-01 a TC-06 | 6 de 6 pasan ✅ |
| ⚙️ API | Pytest + Requests | TC-07 a TC-10 | 4 de 4 pasan ✅ |

## Contenido

1. [Qué se probó](#1-qué-se-probó)
2. [Requisitos previos](#2-requisitos-previos)
3. [Descargar el proyecto](#3-descargar-el-proyecto)
4. [Ejecutar las pruebas de API](#4-ejecutar-las-pruebas-de-api)
5. [Ejecutar las pruebas de la app](#5-ejecutar-las-pruebas-de-la-app)
6. [Resultados y reportes](#6-resultados-y-reportes)
7. [Integración continua](#7-integración-continua)
8. [Decisiones y buenas prácticas](#8-decisiones-y-buenas-prácticas)
9. [Estructura del proyecto](#9-estructura-del-proyecto)
10. [Problemas frecuentes](#10-problemas-frecuentes)

**Otros documentos:** [Casos de prueba y hallazgos](TEST_CASES.md) · [Bitácora de uso de IA](AI_USAGE.md)

---

## 1. Qué se probó

| Caso | Prueba | Tipo | Prioridad |
|---|---|---|---|
| TC-01 | 📱 Login con credenciales válidas | Positivo | Alta |
| TC-02 | 📱 Login con campos vacíos | Negativo | Alta |
| TC-03 | 📱 Login sin contraseña | Negativo | Media |
| TC-04 | 📱 Ver el detalle de un producto | Positivo | Alta |
| TC-05 | 📱 Agregar un producto al carrito | Positivo | Alta |
| TC-06 | 📱 Eliminar un producto del carrito | Positivo | Media |
| TC-07 | ⚙️ Consultar un producto: código, cabecera, JSON Schema y tiempo | Positivo | Alta |
| TC-08 | ⚙️ Crear un producto con datos dinámicos | Positivo | Alta |
| TC-09 | ⚙️ Consultar un producto que no existe | Negativo | Media |
| TC-10 | ⚙️ Login con contraseña incorrecta | Negativo | Alta |

Durante las pruebas encontré **2 hallazgos** en la app:

- **H-01:** el login acepta usuarios no registrados.
- **H-02:** la app se cierra al abrir algunos productos.

El detalle está en [TEST_CASES.md](TEST_CASES.md#hallazgos).

## 2. Requisitos previos

El proyecto se probó en **Windows 11**, con estas versiones. Los comandos de esta guía son para **PowerShell**.

| Herramienta | Versión | 📱 App | ⚙️ API |
|---|---|:---:|:---:|
| Git | Cualquiera reciente | ✔ | ✔ |
| Python | 3.14 | | ✔ |
| Java | 21 (mínimo 17) | ✔ | |
| Android Studio, con Android SDK | 2026.2.2 | ✔ | |
| Maestro | 2.13.0 | ✔ | |
| My Demo App | 2.2.0 | ✔ | |

No se necesita Node.js. Para el emulador se recomiendan más de 8 GB de RAM.

## 3. Descargar el proyecto

```powershell
git clone https://github.com/JuLian0705/avl-qa-automation-prueba-tecnica.git
cd avl-qa-automation-prueba-tecnica
```

> Todos los comandos siguientes se ejecutan desde esta carpeta.

---

## 4. Ejecutar las pruebas de API

Es la suite más rápida: no necesita emulador.

**Paso 1. Instalar las librerías**

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
```

**Paso 2. Crear el archivo de configuración**

```powershell
Copy-Item .env.example .env
notepad .env
```

Completar los valores con cualquier usuario de prueba de [dummyjson.com/users](https://dummyjson.com/users) y guardar:

| Variable | Qué es | Valor |
|---|---|---|
| `BASE_URL` | Dirección de la API | Ya viene configurada |
| `API_USERNAME` | Usuario de prueba | Campo `username` |
| `API_PASSWORD` | Clave de prueba | Campo `password` |

**Paso 3. Ejecutar**

```powershell
.\.venv\Scripts\python -m pytest -v
```

✅ **Resultado esperado:** `4 passed`

![Pruebas de la API: 4 de 4 exitosas](docs/reporte-api.png)
---

## 5. Ejecutar las pruebas de la app

> Los pasos 1 a 4 se hacen **una sola vez**. Si ya tienes el entorno listo, ve al [paso 5](#paso-5-ejecutar).

### Paso 1. Instalar Java y Android Studio

```powershell
winget install EclipseAdoptium.Temurin.21.JDK
winget install Google.AndroidStudio
```

Abrir Android Studio y completar la instalación **Standard**, que descarga el Android SDK.

### Paso 2. Crear y prender el emulador

1. En Android Studio, abrir **More Actions → Virtual Device Manager**.
2. Crear un dispositivo con estos datos:

   | Opción | Valor |
   |---|---|
   | Dispositivo | Pixel 7 |
   | Versión | API 34 (Android 14) |
   | Imagen | Google APIs, x86_64 |

3. Prenderlo con el botón ▶.

**Alternativa:** un celular Android conectado por USB, con la depuración USB activada.

### Paso 3. Configurar las variables e instalar Maestro

Configurar `ANDROID_HOME` y agregar `adb` y Maestro al Path:

```powershell
[Environment]::SetEnvironmentVariable("ANDROID_HOME", "$env:LOCALAPPDATA\Android\Sdk", "User")

$p = [Environment]::GetEnvironmentVariable("Path", "User")
[Environment]::SetEnvironmentVariable("Path", "$p;$env:LOCALAPPDATA\Android\Sdk\platform-tools;$HOME\maestro\bin", "User")
```

Descargar Maestro:

```powershell
curl.exe -L -o "$HOME\maestro.zip" "https://github.com/mobile-dev-inc/maestro/releases/latest/download/maestro.zip"

Expand-Archive "$HOME\maestro.zip" -DestinationPath $HOME
```

**Cerrar y abrir PowerShell**, volver a la carpeta del proyecto y comprobar:

| Comando | Debe mostrar |
|---|---|
| `java -version` | 17 o superior |
| `echo $env:JAVA_HOME` | La carpeta de Java |
| `echo $env:ANDROID_HOME` | La carpeta del SDK |
| `maestro --version` | Un número de versión |
| `adb devices` | El emulador como `device` |

### Paso 4. Instalar la app

Con el emulador prendido:

```powershell
curl.exe -L -o mda.apk "https://github.com/saucelabs/my-demo-app-android/releases/download/2.2.0/mda-2.2.0-25.apk"

adb install mda.apk
```

Debe mostrar `Success`.

### Paso 5. Ejecutar

Con el emulador prendido:

```powershell
# Todas las pruebas (unos 3 minutos)
maestro test mobile-tests/specs

# Una sola prueba
maestro test mobile-tests/specs/tc01-login-exitoso.yaml
```

✅ **Resultado esperado:** `6/6 Flows Passed`


![Pruebas de la app: 6 de 6 exitosas](docs/reporte-app.png)

---

## 6. Resultados y reportes

Estos comandos ejecutan las pruebas y crean un reporte HTML en la carpeta `reports`.

**📱 App**

```powershell
maestro test mobile-tests/specs --format html --output reports/mobile.html

start reports/mobile.html
```


**⚙️ API**

```powershell
.\.venv\Scripts\python -m pytest -v --html=reports/api.html --self-contained-html

start reports/api.html
```

## 7. Integración continua

En cada push, **GitHub Actions** ejecuta las pruebas de API y guarda el reporte HTML. [Ver las ejecuciones](https://github.com/JuLian0705/avl-qa-automation-prueba-tecnica/actions).

El usuario y la clave se guardan como secretos del repositorio (`API_USERNAME` y `API_PASSWORD`), no en el código.

## 8. Decisiones y buenas prácticas

**¿Por qué Maestro y no Appium?** Es open source, se configura rápido y sus pruebas en YAML son fáciles de leer. Todavía no he trabajado con Appium, y para este alcance Maestro cubre lo necesario con menos configuración.

**¿Por qué Pytest + Requests?** Es simple para probar una API y ya conozco Python.

| Buena práctica | Cómo se aplicó |
|---|---|
| Pantallas separadas | Subflujos reutilizables en `page-objects` |
| Datos fuera del código | `test-data` para la app y `.env` para la API |
| Selectores estables | Se prioriza `resource-id`; sin XPath |
| Esperas explícitas | `extendedWaitUntil`, sin pausas fijas |
| Pruebas independientes | Cada prueba de la app empieza desde cero (`clearState`) |

## 9. Estructura del proyecto

```
├── .github/workflows    # Integración continua
├── mobile-tests         # 📱 Pruebas de la app (Maestro)
│   ├── page-objects     # Un subflujo por pantalla o acción
│   ├── test-data        # Usuarios y productos de prueba
│   └── specs            # Casos TC-01 a TC-06
├── api-tests            # ⚙️ Pruebas de la API (Pytest)
│   ├── config           # Lectura de las variables de entorno
│   ├── schemas          # JSON Schema
│   └── specs            # Casos TC-07 a TC-10
├── docs                 # Imágenes de este README
├── .env.example         # Ejemplo de configuración
├── requirements.txt     # Librerías de Python
├── pytest.ini           # Configuración de Pytest
├── TEST_CASES.md        # Casos de prueba y hallazgos
└── AI_USAGE.md          # Bitácora de uso de IA
```

## 10. Problemas frecuentes

| Problema | Solución |
|---|---|
| `adb` o `maestro` no se reconoce | Cerrar y abrir PowerShell para que tome el nuevo Path |
| `adb devices` no muestra nada | Prender el emulador y esperar a que cargue la pantalla de inicio |
| `Flow path does not exist` | Ejecutar el comando desde la carpeta principal del proyecto |
| La app se cierra al abrir un producto a mano | Es un error de la app (H-02). Las pruebas usan el primer producto, que no falla |