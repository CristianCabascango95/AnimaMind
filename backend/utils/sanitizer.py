"""
AnimaMind - Utilidades de Seguridad
Sanitización de inputs y protección contra XSS.
"""
import re
import html


def sanitize_input(text: str, max_length: int = 2000) -> str:
    """
    Sanitiza el input del usuario para prevenir XSS y ataques de inyección.
    
    Args:
        text: Texto del usuario.
        max_length: Longitud máxima permitida.
        
    Returns:
        Texto sanitizado.
    """
    if not text or not isinstance(text, str):
        return ''

    # Escapar caracteres HTML peligrosos
    text = html.escape(text)

    # Eliminar etiquetas HTML residuales
    text = re.sub(r'<[^>]+>', '', text)

    # Eliminar caracteres de control peligrosos
    text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', '', text)

    # Limitar longitud
    text = text[:max_length].strip()

    return text


def sanitize_query_param(param: str, max_length: int = 100) -> str:
    """Sanitiza parámetros de query string."""
    if not param or not isinstance(param, str):
        return ''
    # Solo permitir caracteres alfanuméricos, guiones y espacios
    param = re.sub(r'[^a-zA-Z0-9áéíóúñÁÉÍÓÚÑ\s\-_]', '', param)
    return param[:max_length].strip()


def validate_message(data: dict) -> tuple[bool, str]:
    """
    Valida el payload de un mensaje de chat.
    
    Returns:
        (válido, mensaje_error)
    """
    if not data:
        return False, 'Datos vacíos'

    message = data.get('message', '')
    if not message:
        return False, 'El mensaje no puede estar vacío'

    if len(message) > 2000:
        return False, 'El mensaje es demasiado largo (máximo 2000 caracteres)'

    history = data.get('history', [])
    if not isinstance(history, list):
        return False, 'El historial debe ser una lista'

    if len(history) > 50:
        return False, 'Historial demasiado largo'

    return True, ''
