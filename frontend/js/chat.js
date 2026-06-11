/**
 * AnimaMind — Chat Psicológico Inteligente
 * Maneja el envío de mensajes, respuestas de IA, efectos de escritura y detección emocional.
 */

// ============================================================
// ESTADO DEL CHAT
// ============================================================
const ChatState = {
  history: [],         // Historial de mensajes [{role, content}]
  isLoading: false,    // Si estamos esperando respuesta
  lastEmotion: null    // Última emoción detectada
};

// ============================================================
// REFERENCIAS DOM
// ============================================================
let messagesArea, chatTextarea, sendBtn, typingIndicator, welcomeChat;

// ============================================================
// INICIALIZACIÓN
// ============================================================
document.addEventListener('DOMContentLoaded', () => {
  messagesArea    = document.getElementById('messagesArea');
  chatTextarea    = document.getElementById('chatTextarea');
  sendBtn         = document.getElementById('sendBtn');
  typingIndicator = document.getElementById('typingIndicator');
  welcomeChat     = document.getElementById('welcomeChat');

  // Eventos del textarea
  chatTextarea.addEventListener('keydown', handleKeyDown);
  chatTextarea.addEventListener('input', autoResizeTextarea);

  // Botón de enviar
  sendBtn.addEventListener('click', handleSend);

  // Sugerencias rápidas
  document.querySelectorAll('.suggestion-chip').forEach(chip => {
    chip.addEventListener('click', () => {
      const msg = chip.getAttribute('data-msg');
      if (msg) {
        chatTextarea.value = msg;
        handleSend();
      }
    });
  });
});

// ============================================================
// MANEJO DE ENVÍO
// ============================================================
function handleKeyDown(e) {
  // Enter sin shift → enviar
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault();
    handleSend();
  }
}

async function handleSend() {
  const message = chatTextarea.value.trim();
  if (!message || ChatState.isLoading) return;

  // Ocultar bienvenida
  if (welcomeChat && !welcomeChat.classList.contains('hidden')) {
    welcomeChat.style.display = 'none';
    welcomeChat.classList.add('hidden');
  }

  // Limpiar textarea
  chatTextarea.value = '';
  autoResizeTextarea();

  // Mostrar mensaje del usuario
  appendMessage('user', message);

  // Actualizar historial y contador
  ChatState.history.push({ role: 'user', content: message });
  window.AnimaMind.chatHistory.push({ role: 'user', content: message });
  window.AnimaMind.messageCount++;

  // Estado de carga
  setLoading(true);

  try {
    const response = await fetch('/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        message: message,
        history: ChatState.history.slice(-20) // Enviar últimos 20 mensajes
      })
    });

    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }

    const data = await response.json();

    // Actualizar indicador de emoción
    if (data.emotion && data.emotion !== 'neutral') {
      updateEmotionIndicator(data.emotion_icon, data.emotion_label, data.emotion_color);
      ChatState.lastEmotion = data;
      window.AnimaMind.emotionLog.push({
        emotion: data.emotion,
        label: data.emotion_label,
        icon: data.emotion_icon,
        color: data.emotion_color,
        timestamp: new Date().toISOString()
      });
    }

    // Mostrar respuesta del bot
    const botResponse = data.response || 'Lo siento, no pude generar una respuesta.';
    appendMessage('bot', botResponse, data);

    // Agregar al historial
    ChatState.history.push({ role: 'assistant', content: botResponse });
    window.AnimaMind.chatHistory.push({ role: 'assistant', content: botResponse });

  } catch (error) {
    console.error('Error al enviar mensaje:', error);
    appendMessage('bot', '⚠️ Hubo un error al conectar con el asistente. Por favor, verifica que el servidor esté ejecutándose e intenta de nuevo.', null, true);
  } finally {
    setLoading(false);
  }
}

