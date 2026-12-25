/**
 * Quản trị mạng - Hệ thống thi trắc nghiệm trên máy tính
 * Hỗ trợ các bộ đề chuẩn 60 câu, đề ngẫu nhiên đảo đáp án,
 * thời gian linh hoạt do người dùng chọn, phím tắt, phóng to sơ đồ và lịch sử thi.
 */

const STORAGE_KEYS = {
  theme: 'qtm_quiz_theme',
  sound: 'qtm_quiz_sound',
  duration: 'qtm_quiz_duration',
  student: 'qtm_student_info',
  history: 'qtm_exam_history'
};

const SCORE_RING_CIRCUMFERENCE = 2 * Math.PI * 52;
const PRESET_DURATIONS = [30, 45, 60, 90, 0];

// Sound effect generator using Web Audio API (no external files required)
class SoundManager {
  constructor() {
    this.ctx = null;
    this.enabled = true;
  }
  init() {
    if (!this.ctx) {
      try {
        const AudioContext = window.AudioContext || window.webkitAudioContext;
        this.ctx = new AudioContext();
      } catch (e) {
        this.enabled = false;
      }
    }
  }
  playClick() {
    if (!this.enabled) return;
    this.init();
    if (!this.ctx) return;
    const osc = this.ctx.createOscillator();
    const gain = this.ctx.createGain();
    osc.type = 'sine';
    osc.frequency.setValueAtTime(600, this.ctx.currentTime);
    osc.frequency.exponentialRampToValueAtTime(800, this.ctx.currentTime + 0.05);
    gain.gain.setValueAtTime(0.07, this.ctx.currentTime);
    gain.gain.linearRampToValueAtTime(0.008, this.ctx.currentTime + 0.05);
    osc.connect(gain);
    gain.connect(this.ctx.destination);
    osc.start();
    osc.stop(this.ctx.currentTime + 0.05);
  }
  playSuccess() {
    if (!this.enabled) return;
    this.init();
    if (!this.ctx) return;
    const notes = [523.25, 659.25, 783.99, 1046.50];
    notes.forEach((freq, idx) => {
      const osc = this.ctx.createOscillator();
      const gain = this.ctx.createGain();
      osc.type = 'triangle';
      osc.frequency.setValueAtTime(freq, this.ctx.currentTime + idx * 0.08);
      gain.gain.setValueAtTime(0.11, this.ctx.currentTime + idx * 0.08);
      gain.gain.linearRampToValueAtTime(0.001, this.ctx.currentTime + idx * 0.08 + 0.2);
      osc.connect(gain);
      gain.connect(this.ctx.destination);
      osc.start(this.ctx.currentTime + idx * 0.08);
      osc.stop(this.ctx.currentTime + idx * 0.08 + 0.25);
    });
  }
}

const sounds = new SoundManager();

// App State
const state = {
  currentScreen: 'lobby', // 'lobby' | 'exam' | 'result'
  selectedSet: 'set1', // 'set1' | 'set2' | 'set3' | 'set4' | 'random' | 'full'
  testMode: 'exam', // 'exam' | 'practice'
  durationMinutes: 60, // 0 = unlimited, 1..300 = timed
  studentName: 'Nguyễn Văn A',
  studentId: 'SV2026-QTM',
  studentClass: 'KTPM - CNTT',

  // Running exam data
  questions: [],
  currentIndex: 0,
  userAnswers: {}, // questionId -> array of selected option indices
  flaggedQuestions: new Set(),
  startTime: null,
  endTime: null,
  timerInterval: null,
  remainingSeconds: 0,

  // Result data
  score: 0,
  correctCount: 0,
  wrongCount: 0,
  unansweredCount: 0,
  reviewFilter: 'all'
};

// Exam set configuration (60-question sets covering all 176 questions)
const EXAM_PRESETS = {
  set1: {
    name: "Đề số 01: Đại cương Mạng, IPv4 & Thiết bị cơ bản",
    desc: "60 câu hỏi từ Câu 1 đến Câu 60: Mô hình TCP/IP, NS-3, Wireshark, Subnetting, Giao thức, Port và Thiết bị mạng cơ bản.",
    filter: (q) => q.id >= 1 && q.id <= 60,
    count: 60,
    duration: 60
  },
  set2: {
    name: "Đề số 02: Thiết bị Cisco, CLI IOS & Định tuyến",
    desc: "60 câu hỏi từ Câu 61 đến Câu 120: Cáp mạng, Bộ nhớ Cisco (RAM/NVRAM/Flash), Lệnh CLI IOS, Định tuyến tĩnh, RIP, EIGRP, OSPF.",
    filter: (q) => q.id >= 61 && q.id <= 120,
    count: 60,
    duration: 60
  },
  set3: {
    name: "Đề số 03: Cấu hình Thực tế, Frame Relay & VLAN",
    desc: "60 câu hỏi từ Câu 117 đến Câu 176: Mô phỏng Router ĐH Thành Đô, Xử lý sự cố, Frame Relay, Chuyển mạch Switch và cấu hình VLAN.",
    filter: (q) => q.id >= 117 && q.id <= 176,
    count: 60,
    duration: 60
  },
  set4: {
    name: "Đề số 04: Chuyên đề Thực tế & VLAN cuối (Không trùng Đề 02)",
    desc: "56 câu hỏi từ Câu 121 đến Câu 176: Trọn vẹn phần cuối đề cương không lặp câu với Đề 01 và Đề 02.",
    filter: (q) => q.id >= 121 && q.id <= 176,
    count: 56,
    duration: 60
  },
  random: {
    name: "🎲 Đề Thi Ngẫu Nhiên (60 câu chuẩn thi thật)",
    desc: "Hệ thống tự động bốc ngẫu nhiên 60 câu từ toàn bộ ngân hàng 176 câu hỏi, đảo thứ tự câu hỏi và đảo ngẫu nhiên phương án A, B, C, D.",
    filter: () => true,
    count: 60,
    duration: 60
  },
  full: {
    name: "📖 Toàn Bộ Ngân Hàng (176 câu ôn tập)",
    desc: "Bộ câu hỏi trọn vẹn 176 câu hỏi có đáp án chi tiết theo đề cương ôn tập thi trắc nghiệm Quản trị mạng.",
    filter: () => true,
    count: 176,
    duration: 0
  }
};

