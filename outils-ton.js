// Quatre notes → de combien de demi-tons déplacer la chanson, ou « ne rentre pas ».
Outil.monte('ton', function (box, T) {
  const { el, choix } = Outil, C = window.Calc, notes = [];
  for (let m = C.midi(0, 2); m <= C.midi(0, 6); m++) notes.push([m, Outil.note(T, C.EN[m % 12], Math.floor(m / 12) - 1)]);
  const choisis = [C.midi(2, 3), C.midi(7, 4), C.midi(9, 2), C.midi(4, 4)].map((defaut, i) => choix(T.listes[i], notes, defaut));
  const ton = (v, pas) => { const q = v >= 12 ? 'mineure' : 'majeure'; return T['format_tonalite_' + q].replace('{nom}', T['tonalites_' + q + 's'][(v % 12 + pas + 12) % 12]); };
  const cle = choix(T.origine, [['', T.inconnue], ...Array.from({ length: 24 }, (_, v) => [v, ton(v, 0)])], '');
  const dit = el('p', { class: 'resultat', role: 'status' });
  [...choisis.map(c => c.boite), cle.boite, dit].forEach(e => box.appendChild(e));
  const signe = n => n > 0 ? '+' + n : String(n).replace('-', '−');
  const demi = (un, plusieurs, n) => (n === 1 ? un : plusieurs).replace('{n}', n);
  function montre() {
    const r = C.transpose(...choisis.map(c => Number(c.s.value)));
    if (r.error) dit.textContent = T.ordre;
    else if (!r.fits) dit.textContent = demi(T.depasse1, T.depasseN, r.over);
    else {
      const pas = r.best ? demi(r.best < 0 ? T.descendez1 : T.montez1, r.best < 0 ? T.descendezN : T.montezN, Math.abs(r.best)) : T.garder;
      dit.textContent = pas + ' ' + T.possibles.replace('{a}', signe(r.min)).replace('{b}', signe(r.max)) + (cle.s.value === '' ? '' : ' ' + T.nouvelle.replace('{ton}', ton(Number(cle.s.value), r.best)));
    }
  }
  [...choisis, cle].forEach(c => c.s.addEventListener('change', montre));
  montre();
});
