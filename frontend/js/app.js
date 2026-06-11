/**
 * AnimaMind — App Router y Estado Global
 * Maneja navegación entre páginas, tema oscuro/claro y estado compartido.
 */

// ============================================================
// ESTADO GLOBAL
// ============================================================
const AnimaMind = {
  currentPage: 'home',
  theme: localStorage.getItem('animamind-theme') || 'dark',
  chatHistory: [],
  emotionLog: [],
  sessionStart: Date.now(),
  messageCount: 0
};

// ============================================================
// VOZ FEMENINA GLOBAL — Web Speech API (sin costo, sin internet)
// ============================================================
const Voice = {
  synth: window.speechSynthesis || null,
  playing: false,
  _btn: null,   // Botón activo actualmente

  /** Busca la mejor voz femenina en español */
  getBestVoice() {
    if (!this.synth) return null;
    const voices = this.synth.getVoices();
    return (
      voices.find(v => v.lang.startsWith('es') && /paulina|mónica|monica|lucia|elena|isabel|carmen|sabina/i.test(v.name)) ||
      voices.find(v => v.lang.startsWith('es') && v.name.toLowerCase().includes('female')) ||
      voices.find(v => v.lang.startsWith('es')) ||
      voices[0] || null
    );
  },

  /** Lee un texto en voz alta */
  speak(text, btn = null) {
    if (!this.synth) return;
    this.stop();

    const clean = text.replace(/<[^>]*>/g, '').replace(/\s+/g, ' ').trim();
    const u = new SpeechSynthesisUtterance(clean);
    u.voice  = this.getBestVoice();
    u.lang   = 'es-ES';
    u.rate   = 1.0;     // Velocidad normal (0.90 suena como en cámara lenta/robótica)
    u.pitch  = 1.0;     // Tono natural (modificarlo mucho causa distorsión metálica)
    u.volume = 1;

    this._btn = btn;
    if (btn) { btn.innerHTML = '⏹'; btn.title = 'Detener'; }

    u.onend = () => {
      this.playing = false;
      if (this._btn) { this._btn.innerHTML = '🔊'; this._btn.title = 'Escuchar'; }
      this._btn = null;
    };
    u.onerror = () => { this.playing = false; };

    this.playing = true;
    this.synth.speak(u);
  },

  /** Detiene la reproducción */
  stop() {
    if (this.synth && this.synth.speaking) this.synth.cancel();
    this.playing = false;
    if (this._btn) { this._btn.innerHTML = '🔊'; this._btn.title = 'Escuchar'; }
    this._btn = null;
  },

  /** Alterna reproducción/pausa desde un botón */
  toggle(text, btn) {
    if (this.playing) { this.stop(); return; }
    this.speak(text, btn);
  }
};

// Precargar voces cuando el navegador las tenga listas
if (window.speechSynthesis) {
  window.speechSynthesis.onvoiceschanged = () => Voice.getBestVoice();
}

// ============================================================
// ROUTER — Navegación entre páginas
// ============================================================
function navigateTo(pageId) {
  // Ocultar todas las páginas
  document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('active'));

  // Activar la página objetivo
  const page = document.getElementById(`page-${pageId}`);
  if (!page) return;
  page.classList.add('active');

  // Activar el nav item correspondiente
  const navItem = document.querySelector(`[data-page="${pageId}"]`);
  if (navItem) navItem.classList.add('active');

  AnimaMind.currentPage = pageId;

  // Actualizar título del topbar
  const titles = {
    home:     '🏠 Inicio',
    chat:     '💬 Chat Psicológico',
    tests:    '📋 Tests Psicológicos',
    articles: '📚 Artículos CBT',
    profile:  '👤 Mi Perfil'
  };
  document.getElementById('topbarTitle').textContent = titles[pageId] || pageId;

  // Acciones especiales por página
  if (pageId === 'tests') window.loadTests?.();
  if (pageId === 'articles') window.loadArticles?.();
  if (pageId === 'profile') window.updateProfile?.();

  // Cerrar sidebar en mobile
  closeMobileSidebar();
}

// Asignar eventos de navegación a todos los botones data-page
function bindNavigation() {
  document.querySelectorAll('[data-page]').forEach(el => {
    el.addEventListener('click', () => {
      const page = el.getAttribute('data-page');
      if (page) navigateTo(page);
    });
  });
}

