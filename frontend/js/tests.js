/**
 * AnimaMind — Tests Psicológicos (interactivos, en español)
 */
const TestsState = { allTests: [], filteredTests: [], currentCategory: 'all', searchQuery: '', loaded: false };

async function loadTests() {
  if (TestsState.loaded && TestsState.allTests.length > 0) { renderTests(TestsState.filteredTests); return; }
  showTestsLoading();
  try {
    const r = await fetch('/api/tests');
    const data = await r.json();
    TestsState.allTests = data.tests || [];
    TestsState.filteredTests = [...TestsState.allTests];
    TestsState.loaded = true;
    const el = document.getElementById('totalTestsCount');
    if (el) el.textContent = data.total || TestsState.allTests.length;
    renderCategoryFilters(data.categories || []);
    renderTests(TestsState.filteredTests);
  } catch(e) { showError('testsGrid', 'Error cargando tests. Verifica la conexión.'); }
}

function renderCategoryFilters(categories) {
  const container = document.getElementById('categoryFilters');
  if (!container) return;
  let html = `<button class="category-filter-btn active" data-category="all">🧠 Todos <span class="filter-count">${TestsState.allTests.length}</span></button>`;
  categories.forEach(cat => {
    html += `<button class="category-filter-btn" data-category="${cat.key}">${cat.icon} ${cat.label} <span class="filter-count">${cat.count}</span></button>`;
  });
  container.innerHTML = html;
  container.querySelectorAll('.category-filter-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      container.querySelectorAll('.category-filter-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      TestsState.currentCategory = btn.getAttribute('data-category');
      applyTestFilters();
    });
  });
}

function renderTests(tests) {
  const grid = document.getElementById('testsGrid');
  if (!grid) return;
  if (!tests || tests.length === 0) {
    grid.innerHTML = `<div style="grid-column:1/-1" class="empty-state"><div class="empty-state-icon">🔍</div><div class="empty-state-title">No se encontraron tests</div></div>`;
    return;
  }
  const COLORS = { ansiedad:'#f59e0b', depresion:'#6366f1', estres:'#ef4444', personalidad:'#8b5cf6', autoestima:'#ec4899', habilidades:'#06b6d4', bienestar:'#22c55e', mindfulness:'#10b981' };
  grid.innerHTML = tests.map((test, i) => {
    const color = COLORS[test.category] || '#8b5cf6';
    return `<div class="test-card" style="animation-delay:${Math.min(i*0.05,0.5)}s">
      <div class="test-card-header">
        <div class="test-category-icon" style="background:${color}20;color:${color}">${test.category_icon||'🧠'}</div>
        <div class="test-badges"><span class="badge" style="background:${color}20;color:${color}">${test.difficulty}</span></div>
      </div>
      <h3 class="test-title">${test.title}</h3>
      <p class="test-description">${test.description}</p>
      <div class="test-stats">
        <div class="test-stat"><span>❓</span><span>${test.questions_count} preguntas</span></div>
        <div class="test-stat"><span>⏱️</span><span>~${test.duration_min} min</span></div>
      </div>
      <div class="test-card-footer">
        <button class="btn-take-test" onclick="startTest('${test.id}')">Hacer test →</button>
      </div>
    </div>`;
  }).join('');
}

function applyTestFilters() {
  let f = [...TestsState.allTests];
  if (TestsState.currentCategory !== 'all') f = f.filter(t => t.category === TestsState.currentCategory);
  if (TestsState.searchQuery) { const q = TestsState.searchQuery.toLowerCase(); f = f.filter(t => t.title.toLowerCase().includes(q) || t.description.toLowerCase().includes(q)); }
  TestsState.filteredTests = f;
  renderTests(f);
}

function showTestsLoading() {
  const grid = document.getElementById('testsGrid');
  if (!grid) return;
  grid.innerHTML = Array(6).fill(0).map(() => `<div class="test-card"><div class="skeleton" style="height:44px;width:44px;border-radius:8px;margin-bottom:12px"></div><div class="skeleton" style="height:18px;width:80%;margin-bottom:8px"></div><div class="skeleton" style="height:14px;width:100%;margin-bottom:4px"></div><div class="skeleton" style="height:36px;margin-top:16px;border-radius:20px"></div></div>`).join('');
}

// ══════════════════════════════════════════════
// MODAL DE TEST INTERACTIVO
// ══════════════════════════════════════════════
let currentTest = null, currentAnswers = [], currentQuestion = 0;