// Render question diagram/image directly from original PDF
function renderDiagram(target) {
  if (!target) return '';
  const q = typeof target === 'object' ? target : QUIZ_DATABASE.find(item => item.id === target);
  if (q && q.image) {
    return `
      <div class="question-image-box">
        <img src="${q.image}" alt="Sơ đồ/Hình ảnh gốc câu hỏi ${q.id}" class="question-diagram-img" loading="lazy" data-zoom-src="${q.image}">
        <span class="question-image-hint">🔍 Nhấn vào ảnh để phóng to</span>
      </div>
    `;
  }
  return '';
}

// Utility: Fisher-Yates shuffle array
function shuffleArray(arr) {
  const array = [...arr];
  for (let i = array.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [array[i], array[j]] = [array[j], array[i]];
  }
  return array;
}

// Format duration label
function formatDurationLabel(minutes) {
  if (!minutes || minutes <= 0) return 'Không giới hạn';
  return `${minutes} phút`;
}

// DOM Elements
const elements = {
  screenLobby: document.getElementById('screen-lobby'),
  screenExam: document.getElementById('screen-exam'),
  screenResult: document.getElementById('screen-result'),

  // Header Controls
  soundToggleBtn: document.getElementById('sound-toggle-btn'),
  themeToggleBtn: document.getElementById('theme-toggle-btn'),

  // Lobby & Settings
  heroDurationBadge: document.getElementById('hero-duration-badge'),
  studentNameInput: document.getElementById('student-name'),
  studentIdInput: document.getElementById('student-id'),
  studentClassInput: document.getElementById('student-class'),
  durationPresets: document.getElementById('duration-presets'),
  customDurationInput: document.getElementById('custom-duration-input'),
  shuffleQuestionsToggle: document.getElementById('shuffle-questions-toggle'),
  shuffleOptionsToggle: document.getElementById('shuffle-options-toggle'),
  examSetsContainer: document.getElementById('exam-sets-container'),
  btnStartExam: document.getElementById('btn-start-exam'),
  btnQuickRandomExam: document.getElementById('btn-quick-random-exam'),

  // History
  historyCard: document.getElementById('history-card'),
  historyList: document.getElementById('history-list'),
  btnClearHistory: document.getElementById('btn-clear-history'),

  // Exam Screen
  examTopProgressFill: document.getElementById('exam-top-progress-fill'),
  examTitleHeader: document.getElementById('exam-title-header'),
  examUserHeader: document.getElementById('exam-user-header'),
  examTimer: document.getElementById('exam-timer'),
  timerDisplay: document.getElementById('timer-display'),
  questionCurrentIndex: document.getElementById('question-current-index'),
  questionBankId: document.getElementById('question-bank-id'),
  questionBadgeType: document.getElementById('question-badge-type'),
  questionFlagBtn: document.getElementById('btn-flag-question'),
  questionText: document.getElementById('question-text'),
  questionDiagramArea: document.getElementById('question-diagram-area'),
  optionsList: document.getElementById('options-list'),
  instantFeedbackArea: document.getElementById('instant-feedback-area'),
  btnPrevQuestion: document.getElementById('btn-prev-question'),
  btnNextQuestion: document.getElementById('btn-next-question'),
  btnSubmitExam: document.getElementById('btn-submit-exam'),
  btnReturnLobbyExam: document.getElementById('btn-return-lobby-exam'),

  // Palette Sidebar
  paletteGrid: document.getElementById('palette-grid'),
  progressAnsweredCount: document.getElementById('progress-answered-count'),
  progressBarFill: document.getElementById('progress-bar-fill'),

  // Confirm Modal
  confirmModal: document.getElementById('confirm-modal'),
  modalAnsweredCount: document.getElementById('modal-answered-count'),
  modalRemainingCount: document.getElementById('modal-remaining-count'),
  modalFlaggedCount: document.getElementById('modal-flagged-count'),
  btnModalCancel: document.getElementById('btn-modal-cancel'),
  btnModalConfirm: document.getElementById('btn-modal-confirm'),

  // Image Lightbox Modal
  imageModal: document.getElementById('image-modal'),
  imageModalImg: document.getElementById('image-modal-img'),
  btnCloseImageModal: document.getElementById('btn-close-image-modal'),

  // Result Screen
  scoreRingProgress: document.getElementById('score-ring-progress'),
  resultScoreDisplay: document.getElementById('result-score-display'),
  resultEvaluationBadge: document.getElementById('result-evaluation-badge'),
  resultCorrectCount: document.getElementById('result-correct-count'),
  resultWrongCount: document.getElementById('result-wrong-count'),
  resultUnansweredCount: document.getElementById('result-unanswered-count'),
  resultDurationText: document.getElementById('result-duration-text'),
  countAll: document.getElementById('count-all'),
  countCorrect: document.getElementById('count-correct'),
  countWrong: document.getElementById('count-wrong'),
  countUnanswered: document.getElementById('count-unanswered'),
  countFlagged: document.getElementById('count-flagged'),
  reviewCardsContainer: document.getElementById('review-cards-container'),
  btnRetakeExam: document.getElementById('btn-retake-exam'),
  btnNewRandomExam: document.getElementById('btn-new-random-exam'),
  btnPrintReview: document.getElementById('btn-print-review'),
  btnReturnLobbyResult: document.getElementById('btn-return-lobby-result'),
  btnReturnLobbyBottom: document.getElementById('btn-return-lobby-bottom')
};

// Initialize App
function initApp() {
  setupTheme();
  setupSound();
  loadStudentInfo();
  setupDurationPicker();
  setupEventListeners();
  setupKeyboardShortcuts();
  renderExamSetCards();
  renderHistory();
}

