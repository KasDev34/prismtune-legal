// Tableau des fréquences : le tableau écrit dans la page devient sonore et suit le diapason choisi.
Outil.monte('frequences', function (box, T) {
  const { el, hz, joue } = Outil;
  const table = box.parentNode.querySelector('table'); if (!table) return;
  if (window.Compte) Compte.suit(table, 'frequences');   // le tableau sonore est hors du bloc
  const champ = el('input', { type: 'number', min: '415', max: '466', step: 'any', value: '440', inputmode: 'numeric' });
  const dit = el('p', { class: 'resultat', role: 'status', text: T.aide });
  box.appendChild(el('label', {}, [el('span', { text: T.diapason }), champ]));
  box.appendChild(dit);
  let la = 440;
  const ecrit = x => x.toFixed(2).replace('.', T.decimale);
  const lignes = Array.from(table.tBodies[0].rows), boutons = lignes.map((tr, p) => Array.from(tr.cells).slice(1).map((td, o) => {
    const b = el('button', { type: 'button', tabindex: '-1' }), midi = (o + 1) * 12 + p, note = tr.cells[0].textContent + ' ' + o;
    td.textContent = ''; td.appendChild(b);
    b.addEventListener('click', () => { joue(hz(midi, la)); dit.textContent = note + ' : ' + ecrit(hz(midi, la)) + ' Hz'; viser(p, o); });
    b.dataset.midi = midi; b.dataset.note = note;
    return b;
  }));
  // une seule case dans l'ordre de tabulation, les flèches font le reste
  let ici = boutons[9][4];
  function viser(p, o) { ici.tabIndex = -1; ici = boutons[p][o]; ici.tabIndex = 0; }
  viser(9, 4);
  table.addEventListener('keydown', e => {
    const pas = { ArrowUp: [-1, 0], ArrowDown: [1, 0], ArrowLeft: [0, -1], ArrowRight: [0, 1] }[e.key]; if (!pas) return;
    const p = boutons.findIndex(l => l.includes(e.target)); if (p < 0) return;
    e.preventDefault();
    const sens = getComputedStyle(table).direction === 'rtl' ? -1 : 1;
    viser(Math.min(11, Math.max(0, p + pas[0])), Math.min(8, Math.max(0, boutons[p].indexOf(e.target) + pas[1] * sens)));
    ici.focus();
  });
  function dessine() {
    boutons.flat().forEach(b => { const v = ecrit(hz(Number(b.dataset.midi), la)); b.textContent = v; b.setAttribute('aria-label', b.dataset.note + ', ' + v + ' Hz'); });
  }
  champ.addEventListener('change', () => { la = Math.min(466, Math.max(415, Number(champ.value) || 440)); champ.value = la; dessine(); dit.textContent = T.montre.replace('{n}', String(la).replace('.', T.decimale)); });
  dessine();
});