async function startTest(testId) {
  try {
    const r = await fetch(`/api/tests/${testId}`);
    currentTest = await r.json();
    currentAnswers = new Array(currentTest.questions.length).fill(null);
    currentQuestion = 0;
    showTestModal();
  } catch(e) { alert('Error al cargar el test. Intenta de nuevo.'); }
}

function showTestModal() {
  let modal = document.getElementById('testModal');
  if (!modal) {
    modal = document.createElement('div');
    modal.id = 'testModal';
    modal.style.cssText = 'position:fixed;inset:0;z-index:1000;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(0,0,0,0.7);backdrop-filter:blur(8px)';
    document.body.appendChild(modal);
  }
  renderTestQuestion(modal);
}

function renderTestQuestion(modal) {
  const t = currentTest;
  const q = currentQuestion;
  const total = t.questions.length;
  const progress = Math.round((q / total) * 100);
  const answered = currentAnswers.filter(a => a !== null).length;

  modal.innerHTML = `
  <div style="background:var(--bg-card);border:1px solid var(--border-color);border-radius:20px;max-width:640px;width:100%;max-height:90vh;overflow-y:auto;padding:32px">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:20px">
      <h2 style="font-size:1rem;font-weight:700;color:var(--text-primary)">${t.title}</h2>
      <button onclick="closeTestModal()" style="background:none;border:none;color:var(--text-muted);font-size:1.5rem;cursor:pointer">✕</button>
    </div>
    <div style="background:var(--border-color);border-radius:99px;height:6px;margin-bottom:8px">
      <div style="background:linear-gradient(90deg,#667eea,#764ba2);height:100%;border-radius:99px;width:${progress}%;transition:width 0.3s"></div>
    </div>
    <p style="font-size:0.75rem;color:var(--text-muted);margin-bottom:24px">Pregunta ${q+1} de ${total} · ${answered} respondidas</p>

    ${q === 0 ? `<div style="background:rgba(102,126,234,0.1);border:1px solid rgba(102,126,234,0.2);border-radius:12px;padding:16px;margin-bottom:20px;font-size:0.85rem;color:var(--text-secondary)">${t.instructions}</div>` : ''}

    <p style="font-size:1.1rem;font-weight:600;color:var(--text-primary);margin-bottom:20px;line-height:1.5">${q+1}. ${t.questions[q]}</p>

    <div style="display:flex;flex-direction:column;gap:10px;margin-bottom:24px">
      ${t.options.map((opt, i) => `
        <button onclick="selectAnswer(${i})" style="text-align:left;padding:14px 18px;border-radius:12px;border:2px solid ${currentAnswers[q]===i?'#667eea':'var(--border-color)'};background:${currentAnswers[q]===i?'rgba(102,126,234,0.12)':'var(--bg-input)'};color:var(--text-primary);cursor:pointer;font-size:0.9rem;transition:all 0.2s">
          <span style="display:inline-flex;align-items:center;justify-content:center;width:26px;height:26px;border-radius:50%;background:${currentAnswers[q]===i?'#667eea':'var(--border-color)'};color:${currentAnswers[q]===i?'white':'var(--text-muted)'};font-size:0.75rem;margin-right:12px;flex-shrink:0">${i+1}</span>
          ${opt}
        </button>`).join('')}
    </div>

    <div style="display:flex;gap:12px">
      ${q > 0 ? `<button onclick="prevQuestion()" class="btn btn-secondary" style="flex:1">← Anterior</button>` : ''}
      ${q < total-1
        ? `<button onclick="nextQuestion()" class="btn btn-primary" style="flex:1" ${currentAnswers[q]===null?'disabled':''}>Siguiente →</button>`
        : `<button onclick="finishTest()" class="btn btn-primary" style="flex:1" ${answered<total?'disabled':''}>Ver resultados 🎯</button>`}
    </div>
    ${answered < total && q === total-1 ? `<p style="text-align:center;font-size:0.75rem;color:var(--text-muted);margin-top:8px">Responde todas las preguntas para ver los resultados</p>` : ''}
  </div>`;
}

function selectAnswer(optionIndex) {
  currentAnswers[currentQuestion] = optionIndex;
  const modal = document.getElementById('testModal');
  renderTestQuestion(modal);
}

function nextQuestion() {
  if (currentAnswers[currentQuestion] === null) return;
  currentQuestion++;
  const modal = document.getElementById('testModal');
  renderTestQuestion(modal);
}

function prevQuestion() {
  if (currentQuestion > 0) { currentQuestion--; const modal = document.getElementById('testModal'); renderTestQuestion(modal); }
}