// Theme handling
function setupTheme() {
  const savedTheme = localStorage.getItem(STORAGE_KEYS.theme) || 'dark';
  document.documentElement.setAttribute('data-theme', savedTheme);
  updateThemeIcon(savedTheme);

  if (elements.themeToggleBtn) {
    elements.themeToggleBtn.addEventListener('click', () => {
      const current = document.documentElement.getAttribute('data-theme') || 'dark';
      const next = current === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      localStorage.setItem(STORAGE_KEYS.theme, next);
      updateThemeIcon(next);
    });
  }
}

function updateThemeIcon(theme) {
  if (elements.themeToggleBtn) {
    elements.themeToggleBtn.textContent = theme === 'dark' ? '☀️' : '🌙';
  }
}

// Sound toggle handling
function setupSound() {
  const savedSound = localStorage.getItem(STORAGE_KEYS.sound);
  if (savedSound === 'off') {
    sounds.enabled = false;
  }
  updateSoundIcon();

  if (elements.soundToggleBtn) {
    elements.soundToggleBtn.addEventListener('click', () => {
      sounds.enabled = !sounds.enabled;
      localStorage.setItem(STORAGE_KEYS.sound, sounds.enabled ? 'on' : 'off');
      updateSoundIcon();
      if (sounds.enabled) sounds.playClick();
    });
  }
}

function updateSoundIcon() {
  if (elements.soundToggleBtn) {
    elements.soundToggleBtn.textContent = sounds.enabled ? '🔊' : '🔇';
    elements.soundToggleBtn.title = sounds.enabled ? 'Tắt âm thanh' : 'Bật âm thanh';
  }
}

// Load / Save student info
function loadStudentInfo() {
  try {
    const raw = localStorage.getItem(STORAGE_KEYS.student);
    if (!raw) return;
    const info = JSON.parse(raw);
    if (info.name && elements.studentNameInput) elements.studentNameInput.value = info.name;
    if (info.id && elements.studentIdInput) elements.studentIdInput.value = info.id;
    if (info.cls && elements.studentClassInput) elements.studentClassInput.value = info.cls;
  } catch (e) {
    // Ignore corrupted storage
  }
}

function saveStudentInfo() {
  try {
    localStorage.setItem(STORAGE_KEYS.student, JSON.stringify({
      name: state.studentName,
      id: state.studentId,
      cls: state.studentClass
    }));
  } catch (e) {
    // Ignore storage errors
  }
}

// Flexible exam duration picker
function setupDurationPicker() {
  const savedRaw = localStorage.getItem(STORAGE_KEYS.duration);
  const parsed = savedRaw !== null ? parseInt(savedRaw, 10) : 60;
  const initialMinutes = Number.isFinite(parsed) && parsed >= 0 && parsed <= 300 ? parsed : 60;
  setDuration(initialMinutes, { save: false });

  if (elements.durationPresets) {
    elements.durationPresets.querySelectorAll('.duration-pill').forEach(btn => {
      btn.addEventListener('click', () => {
        sounds.playClick();
        const mins = parseInt(btn.dataset.minutes, 10);
        setDuration(Number.isFinite(mins) ? mins : 60);
      });
    });
  }

  if (elements.customDurationInput) {
    elements.customDurationInput.addEventListener('input', () => {
      const raw = elements.customDurationInput.value.trim();
      if (raw === '') return;
      let val = parseInt(raw, 10);
      if (!Number.isFinite(val)) return;
      if (val > 300) val = 300;
      if (val < 1) val = 1;
      setDuration(val, { updateInput: false });
    });

    elements.customDurationInput.addEventListener('blur', () => {
      if (state.durationMinutes === 0) return;
      const val = parseInt(elements.customDurationInput.value, 10);
      if (!Number.isFinite(val) || val < 1) {
        setDuration(60);
      } else if (val > 300) {
        setDuration(300);
      } else {
        setDuration(val);
      }
    });
  }
}

function setDuration(minutes, opts = {}) {
  const { save = true, updateInput = true } = opts;
  const normalized = minutes === 0 ? 0 : Math.min(300, Math.max(1, parseInt(minutes, 10) || 60));
  state.durationMinutes = normalized;

  if (elements.durationPresets) {
    elements.durationPresets.querySelectorAll('.duration-pill').forEach(btn => {
      const btnMins = parseInt(btn.dataset.minutes, 10);
      btn.classList.toggle('active', btnMins === normalized);
    });
  }

  if (updateInput && elements.customDurationInput) {
    if (normalized === 0) {
      elements.customDurationInput.value = '';
      elements.customDurationInput.placeholder = 'Không giới hạn';
    } else {
      elements.customDurationInput.value = String(normalized);
      elements.customDurationInput.placeholder = 'VD: 50';
    }
  }

  if (elements.heroDurationBadge) {
    elements.heroDurationBadge.textContent = formatDurationLabel(normalized);
  }

  if (save) {
    try {
      localStorage.setItem(STORAGE_KEYS.duration, String(normalized));
    } catch (e) {
      // Ignore storage errors
    }
  }
}

// Render exam sets cards on lobby
function renderExamSetCards() {
  if (!elements.examSetsContainer) return;
  elements.examSetsContainer.innerHTML = '';

  Object.entries(EXAM_PRESETS).forEach(([key, conf]) => {
    const card = document.createElement('div');
    let extraClass = '';
    if (key === 'random') extraClass = 'random';
    if (key === 'full') extraClass = 'full';
    card.className = `exam-set-card ${extraClass} ${state.selectedSet === key ? 'selected' : ''}`;
    card.dataset.set = key;

    const tagText = key === 'random'
      ? '🎲 Ngẫu nhiên & Đảo đáp án'
      : (key === 'full' ? '📖 Toàn ngân hàng' : '📝 Bộ đề chuẩn');

    card.innerHTML = `
      <span class="exam-set-badge">${conf.count} Câu hỏi</span>
      <h3 class="exam-set-name">${conf.name}</h3>
      <p class="exam-set-desc">${conf.desc}</p>
      <div class="exam-set-meta">
        <span>⏱ Tự chọn thời gian</span>
        <span>${tagText}</span>
      </div>
    `;

    card.addEventListener('click', () => {
      sounds.playClick();
      document.querySelectorAll('.exam-set-card').forEach(c => c.classList.remove('selected'));
      card.classList.add('selected');
      state.selectedSet = key;
    });

    elements.examSetsContainer.appendChild(card);
  });
}

