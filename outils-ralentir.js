// Ralentir un morceau : le fichier est ouvert ici, dans le navigateur, et n'est envoyé nulle part.
(function () {
  const box = document.getElementById('slow'), $ = s => box.querySelector(s), son = new Audio(), choix = $('#fichier'), onde = $('.onde'), toile = $('canvas'), go = $('.table .go-btn'), dit = $('.say'), slide = $('.slide'), sortie = $('output'), tout = $('[data-b=tout]');
  let pics = null, a = null, b = null, vitesse = 75, lien = '', tour = 0, geste = null, raf = 0, zoom = 1, v0 = 0;
  const N = 24000, large = () => duree() / zoom; // N : finesse du dessin ; v0 et large() : partie du morceau visible
  son.preload = 'auto'; son.preservesPitch = son.webkitPreservesPitch = son.mozPreservesPitch = true;
  const duree = () => isFinite(son.duration) ? son.duration : 0, borne = (v, x, y) => Math.max(x, Math.min(y, v));
  const heure = t => Math.floor(t / 60) + ':' + String(Math.floor(t % 60)).padStart(2, '0');

  function regle(v) { vitesse = borne(Math.round(v), 30, 120); son.defaultPlaybackRate = son.playbackRate = vitesse / 100; slide.value = vitesse; slide.setAttribute('aria-valuetext', vitesse + ' %'); sortie.textContent = vitesse + ' %'; }
  function passage(x, y) { if (x !== null && y !== null && y - x < .3) y = Math.min(duree(), x + .3); a = x; b = y; tout.disabled = a === null && b === null; dessine(); }

  function dessine() {
    const w = onde.clientWidth, h = onde.clientHeight, k = Math.min(devicePixelRatio || 1, 2), d = duree(); if (!w || !d) return;
    if (toile.width !== Math.round(w * k)) { toile.width = Math.round(w * k); toile.height = Math.round(h * k); }
    if (zoom > 1 && !geste && a === null && b === null && (son.currentTime < v0 || son.currentTime > v0 + large() * .92)) v0 = borne(son.currentTime - large() * .08, 0, d - large());
    const l = large(), X = t => (t - v0) / l * w, c = toile.getContext('2d'); c.setTransform(k, 0, 0, k, 0, 0); c.clearRect(0, 0, w, h);
    const xa = X(a === null ? 0 : a), xb = X(b === null ? d : b), xt = X(son.currentTime), choisi = a !== null || b !== null;
    if (choisi) { c.fillStyle = '#6b2c1c'; c.fillRect(xa, 0, xb - xa, h); }
    for (let x = 0; x < w; x += 4) {
      const i = Math.floor((v0 + x / w * l) / d * N), j = Math.max(i + 1, Math.floor((v0 + (x + 4) / w * l) / d * N)); let v = pics ? 0 : .08;
      if (pics) for (let n = i; n < j && n < N; n++) v = Math.max(v, pics[n]);
      const e = Math.max(2, v * (h - 26)); c.fillStyle = x + 2 < xa || x > xb ? '#7a5146' : x < xt ? '#FBF1E8' : '#FF6A4D'; c.fillRect(x, (h - e) / 2, 3, e);
    }
    if (choisi) { c.fillStyle = '#FFB45C'; for (const x of [xa, xb]) { if (x < -1 || x > w + 1) continue; const p = borne(x, 1.5, w - 1.5); c.fillRect(p - 1.5, 0, 3, h); c.fillRect(p === 1.5 || x === xa ? p - 1.5 : p - 10.5, 0, 12, 12); } }
    if (xt >= 0 && xt <= w) { c.fillStyle = '#FBF1E8'; c.fillRect(borne(xt, 1, w - 1) - 1, 0, 2, h); }
    $('.ici').textContent = heure(son.currentTime); onde.setAttribute('aria-valuenow', Math.round(son.currentTime)); onde.setAttribute('aria-valuetext', heure(son.currentTime));
  }
  function boucle() { const fin = b === null ? duree() : b; if (!son.paused && (son.currentTime >= fin - .01 || (a !== null && son.currentTime < a - .25))) son.currentTime = a || 0; }
  function peint() { boucle(); dessine(); raf = son.paused ? 0 : requestAnimationFrame(peint); }
  function loupe(z) { const m = a !== null || b !== null ? ((a || 0) + (b === null ? duree() : b)) / 2 : son.currentTime; zoom = borne(z, 1, 32); v0 = borne(m - large() / 2, 0, duree() - large()); box.querySelectorAll('[data-z]').forEach(k => { k.disabled = zoom === (+k.dataset.z > 0 ? 32 : 1); }); dessine(); }
  function va(t) { if (!duree()) return; son.currentTime = borne(t, 0, Math.max(0, duree() - .05)); dessine(); }
  function joue() { if (!son.paused) return son.pause(); if (son.currentTime >= (b === null ? duree() : b) - .05 || (a !== null && son.currentTime < a)) son.currentTime = a || 0; son.play().catch(rate); }
  function rate() { if (!son.error) return; $('.table').hidden = true; $('.vide').hidden = false; dit.textContent = box.dataset.bad; }

  async function forme(fichier, n) { // dessin du son, à basse résolution pour ménager la mémoire du téléphone
    try {
      if (fichier.size > 12e7) return;
      const C = window.OfflineAudioContext || window.webkitOfflineAudioContext, t = await new C(1, 1, 8000).decodeAudioData(await fichier.arrayBuffer()); if (n !== tour) return;
      const d = t.getChannelData(0), pas = d.length / N, p = new Float32Array(N); let max = 0;
      for (let i = 0; i < N; i++) { let m = 0; for (let j = Math.floor(i * pas), f = Math.min(d.length, Math.floor((i + 1) * pas) + 1); j < f; j++) { const v = Math.abs(d[j]); if (v > m) m = v; } p[i] = m; if (m > max) max = m; }
      pics = p.map(v => Math.pow(v / (max || 1), .8)); dessine();
    } catch (e) { /* le son se lit quand même, sans dessin */ }
  }
  function ouvre(fichier, nom) {
    const n = ++tour; son.pause(); if (lien) URL.revokeObjectURL(lien); lien = URL.createObjectURL(fichier); pics = null; a = b = null; zoom = 1; v0 = 0; tout.disabled = true; dit.textContent = '';
    son.src = lien; regle(vitesse); $('.titre b').textContent = nom; forme(fichier, n);
  }
  son.addEventListener('loadedmetadata', function () { $('.vide').hidden = true; $('.table').hidden = false; $('.fin').textContent = heure(duree()); onde.setAttribute('aria-valuemax', Math.round(duree())); regle(vitesse); loupe(1); });
  son.addEventListener('error', rate);
  son.addEventListener('play', function () { go.textContent = box.dataset.pause; if (!raf) raf = requestAnimationFrame(peint); });
  son.addEventListener('pause', function () { go.textContent = box.dataset.play; dessine(); });
  son.addEventListener('timeupdate', boucle); son.addEventListener('seeked', dessine);
  son.addEventListener('ended', function () { son.currentTime = a || 0; son.play().catch(rate); });

  choix.addEventListener('change', function () { const f = choix.files[0]; if (f) ouvre(f, f.name.replace(/\.[^.]+$/, '')); choix.value = ''; });
  $('.essai').addEventListener('click', async function () { try { const r = await fetch(box.dataset.demo); if (!r.ok) throw 0; ouvre(await r.blob(), 'J.-S. Bach, BWV 846'); } catch (e) { dit.textContent = box.dataset.bad; } });
  ['dragenter', 'dragover'].forEach(k => box.addEventListener(k, function (e) { e.preventDefault(); box.classList.add('vise'); }));
  ['dragleave', 'drop'].forEach(k => box.addEventListener(k, function (e) { e.preventDefault(); if (k === 'drop' || !box.contains(e.relatedTarget)) box.classList.remove('vise'); }));
  box.addEventListener('drop', function (e) { const f = e.dataTransfer.files[0]; if (f) ouvre(f, f.name.replace(/\.[^.]+$/, '')); });

  go.addEventListener('click', joue);
  $('[data-b=a]').addEventListener('click', () => { const t = son.currentTime; passage(t, b !== null && b > t + .3 ? b : null); });
  $('[data-b=b]').addEventListener('click', () => { const t = son.currentTime; if (t > .3) { passage(a !== null && a < t - .3 ? a : 0, t); va(a); } });
  tout.addEventListener('click', () => passage(null, null));
  slide.addEventListener('input', () => regle(+slide.value));
  box.querySelectorAll('.step').forEach(s => s.addEventListener('click', () => regle(vitesse + +s.dataset.d)));

  box.querySelectorAll('[data-z]').forEach(k => k.addEventListener('click', () => loupe(+k.dataset.z > 0 ? zoom * 2 : zoom / 2)));
  const instant = e => { const r = onde.getBoundingClientRect(); return v0 + borne((e.clientX - r.left) / r.width, 0, 1) * large(); };
  onde.addEventListener('pointerdown', function (e) {
    const w = onde.clientWidth, t = instant(e), pres = v => v !== null && Math.abs(v - t) / large() * w < 18;
    geste = { x: e.clientX, t, bord: pres(b) ? 'b' : pres(a) ? 'a' : '', bouge: false }; onde.setPointerCapture(e.pointerId);
  });
  onde.addEventListener('pointermove', function (e) {
    if (!geste || (!geste.bouge && Math.abs(e.clientX - geste.x) < 6)) return; geste.bouge = true; const t = instant(e);
    if (geste.bord === 'a') passage(Math.min(t, (b === null ? duree() : b) - .3), b); else if (geste.bord === 'b') passage(a, Math.max(t, (a || 0) + .3)); else passage(Math.min(geste.t, t), Math.max(geste.t, t));
  });
  onde.addEventListener('pointerup', function (e) { if (!geste) return; if (!geste.bouge) va(instant(e)); else if (!geste.bord || son.currentTime < (a || 0) || (b !== null && son.currentTime > b)) va(a || 0); geste = null; });
  onde.addEventListener('pointercancel', () => { geste = null; });
  onde.addEventListener('keydown', function (e) { const d = { ArrowLeft: -2, ArrowDown: -2, ArrowRight: 2, ArrowUp: 2, PageDown: -15, PageUp: 15 }[e.key]; if (d) { e.preventDefault(); va(son.currentTime + d); } else if (e.key === 'Home') { e.preventDefault(); va(a || 0); } });
  document.addEventListener('keydown', function (e) { if (e.code === 'Space' && !$('.table').hidden && !e.target.closest('button, input, summary, a')) { e.preventDefault(); joue(); } });
  addEventListener('resize', dessine);
  if (window.Compte) Compte.suit(box, 'ralentir');
  regle(75);
})();
