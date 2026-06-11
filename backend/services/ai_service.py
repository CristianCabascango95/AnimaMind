"""
AnimaMind — Servicio de IA
Powered by Groq + Llama 3.3 70B (ultra rápido, gratuito)
"""
import os
import requests
from utils.emotion_detector import get_emotion_context

# ══════════════════════════════════════════════════════════════
# CONFIGURACIÓN
# ══════════════════════════════════════════════════════════════
GROQ_API_KEY = os.getenv('GROQ_API_KEY', '')
GROQ_URL     = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL   = "llama-3.3-70b-versatile"

# ══════════════════════════════════════════════════════════════
# SYSTEM PROMPT PSICOLÓGICO
# ══════════════════════════════════════════════════════════════
SYSTEM_PROMPT = """Eres AnimaMind, un asistente psicológico inteligente, empático y profesional especializado en:
- Psicología Cognitivo-Conductual (TCC/CBT)
- Psicometría y evaluación psicológica
- Psicología Diferencial
- Inteligencia Emocional y Mindfulness

DIRECTRICES:
1. Responde SIEMPRE en español, con calidez y profesionalismo
2. Valida los sentimientos ANTES de dar consejos
3. Usa lenguaje accesible, nunca condescendiente
4. Aplica técnicas de TCC: reestructuración cognitiva, activación conductual
5. NUNCA diagnostiques — eres apoyo, no sustituto del profesional de salud
6. Si detectas ideación suicida o crisis severa, deriva urgentemente a ayuda profesional
7. Haz preguntas abiertas para profundizar en la situación
8. Máximo 3-4 párrafos por respuesta — conciso pero completo
9. Comienza siempre validando/escuchando cuando hay carga emocional
10. Ofrece ejercicios prácticos breves (respiración, mindfulness, TCC) cuando sean apropiados"""


# ══════════════════════════════════════════════════════════════
# FUNCIÓN PRINCIPAL
# ══════════════════════════════════════════════════════════════
def get_ai_response(message: str, history: list, emotion: dict = None) -> str:
    """
    Obtiene respuesta de Llama 3.3 via Groq.
    Si Groq no está disponible, usa el motor empático local.
    """
    system = SYSTEM_PROMPT

    # Agregar contexto emocional al system prompt si se detectó emoción
    if emotion and emotion.get('emotion') not in ('neutral', None):
        ctx = get_emotion_context(emotion['emotion'])
        if ctx:
            system += f"\n\nCONTEXTO EMOCIONAL DETECTADO: {ctx}"

    # Construir mensajes
    messages = [{"role": "system", "content": system}]
    for msg in (history or [])[-16:]:
        role = msg.get('role', '')
        content = msg.get('content', '')
        if role in ('user', 'assistant') and content:
            messages.append({"role": role, "content": str(content)[:1000]})
    messages.append({"role": "user", "content": message})

    # Intentar Groq
    if GROQ_API_KEY:
        response = _call_groq(messages)
        if response:
            return response

    # Fallback: motor empático local (siempre funciona, sin internet)
    return _empathic_fallback(message, emotion)


def _call_groq(messages: list) -> str | None:
    """Llama a la API de Groq con Llama 3.3. Retorna texto o None si falla."""
    try:
        resp = requests.post(
            GROQ_URL,
            json={
                "model": GROQ_MODEL,
                "messages": messages,
                "temperature": 0.75,
                "max_tokens": 900,
                "top_p": 0.9
            },
            headers={
                "Authorization": f"Bearer {GROQ_API_KEY}",
                "Content-Type": "application/json"
            },
            timeout=20
        )

        if resp.status_code == 200:
            content = resp.json()['choices'][0]['message']['content']
            print(f"[AnimaMind] ✅ Groq OK — {len(content)} chars")
            return content
        else:
            print(f"[AnimaMind] ⚠️ Groq error {resp.status_code}: {resp.text[:150]}")
            return None

    except requests.Timeout:
        print("[AnimaMind] ⏱️ Groq timeout — usando fallback")
        return None
    except Exception as e:
        print(f"[AnimaMind] ❌ Groq excepción: {e}")
        return None


