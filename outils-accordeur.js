// Accordeur en ligne : le son est analysé ici même, jamais enregistré ni envoyé.
(function () {
  const box = document.getElementById('tuner'), say = box.querySelector('.say'), hzEl = box.querySelector('.hz');
  const noteEl = box.querySelector('.note b'), octEl = box.querySelector('.note sub'), go = box.querySelector('.go-btn');
  const strings = box.querySelector('.strings'), hint = box.querySelector('.hint'), svg = box.querySelector('svg');
  const SETS = { guitar: [40, 45, 50, 55, 59, 64], bass: [28, 33, 38, 43], ukulele: [67, 60, 64, 69], violin: [55, 62, 69, 76], any: [] };
  const lang = document.documentElement.lang, solfege = ['fr', 'es', 'it', 'pt', 'ar', 'ru', 'tr'].includes(lang);
  const AR = ['دو', 'دو♯', 'ري', 'ري♯', 'مي', 'فا', 'فا♯', 'صول', 'صول♯', 'لا', 'لا♯', 'سي'];
  const RU = ['До', 'До♯', 'Ре', 'Ре♯', 'Ми', 'Фа', 'Фа♯', 'Соль', 'Соль♯', 'Ля', 'Ля♯', 'Си'];
  const DO = ['Do', 'Do♯', lang === 'fr' ? 'Ré' : lang === 'pt' ? 'Ré' : 'Re', '', 'Mi', 'Fa', 'Fa♯', 'Sol', 'Sol♯', lang === 'pt' ? 'Lá' : 'La', '', 'Si'];
  DO[3] = DO[2] + '♯'; DO[10] = DO[9] + '♯'; if (lang === 'pt') { DO[0] = 'Dó'; DO[1] = 'Dó♯'; DO[5] = 'Fá'; DO[6] = 'Fá♯'; }
  const EN = ['C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'A♯', 'B'], DE = EN.slice(0, 11).concat('H');
  const NAMES = lang === 'ar' ? AR : lang === 'ru' ? RU : solfege ? DO : (lang === 'de' || lang === 'pl') ? DE : EN;
  const freq = m => 440 * Math.pow(2, (m - 69) / 12), name = m => NAMES[((m % 12) + 12) % 12], oct = m => Math.floor(m / 12) - 1;

  // Éventail de 21 blocs : 5 centièmes chacun, le bloc du milieu est la note juste.
  const N = 21, blocks = [];
  for (let i = 0; i < N; i++) {
    const r = document.createElementNS('http://www.w3.org/2000/svg', 'rect'), mid = i === (N - 1) / 2;
    const h = mid ? 78 : 56;
    r.setAttribute('width', mid ? 30 : 24); r.setAttribute('height', h); r.setAttribute('x', 320 - (mid ? 15 : 12)); r.setAttribute('y', 12); r.setAttribute('rx', 7);
    r.setAttribute('transform', 'rotate(' + (i - (N - 1) / 2) * 7.6 + ' 320 316)');
    svg.appendChild(r); blocks.push(r);
  }
  function dial(cents, good) {
    const at = cents === null ? -1 : Math.round(Math.max(-50, Math.min(50, cents)) / 5) + 10;
    blocks.forEach(function (b, i) {
      const lit = at >= 0 && (at < 10 ? i >= at && i < 10 : i <= at && i > 10);
      b.setAttribute('fill', good && i === 10 ? '#63e6a5' : i === 10 ? '#ffeef2' : lit ? '#ff5f80' : '#5a2a3b');
      b.setAttribute('opacity', i === 10 && at < 0 ? .5 : 1);
    });
  }

  let inst = 'guitar', ctx, stream, node, buf, timer = 0, hist = [], quietSince = 0, tone;
  function audio() { if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)(); if (ctx.state === 'suspended') ctx.resume(); return ctx; }

  function draw() {
    strings.textContent = '';
    SETS[inst].forEach(function (m) {
      const b = document.createElement('button'); b.type = 'button'; b.dataset.m = m;
      b.innerHTML = name(m) + '<small>' + oct(m) + '</small>';
      b.addEventListener('click', function () { play(m); });
      strings.appendChild(b);
    });
    hint.hidden = !SETS[inst].length;
  }
  function play(m) {   // corde pincée douce : trois harmoniques qui s'éteignent
    const c = audio(), t = c.currentTime, out = c.createGain(); if (tone) tone.gain.setTargetAtTime(0, t, .03);
    tone = out; out.gain.setValueAtTime(0, t); out.gain.linearRampToValueAtTime(.32, t + .008); out.gain.exponentialRampToValueAtTime(.0008, t + 2.6); out.connect(c.destination);
    [[1, .7], [2, .32], [3, .14], [4, .07]].forEach(function (h) {
      const o = c.createOscillator(), g = c.createGain(); o.frequency.value = freq(m) * h[0]; g.gain.setValueAtTime(h[1], t); g.gain.exponentialRampToValueAtTime(.001, t + 2.6 / h[0]);
      o.connect(g).connect(out); o.start(t); o.stop(t + 2.7);
    });
  }

  // Hauteur du son : méthode YIN, sur un signal ramené vers 24 kHz.
  function pitch(x, sr) {
    const step = sr > 32000 ? 2 : 1, n = Math.floor(x.length / step), s = new Float32Array(n); let e = 0;
    for (let i = 0; i < n; i++) { s[i] = step === 2 ? (x[2 * i] + x[2 * i + 1]) / 2 : x[i]; e += s[i] * s[i]; }
    if (Math.sqrt(e / n) < .004) return null;
    const rate = sr / step, w = n >> 1, max = Math.min(w, Math.floor(rate / 26)), min = Math.floor(rate / 1400), d = new Float32Array(max + 1); let sum = 0, best = -1;
    d[0] = 1;
    for (let l = 1; l <= max; l++) { let v = 0; for (let i = 0; i < w; i++) { const q = s[i] - s[i + l]; v += q * q; } sum += v; d[l] = sum ? v * l / sum : 1; }
    for (let l = min; l < max; l++) if (d[l] < .14) { while (l + 1 < max && d[l + 1] < d[l]) l++; best = l; break; }
    if (best < 1) return null;
    const a = d[best - 1], b = d[best], c = d[best + 1], k = a + c - 2 * b;
    return rate / (best + (k ? (a - c) / (2 * k) : 0));
  }
  window.__pitch = pitch;

  function show(hz) {
    const exact = 69 + 12 * Math.log2(hz / 440), set = SETS[inst]; let m = Math.round(exact);
    if (set.length) { const near = set.reduce((p, q) => Math.abs(q - exact) < Math.abs(p - exact) ? q : p); if (Math.abs(near - exact) < 3.5) m = near; }
    const cents = (exact - m) * 100, good = Math.abs(cents) <= 4;
    noteEl.textContent = name(m); octEl.textContent = oct(m); dial(cents, good);
    say.textContent = good ? box.dataset.ok : cents < 0 ? box.dataset.low : box.dataset.high;
    hzEl.textContent = hz.toFixed(1) + ' Hz   ' + (cents > 0 ? '+' : cents < 0 ? '−' : '') + Math.abs(Math.round(cents)) + ' ¢';
    strings.querySelectorAll('button').forEach(function (b) { const on = +b.dataset.m === m; b.classList.toggle('good', on && good); b.classList.toggle('near', on && !good); });
  }
  function idle() { noteEl.textContent = ''; octEl.textContent = ''; hzEl.textContent = ''; dial(null); say.textContent = box.dataset.wait; strings.querySelectorAll('button').forEach(b => b.classList.remove('good', 'near')); }

  function listen() {
    node.getFloatTimeDomainData(buf);
    const hz = pitch(buf, ctx.sampleRate), now = performance.now();
    if (hz) {
      if (hist.length && Math.abs(12 * Math.log2(hz / hist[hist.length - 1])) > 1) hist = [];
      hist.push(hz); if (hist.length > 5) hist.shift(); quietSince = now;
      if (hist.length > 1) show(hist.slice().sort((a, b) => a - b)[hist.length >> 1]);
    } else if (now - quietSince > 1800) { hist = []; idle(); }
    timer = setTimeout(listen, 60);
  }
  async function start() {
    const c = audio();
    try { stream = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: false, noiseSuppression: false, autoGainControl: false } }); }
    catch (e) { say.textContent = box.dataset.denied; return; }
    node = c.createAnalyser(); node.fftSize = 8192; buf = new Float32Array(node.fftSize); c.createMediaStreamSource(stream).connect(node);
    hzEl.after(go); go.focus(); go.textContent = box.dataset.stop; quietSince = performance.now(); idle(); listen();
  }
  function stop() { box.querySelector('.dial').append(go); clearTimeout(timer); if (stream) stream.getTracks().forEach(t => t.stop()); stream = null; go.textContent = box.dataset.start; hist = []; idle(); }
  go.addEventListener('click', function () { stream ? stop() : start(); });
  document.addEventListener('visibilitychange', function () { if (document.hidden && stream) stop(); });
  box.querySelectorAll('.picks button').forEach(function (b) {
    b.addEventListener('click', function () { inst = b.dataset.i; box.querySelectorAll('.picks button').forEach(o => o.setAttribute('aria-pressed', o === b)); hist = []; draw(); idle(); });
  });
  box.querySelector('.dial').append(go);
  if (window.Compte) Compte.suit(box, 'accordeur');
  draw(); idle();
})();
