"""
AnimaMind - Rutas del Chat
Powered by Groq + Llama 3.3 70B
"""
from flask import Blueprint, request, jsonify
from services.ai_service import get_ai_response       # ← nuevo servicio limpio
from utils.emotion_detector import detect_emotion
from utils.sanitizer import sanitize_input, validate_message

chat_bp = Blueprint('chat', __name__)


@chat_bp.route('/chat', methods=['POST'])
def chat():
    """
    Endpoint principal del chatbot.
    Recibe mensaje y retorna respuesta de Llama 3.3 via Groq.

    Body JSON:
        message (str): Mensaje del usuario.
        history (list): Historial de conversación [{role, content}].

    Returns:
        JSON con respuesta, emoción detectada y metadata.
    """
    data = request.get_json(silent=True)

    # Validar payload
    valid, error_msg = validate_message(data)
    if not valid:
        return jsonify({'error': error_msg}), 400

    # Sanitizar mensaje
    message = sanitize_input(data.get('message', ''))
    if not message:
        return jsonify({'error': 'Mensaje inválido'}), 400

    # Sanitizar historial (máx. 20 mensajes)
    history = []
    for item in (data.get('history') or [])[-20:]:
        if isinstance(item, dict) and item.get('role') in ('user', 'assistant'):
            history.append({
                'role': item['role'],
                'content': sanitize_input(str(item.get('content', '')), max_length=1000)
            })

    # Detectar emoción
    emotion = detect_emotion(message)

    # Obtener respuesta de Groq / Llama 3.3
    response_text = get_ai_response(message, history, emotion)

    return jsonify({
        'response':      response_text,
        'emotion':       emotion.get('emotion', 'neutral'),
        'emotion_label': emotion.get('label', 'General'),
        'emotion_color': emotion.get('color', '#667eea'),
        'emotion_icon':  emotion.get('icon', '🧠')
    })


@chat_bp.route('/chat/health', methods=['GET'])
def chat_health():
    """Verifica que el servicio de chat está activo."""
    from services.ai_service import GROQ_API_KEY, GROQ_MODEL
    return jsonify({
        'status':   'ok',
        'service':  'AnimaMind Chat',
        'model':    GROQ_MODEL,
        'provider': 'Groq',
        'api_key':  '✅ Configurada' if GROQ_API_KEY else '❌ No configurada'
    })
