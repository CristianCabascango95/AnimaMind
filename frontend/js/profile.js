/**
 * AnimaMind — Perfil del Usuario
 * Muestra estadísticas emocionales, historial de chat y recomendaciones.
 */

// ============================================================
// ACTUALIZAR PERFIL
// ============================================================
function updateProfile() {
  const state = window.AnimaMind;
  if (!state) return;

  // Contador de mensajes
  const msgCountEl = document.getElementById('profileMsgCount');
  if (msgCountEl) msgCountEl.textContent = state.messageCount || 0;

  // Tiempo de sesión en minutos
  const sessionTimeEl = document.getElementById('profileSessionTime');
  if (sessionTimeEl) {
    const minutes = Math.floor((Date.now() - state.sessionStart) / 60000);
    sessionTimeEl.textContent = minutes || '< 1';
  }

  // Emoción más frecuente
  const topEmotionEl = document.getElementById('profileTopEmotion');
  if (topEmotionEl && state.emotionLog.length > 0) {
    const counts = {};
    state.emotionLog.forEach(e => {
      counts[e.emotion] = (counts[e.emotion] || 0) + 1;
    });
    const topEmotion = Object.entries(counts).sort((a, b) => b[1] - a[1])[0];
    if (topEmotion) {
      const log = state.emotionLog.find(e => e.emotion === topEmotion[0]);
      topEmotionEl.textContent = log ? `${log.icon} ${log.label}` : '—';
    }
  }

  // Actualizar mapa emocional
  renderEmotionMap();

  // Actualizar historial de chat en perfil
  renderChatHistoryProfile();
}

// ============================================================
// MAPA EMOCIONAL
// ============================================================
function renderEmotionMap() {
  const container = document.getElementById('emotionHistory');
  if (!container) return;

  const emotionLog = window.AnimaMind?.emotionLog || [];

  if (emotionLog.length === 0) {
    container.innerHTML = '<p style="color:var(--text-muted); font-size:var(--font-size-sm);">Inicia una conversación para ver tu mapa emocional.</p>';
    return;
  }

  // Calcular frecuencias
  const counts = {};
  emotionLog.forEach(e => {
    if (!counts[e.emotion]) {
      counts[e.emotion] = { ...e, count: 0 };
    }
    counts[e.emotion].count++;
  });

  const maxCount = Math.max(...Object.values(counts).map(c => c.count));

  const html = Object.values(counts).map(emotion => {
    const percentage = Math.round((emotion.count / maxCount) * 100);
    return `
      <div style="display:flex; flex-direction:column; gap:var(--space-1);">
        <div style="display:flex; justify-content:space-between; align-items:center;">
          <span style="font-size:var(--font-size-sm); font-weight:600; display:flex; align-items:center; gap:var(--space-2);">
            <span>${emotion.icon}</span>
            <span style="color:var(--text-primary);">${emotion.label}</span>
          </span>
          <span style="font-size:var(--font-size-xs); color:var(--text-muted);">${emotion.count} veces</span>
        </div>
        <div style="height:8px; background:var(--border-color); border-radius:var(--radius-full); overflow:hidden;">
          <div style="
            height:100%;
            width:${percentage}%;
            background:${emotion.color};
            border-radius:var(--radius-full);
            transition: width 0.8s ease;
          "></div>
        </div>
      </div>
    `;
  }).join('');

  container.innerHTML = html;
}

// ============================================================
// HISTORIAL DE CHAT EN PERFIL
// ============================================================
function renderChatHistoryProfile() {
  const container = document.getElementById('chatHistoryProfile');
  if (!container) return;

  const history = window.AnimaMind?.chatHistory || [];

  if (history.length === 0) {
    container.innerHTML = '<p style="color:var(--text-muted); font-size:var(--font-size-sm);">No hay mensajes en el historial.</p>';
    return;
  }

  // Mostrar últimos 20 mensajes
  const recent = history.slice(-20);

  container.innerHTML = recent.map(msg => {
    const isUser = msg.role === 'user';
    const shortContent = msg.content.length > 150
      ? msg.content.substring(0, 150) + '...'
      : msg.content;

    return `
      <div style="
        display:flex;
        gap:var(--space-3);
        padding:var(--space-3);
        border-radius:var(--radius-md);
        background:${isUser ? 'rgba(102,126,234,0.08)' : 'var(--bg-input)'};
        border:1px solid var(--border-color);
        align-items:flex-start;
      ">
        <span style="font-size:1.2rem; flex-shrink:0;">${isUser ? '👤' : '🧠'}</span>
        <div style="flex:1; min-width:0;">
          <span style="font-size:0.7rem; font-weight:700; color:${isUser ? '#a78bfa' : '#22c55e'}; text-transform:uppercase; letter-spacing:0.05em;">
            ${isUser ? 'Tú' : 'AnimaMind'}
          </span>
          <p style="font-size:var(--font-size-xs); color:var(--text-secondary); margin-top:2px; line-height:1.5; word-break:break-word;">
            ${escapeProfile(shortContent)}
          </p>
        </div>
      </div>
    `;
  }).join('');

  // Auto-scroll al final
  container.scrollTop = container.scrollHeight;
}

// ============================================================
// LIMPIAR HISTORIAL
// ============================================================
function clearChatHistory() {
  if (!confirm('¿Deseas limpiar el historial de esta sesión?')) return;

  window.AnimaMind.chatHistory = [];
  window.AnimaMind.emotionLog = [];
  window.AnimaMind.messageCount = 0;

  if (window.ChatState) {
    window.ChatState.history = [];
  }

  // Resetear el chat
  const messagesArea = document.getElementById('messagesArea');
  const welcomeChat = document.getElementById('welcomeChat');
  if (messagesArea && welcomeChat) {
    // Eliminar mensajes pero mantener el typing indicator
    const typingIndicator = document.getElementById('typingIndicator');
    messagesArea.innerHTML = '';
    messagesArea.appendChild(welcomeChat);
    if (typingIndicator) messagesArea.appendChild(typingIndicator);
    welcomeChat.style.display = '';
    welcomeChat.classList.remove('hidden');
  }

  // Actualizar UI del perfil
  updateProfile();

  // Ocultar emotion indicator
  const emoIndicator = document.getElementById('emotionIndicator');
  if (emoIndicator) emoIndicator.style.display = 'none';
}

function escapeProfile(str) {
  if (!str) return '';
  return str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

// ============================================================
// INICIALIZACIÓN
// ============================================================
document.addEventListener('DOMContentLoaded', () => {
  const clearBtn = document.getElementById('clearHistoryBtn');
  if (clearBtn) clearBtn.addEventListener('click', clearChatHistory);
});

// Exportar para el router
window.updateProfile = updateProfile;