// Exam history (localStorage, latest 5 attempts)
function loadHistory() {
  try {
    const raw = localStorage.getItem(STORAGE_KEYS.history);
    const list = raw ? JSON.parse(raw) : [];
    return Array.isArray(list) ? list : [];
  } catch (e) {
    return [];
  }
}

function saveHistoryEntry(entry) {
  try {
    const list = loadHistory();
    list.unshift(entry);
    localStorage.setItem(STORAGE_KEYS.history, JSON.stringify(list.slice(0, 5)));
  } catch (e) {
    // Ignore storage errors
  }
}

function renderHistory() {
  if (!elements.historyList) return;
  const list = loadHistory();

  if (elements.btnClearHistory) {
    elements.btnClearHistory.hidden = list.length === 0;
  }

  if (list.length === 0) {
    elements.historyList.innerHTML = '<p class="history-empty">Chưa có bài thi nào được lưu trên trình duyệt này.</p>';
    return;
  }

  elements.historyList.innerHTML = list.map(item => {
    const passClass = item.score >= 5 ? 'pass' : 'fail';
    return `
      <div class="history-item">
        <div class="history-item-info">
          <div class="history-item-title">${escapeHtml(item.setName)}</div>
          <div class="history-item-meta">${escapeHtml(item.date)} • ${item.correct}/${item.total} câu đúng • ${escapeHtml(item.durationText)}</div>
        </div>
        <span class="history-item-score ${passClass}">${Number(item.score).toFixed(1)}/10</span>
      </div>
    `;
  }).join('');
}

// Image Lightbox Modal
function openImageModal(src) {
  if (!elements.imageModal || !elements.imageModalImg || !src) return;
  elements.imageModalImg.src = src;
  elements.imageModal.classList.add('active');
}

function closeImageModal() {
  if (!elements.imageModal) return;
  elements.imageModal.classList.remove('active');
}

function bindImageZoom(container) {
  if (!container) return;
  container.querySelectorAll('.question-diagram-img').forEach(img => {
    img.addEventListener('click', () => openImageModal(img.dataset.zoomSrc || img.src));
  });
}

// Setup Event Listeners
function setupEventListeners() {
  // Mode options selector
  document.querySelectorAll('.mode-option').forEach(opt => {
    const selectMode = () => {
      sounds.playClick();
      document.querySelectorAll('.mode-option').forEach(o => o.classList.remove('selected'));
      opt.classList.add('selected');
      state.testMode = opt.dataset.mode;
      if (state.testMode === 'exam' && elements.shuffleOptionsToggle) {
        elements.shuffleOptionsToggle.checked = true;
      }
    };
    opt.addEventListener('click', selectMode);
    opt.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        selectMode();
      }
    });
  });

  // Start exam button
  if (elements.btnStartExam) {
    elements.btnStartExam.addEventListener('click', startExam);
  }

  // Quick Random Exam button
  if (elements.btnQuickRandomExam) {
    elements.btnQuickRandomExam.addEventListener('click', () => {
      sounds.playClick();
      state.selectedSet = 'random';
      renderExamSetCards();
      startExam();
    });
  }

  // Clear history
  if (elements.btnClearHistory) {
    elements.btnClearHistory.addEventListener('click', () => {
      if (confirm('Xóa toàn bộ lịch sử thi gần đây trên trình duyệt này?')) {
        localStorage.removeItem(STORAGE_KEYS.history);
        renderHistory();
      }
    });
  }

  // Question navigation
  if (elements.btnPrevQuestion) {
    elements.btnPrevQuestion.addEventListener('click', () => {
      if (state.currentIndex > 0) {
        sounds.playClick();
        state.currentIndex--;
        renderCurrentQuestion();
      }
    });
  }

  if (elements.btnNextQuestion) {
    elements.btnNextQuestion.addEventListener('click', () => {
      if (state.currentIndex < state.questions.length - 1) {
        sounds.playClick();
        state.currentIndex++;
        renderCurrentQuestion();
      }
    });
  }

  // Flag question button
  if (elements.questionFlagBtn) {
    elements.questionFlagBtn.addEventListener('click', toggleFlagCurrentQuestion);
  }

  // Submit button
  if (elements.btnSubmitExam) {
    elements.btnSubmitExam.addEventListener('click', showSubmitConfirmationModal);
  }

  // Confirm modal actions
  if (elements.btnModalCancel) {
    elements.btnModalCancel.addEventListener('click', () => {
      sounds.playClick();
      elements.confirmModal.classList.remove('active');
    });
  }

  if (elements.confirmModal) {
    elements.confirmModal.addEventListener('click', (e) => {
      if (e.target === elements.confirmModal) {
        elements.confirmModal.classList.remove('active');
      }
    });
  }

  if (elements.btnModalConfirm) {
    elements.btnModalConfirm.addEventListener('click', () => {
      elements.confirmModal.classList.remove('active');
      finishExam();
    });
  }

  // Image modal actions
  if (elements.btnCloseImageModal) {
    elements.btnCloseImageModal.addEventListener('click', closeImageModal);
  }

  if (elements.imageModal) {
    elements.imageModal.addEventListener('click', (e) => {
      if (e.target === elements.imageModal) {
        closeImageModal();
      }
    });
  }

  // Result actions
  if (elements.btnRetakeExam) {
    elements.btnRetakeExam.addEventListener('click', () => {
      sounds.playClick();
      startExam();
    });
  }

  if (elements.btnNewRandomExam) {
    elements.btnNewRandomExam.addEventListener('click', () => {
      sounds.playClick();
      state.selectedSet = 'random';
      renderExamSetCards();
      startExam();
    });
  }

  if (elements.btnPrintReview) {
    elements.btnPrintReview.addEventListener('click', () => window.print());
  }

  // Return to Lobby actions
  const returnToLobby = () => {
    sounds.playClick();
    if (state.timerInterval) clearInterval(state.timerInterval);
    showScreen('lobby');
    renderExamSetCards();
    renderHistory();
  };

  if (elements.btnReturnLobbyExam) {
    elements.btnReturnLobbyExam.addEventListener('click', () => {
      if (confirm('Bạn có chắc chắn muốn quay về trang chủ? Bài thi hiện tại sẽ kết thúc.')) {
        returnToLobby();
      }
    });
  }

  if (elements.btnReturnLobbyResult) {
    elements.btnReturnLobbyResult.addEventListener('click', returnToLobby);
  }

  if (elements.btnReturnLobbyBottom) {
    elements.btnReturnLobbyBottom.addEventListener('click', returnToLobby);
  }

  // Review filters
  document.querySelectorAll('.filter-tab').forEach(tab => {
    tab.addEventListener('click', () => {
      sounds.playClick();
      document.querySelectorAll('.filter-tab').forEach(t => t.classList.remove('active'));
      tab.classList.add('active');
      state.reviewFilter = tab.dataset.filter;
      renderReviewCards();
    });
  });
}

