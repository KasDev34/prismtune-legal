// BPM → millisecondes, avec frappe du tempo.
Outil.monte('bpm', function (box, T) {
  const { el } = Outil, C = window.Calc;
  const champ = el('input', { type: 'number', min: '20', max: '400', value: '120', inputmode: 'numeric' });
  const frappe = el('button', { type: 'button', class: 'go-btn', text: T.frapper });
  const dit = el('p', { class: 'resultat', role: 'status' }), corps = el('tbody'), table = el('table', {}, [corps]);
  let frappes = [];
  function montre() {
    const bpm = Number(champ.value), ok = bpm >= 20 && bpm <= 400;
    dit.textContent = ok ? '' : T.faux; corps.textContent = '';
    if (ok) Object.entries(C.durations(bpm)).forEach(([k, v]) => corps.appendChild(el('tr', {}, [el('th', { scope: 'row', text: T.noms[k] }), el('td', { text: '\u200e' + Math.round(v) + ' ms' })])));
  }
  // « click » couvre le doigt, la souris, Entrée et Espace ; une pause de 2,5 s recommence la mesure
  frappe.addEventListener('click', () => {
    const t = performance.now(), ecart = t - frappes[frappes.length - 1];
    if (ecart < 150) return; // double clic ou rebond : ce n'est pas un tempo
    if (ecart > 2500) frappes = [];
    frappes.push(t); if (frappes.length > 8) frappes.shift();
    const bpm = C.tapBpm(frappes); if (bpm) { champ.value = bpm; montre(); }
  });
  champ.addEventListener('input', montre);
  [el('label', {}, [el('span', { text: T.bpm }), champ]), frappe, dit, table].forEach(e => box.appendChild(e));
  montre();
});
