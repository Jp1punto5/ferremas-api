# Ferremas API

API de servicios externos para el MVP Ferremas.

## Objetivo

Centralizar las integraciones externas del sistema Ferremas.

## Tecnologías utilizadas

- Python
- Flask
- API REST
- Arquitectura MVC

## Arquitectura

El proyecto utiliza arquitectura MVC:

- MODELO
- CONTROLADOR

## Crear entorno virtual

```bash
python -m venv venv
```

## Activar entorno virtual

### PowerShell

```bash
.\venv\Scripts\activate
```

## Instalar dependencias

```bash
pip install flask
```

## Generar archivo requirements.txt

```bash
pip freeze > requirements.txt
```

## Instalar dependencias desde requirements.txt

```bash
pip install -r requirements.txt
```

## Ejecutar proyecto

```bash
python app.py
```

## Estructura del proyecto

```txt
Repo - API/
│
├── CONTROLADOR/
│
├── MODELO/
│
├── venv/
│
├── app.py
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```

## Funcionalidades futuras

- Integración WebPay
- Conversión de divisas CLP/USD
- Validación de pagos
- Integración servicios externos