// Keyboard shortcuts during exam
function setupKeyboardShortcuts() {
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      if (elements.imageModal && elements.imageModal.classList.contains('active')) {
        closeImageModal();
        return;
      }
      if (elements.confirmModal && elements.confirmModal.classList.contains('active')) {
        elements.confirmModal.classList.remove('active');
        return;
      }
    }

    if (state.currentScreen !== 'exam') return;
    if (elements.confirmModal && elements.confirmModal.classList.contains('active')) return;
    if (elements.imageModal && elements.imageModal.classList.contains('active')) return;
    if (e.ctrlKey || e.metaKey || e.altKey) return;

    const tag = document.activeElement && document.activeElement.tagName;
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;

    if (e.key === 'ArrowLeft') {
      if (state.currentIndex > 0) {
        sounds.playClick();
        state.currentIndex--;
        renderCurrentQuestion();
      }
      return;
    }

    if (e.key === 'ArrowRight') {
      if (state.currentIndex < state.questions.length - 1) {
        sounds.playClick();
        state.currentIndex++;
        renderCurrentQuestion();
      }
      return;
    }

    const q = state.questions[state.currentIndex];
    if (!q) return;

    const lower = e.key.toLowerCase();
    const letterIdx = 'abcdef'.indexOf(lower);
    if (letterIdx !== -1 && letterIdx < q.options.length) {
      // Allow 'f' as flag shortcut when question has fewer than 6 options
      if (lower === 'f' && q.options.length <= 5) {
        toggleFlagCurrentQuestion();
        return;
      }
      sounds.playClick();
      handleOptionClick(q, letterIdx, q.answer.length > 1);
      return;
    }

    if (lower === 'f') {
      toggleFlagCurrentQuestion();
      return;
    }

    if (e.key >= '1' && e.key <= '6') {
      const numIdx = parseInt(e.key, 10) - 1;
      if (numIdx < q.options.length) {
        sounds.playClick();
        handleOptionClick(q, numIdx, q.answer.length > 1);
      }
    }
  });
}

// Start Exam
function startExam() {
  sounds.playClick();

  // Read & persist student info
  state.studentName = (elements.studentNameInput && elements.studentNameInput.value.trim()) || 'Thí sinh';
  state.studentId = (elements.studentIdInput && elements.studentIdInput.value.trim()) || 'SV2026';
  state.studentClass = (elements.studentClassInput && elements.studentClassInput.value.trim()) || 'CNTT';
  saveStudentInfo();

  // Resolve user-chosen duration safely (never NaN)
  if (state.durationMinutes !== 0 && elements.customDurationInput) {
    const raw = parseInt(elements.customDurationInput.value, 10);
    const resolved = Number.isFinite(raw) ? Math.min(300, Math.max(1, raw)) : (state.durationMinutes || 60);
    setDuration(resolved);
  }

  // Filter questions based on selectedSet
  const shouldShuffleQuestions = state.selectedSet === 'random' || (elements.shuffleQuestionsToggle && elements.shuffleQuestionsToggle.checked);
  const shouldShuffleOptions = state.selectedSet === 'random' || state.testMode === 'exam' || (elements.shuffleOptionsToggle && elements.shuffleOptionsToggle.checked);

  const preset = EXAM_PRESETS[state.selectedSet] || EXAM_PRESETS.set1;
  let pool = QUIZ_DATABASE.filter(preset.filter);

  if (state.selectedSet === 'random') {
    // Pick 60 random questions from all 176
    const shuffledPool = shuffleArray(QUIZ_DATABASE);
    pool = shuffledPool.slice(0, 60);
  } else if (shouldShuffleQuestions) {
    pool = shuffleArray(pool);
  }

  // Deep clone and prepare questions (never mutate QUIZ_DATABASE)
  state.questions = pool.map(orig => {
    const q = JSON.parse(JSON.stringify(orig));
    if (shouldShuffleOptions) {
      const optionIndices = q.options.map((_, i) => i);
      const shuffledIndices = shuffleArray(optionIndices);
      const newOptions = shuffledIndices.map(i => q.options[i]);
      const newAnswer = q.answer.map(oldIdx => shuffledIndices.indexOf(oldIdx)).sort((a, b) => a - b);
      q.options = newOptions;
      q.answer = newAnswer;
    }
    return q;
  });

  state.currentIndex = 0;
  state.userAnswers = {};
  state.flaggedQuestions = new Set();
  state.startTime = new Date();
  state.reviewFilter = 'all';

  // Reset review filter tab active state
  document.querySelectorAll('.filter-tab').forEach(t => {
    t.classList.toggle('active', t.dataset.filter === 'all');
  });

  // Setup Timer
  if (state.durationMinutes > 0) {
    state.remainingSeconds = state.durationMinutes * 60;
    startTimer();
  } else {
    if (state.timerInterval) clearInterval(state.timerInterval);
    state.remainingSeconds = 0;
    if (elements.timerDisplay) elements.timerDisplay.textContent = '∞ Không giới hạn';
    if (elements.examTimer) elements.examTimer.className = 'timer-box';
  }

  // Header info
  if (elements.examTitleHeader) elements.examTitleHeader.textContent = preset.name;
  if (elements.examUserHeader) {
    elements.examUserHeader.textContent = `Thí sinh: ${state.studentName} (${state.studentId}) - Lớp: ${state.studentClass}`;
  }

  showScreen('exam');
  renderCurrentQuestion();
  renderPalette();
}

