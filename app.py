from flask import Flask, jsonify

app = Flask(__name__)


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


if __name__ == '__main__':
    app.run(debug=True)