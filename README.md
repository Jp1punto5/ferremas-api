# Ferremas API

API de servicios externos utilizada por el proyecto Ferremas MVP.

Este repositorio centraliza las integraciones externas del sistema, incluyendo:
- Integración Webpay Plus (Transbank QA)
- Conversión de divisas USD/CLP
- Endpoints REST consumidos por `ferremas-mvp`

---

# Arquitectura General

El proyecto Ferremas se encuentra dividido en 2 repositorios independientes que deben ejecutarse simultáneamente.

## 1. ferremas-api

Repositorio encargado de integraciones y servicios externos.

Contiene:
- Integración Webpay Plus
- Conversión de divisas USD/CLP
- Endpoints REST
- Arquitectura MVC
- Modelo (módulo `modelo/`) que expone acceso a la Base de Datos SQLite (productos, usuarios, utilidades)

Nota importante: la carpeta `modelo/` contiene la implementación canónica de la lógica de acceso a la base de datos (init_db, database.sql, seed_data.sql, producto_model.py, usuario_model.py, utils.py, conexion.py). Para ejecución en entorno real o pruebas manuales integradas, `ferremas-api` es la fuente de verdad para la BD. Sin embargo, la suite de pruebas automatizadas de `ferremas-mvp` está diseñada para ejecutarse sin levantar `ferremas-api` (usa una base de datos temporal dentro de `ferremas-mvp/test/`).


Puerto configurado:

```txt
http://127.0.0.1:5002
```

---

## 2. ferremas-mvp

Repositorio principal del sistema.

Contiene:
- Frontend
- Backend interno
- Base de datos SQLite
- Carrito de compras
- Login y registro de usuarios
- Flujo de checkout

Puerto configurado:

```txt
http://127.0.0.1:5003
```

IMPORTANTE:

Ambos proyectos deben ejecutarse simultáneamente para que todas las funcionalidades funcionen correctamente.

---

# Tecnologías utilizadas

- Python
- Flask
- Flask-CORS
- SQLite
- API REST
- Arquitectura MVC
- Webpay Plus (Transbank QA)

---

# Requisitos previos

Instalar previamente en el computador:

- Git
- Python 3.x
- Visual Studio Code (opcional)

---

# Verificar instalación de Python

Abrir PowerShell o CMD y ejecutar:

```bash
python --version
```

Verificar también pip:

```bash
pip --version
```

---

# Clonar repositorios

## Clonar ferremas-api

```bash
git clone https://github.com/Jp1punto5/ferremas-api
```

---

## Clonar ferremas-mvp

```bash
git clone https://github.com/Jp1punto5/ferremas-mvp
```

---

# Estructura esperada

Se recomienda mantener ambos repositorios dentro de una misma carpeta:

```txt
Proyecto Ferremas/
│
├── ferremas-api/
│
└── ferremas-mvp/
```

---

# Configuración de ferremas-api

IMPORTANTE:

Para ejecutar la aplicación completa (UI + API) levantar primero `ferremas-api` y luego `ferremas-mvp`. Si solo necesita ejecutar la suite de pruebas de `ferremas-mvp`, no es necesario levantar `ferremas-api`.

---

# Ingresar al proyecto

```bash
cd ferremas-api
```

---

# Abrir en Visual Studio Code

```bash
code .
```

---

# Crear entorno virtual

```bash
python -m venv venv
```

---

# Activar entorno virtual

## PowerShell

```bash
.\venv\Scripts\Activate.ps1
```

## CMD

```bash
venv\Scripts\activate.bat
```

Si el entorno virtual se activó correctamente aparecerá:

```txt
(venv)
```

al inicio de la terminal.

---

# Instalar dependencias

Con el entorno virtual activo ejecutar:

```bash
python -m pip install -r requirements.txt
```

Esto instalará automáticamente todas las librerías necesarias del proyecto.

---

# Ejecutar API

```bash
python app.py
```

---

# Verificar ejecución

Abrir navegador en:

```txt
http://127.0.0.1:5002
```

Se espera visualizar un mensaje indicando que la API se encuentra funcionando correctamente.

---

# Orden correcto de ejecución

IMPORTANTE:

El orden correcto para ejecutar el sistema es:

## 1. Levantar ferremas-api

```txt
Puerto 5002
```

IMPORTANTE:

Si se modifica el puerto será necesario actualizar los `fetch()` y endpoints utilizados por `ferremas-mvp`.

---

## 2. Levantar ferremas-mvp

```txt
Puerto 5003
```

---

## 3. Abrir aplicación

```txt
http://127.0.0.1:5003/vista/catalogo_p.html
```

---

# Endpoints disponibles

## Health Check

```http
GET /health
```

## Endpoints de productos y usuarios (migrados desde ferremas-mvp)

- GET /productos
- GET /productos/<codigo_producto>
- GET /productos/categoria/<categoria>
- POST /login  (body: {"correo": "...", "clave": "..."})
- POST /registro (body: {"nombre_completo": "...", "correo": "...", "telefono": "...", "password": "..."})
- POST /actualizar-precios-usd (body: {"tasa_cambio": number})
- POST /actualizar-precio-usd/<codigo_producto> (body: {"tasa_cambio": number})

Nota: estos endpoints usan el módulo `ferremas-api/modelo/` para acceder a la base de datos. Para ejecución de pruebas automatizadas en `ferremas-mvp`, la suite usa una base de datos temporal y no requiere levantar `ferremas-api`.

