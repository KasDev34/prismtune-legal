// Capodastre dans les deux sens, avec le schéma du manche.
Outil.monte('capo', function (box, T) {
  const { el, choix } = Outil;
  const MAJ = ['C', 'D♭', 'D', 'E♭', 'E', 'F', 'F♯', 'G', 'A♭', 'A', 'B♭', 'B'], MIN = ['C', 'C♯', 'D', 'E♭', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'B♭', 'B'];
  const FORMES = [[0], [9], [7], [4], [2], [9, true], [4, true], [2, true]];
  const nom = (pc, min) => { const n = (min ? MIN : MAJ)[pc], s = min ? 'm' : ''; return T.solfege ? T.solfege[n[0]] + n.slice(1) + (min ? ' m' : '') + ' (' + n + s + ')' : n + s; };
  const sens = choix(T.cherche, [['son', T.entendu], ['forme', T.ajouer]]);
  const forme = choix(T.forme, FORMES.map((f, i) => [i, nom(f[0], f[1])]), 2);
  const accords = []; [false, true].forEach(m => { for (let p = 0; p < 12; p++) accords.push([p + (m ? 'm' : ''), nom(p, m)]); });
  const voulu = choix(T.voulu, accords, '10');
  const cases = choix(T.capocase, [0, 1, 2, 3, 4, 5, 6, 7].map(i => [i, i ? String(i) : T.sans]), 3);
  const dit = el('p', { class: 'resultat', role: 'status' });
  const NS = 'http://www.w3.org/2000/svg', svg = document.createElementNS(NS, 'svg');
  svg.setAttribute('viewBox', '0 0 320 90'); svg.setAttribute('role', 'img'); svg.setAttribute('dir', 'ltr');
  [sens.boite, forme.boite, voulu.boite, cases.boite, dit, svg].forEach(e => box.appendChild(e));
  function trait(tag, a) { const e = document.createElementNS(NS, tag); Object.entries(a).forEach(([k, v]) => e.setAttribute(k, v)); svg.appendChild(e); return e; }
  function manche(n) {
    svg.textContent = '';
    for (let c = 0; c <= 7; c++) trait('line', { x1: 20 + c * 40, x2: 20 + c * 40, y1: 10, y2: 66, stroke: 'currentColor', 'stroke-width': c ? 1 : 4 });
    for (let s = 0; s < 6; s++) trait('line', { x1: 20, x2: 300, y1: 13 + s * 10, y2: 13 + s * 10, stroke: 'currentColor', 'stroke-width': .6 + s * .25 });
    for (let c = 1; c <= 7; c++) trait('text', { x: c * 40, y: 84, 'text-anchor': 'middle', 'font-size': 11, fill: 'currentColor' }).textContent = c;
    if (n) trait('rect', { x: 20 + n * 40 - 14, y: 6, width: 10, height: 64, rx: 5, fill: 'currentColor' });
    svg.setAttribute('aria-label', n ? T.capoen.replace('{n}', n) : T.sans);
  }
  function calcule() {
    const inverse = sens.s.value === 'forme', n = Number(cases.s.value);
    forme.boite.hidden = inverse; voulu.boite.hidden = !inverse; cases.boite.hidden = inverse;
    svg.style.display = inverse ? 'none' : '';
    if (!inverse) {
      const [pc, min] = FORMES[forme.s.value];
      dit.textContent = T.onentend.replace('{accord}', nom((pc + n) % 12, min));
    } else {
      const pc = parseInt(voulu.s.value, 10), min = voulu.s.value.endsWith('m');
      const liste = FORMES.filter(f => !!f[1] === min).map(f => [(pc - f[0] + 12) % 12, f[0]]).filter(x => x[0] <= 7).sort((a, b) => a[0] - b[0])
        .map(([c, p]) => (c ? T.avec : T.avecsans).replace('{forme}', nom(p, min)).replace('{n}', c));
      dit.textContent = liste.length ? liste.join(' · ') : T.aucune;
    }
    manche(n);
  }
  [sens, forme, voulu, cases].forEach(x => x.s.addEventListener('change', calcule));
  calcule();
});
