// Métronome en ligne : les clics sont programmés à l'avance sur l'horloge audio, donc réguliers même si la page travaille.
(function () {
  const box = document.getElementById('metro'), num = box.querySelector('.tempo input'), slide = box.querySelector('.slide'), go = box.querySelector('.go-btn'), beatsEl = box.querySelector('.beats');
  let bpm = 100, beats = 4, div = 1, acc = [2, 1, 1, 1], ctx, timer, next = 0, tick = 0, queue = [], raf = 0, taps = [];
  try { const s = JSON.parse(localStorage.getItem('pt-metro')); if (s && s.bpm >= 30 && s.bpm <= 300 && s.acc.length === s.beats && s.beats <= 12 && s.div <= 4) { bpm = s.bpm; beats = s.beats; div = s.div; acc = s.acc; } } catch (e) {}
  const save = () => { try { localStorage.setItem('pt-metro', JSON.stringify({ bpm, beats, div, acc })); } catch (e) {} };

  function setBpm(v) { bpm = Math.max(30, Math.min(300, Math.round(v) || 100)); num.value = bpm; slide.value = bpm; save(); }
  function drawBeats() {
    beatsEl.textContent = '';
    acc.forEach(function (a, i) {
      const b = document.createElement('button'); b.type = 'button'; b.dataset.a = a; b.setAttribute('aria-label', String(i + 1)); b.setAttribute('aria-pressed', a > 0);
      b.addEventListener('click', function () { acc[i] = (acc[i] + 2) % 3; b.dataset.a = acc[i]; b.setAttribute('aria-pressed', acc[i] > 0); save(); });
      beatsEl.appendChild(b);
    });
  }
  function options(key, values, get, set) {
    const w = box.querySelector('[data-k="' + key + '"]');
    values.forEach(function (v) {
      const b = document.createElement('button'); b.type = 'button'; b.textContent = v; b.setAttribute('aria-pressed', v === get());
      b.addEventListener('click', function () { set(v); w.querySelectorAll('button').forEach(o => o.setAttribute('aria-pressed', o === b)); save(); });
      w.appendChild(b);
    });
  }
  function click(t, kind) {   // bloc de bois : 2 accent, 1 temps, 0 subdivision
    const o = ctx.createOscillator(), g = ctx.createGain(), f = [1150, 1320, 1980][kind], v = [.16, .4, .62][kind];
    o.type = 'triangle'; o.frequency.setValueAtTime(f * 1.5, t); o.frequency.exponentialRampToValueAtTime(f, t + .006);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + .001); g.gain.exponentialRampToValueAtTime(.0005, t + (kind ? .07 : .035));
    o.connect(g).connect(ctx.destination); o.start(t); o.stop(t + .09);
  }
  function plan() {
    if (next < ctx.currentTime - .2) next = ctx.currentTime + .05;
    while (next < ctx.currentTime + .15) {
      const b = Math.floor(tick / div) % beats, sub = tick % div;
      if (sub === 0) { if (acc[b]) click(next, acc[b]); queue.push([next, b]); } else if (acc[b]) click(next, 0);
      next += 60 / bpm / div; tick = (tick + 1) % (beats * div);
    }
  }
  function paint() {
    const now = ctx.currentTime - (ctx.outputLatency || 0); let cur = null;
    while (queue.length && queue[0][0] <= now) cur = queue.shift();
    if (cur) [...beatsEl.children].forEach((b, i) => b.classList.toggle('on', i === cur[1]));
    raf = requestAnimationFrame(paint);
  }
  function start() {
    ctx = ctx || new (window.AudioContext || window.webkitAudioContext)(); ctx.resume();
    tick = 0; queue = []; next = ctx.currentTime + .08; plan(); timer = setInterval(plan, 25); raf = requestAnimationFrame(paint); go.textContent = box.dataset.stop;
  }
  function stop() { clearInterval(timer); timer = 0; cancelAnimationFrame(raf); [...beatsEl.children].forEach(b => b.classList.remove('on')); go.textContent = box.dataset.start; }
  const toggle = () => timer ? stop() : start();

  go.addEventListener('click', toggle);
  num.addEventListener('change', () => setBpm(+num.value)); num.addEventListener('focus', () => num.select());
  slide.addEventListener('input', () => setBpm(+slide.value));
  box.querySelectorAll('.step').forEach(b => b.addEventListener('click', () => setBpm(bpm + +b.dataset.d)));
  box.querySelector('.tap').addEventListener('click', function () {
    const t = performance.now(); if (taps.length && t - taps[taps.length - 1] > 2200) taps = [];
    taps.push(t); if (taps.length > 6) taps.shift(); if (taps.length > 1) setBpm(60000 * (taps.length - 1) / (t - taps[0]));
  });
  document.addEventListener('keydown', function (e) { if (e.code === 'Space' && !e.target.closest('button, input, summary, a')) { e.preventDefault(); toggle(); if (window.Compte) Compte.outil('metronome'); } });
  options('beats', [2, 3, 4, 5, 6, 7, 8, 9, 12], () => beats, function (v) { beats = v; acc = Array.from({ length: v }, (_, i) => i ? 1 : 2); tick = 0; queue = []; drawBeats(); });
  options('div', [1, 2, 3, 4], () => div, function (v) { div = v; tick = 0; });
  if (window.Compte) Compte.suit(box, 'metronome');
  setBpm(bpm); drawBeats();
})();
