from flask import Flask, jsonify
from flask_cors import CORS
from controlador.divisa_controller import divisa_bp
from controlador.webpay_controller import webpay_bp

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


app.register_blueprint(divisa_bp)
app.register_blueprint(webpay_bp)


if __name__ == '__main__':
    app.run(debug=True, port=5002)