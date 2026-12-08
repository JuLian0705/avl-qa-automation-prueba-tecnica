# Casos de prueba

| ID | Título | Precondiciones | Pasos | Resultado esperado | Prioridad | ¿Automatizado? |
|---|---|---|---|---|---|---|
| TC-01 | App: Login con credenciales válidas | App instalada y sin sesión iniciada | 1. Abrir la app<br>2. Abrir el menú<br>3. Seleccionar "Log In"<br>4. Ingresar usuario y contraseña válidos<br>5. Tocar "Login" | Se inicia sesión y se muestra el catálogo | Alta | Sí |
| TC-02 | App: Login con campos vacíos | App instalada y sin sesión iniciada | 1. Abrir la app<br>2. Abrir el menú<br>3. Seleccionar "Log In"<br>4. Dejar los campos vacíos<br>5. Tocar "Login" | No inicia sesión y muestra "Username is required" | Alta | Sí |
| TC-03 | App: Login sin contraseña | App instalada y sin sesión iniciada | 1. Abrir la app<br>2. Abrir el menú<br>3. Seleccionar "Log In"<br>4. Ingresar solo el usuario<br>5. Tocar "Login" | No inicia sesión y muestra "Enter Password" | Media | Sí |
| TC-04 | App: Ver el detalle de un producto | App instalada | 1. Abrir la app<br>2. Ubicar "Sauce Labs Backpack"<br>3. Tocar su imagen<br>4. Comparar nombre y precio | Se abre el detalle con la misma información del catálogo | Alta | Sí |
| TC-05 | App: Agregar un producto al carrito | App instalada y carrito vacío | 1. Abrir la app<br>2. Tocar "Sauce Labs Backpack"<br>3. Tocar "Add to cart"<br>4. Abrir el carrito | El ícono muestra 1 y el producto aparece con cantidad 1 | Alta | Sí |
| TC-06 | App: Eliminar un producto del carrito | App instalada y carrito vacío | 1. Abrir la app<br>2. Agregar "Sauce Labs Backpack"<br>3. Abrir el carrito<br>4. Tocar "Remove Item" | El producto desaparece y el carrito queda vacío | Media | Sí |
| TC-07 | API: Consultar un producto existente | Internet y DummyJSON disponible | 1. Enviar GET a /products/1<br>2. Revisar código y cabecera<br>3. Validar el JSON Schema<br>4. Medir el tiempo | Código 200, Content-Type application/json, contrato correcto y menos de 1.5 s | Alta | No |
| TC-08 | API: Crear un producto | Internet y DummyJSON disponible | 1. Generar un nombre único<br>2. Enviar POST a /products/add<br>3. Revisar la respuesta | Código 201, con un id y los datos enviados | Alta | No |
| TC-09 | API: Consultar un producto que no existe | Internet y DummyJSON disponible | 1. Enviar GET a /products/99999<br>2. Revisar la respuesta | Código 404 y mensaje de producto no encontrado | Media | No |
| TC-10 | API: Login con contraseña incorrecta | Internet, DummyJSON disponible y usuario válido | 1. Enviar POST a /auth/login con una clave incorrecta<br>2. Revisar la respuesta | Código 400, mensaje de error y sin accessToken | Alta | No |

## ¿Por qué estas prioridades?
Elegí 6 casos de prueba para validar la app y 4 para la API. Pensé en el usuario final y en lo que puede hacer al interactuar dentro de la app móvil.

**ALTA:** Si el usuario entra al login y este falla, no podrá tener acceso a su cuenta. Y si en el flujo de compra selecciona un producto y falla el detalle o el carrito, no podrá comprar y el negocio perderá ventas.

En la API, si no responde, una app que dependa de ella se queda sin datos, y si acepta una clave incorrecta, cualquier persona podría ingresar a una cuenta.

**MEDIA:** Estas son fallas que podrían molestar al usuario, pero todavía se puede comprar.

## Hallazgos

### H-01: El login acepta usuarios no registrados
- **Pasos:** 1. Menú → Log In 2. Ingresar un correo (pruebaspepito@gmail.com) y una clave inventada 3. Tocar "Login"
- **Resultado esperado:** muestra un error y no permite el ingreso.
- **Resultado obtenido:** permite el ingreso y muestra el catálogo.
- **Nota:** al ser una app demo, podría ser intencional.

### H-02: La app se cierra al abrir algunos productos
- **Pasos:** 1. Abrir la app 2. Tocar el segundo producto del catálogo, o del séptimo en adelante
- **Resultado esperado:** se abre el detalle del producto.
- **Resultado obtenido:** la app se cierra ("My Demo App keeps stopping").
- **Cómo lo investigué:** con `adb logcat -b crash` en powershell. Con apoyo de IA, ubiqué en el código público un error intencional para demos.
- **Errores:** NullPointerException y ArrayIndexOutOfBoundsException (ProductCatalogFragment.java:156).
- **Entorno:** My Demo App 2.2.0, emulador Pixel 7, Android 14.
- **Decisión:** automatizar con el primer producto, que no se ve afectado.
