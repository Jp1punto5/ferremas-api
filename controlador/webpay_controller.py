from flask import Blueprint, jsonify, request
from modelo.webpay_model import (
    crear_transaccion,
    confirmar_transaccion
)

webpay_bp = Blueprint('webpay', __name__)

@webpay_bp.route('/crear-pago', methods=['POST'])
def crear_pago():
    """
    Crea una nueva transacción en Webpay.
    
    Body JSON esperado:
    {
        "buy_order": "ORD123",
        "session_id": "SESS123",
        "amount": 10000,
        "return_url": "http://localhost:5003/pago-confirmado"
    }
    """
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "No se envió JSON"}), 400
        
        buy_order = data.get('buy_order')
        session_id = data.get('session_id')
        amount = data.get('amount')
        return_url = data.get('return_url')
        
        # Validaciones
        if not all([buy_order, session_id, amount, return_url]):
            return jsonify({
                "error": "Faltan parámetros requeridos",
                "requeridos": ["buy_order", "session_id", "amount", "return_url"]
            }), 400
        
        if not isinstance(amount, (int, float)) or amount <= 0:
            return jsonify({"error": "El monto debe ser un número positivo"}), 400
        
        response = crear_transaccion(
            buy_order,
            session_id,
            int(amount),
            return_url
        )
        
        return jsonify(response), 200
    
    except Exception as e:
        return jsonify({
            "error": f"Error al crear transacción: {str(e)}",
            "tipo": type(e).__name__
        }), 500


@webpay_bp.route('/confirmar', methods=['POST'])
def confirmar_pago():
    """
    Confirma una transacción de Webpay usando el token recibido.
    
    Body esperado (form-data):
    - token_ws: Token recibido desde Webpay
    """
    try:
        token = request.form.get("token_ws")
        
        if not token:
            return jsonify({"error": "Token no recibido"}), 400
        
        response = confirmar_transaccion(token)
        
        if response.get("status") == "AUTHORIZED":
            return jsonify({
                "success": True,
                "estado": response.get("status"),
                "orden": response.get("buy_order"),
                "monto": response.get("amount"),
                "codigo_respuesta": response.get("response_code"),
                "autorizacion": response.get("authorization_code")
            }), 200
        else:
            return jsonify({
                "success": False,
                "estado": response.get("status"),
                "codigo_respuesta": response.get("response_code")
            }), 400
    
    except Exception as e:
        return jsonify({
            "error": f"Error al confirmar transacción: {str(e)}",
            "tipo": type(e).__name__
        }), 500