// ============================================================
// TEMA OSCURO / CLARO
// ============================================================
function initTheme() {
  document.documentElement.setAttribute('data-theme', AnimaMind.theme);
  updateThemeUI();
}

function toggleTheme() {
  AnimaMind.theme = AnimaMind.theme === 'dark' ? 'light' : 'dark';
  document.documentElement.setAttribute('data-theme', AnimaMind.theme);
  localStorage.setItem('animamind-theme', AnimaMind.theme);
  updateThemeUI();
}

function updateThemeUI() {
  const isDark = AnimaMind.theme === 'dark';
  document.getElementById('themeIcon').textContent = isDark ? '🌙' : '☀️';
  document.getElementById('themeLabel').textContent = isDark ? 'Modo Oscuro' : 'Modo Claro';
  const toggle = document.getElementById('toggleSwitch');
  if (isDark) toggle.classList.add('on');
  else toggle.classList.remove('on');
}

// ============================================================
// SIDEBAR MOBILE
// ============================================================
function openMobileSidebar() {
  document.getElementById('sidebar').classList.add('open');
  document.getElementById('sidebarOverlay').classList.add('active');
}

function closeMobileSidebar() {
  document.getElementById('sidebar').classList.remove('open');
  document.getElementById('sidebarOverlay').classList.remove('active');
}

// ============================================================
// UTILITIES GLOBALES
// ============================================================

/**
 * Formatea fecha ISO a texto legible en español.
 */
function formatDate(isoString) {
  if (!isoString) return '';
  const date = new Date(isoString);
  return date.toLocaleDateString('es-ES', { day: 'numeric', month: 'short', year: 'numeric' });
}

/**
 * Convierte Markdown básico a HTML seguro.
 */
function markdownToHtml(text) {
  if (!text) return '';
  return text
    // Negrita
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
    // Cursiva
    .replace(/\*(.*?)\*/g, '<em>$1</em>')
    // Saltos de línea dobles → párrafos
    .replace(/\n\n/g, '</p><p>')
    // Saltos simples
    .replace(/\n/g, '<br>')
    // Listas con -
    .replace(/^- (.+)$/gm, '<li>$1</li>')
    // Wrap en párrafos
    .replace(/^(?!<[lop])(.+)$/gm, (match) => {
      if (match.startsWith('<li>')) return `<ul>${match}</ul>`;
      return match;
    });
}

/**
 * Debounce para inputs de búsqueda.
 */
function debounce(fn, delay = 300) {
  let timer;
  return function(...args) {
    clearTimeout(timer);
    timer = setTimeout(() => fn.apply(this, args), delay);
  };
}

/**
 * Muestra un error en un contenedor.
 */
function showError(containerId, message) {
  const el = document.getElementById(containerId);
  if (!el) return;
  el.innerHTML = `
    <div style="grid-column:1/-1;" class="empty-state">
      <div class="empty-state-icon">⚠️</div>
      <div class="empty-state-title">Error</div>
      <div class="empty-state-desc">${message}</div>
    </div>
  `;
}

// ============================================================
// INICIALIZACIÓN
// ============================================================
document.addEventListener('DOMContentLoaded', () => {
  // Inicializar tema
  initTheme();

  // Bind navegación
  bindNavigation();

  // Toggle tema
  document.getElementById('themeToggle').addEventListener('click', toggleTheme);
  document.getElementById('themeToggle').addEventListener('keydown', (e) => {
    if (e.key === 'Enter' || e.key === ' ') toggleTheme();
  });

  // Hamburger (mobile)
  document.getElementById('hamburger').addEventListener('click', () => {
    document.getElementById('sidebar').classList.contains('open')
      ? closeMobileSidebar()
      : openMobileSidebar();
  });

  // Overlay click (mobile)
  document.getElementById('sidebarOverlay').addEventListener('click', closeMobileSidebar);

  // Navegar a chat al clickar el botón hero
  document.getElementById('startChatBtn').addEventListener('click', () => navigateTo('chat'));

  console.log('🧠 AnimaMind inicializado correctamente');
});

// Exportar para uso global
window.AnimaMind     = AnimaMind;
window.Voice         = Voice;
window.navigateTo    = navigateTo;
window.formatDate    = formatDate;
window.markdownToHtml = markdownToHtml;
window.debounce      = debounce;