// Timer Functions
function startTimer() {
  if (state.timerInterval) clearInterval(state.timerInterval);

  updateTimerUI();
  state.timerInterval = setInterval(() => {
    state.remainingSeconds--;
    updateTimerUI();

    if (state.remainingSeconds <= 0) {
      clearInterval(state.timerInterval);
      alert('Đã hết thời gian làm bài thi! Hệ thống tự động thu bài.');
      finishExam();
    }
  }, 1000);
}

function updateTimerUI() {
  const m = Math.floor(state.remainingSeconds / 60);
  const s = state.remainingSeconds % 60;
  if (elements.timerDisplay) {
    elements.timerDisplay.textContent = `${m.toString().padStart(2, '0')}:${s.toString().padStart(2, '0')}`;
  }
  if (elements.examTimer) {
    if (state.remainingSeconds <= 60) {
      elements.examTimer.className = 'timer-box danger';
    } else if (state.remainingSeconds <= 300) {
      elements.examTimer.className = 'timer-box warning';
    } else {
      elements.examTimer.className = 'timer-box';
    }
  }
}

// Render Current Question
function renderCurrentQuestion() {
  const q = state.questions[state.currentIndex];
  if (!q) return;

  const total = state.questions.length;
  if (elements.questionCurrentIndex) {
    elements.questionCurrentIndex.textContent = `Câu ${state.currentIndex + 1} / ${total}`;
  }
  if (elements.questionBankId) {
    elements.questionBankId.textContent = `Đề cương #${q.id}`;
  }

  const isMulti = q.answer.length > 1;
  if (elements.questionBadgeType) {
    elements.questionBadgeType.textContent = isMulti ? `Chọn ${q.answer.length} đáp án` : 'Chọn 1 đáp án';
  }

  // Flag button status
  const isFlagged = state.flaggedQuestions.has(q.id);
  if (elements.questionFlagBtn) {
    elements.questionFlagBtn.classList.toggle('flagged', isFlagged);
    elements.questionFlagBtn.innerHTML = isFlagged ? '★ Đã đánh dấu' : '☆ Đánh dấu cờ';
  }

  // Question text & diagram
  if (elements.questionText) elements.questionText.textContent = q.question;
  if (elements.questionDiagramArea) {
    elements.questionDiagramArea.innerHTML = renderDiagram(q);
    bindImageZoom(elements.questionDiagramArea);
  }

  // Options
  const currentSelections = state.userAnswers[q.id] || [];
  const showPracticeState = state.testMode === 'practice' && currentSelections.length > 0;
  if (elements.optionsList) {
    elements.optionsList.innerHTML = '';
    const letters = ['A', 'B', 'C', 'D', 'E', 'F'];

    q.options.forEach((optText, optIdx) => {
      const isSelected = currentSelections.includes(optIdx);
      const isOfficial = q.answer.includes(optIdx);
      const item = document.createElement('div');
      let cls = 'option-item';
      if (showPracticeState) {
        if (isOfficial) cls += ' practice-correct';
        else if (isSelected) cls += ' practice-wrong';
      } else if (isSelected) {
        cls += ' selected';
      }
      item.className = cls;
      item.innerHTML = `
        <div class="option-letter">${letters[optIdx] || optIdx + 1}</div>
        <div class="option-text">${escapeHtml(optText)}</div>
      `;

      item.addEventListener('click', () => {
        sounds.playClick();
        handleOptionClick(q, optIdx, isMulti);
      });

      elements.optionsList.appendChild(item);
    });
  }

  // Practice instant feedback
  if (showPracticeState) {
    renderInstantFeedback(q, currentSelections);
  } else if (elements.instantFeedbackArea) {
    elements.instantFeedbackArea.innerHTML = '';
  }

  // Navigation button states
  if (elements.btnPrevQuestion) elements.btnPrevQuestion.disabled = state.currentIndex === 0;
  if (elements.btnNextQuestion) elements.btnNextQuestion.disabled = state.currentIndex === total - 1;

  updatePaletteActive();
  updateProgressStats();
}

function handleOptionClick(q, optIdx, isMulti) {
  let selected = state.userAnswers[q.id] ? [...state.userAnswers[q.id]] : [];

  if (isMulti) {
    if (selected.includes(optIdx)) {
      selected = selected.filter(i => i !== optIdx);
    } else {
      selected.push(optIdx);
    }
  } else {
    selected = [optIdx];
  }

  if (selected.length === 0) {
    delete state.userAnswers[q.id];
  } else {
    state.userAnswers[q.id] = selected;
  }

  renderCurrentQuestion();
  renderPalette();
}

function toggleFlagCurrentQuestion() {
  const q = state.questions[state.currentIndex];
  if (!q) return;
  sounds.playClick();

  if (state.flaggedQuestions.has(q.id)) {
    state.flaggedQuestions.delete(q.id);
  } else {
    state.flaggedQuestions.add(q.id);
  }

  renderCurrentQuestion();
  renderPalette();
}

