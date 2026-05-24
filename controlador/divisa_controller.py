from flask import Blueprint, jsonify
from modelo.divisa_model import obtener_dolar

divisa_bp = Blueprint('divisa', __name__)

@divisa_bp.route('/dolar', methods=['GET'])
def dolar():
    data = obtener_dolar()

    if data:
        return jsonify({
            "fecha": data["fecha"],
            "valor": data["valor"]
        })
        
    return jsonify({
        "error": "No se pudo obtener valor del dólar"
    }), 500