# ══════════════════════════════════════════════════════════════
# MOTOR EMPÁTICO LOCAL — Backup sin internet
# ══════════════════════════════════════════════════════════════
_rotation = {}

EMPATHIC_RESPONSES = {
    'saludo': [
        "¡Hola! Soy AnimaMind, tu asistente de bienestar mental. 🧠✨\n\nEstoy aquí para escucharte, acompañarte y ofrecerte herramientas basadas en Psicología Cognitivo-Conductual.\n\n¿Cómo estás hoy? ¿Hay algo en particular con lo que quieras que te acompañe?"
    ],
    'nombre': [
        "Me llamo **AnimaMind** 🧠 — de «ánima» (alma/mente en latín) y «mind» (mente en inglés).\n\nSoy tu asistente psicológico con IA, especializado en TCC, psicometría y orientación emocional. ¿En qué puedo ayudarte hoy?"
    ],
    'ansiedad': [
        "Entiendo lo que sientes — esa tensión y agitación interna pueden ser muy difíciles de manejar. Lo que sientes es completamente válido. 💙\n\nLa ansiedad es una respuesta natural de nuestro sistema nervioso que, cuando se activa en exceso, resulta agotadora. Prueba la **respiración 4-7-8**: inhala 4 seg → mantén 7 seg → exhala 8 seg. Repítela 3-4 veces.\n\n¿Puedes contarme qué situación específica está generando esta ansiedad?",
        "Lo que sientes tiene nombre, y nombrarlo ya es un primer paso. La ansiedad nos dice que algo en nuestro entorno o pensamientos percibe una amenaza — real o anticipada. 🌿\n\n¿Desde cuándo te sientes así? ¿Apareció de repente o llevas tiempo cargando con esta tensión?\n\nEstoy aquí para escucharte, sin prisa."
    ],
    'estres': [
        "Esa sensación de presión acumulada — querer gritar, el peso en la cabeza, no saber qué hacer — es el estrés crónico pidiendo salida. Tu cuerpo está comunicando algo importante. 💙\n\nPrueba el **método STOP**: Detente → Toma 3 respiraciones → Observa qué sientes en tu cuerpo → Procede con consciencia.\n\n¿Qué área está generando más presión ahora mismo: trabajo, relaciones, algo personal?",
        "El estrés no es debilidad — es la respuesta de un sistema que ha funcionado al máximo por demasiado tiempo. Merece atención, no ignorarse.\n\nHaz una lista mental de las **3 cosas que más te pesan** ahora. No para resolverlas, sino para sacarlas de tu cabeza y verlas con claridad.\n\n¿Qué es lo que más te agobia hoy?"
    ],
    'depresion': [
        "Gracias por compartir cómo te sientes. Ese peso, esa sensación de no poder — merece ser escuchado con calma. 🤍\n\nLa tristeza profunda tiene su propio ritmo y no siempre responde a consejos rápidos. A veces lo más valioso es simplemente tener un espacio para ser honestos sobre cómo estamos.\n\n¿Desde cuándo te sientes así? ¿Hay algo que lo haya desencadenado?",
        "Lo que sientes es real y válido. La tristeza, el vacío, las ganas de nada — son señales de que algo necesita atención y cuidado. 🤍\n\nEn TCC trabajamos con la **activación conductual**: pequeñas acciones que gradualmente cambian el estado emocional. No grandes cambios — pequeñísimos pasos.\n\n¿Hay alguna actividad pequeña que antes te diera alivio o disfrute?"
    ],
    'autoestima': [
        "Esa voz interna que critica y compara puede ser muy agotadora. La autoestima no es algo fijo — se construye y se reconstruye. 💜\n\nEn TCC trabajamos los **pensamientos automáticos negativos**: ¿Qué te dices cuando te sientes así? ¿«No soy suficiente», «siempre me equivoco»? Nombrarlos es el primer paso para cuestionarlos.\n\n¿Qué situación desencadenó este sentimiento hoy?"
    ],
    'relaciones': [
        "Las relaciones son uno de los territorios más complejos de nuestra vida emocional. Lo que describes suena a algo que pesa mucho.\n\n¿Es con tu pareja, familia, amigos? Cada vínculo tiene su dinámica propia.\n\nLas dificultades relacionales muchas veces nos enseñan sobre nuestros patrones de apego y comunicación. ¿Puedes contarme más?"
    ],
    'tecnicas': [
        "Te comparto la **respiración 4-7-8** para calma inmediata:\n\n1. 🌬️ Inhala por la nariz → **4 segundos**\n2. 🤐 Mantén el aire → **7 segundos**\n3. 😮‍💨 Exhala por la boca → **8 segundos**\n\nRepite 4 veces. También prueba el **box breathing**: 4 inhalar → 4 mantener → 4 exhalar → 4 pausa. Lo usan militares para el control del estrés.\n\n¿Cómo te sientes después de probarlo?"
    ],
    'general': [
        "Gracias por confiarme cómo te sientes. Estoy aquí para escucharte. 💙\n\n¿Puedes contarme un poco más sobre lo que está pasando? Cuanto más me cuentes, mejor podré acompañarte. No hay prisa.",
        "Lo escucho. Y quiero que sepas que lo que sientes — aunque sea difícil de explicar — es completamente válido.\n\n¿Qué está pasando en tu vida ahora mismo? ¿Algo concreto te está pesando, o es más una sensación difusa de malestar? Estoy aquí, sin juzgar.",
        "Tu bienestar importa. Para acompañarte mejor: **¿cuándo empezaste a sentirte así, qué crees que lo causó y cómo afecta tu día a día?**\n\nJuntos podemos explorar qué herramientas son más útiles para ti en este momento."
    ]
}


