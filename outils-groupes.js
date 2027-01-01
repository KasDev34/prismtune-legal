// Lecteur de clics par groupement : clics programmés sur l'horloge audio, démarrage sur appui seulement.
Outil.monte('groupes', function (box, T) {
  const { el, choix } = Outil, C = window.Calc;
  const LISTE = [['7/8', '2+2+3'], ['7/8', '3+2+2'], ['7/8', '2+3+2'], ['5/4', '3+2'], ['5/4', '2+3'], ['5/8', '3+2'], ['5/8', '2+3']];
  // la valeur porte la mesure : 5/4 et 5/8 ont les mêmes groupements
  const groupe = choix(T.groupement, LISTE.map(([m, g]) => [m + ' ' + g, T.ligne.replace('{m}', m).replace('{g}', g).replace('{u}', m === '5/4' ? T.noires : T.croches)]), '7/8 2+2+3');
  const tempo = el('input', { type: 'range', min: '60', max: '240', value: '120' }), val = el('b', { text: '120' });
  const titre = el('span', { text: T.tempo + ' ' }); titre.appendChild(val);
  const go = el('button', { type: 'button', class: 'go-btn', text: T.demarrer }), temps = el('div', { class: 'temps', dir: 'ltr' });
  let acc, ctx, minuteur = 0, suivant = 0, i = 0, file = [], image = 0;
  function dessine() {
    acc = C.accents(groupe.s.value.split(' ')[1]); temps.textContent = '';
    acc.forEach((a, n) => temps.appendChild(el('span', { text: n + 1, 'data-a': a })));
  }
  function clic(t, a) {
    const o = ctx.createOscillator(), g = ctx.createGain();
    o.type = 'triangle'; o.frequency.value = [1100, 1500, 2000][a];
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime([.08, .16, .25][a], t + .001); g.gain.exponentialRampToValueAtTime(.0005, t + .06);
    o.connect(g).connect(ctx.destination); o.start(t); o.stop(t + .07);
  }
  function prevoit() {
    if (suivant < ctx.currentTime - .2) suivant = ctx.currentTime + .05;
    while (suivant < ctx.currentTime + .15) { i %= acc.length; clic(suivant, acc[i]); file.push([suivant, i]); suivant += 60 / Number(tempo.value); i++; }
  }
  function peint() {
    let ici = null; while (file.length && file[0][0] <= ctx.currentTime) ici = file.shift();
    if (ici) Array.from(temps.children).forEach((s, n) => s.classList.toggle('on', n === ici[1]));
    image = requestAnimationFrame(peint);
  }
  function arrete() { clearInterval(minuteur); minuteur = 0; cancelAnimationFrame(image); file = []; go.textContent = T.demarrer; Array.from(temps.children).forEach(s => s.classList.remove('on')); }
  function demarre() {
    ctx = ctx || new (window.AudioContext || window.webkitAudioContext)(); ctx.resume();
    i = 0; suivant = ctx.currentTime + .08; prevoit(); minuteur = setInterval(prevoit, 25); image = requestAnimationFrame(peint); go.textContent = T.arreter;
  }
  go.addEventListener('click', () => minuteur ? arrete() : demarre());
  groupe.s.addEventListener('change', () => { dessine(); i = 0; file = []; });
  tempo.addEventListener('input', () => { val.textContent = tempo.value; });
  document.addEventListener('visibilitychange', () => { if (document.hidden) arrete(); });
  [groupe.boite, el('label', {}, [titre, tempo]), temps, go].forEach(e => box.appendChild(e));
  dessine();
});