Respuesta esperada:

```json
{
  "status": "online",
  "api": "Ferremas API"
}
```

---

# Conversión de divisas USD/CLP

## Obtener valor actual del dólar

```http
GET /dolar
```

Respuesta esperada:

```json
{
  "fecha": "2026-05-22T04:00:00.000Z",
  "valor": 899.68
}
```

IMPORTANTE:

Este endpoint es consumido directamente por `ferremas-mvp` para:
- Conversión CLP/USD
- Cálculo de precios
- Inserción y/o actualización de precio USD en Base de datos SQLite, tabla 'productos', columna 'precio_USD'
- Visualización de valores convertidos

---

# Webpay Plus - Pagos con tarjeta

## Crear transacción de pago

```http
POST /crear-pago
Content-Type: application/json
```

Body ejemplo:

```json
{
  "buy_order": "ORD-1234567890-ABC",
  "session_id": "SES-1234567890-XYZ",
  "amount": 50000,
  "return_url": "http://localhost:5003/pago-confirmado"
}
```

Respuesta exitosa:

```json
{
  "token": "01ab23cd45ef6789",
  "url": "https://webpay3gint.transbank.cl/webpayserver/initTransaction"
}
```

IMPORTANTE:

La respuesta entrega:
- Token de transacción
- URL de redirección hacia Webpay Plus

---

## Confirmar pago realizado

```http
POST /confirmar-pago
Content-Type: application/json
```

Body ejemplo:

```json
{
  "token_ws": "01ab23cd45ef6789"
}
```

Respuesta exitosa:

```json
{
  "success": true,
  "mensaje": "Pago confirmado exitosamente"
}
```

IMPORTANTE:

La confirmación del pago es utilizada por `ferremas-mvp`
para validar el resultado final de la transacción.

---

# Credenciales Webpay QA

El proyecto utiliza credenciales de prueba QA de Transbank Webpay Plus.

```txt
Comercio ID: 597055555532
API Key: 579B532A7440BB0C9079DED94D31EA1615BACB56
Ambiente: QA
```

URL ambiente QA:

```txt
https://webpay3gint.transbank.cl
```

IMPORTANTE:

Estas credenciales corresponden únicamente al entorno de pruebas (QA).

---

# Tarjetas de prueba Webpay Plus

## Pago aprobado

```txt
Número tarjeta: 4051885600446623
CVV: 123
Fecha expiración: Cualquier fecha futura
RUT: 11.111.111-1
Clave: 123
Resultado esperado: TRANSACCIÓN APROBADA
```

---

## Pago rechazado

```txt
Número tarjeta: 4051885600446607
CVV: 123
Fecha expiración: Cualquier fecha futura
RUT: 11.111.111-1
Clave: 123
Resultado esperado: TRANSACCIÓN RECHAZADA
```

---

# Flujo de integración Webpay

```txt
Ferremas MVP
    ↓
Usuario selecciona pagar
    ↓
POST /crear-pago
    ↓
Ferremas API
    ↓
Transbank Webpay Plus
    ↓
Retorno token + URL pago
    ↓
Usuario completa pago
    ↓
POST /confirmar-pago
    ↓
Ferremas API valida transacción
    ↓
Resultado final al MVP
```

---

# Funcionalidades actuales

- Integración Webpay Plus QA
- Conversión USD/CLP
- Endpoints REST
- Confirmación de pagos
- Arquitectura MVC
- Integración con `ferremas-mvp`
- Manejo de CORS
- Comunicación cliente-servidor mediante API REST

---

# Estructura del proyecto

```txt
ferremas-api/
│
├── controlador/
│   ├── divisa_controller.py
│   └── webpay_controller.py
│
├── modelo/
│   ├── divisa_model.py
│   └── webpay_model.py
│
├── venv/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Actualizar requirements.txt

Cada vez que se instale una nueva librería ejecutar:

```bash
pip freeze > requirements.txt
```

Luego subir los cambios al repositorio.

---

# Instalar nueva librería

Ejemplo:

```bash
pip install flask-cors
```

Actualizar requirements:

```bash
pip freeze > requirements.txt
```

---

# Subir cambios a GitHub

IMPORTANTE:

Los siguientes comandos solo deben utilizarse si se tiene acceso para subir cambios al repositorio.

---

## Ver archivos modificados

```bash
git status
```

---

## Agregar cambios

```bash
git add .
```

---

## Crear commit

```bash
git commit -m "Descripción cambios"
```

---

## Subir cambios

```bash
git push
```

---

# Descargar cambios del repositorio

```bash
git pull
```

---

# Problemas comunes

## Error: flask_cors no encontrado

Instalar:

```bash
pip install flask-cors
```

---

## Error: No module named flask

Instalar:

```bash
pip install flask
```

---

## Error: Address already in use

El puerto 5002 está siendo utilizado por otra aplicación.

Modificar en `app.py`:

```python
app.run(debug=True, port=5002)
```

---

## Error de CORS

CORS ya se encuentra habilitado en `app.py`:

```python
CORS(app)
```

---

# Notas importantes

- Webpay está configurado en ambiente QA
- Los precios en USD se calculan automáticamente mediante tasa de cambio
- Las órdenes de compra utilizan timestamp para garantizar unicidad
- CORS se encuentra habilitado para permitir consumo desde `ferremas-mvp`
- No subir carpeta `venv/`
- No subir archivos de pruebas internas

---