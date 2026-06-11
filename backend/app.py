"""
AnimaMind - Backend Principal Flask
Plataforma de Chatbot Psicológico Inteligente
"""
import os
from flask import Flask, send_from_directory, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Ruta absoluta al frontend
FRONTEND_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), '..', 'frontend')
)

# Importar blueprints de rutas
from routes.chat import chat_bp
from routes.tests import tests_bp

# Crear la app SIN static_folder para evitar conflictos de rutas
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'animamind-dev-key')
app.config['JSON_AS_ASCII'] = False

# Habilitar CORS globalmente para rutas /api/*
CORS(app, resources={r"/api/*": {"origins": "*"}})

# ══════════════════════════════════════════════════════════════
# BLUEPRINTS — registrados primero para garantizar prioridad
# sobre el catch-all del frontend
# ══════════════════════════════════════════════════════════════
app.register_blueprint(chat_bp,     url_prefix='/api')
app.register_blueprint(tests_bp,    url_prefix='/api')


# ══════════════════════════════════════════════════════════════
# RUTAS DE FRONTEND — sirven index.html y archivos estáticos
# ══════════════════════════════════════════════════════════════
@app.route('/')
def serve_index():
    """Sirve la SPA principal."""
    return send_from_directory(FRONTEND_DIR, 'index.html')


@app.route('/css/<path:filename>')
def serve_css(filename):
    return send_from_directory(os.path.join(FRONTEND_DIR, 'css'), filename)


@app.route('/js/<path:filename>')
def serve_js(filename):
    return send_from_directory(os.path.join(FRONTEND_DIR, 'js'), filename)


@app.route('/assets/<path:filename>')
def serve_assets(filename):
    return send_from_directory(os.path.join(FRONTEND_DIR, 'assets'), filename)


# ══════════════════════════════════════════════════════════════
# MANEJADORES DE ERROR
# ══════════════════════════════════════════════════════════════
@app.errorhandler(404)
def not_found(e):
    return jsonify({'error': 'Recurso no encontrado', 'status': 404}), 404


@app.errorhandler(500)
def server_error(e):
    return jsonify({'error': 'Error interno del servidor', 'status': 500}), 500


# ══════════════════════════════════════════════════════════════
# INICIO
# ══════════════════════════════════════════════════════════════
if __name__ == '__main__':
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
    print("[AnimaMind] Backend iniciando...")
    print(f"[AnimaMind] Frontend desde: {FRONTEND_DIR}")
    print("[AnimaMind] Accede en: http://localhost:5000")
    print("[AnimaMind] API Chat:     POST http://localhost:5000/api/chat")
    print("[AnimaMind] API Tests:    GET  http://localhost:5000/api/tests")
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
