// Douze bourdons en cercle des quintes, à jouer sur son morceau. Rien ne sonne sans un appui.
Outil.monte('bourdon', function (box, T) {
  const { el, accord, hz } = Outil, C = window.Calc;
  const nom = n => accord(T, n, false);
  const NOTE = ['C', 'D♭', 'D', 'E♭', 'E', 'F', 'F♯', 'G', 'A♭', 'A', 'B♭', 'B'];
  const cercle = el('div', { class: 'cercle', dir: 'ltr' }), dit = el('p', { class: 'resultat', role: 'status', text: T.aide });
  const volume = el('input', { type: 'range', min: '0', max: '0.2', step: '0.01', value: '0.08' });
  const arret = el('button', { type: 'button', class: 'go-btn', text: T.arreter });
  let ctx, gain, oscs = [], courant = null;
  function silence() {
    if (!ctx || courant === null) return;
    const t = ctx.currentTime; gain.gain.cancelScheduledValues(t); gain.gain.setTargetAtTime(0, t, .03); oscs.forEach(o => o.stop(t + .2));
    courant.setAttribute('aria-pressed', 'false'); courant = null;
  }
  function joue(pc, bouton) {
    const encore = courant === bouton; silence(); if (encore) return;
    ctx = ctx || new (window.AudioContext || window.webkitAudioContext)(); ctx.resume();
    gain = ctx.createGain(); gain.gain.setValueAtTime(0, ctx.currentTime); gain.gain.setTargetAtTime(Number(volume.value), ctx.currentTime, .05); gain.connect(ctx.destination);
    // octave 3 et deux harmoniques, pour rester audible sur un petit haut-parleur
    oscs = [[1, .7], [2, .22], [3, .08]].map(([rang, force]) => {
      const o = ctx.createOscillator(), g = ctx.createGain(); o.frequency.value = hz(C.midi(pc, 3)) * rang; g.gain.value = force; o.connect(g).connect(gain); o.start(); return o;
    });
    courant = bouton; bouton.setAttribute('aria-pressed', 'true');
  }
  for (let i = 0; i < 12; i++) {
    const pc = i * 7 % 12, mineur = T.tonalites_mineures[C.relative(pc)], ligne = T.format_tonalite_mineure.replace('{nom}', mineur), a = i / 12 * 2 * Math.PI, n = i <= 6 ? i : 12 - i;
    const armure = i === 0 ? T.aucune : (i <= 6 ? (n === 1 ? T.diese1 : T.dieseN) : (n === 1 ? T.bemol1 : T.bemolN)).replace('{n}', n);
    const b = el('button', { type: 'button', 'aria-pressed': 'false' }, [el('b', { text: nom(NOTE[pc]) }), el('small', { text: ligne })]);
    b.style.left = 50 + 41 * Math.sin(a) + '%'; b.style.top = 50 - 41 * Math.cos(a) + '%';
    b.addEventListener('click', () => { dit.textContent = T.info.replace('{M}', nom(NOTE[pc])).replace('{m}', mineur).replace('{s}', armure); joue(pc, b); });
    cercle.appendChild(b);
  }
  volume.addEventListener('input', () => { if (courant) gain.gain.setTargetAtTime(Number(volume.value), ctx.currentTime, .03); });
  arret.addEventListener('click', silence);
  document.addEventListener('visibilitychange', () => { if (document.hidden) silence(); });
  [cercle, el('label', {}, [el('span', { text: T.volume }), volume]), arret, dit].forEach(e => box.appendChild(e));
});