// Render Instant Feedback for Practice Mode
function renderInstantFeedback(q, currentSelections) {
  if (!elements.instantFeedbackArea) return;
  const isCorrect = isAnswerCorrect(q.answer, currentSelections);
  const letters = ['A', 'B', 'C', 'D', 'E', 'F'];
  const correctLetters = q.answer.map(idx => letters[idx]).join(', ');

  elements.instantFeedbackArea.innerHTML = `
    <div class="instant-feedback ${isCorrect ? 'is-correct' : 'is-wrong'}">
      <div class="feedback-title">
        ${isCorrect ? '✓ Đáp án của bạn CHÍNH XÁC!' : `✗ Chưa chính xác. Đáp án đúng là: [${correctLetters}]`}
      </div>
      <div class="feedback-desc">
        ${escapeHtml(q.explanation || 'Không có giải thích chi tiết.')}
      </div>
    </div>
  `;
}

function isAnswerCorrect(officialAnswers, userAnswers) {
  if (!userAnswers || userAnswers.length === 0) return false;
  if (officialAnswers.length !== userAnswers.length) return false;
  const sortedOfficial = [...officialAnswers].sort((a, b) => a - b).join(',');
  const sortedUser = [...userAnswers].sort((a, b) => a - b).join(',');
  return sortedOfficial === sortedUser;
}

// Render Sidebar Palette Grid (sequential 1..N)
function renderPalette() {
  if (!elements.paletteGrid) return;
  elements.paletteGrid.innerHTML = '';

  state.questions.forEach((q, idx) => {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'palette-btn';
    btn.textContent = idx + 1;
    btn.title = `Câu ${idx + 1} (Đề cương #${q.id})`;

    const isAnswered = state.userAnswers[q.id] && state.userAnswers[q.id].length > 0;
    const isFlagged = state.flaggedQuestions.has(q.id);
    const isCurrent = idx === state.currentIndex;

    if (isAnswered) btn.classList.add('answered');
    if (isFlagged) btn.classList.add('flagged');
    if (isCurrent) btn.classList.add('current');

    btn.addEventListener('click', () => {
      sounds.playClick();
      state.currentIndex = idx;
      renderCurrentQuestion();
    });

    elements.paletteGrid.appendChild(btn);
  });

  updateProgressStats();
}

function updatePaletteActive() {
  if (!elements.paletteGrid) return;
  const buttons = elements.paletteGrid.querySelectorAll('.palette-btn');
  buttons.forEach((btn, idx) => {
    btn.classList.toggle('current', idx === state.currentIndex);
  });
}

function updateProgressStats() {
  const total = state.questions.length;
  const answered = Object.keys(state.userAnswers).length;
  const pct = total > 0 ? (answered / total) * 100 : 0;
  if (elements.progressAnsweredCount) {
    elements.progressAnsweredCount.textContent = `${answered} / ${total}`;
  }
  if (elements.progressBarFill) {
    elements.progressBarFill.style.width = `${pct}%`;
  }
  if (elements.examTopProgressFill) {
    elements.examTopProgressFill.style.width = `${pct}%`;
  }
}

// Submit Modal Confirmation
function showSubmitConfirmationModal() {
  sounds.playClick();
  const total = state.questions.length;
  const answered = Object.keys(state.userAnswers).length;
  const remaining = total - answered;
  const flagged = state.flaggedQuestions.size;

  if (elements.modalAnsweredCount) elements.modalAnsweredCount.textContent = answered;
  if (elements.modalRemainingCount) elements.modalRemainingCount.textContent = remaining;
  if (elements.modalFlaggedCount) elements.modalFlaggedCount.textContent = flagged;
  if (elements.confirmModal) elements.confirmModal.classList.add('active');
}

