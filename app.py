from flask import Flask, jsonify, request
from flask_cors import CORS
from controlador.divisa_controller import divisa_bp
from controlador.webpay_controller import webpay_bp

# Importar modelos y utilidades para exponer los endpoints de productos/usuarios
from modelo.producto_model import (
    obtener_productos,
    obtener_producto,
    listar_productos_categoria,
    actualizar_precio_usd,
    actualizar_todos_precios_usd
)
from modelo.usuario_model import (
    obtener_usuario_por_correo,
    validar_login,
    registrar_usuario
)
from modelo.utils import formato_producto, respuesta_error, respuesta_exito

app = Flask(__name__)
CORS(app)  # Habilitar CORS para todas las rutas


@app.route('/')
def home():
    return jsonify({
        "mensaje": "Ferremas API funcionando correctamente"
    })


@app.route('/health')
def health():
    return jsonify({
        "status": "online",
        "api": "Ferremas API"
    })


# =========================
# Registrar blueprints existentes
# =========================
app.register_blueprint(divisa_bp)
app.register_blueprint(webpay_bp)


# =========================
# ENDPOINTS DE PRODUCTOS Y USUARIOS (migrados desde ferremas-mvp)
# =========================

@app.route('/productos')
def productos():
    try:
        productos = obtener_productos()
        lista_productos = [formato_producto(p) for p in productos]
        return jsonify(lista_productos), 200
    except Exception as e:
        resp, code = respuesta_error(f"Error obteniendo productos: {str(e)}", 500)
        return jsonify(resp), code


@app.route('/productos/<codigo_producto>')
def producto_individual(codigo_producto):
    try:
        producto = obtener_producto(codigo_producto)
        if producto:
            return jsonify(formato_producto(producto)), 200
        resp, code = respuesta_error("Producto no encontrado", 404)
        return jsonify(resp), code
    except Exception as e:
        resp, code = respuesta_error(f"Error: {str(e)}", 500)
        return jsonify(resp), code


@app.route('/productos/categoria/<categoria>')
def productos_por_categoria(categoria):
    try:
        productos = listar_productos_categoria(categoria)
        lista_productos = [formato_producto(p) for p in productos]
        return jsonify(lista_productos), 200
    except Exception as e:
        resp, code = respuesta_error(f"Error: {str(e)}", 500)
        return jsonify(resp), code


@app.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        if not data:
            resp, code = respuesta_error("Datos inválidos", 400)
            return jsonify(resp), code

        correo = data.get('correo')
        clave = data.get('clave')

        if not correo or not clave:
            resp, code = respuesta_error("Correo y contraseña requeridos", 400)
            return jsonify(resp), code

        usuario = validar_login(correo, clave)
        if usuario:
            return jsonify({
                "success": True,
                "usuario": usuario["nombre_completo"] if isinstance(usuario, dict) else usuario['nombre_completo'],
                "rol": usuario["rol"] if isinstance(usuario, dict) else usuario['rol']
            }), 200

        resp, code = respuesta_error("Correo o contraseña incorrectos", 401)
        return jsonify(resp), code

    except Exception as e:
        resp, code = respuesta_error(f"Error en login: {str(e)}", 500)
        return jsonify(resp), code


@app.route('/registro', methods=['POST'])
def registro():
    try:
        datos = request.get_json()
        if not datos:
            resp, code = respuesta_error("Datos inválidos", 400)
            return jsonify(resp), code

        nombre_completo = datos.get('nombre_completo')
        correo = datos.get('correo')
        telefono = datos.get('telefono')
        password = datos.get('password')

        if not all([nombre_completo, correo, telefono, password]):
            resp, code = respuesta_error("Todos los campos son requeridos", 400)
            return jsonify(resp), code

        usuario_existente = obtener_usuario_por_correo(correo)
        if usuario_existente:
            resp, code = respuesta_error("El correo ya está registrado", 400)
            return jsonify(resp), code

        registrar_usuario(nombre_completo, correo, telefono, password)
        resp, code = respuesta_exito(data=None, mensaje="Usuario registrado correctamente")
        return jsonify(resp), code

    except Exception as e:
        resp, code = respuesta_error(f"Error en registro: {str(e)}", 500)
        return jsonify(resp), code


@app.route('/actualizar-precios-usd', methods=['POST'])
def actualizar_precios_endpoint():
    try:
        data = request.get_json()
        if not data:
            resp, code = respuesta_error("Datos inválidos", 400)
            return jsonify(resp), code

        tasa_cambio = data.get('tasa_cambio')
        if not tasa_cambio or tasa_cambio <= 0:
            resp, code = respuesta_error("Tasa de cambio inválida", 400)
            return jsonify(resp), code

        resultado = actualizar_todos_precios_usd(tasa_cambio)
        return jsonify(resultado), 200 if resultado['success'] else 500

    except Exception as e:
        resp, code = respuesta_error(f"Error al actualizar precios: {str(e)}", 500)
        return jsonify(resp), code


@app.route('/actualizar-precio-usd/<codigo_producto>', methods=['POST'])
def actualizar_precio_individual(codigo_producto):
    try:
        data = request.get_json()
        if not data:
            resp, code = respuesta_error("Datos inválidos", 400)
            return jsonify(resp), code

        tasa_cambio = data.get('tasa_cambio')
        if not tasa_cambio or tasa_cambio <= 0:
            resp, code = respuesta_error("Tasa de cambio inválida", 400)
            return jsonify(resp), code

        exito = actualizar_precio_usd(codigo_producto, tasa_cambio)
        if exito:
            producto = obtener_producto(codigo_producto)
            if producto:
                return jsonify({
                    "success": True,
                    "mensaje": "Precio USD actualizado",
                    "producto": formato_producto(producto)
                }), 200
            resp, code = respuesta_error("Producto no encontrado después de actualizar", 404)
            return jsonify(resp), code

        resp, code = respuesta_error("No se pudo actualizar el precio", 500)
        return jsonify(resp), code

    except Exception as e:
        resp, code = respuesta_error(f"Error: {str(e)}", 500)
        return jsonify(resp), code


if __name__ == '__main__':
    app.run(debug=True, port=5002)