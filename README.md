# AnimaMind 🧠

**AnimaMind** es un asistente psicológico inteligente impulsado por Inteligencia Artificial, diseñado para ofrecer apoyo emocional, orientación basada en Terapia Cognitivo-Conductual (TCC) y evaluaciones psicométricas. Es un proyecto desarrollado como tesis de grado técnico.

## 🚀 Características Principales

1. **Chat Bot Psicológico Inteligente (IA):**
   - Integración con modelos de IA avanzados (ej. Llama 3 vía Groq) para procesar lenguaje natural con un alto nivel de empatía.
   - Respuestas enfocadas en ayudar al usuario a entender sus emociones mediante heurísticas de TCC.
   
2. **Tests Psicológicos y Psicométricos:**
   - 11 evaluaciones estructuradas y validadas, divididas en 9 categorías (Ansiedad, TDAH, Personalidad, Relaciones, etc.).
   - Interfaz interactiva y cálculo automático de resultados.

3. **Perfil Emocional Dinámico:**
   - Registro de las emociones detectadas, tiempo de sesión y conteo de mensajes.
   - Historial de chat integrado para revisión rápida de conversaciones previas.

4. **Diseño de Interfaz Premium (UI/UX):**
   - Tema oscuro (Dark Mode) con estética "Glassmorphism".
   - Navegación asíncrona sin recargas de página (Single Page Application).
   - Micro-interacciones y diseño responsivo para móviles y escritorio.

## 🛠️ Stack Tecnológico

- **Frontend:** HTML5, CSS3 Vanilla, JavaScript Vanilla.
- **Backend:** Python 3, Flask, Flask-CORS.
- **IA y APIs:** Groq API (Llama 3.3 70B).
- **Despliegue:** Gunicorn, preparado para Render (Web Services).

## 💻 Instalación y Uso Local

1. Clona este repositorio:
   ```bash
   git clone https://github.com/CristianCabascango95/AnimaMind.git
   cd AnimaMind
   ```

2. Instala las dependencias de Python:
   ```bash
   pip install -r requirements.txt
   ```

3. Ejecuta la aplicación:
   ```bash
   python backend\app.py
   ```

4. Abre tu navegador en: `http://localhost:5000`

## 🌐 Despliegue en Producción (Render)

- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `cd backend && gunicorn app:app`
- **Variables de Entorno Requeridas:** `GROQ_API_KEY`

---
*Desarrollado por Cristian Cabascango.*