// ============================================================
// RENDERIZADO DE MENSAJES
// ============================================================
function appendMessage(role, content, metadata = null, isError = false) {
  const wrapper = document.createElement('div');
  wrapper.className = `message-wrapper ${role}`;

  const avatar = document.createElement('div');
  avatar.className = 'message-avatar';
  avatar.textContent = role === 'user' ? '👤' : '🧠';

  const bubbleContainer = document.createElement('div');
  bubbleContainer.style.display = 'flex';
  bubbleContainer.style.flexDirection = 'column';
  bubbleContainer.style.gap = '4px';
  if (role === 'user') bubbleContainer.style.alignItems = 'flex-end';

  const bubble = document.createElement('div');
  bubble.className = 'message-bubble';

  if (isError) {
    bubble.style.background = 'rgba(239, 68, 68, 0.1)';
    bubble.style.borderColor = 'rgba(239, 68, 68, 0.3)';
    bubble.textContent = content;
  } else if (role === 'bot') {
    bubble.innerHTML = `<p>${markdownToHtml(content)}</p>`;
  } else {
    bubble.textContent = content;
  }

  // Metadata: tiempo y emoción
  const meta = document.createElement('div');
  meta.className = 'message-meta';

  const time = document.createElement('span');
  time.className = 'message-time';
  time.textContent = new Date().toLocaleTimeString('es-ES', { hour: '2-digit', minute: '2-digit' });
  meta.appendChild(time);

  // Badge de emoción para mensajes del bot
  if (role === 'bot' && metadata?.emotion && metadata.emotion !== 'neutral') {
    const emotionTag = document.createElement('span');
    emotionTag.className = 'emotion-tag';
    emotionTag.style.color = metadata.emotion_color;
    emotionTag.style.borderColor = metadata.emotion_color + '40';
    emotionTag.style.background = metadata.emotion_color + '15';
    emotionTag.textContent = `${metadata.emotion_icon} ${metadata.emotion_label}`;
    meta.appendChild(emotionTag);
  }

  // ── Botón 🔊 de voz para respuestas del bot ──
  if (role === 'bot' && !isError && window.Voice && window.speechSynthesis) {
    const voiceBtn = document.createElement('button');
    voiceBtn.className  = 'msg-voice-btn';
    voiceBtn.innerHTML  = '🔊';
    voiceBtn.title      = 'Escuchar respuesta';
    voiceBtn.style.cssText = [
      'background: none',
      'border: 1px solid var(--border-color)',
      'border-radius: 20px',
      'padding: 2px 8px',
      'font-size: 0.75rem',
      'cursor: pointer',
      'color: var(--text-muted)',
      'transition: all 0.2s',
      'margin-left: 4px',
      'line-height: 1.6'
    ].join(';');
    voiceBtn.onmouseover = () => voiceBtn.style.borderColor = '#667eea';
    voiceBtn.onmouseout  = () => voiceBtn.style.borderColor = 'var(--border-color)';
    voiceBtn.addEventListener('click', () => {
      window.Voice.toggle(content, voiceBtn);
    });
    meta.appendChild(voiceBtn);
  }

  bubbleContainer.appendChild(bubble);
  bubbleContainer.appendChild(meta);

  wrapper.appendChild(avatar);
  wrapper.appendChild(bubbleContainer);

  // Añadir mensaje al área — siempre antes del indicador de escritura
  if (typingIndicator && typingIndicator.parentNode === messagesArea) {
    messagesArea.insertBefore(wrapper, typingIndicator);
  } else {
    messagesArea.appendChild(wrapper);
  }
  scrollToBottom();
}

// ============================================================
// UTILIDADES DEL CHAT
// ============================================================
function setLoading(loading) {
  ChatState.isLoading = loading;
  sendBtn.disabled = loading;
  chatTextarea.disabled = loading;

  if (loading) {
    // Mover el indicador al final de messagesArea y mostrarlo
    messagesArea.appendChild(typingIndicator);
    typingIndicator.classList.add('active');
    scrollToBottom();
  } else {
    typingIndicator.classList.remove('active');
  }
}

function scrollToBottom() {
  setTimeout(() => {
    messagesArea.scrollTop = messagesArea.scrollHeight;
  }, 50);
}

function autoResizeTextarea() {
  chatTextarea.style.height = 'auto';
  chatTextarea.style.height = Math.min(chatTextarea.scrollHeight, 140) + 'px';
}

function updateEmotionIndicator(icon, label, color) {
  const indicator = document.getElementById('emotionIndicator');
  const iconEl = document.getElementById('emotionIcon');
  const textEl = document.getElementById('emotionText');

  if (indicator && iconEl && textEl) {
    iconEl.textContent = icon;
    textEl.textContent = label;
    indicator.style.display = 'flex';
    indicator.style.borderColor = color + '60';
    indicator.style.color = color;
  }
}

// Exportar para uso desde profile.js y tests.js
window.ChatState  = ChatState;
window.handleSend = handleSend;