function finishTest() {
  const t = currentTest;
  // Calcular puntuación
  let score = 0;
  const reversed = t.reversed || [];
  currentAnswers.forEach((ansIdx, qIdx) => {
    if (ansIdx === null) return;
    let val = t.option_values[ansIdx];
    if (reversed.includes(qIdx)) {
      const maxVal = Math.max(...t.option_values);
      const minVal = Math.min(...t.option_values);
      val = maxVal + minVal - val;
    }
    score += val;
  });

  // Encontrar nivel de resultado
  const result = t.scoring.find(s => score >= s.min && score <= s.max) || t.scoring[t.scoring.length-1];
  showTestResults(score, result);
}

function showTestResults(score, result) {
  const modal = document.getElementById('testModal');
  modal.innerHTML = `
  <div style="background:var(--bg-card);border:1px solid var(--border-color);border-radius:20px;max-width:560px;width:100%;padding:40px;text-align:center">
    <div style="font-size:4rem;margin-bottom:16px">🎯</div>
    <h2 style="font-size:1.4rem;font-weight:800;margin-bottom:8px">${currentTest.title}</h2>
    <div style="margin:24px 0;padding:24px;background:${result.color}15;border:2px solid ${result.color}40;border-radius:16px">
      <div style="font-size:2.5rem;font-weight:800;color:${result.color};margin-bottom:8px">${score} pts</div>
      <div style="font-size:1.1rem;font-weight:700;color:${result.color};margin-bottom:12px">${result.label}</div>
      <p style="font-size:0.9rem;color:var(--text-secondary);line-height:1.6">${result.description}</p>
    </div>
    <div style="background:var(--bg-input);border-radius:12px;padding:16px;margin-bottom:24px;text-align:left">
      <p style="font-size:0.8rem;font-weight:700;color:var(--text-muted);margin-bottom:6px">💡 RECOMENDACIÓN</p>
      <p style="font-size:0.9rem;color:var(--text-secondary);line-height:1.6">${result.recommendation}</p>
    </div>
    <div style="display:flex;gap:12px">
      <button onclick="closeTestModal()" class="btn btn-secondary" style="flex:1">Cerrar</button>
      <button onclick="chatWithTestResults()" class="btn btn-primary" style="flex:1">💬 Hablar con AnimaMind</button>
    </div>
    <p style="font-size:0.7rem;color:var(--text-muted);margin-top:16px">⚠️ Este test es orientativo y no sustituye una evaluación profesional.</p>
  </div>`;

  // ✅ Guardar resultado en variable global para que chatWithTestResults() lo pueda leer
  window._lastTestResult = { score, result, testName: currentTest.title };
}

/**
 * Lee el resultado guardado, cierra el modal, navega al chat
 * e inyecta automáticamente el resumen como primer mensaje.
 */
function chatWithTestResults() {
  const saved = window._lastTestResult;
  if (!saved) return;

  const { score, result, testName } = saved;

  // Construir mensaje de contexto completo
  const summary =
    `Acabo de completar el test "${testName}" y obtuve ${score} puntos. ` +
    `Mi resultado es: ${result.label}. ` +
    `${result.description} ` +
    `Recomendación del test: ${result.recommendation} ` +
    `\n\n¿Puedes ayudarme a entender mejor este resultado y qué puedo hacer al respecto?`;

  // Cerrar modal y navegar al chat
  closeTestModal();
  if (typeof navigateTo === 'function') navigateTo('chat');

  // Inyectar y enviar el mensaje después de que el DOM del chat esté visible
  setTimeout(() => {
    const textarea = document.getElementById('chatTextarea');
    if (!textarea) return;

    // Ocultar pantalla de bienvenida si está visible
    const welcome = document.getElementById('welcomeChat');
    if (welcome) {
      welcome.style.display = 'none';
      welcome.classList.add('hidden');
    }

    // Escribir el mensaje y enviarlo
    textarea.value = summary;
    textarea.dispatchEvent(new Event('input')); // Ajusta el alto del textarea
    if (typeof window.handleSend === 'function') {
      window.handleSend();
    }
  }, 350);
}

function closeTestModal() {
  const modal = document.getElementById('testModal');
  if (modal) modal.remove();
}

document.addEventListener('DOMContentLoaded', () => {
  const searchInput = document.getElementById('testsSearch');
  if (searchInput) {
    searchInput.addEventListener('input', debounce(() => {
      TestsState.searchQuery = searchInput.value.trim();
      applyTestFilters();
    }, 300));
  }
});

window.loadTests = loadTests;
window.startTest = startTest;
