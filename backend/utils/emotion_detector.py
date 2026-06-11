"""
AnimaMind - Detector de Emociones
Analiza texto del usuario para identificar estado emocional dominante.
"""

# Mapa de emociones con palabras clave en español
EMOTION_MAP = {
    'ansiedad': {
        'keywords': [
            'ansioso', 'ansiedad', 'angustia', 'nervios', 'nervioso', 'preocupado',
            'preocupación', 'miedo', 'pánico', 'terror', 'fobia', 'taquicardia',
            'agitado', 'inquieto', 'intranquilo', 'tensión', 'tenso', 'acelerado',
            'no puedo respirar', 'me ahogo', 'angustiado', 'alarmado'
        ],
        'color': '#f59e0b',
        'icon': '😰',
        'label': 'Ansiedad'
    },
    'depresion': {
        'keywords': [
            'deprimido', 'depresión', 'tristeza', 'triste', 'sin ganas', 'vacío',
            'melancolía', 'melancólico', 'lloro', 'llorando', 'sin esperanza',
            'inútil', 'fracasado', 'cansado de todo', 'no quiero nada', 'dolor',
            'soledad', 'solo', 'nadie me entiende', 'sin valor', 'sin sentido',
            'desolado', 'abatido', 'hundido', 'desesperado', 'desesperanza'
        ],
        'color': '#6366f1',
        'icon': '😔',
        'label': 'Depresión'
    },
    'estres': {
        'keywords': [
            'estrés', 'estresado', 'agobiado', 'sobrecargado', 'burnout', 'agotado',
            'exhaust', 'no puedo más', 'demasiado trabajo', 'presión', 'saturado',
            'desbordado', 'abrumado', 'sin tiempo', 'urgente', 'deadline',
            'responsabilidades', 'carga', 'pesado', 'insomnio por trabajo'
        ],
        'color': '#ef4444',
        'icon': '😤',
        'label': 'Estrés'
    },
    'autoestima': {
        'keywords': [
            'autoestima', 'inseguro', 'inseguridad', 'no valgo', 'me odio',
            'feo', 'inútil', 'inferior', 'menos que', 'comparar', 'envidia',
            'complejo', 'vergüenza', 'me avergüenzo', 'ridículo', 'tonto',
            'fracaso', 'no soy suficiente', 'no merezco', 'culpa', 'culpable',
            'síndrome del impostor', 'impostora'
        ],
        'color': '#8b5cf6',
        'icon': '💔',
        'label': 'Autoestima'
    },
    'relaciones': {
        'keywords': [
            'pareja', 'novio', 'novia', 'esposo', 'esposa', 'relación', 'ruptura',
            'separación', 'divorcio', 'infidelidad', 'celos', 'abandono', 'traición',
            'amor', 'desamor', 'ex', 'familia', 'padres', 'madre', 'padre',
            'hijos', 'amigos', 'amistad', 'conflicto', 'pelea', 'discusión',
            'tóxico', 'manipulación', 'dependencia afectiva'
        ],
        'color': '#ec4899',
        'icon': '💞',
        'label': 'Relaciones'
    },
    'personalidad': {
        'keywords': [
            'personalidad', 'carácter', 'temperamento', 'introvertido', 'extrovertido',
            'quién soy', 'identidad', 'me conozco', 'comportamiento', 'hábitos',
            'big five', 'mbti', 'enneagrama', 'disc', 'empatía', 'narcisismo',
            'hipersensible', 'perfeccionista', 'procrastinar', 'procrastinación'
        ],
        'color': '#14b8a6',
        'icon': '🧩',
        'label': 'Personalidad'
    },
    'motivacion': {
        'keywords': [
            'motivación', 'motivado', 'sin motivación', 'metas', 'objetivos',
            'propósito', 'sentido', 'dirección', 'futuro', 'sueños', 'éxito',
            'productividad', 'procrastino', 'no avanzo', 'estancado', 'bloqueado',
            'fuerza de voluntad', 'disciplina', 'hábitos'
        ],
        'color': '#f97316',
        'icon': '🚀',
        'label': 'Motivación'
    },
    'neutral': {
        'keywords': [],
        'color': '#667eea',
        'icon': '🧠',
        'label': 'General'
    }
}


def detect_emotion(text: str) -> dict:
    """
    Detecta la emoción dominante en el texto del usuario.
    
    Args:
        text: Texto del usuario en español.
        
    Returns:
        dict con 'emotion', 'color', 'icon', 'label' de la emoción detectada.
    """
    if not text:
        return {**EMOTION_MAP['neutral'], 'emotion': 'neutral'}

    text_lower = text.lower()
    scores = {}

    for emotion, data in EMOTION_MAP.items():
        if emotion == 'neutral':
            continue
        score = sum(1 for kw in data['keywords'] if kw in text_lower)
        if score > 0:
            scores[emotion] = score

    if not scores:
        return {**EMOTION_MAP['neutral'], 'emotion': 'neutral'}

    # Retornar la emoción con mayor puntuación
    dominant = max(scores, key=scores.get)
    return {**EMOTION_MAP[dominant], 'emotion': dominant}


def get_emotion_context(emotion: str) -> str:
    """
    Retorna contexto adicional para el system prompt basado en la emoción detectada.
    """
    contexts = {
        'ansiedad': "El usuario está experimentando ansiedad. Sé especialmente calmado, usa técnicas de grounding y respiración. Valida sus sentimientos antes de dar consejos.",
        'depresion': "El usuario muestra signos de tristeza o depresión. Sé muy empático, no minimices su dolor. Valida, acompaña y sugiere buscar apoyo profesional si es severo.",
        'estres': "El usuario está estresado o agobiado. Ayúdale a identificar fuentes de estrés y ofrece técnicas prácticas de manejo del estrés.",
        'autoestima': "El usuario tiene dificultades con su autoestima. Refuerza positivamente, usa técnicas cognitivo-conductuales para reestructurar pensamientos negativos.",
        'relaciones': "El usuario tiene problemas relacionales. Ayúdale a entender dinámicas de apego y comunicación asertiva.",
        'personalidad': "El usuario quiere conocerse mejor. Explora su tipo de personalidad con curiosidad y sin juicio.",
        'motivacion': "El usuario tiene problemas de motivación. Explora sus valores y metas, usa técnicas de activación conductual.",
        'neutral': "Responde de manera profesional y empática sobre cualquier tema psicológico."
    }
    return contexts.get(emotion, contexts['neutral'])