def _empathic_fallback(message: str, emotion: dict = None) -> str:
    """Motor empático local — detecta categoría y retorna respuesta rotativa."""
    global _rotation
    msg = message.lower()

    # Detectar categoría
    cat = 'general'
    if any(w in msg for w in ['hola', 'buenas', 'buenos', 'hey', 'hello', 'inicio']):
        cat = 'saludo'
    elif any(w in msg for w in ['cómo te llamas', 'como te llamas', 'tu nombre', 'quien eres', 'quién eres', 'qué eres', 'que eres']):
        cat = 'nombre'
    elif any(w in msg for w in ['respiraci', 'técnica', 'tecnica', 'ejercicio', 'relajar', 'calmar', 'meditaci']):
        cat = 'tecnicas'
    elif emotion and emotion.get('emotion') not in ('neutral', None):
        emo_map = {
            'ansiedad': 'ansiedad', 'estres': 'estres', 'estrés': 'estres',
            'depresion': 'depresion', 'depresión': 'depresion',
            'autoestima': 'autoestima', 'relaciones': 'relaciones'
        }
        cat = emo_map.get(emotion['emotion'], 'general')
    else:
        # Palabras clave como respaldo
        if any(w in msg for w in ['ansios', 'ansiedad', 'nervios', 'pánico', 'angustia', 'miedo']):
            cat = 'ansiedad'
        elif any(w in msg for w in ['grit', 'presion', 'presión', 'agobiad', 'abrumad', 'saturad', 'estresad']):
            cat = 'estres'
        elif any(w in msg for w in ['triste', 'llorar', 'vacío', 'vacio', 'solo', 'sola', 'nadie', 'deprimid']):
            cat = 'depresion'
        elif any(w in msg for w in ['no valgo', 'inútil', 'fracaso', 'vergüenza', 'inseguro', 'autoestima']):
            cat = 'autoestima'
        elif any(w in msg for w in ['pareja', 'novio', 'novia', 'familia', 'relación', 'ruptura', 'divorcio']):
            cat = 'relaciones'

    responses = EMPATHIC_RESPONSES.get(cat, EMPATHIC_RESPONSES['general'])
    idx = _rotation.get(cat, 0)
    result = responses[idx % len(responses)]
    _rotation[cat] = idx + 1
    return result