// Finish & Grade Exam
function finishExam() {
  if (state.timerInterval) clearInterval(state.timerInterval);
  state.endTime = new Date();
  sounds.playSuccess();

  let correct = 0;
  let wrong = 0;
  let unanswered = 0;

  state.questions.forEach(q => {
    const userAns = state.userAnswers[q.id];
    if (!userAns || userAns.length === 0) {
      unanswered++;
    } else if (isAnswerCorrect(q.answer, userAns)) {
      correct++;
    } else {
      wrong++;
    }
  });

  const total = state.questions.length;
  const rawScore = total > 0 ? (correct / total) * 10 : 0;
  state.score = Math.round(rawScore * 10) / 10;
  state.correctCount = correct;
  state.wrongCount = wrong;
  state.unansweredCount = unanswered;

  const timeSpentSec = Math.max(0, Math.round((state.endTime - state.startTime) / 1000));
  const m = Math.floor(timeSpentSec / 60);
  const s = timeSpentSec % 60;
  const durationText = `${m} phút ${s} giây`;

  const preset = EXAM_PRESETS[state.selectedSet] || EXAM_PRESETS.set1;
  saveHistoryEntry({
    setName: preset.name.replace(/^🎲\s*|^📖\s*/, ''),
    score: state.score,
    correct,
    total,
    durationText,
    date: new Date().toLocaleString('vi-VN', { hour12: false, day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' })
  });

  renderResultScreen(durationText);
  showScreen('result');
}

// Render Result Screen
function renderResultScreen(durationText) {
  if (elements.resultScoreDisplay) {
    elements.resultScoreDisplay.textContent = state.score.toFixed(1);
  }

  // Animate circular score ring
  if (elements.scoreRingProgress) {
    const offset = SCORE_RING_CIRCUMFERENCE * (1 - Math.max(0, Math.min(10, state.score)) / 10);
    elements.scoreRingProgress.style.strokeDasharray = String(SCORE_RING_CIRCUMFERENCE);
    elements.scoreRingProgress.style.stroke = state.score >= 5.0 ? 'var(--success)' : 'var(--danger)';
    // Trigger reflow-safe animation
    elements.scoreRingProgress.style.strokeDashoffset = String(SCORE_RING_CIRCUMFERENCE);
    setTimeout(() => {
      elements.scoreRingProgress.style.strokeDashoffset = String(offset);
    }, 60);
  }

  let evalText = 'XUẤT SẮC (A+)';
  let evalClass = 'pass';
  if (state.score >= 9.0) {
    evalText = 'XUẤT SẮC (A+)';
  } else if (state.score >= 8.0) {
    evalText = 'GIỎI (A)';
  } else if (state.score >= 7.0) {
    evalText = 'KHÁ (B)';
  } else if (state.score >= 5.5) {
    evalText = 'TRUNG BÌNH (C)';
  } else if (state.score >= 4.0) {
    evalText = 'ĐẠT (D)';
  } else {
    evalText = 'CHƯA ĐẠT (F)';
    evalClass = 'fail';
  }

  if (elements.resultEvaluationBadge) {
    elements.resultEvaluationBadge.className = `result-badge ${evalClass}`;
    elements.resultEvaluationBadge.textContent = evalText;
  }

  if (elements.resultCorrectCount) elements.resultCorrectCount.textContent = `${state.correctCount} / ${state.questions.length}`;
  if (elements.resultWrongCount) elements.resultWrongCount.textContent = `${state.wrongCount}`;
  if (elements.resultUnansweredCount) elements.resultUnansweredCount.textContent = `${state.unansweredCount}`;
  if (elements.resultDurationText) elements.resultDurationText.textContent = durationText;

  // Update review tab counts
  if (elements.countAll) elements.countAll.textContent = state.questions.length;
  if (elements.countCorrect) elements.countCorrect.textContent = state.correctCount;
  if (elements.countWrong) elements.countWrong.textContent = state.wrongCount;
  if (elements.countUnanswered) elements.countUnanswered.textContent = state.unansweredCount;
  if (elements.countFlagged) elements.countFlagged.textContent = state.flaggedQuestions.size;

  renderReviewCards();
}

// Render Review Cards List
function renderReviewCards() {
  if (!elements.reviewCardsContainer) return;
  const letters = ['A', 'B', 'C', 'D', 'E', 'F'];
  elements.reviewCardsContainer.innerHTML = '';

  let renderedCount = 0;

  state.questions.forEach((q, idx) => {
    const userAns = state.userAnswers[q.id] || [];
    const isUnans = userAns.length === 0;
    const isCorr = !isUnans && isAnswerCorrect(q.answer, userAns);
    const isWrong = !isUnans && !isCorr;
    const isFlag = state.flaggedQuestions.has(q.id);

    if (state.reviewFilter === 'correct' && !isCorr) return;
    if (state.reviewFilter === 'wrong' && !isWrong) return;
    if (state.reviewFilter === 'unanswered' && !isUnans) return;
    if (state.reviewFilter === 'flagged' && !isFlag) return;

    renderedCount++;

    let cardStatusClass = 'unanswered';
    let statusText = 'Chưa làm';
    if (isCorr) { cardStatusClass = 'correct'; statusText = '✓ Đúng'; }
    else if (isWrong) { cardStatusClass = 'wrong'; statusText = '✗ Sai'; }

    const card = document.createElement('div');
    card.className = `review-card ${cardStatusClass}`;

    let optionsHtml = '';
    q.options.forEach((optText, optIdx) => {
      const isOfficialCorrect = q.answer.includes(optIdx);
      const isUserChoice = userAns.includes(optIdx);

      let optionClasses = 'review-option';
      if (isOfficialCorrect) {
        optionClasses += ' official-correct';
      } else if (isUserChoice) {
        optionClasses += ' user-wrong';
      }

      let badge = '';
      if (isOfficialCorrect && isUserChoice) {
        badge = ' <span class="review-opt-badge correct">Bạn chọn đúng ✓</span>';
      } else if (isOfficialCorrect) {
        badge = ' <span class="review-opt-badge correct">Đáp án đúng ★</span>';
      } else if (isUserChoice) {
        badge = ' <span class="review-opt-badge wrong">Bạn chọn sai ✗</span>';
      }

      optionsHtml += `
        <div class="${optionClasses}">
          <div class="option-letter">${letters[optIdx] || optIdx + 1}</div>
          <div class="option-text">${escapeHtml(optText)}${badge}</div>
        </div>
      `;
    });

    card.innerHTML = `
      <div class="review-card-header">
        <span class="question-badge">Câu ${idx + 1}/${state.questions.length} • Đề cương #${q.id}</span>
        <span class="review-status-badge">${statusText}</span>
      </div>
      <div class="question-text">${escapeHtml(q.question)}</div>
      ${renderDiagram(q)}
      <div class="review-options-list">
        ${optionsHtml}
      </div>
      <div class="review-explanation">
        <div class="review-explanation-title">💡 Giải thích &amp; Phân tích nguyên lý:</div>
        <div class="review-explanation-text">${escapeHtml(q.explanation || 'Đáp án chính xác theo đề cương ôn tập môn Quản trị mạng.')}</div>
      </div>
    `;

    bindImageZoom(card);
    elements.reviewCardsContainer.appendChild(card);
  });

  if (renderedCount === 0) {
    elements.reviewCardsContainer.innerHTML = '<div class="card" style="text-align:center;color:var(--text-muted);">Không có câu hỏi nào thuộc bộ lọc này.</div>';
  }
}

// Screen navigation
function showScreen(screenId) {
  state.currentScreen = screenId;
  if (elements.screenLobby) elements.screenLobby.classList.toggle('active', screenId === 'lobby');
  if (elements.screenExam) elements.screenExam.classList.toggle('active', screenId === 'exam');
  if (elements.screenResult) elements.screenResult.classList.toggle('active', screenId === 'result');
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Utility to escape HTML
function escapeHtml(str) {
  if (!str) return '';
  return str
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#039;");
}

// Bootstrap on DOM load
window.addEventListener('DOMContentLoaded', initApp);
