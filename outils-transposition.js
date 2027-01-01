// Transposition : note ou tonalité, du son réel à la partition et retour.
Outil.monte('transposition', function (box, T) {
  const { el, choix, hz, joue } = Outil;
  const MAJ = ['C', 'D♭', 'D', 'E♭', 'E', 'F', 'F♯', 'G', 'A♭', 'A', 'B♭', 'B'], MIN = ['C', 'C♯', 'D', 'E♭', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'B♭', 'B'];
  const NOTE = ['C', 'C♯', 'D', 'E♭', 'E', 'F', 'F♯', 'G', 'A♭', 'A', 'B♭', 'B'];
  // demi-tons entre le son entendu et la note écrite
  const INSTRUMENTS = { trumpet: 2, soprano: 2, alto: 9, clarinet_a: 3, tenor: 14, baritone: 21, horn: 7, guitar: 12 };
  // « D4 », « Dm » ; avec le solfège « Ré4 (D4) », « Ré m (Dm) »
  const nom = (n, min, oct) => { const s = (min ? 'm' : '') + (oct === undefined ? '' : oct);
    return T.solfege ? T.solfege[n[0]] + n.slice(1) + (min ? ' m' : '') + (oct === undefined ? '' : oct) + ' (' + n + s + ')' : n + s; };
  const inst = choix(T.instrument, Object.keys(INSTRUMENTS).map(k => [k, T.instruments[k]]), 'alto');
  const sens = choix(T.sens, [['ecrit', T.versPartie], ['reel', T.versReel]]);
  const quoi = choix(T.convertis, [['note', T.unenote], ['maj', T.majeure], ['min', T.mineure]]);
  const note = choix(T.note, NOTE.map((n, i) => [i, nom(n)]), 0);
  const octave = choix(T.octave, [2, 3, 4, 5, 6].map(o => [o, String(o)]), 4);
  const dit = el('p', { class: 'resultat', role: 'status' });
  const ecoute = el('button', { type: 'button', class: 'go-btn', text: T.ecouter });
  [inst.boite, sens.boite, quoi.boite, note.boite, octave.boite, dit, ecoute].forEach(e => box.appendChild(e));
  let reel = 60;
  function calcule() {
    const d = INSTRUMENTS[inst.s.value], signe = sens.s.value === 'ecrit' ? 1 : -1, q = quoi.s.value, p = Number(note.s.value);
    const table = q === 'maj' ? MAJ : q === 'min' ? MIN : NOTE;
    octave.boite.hidden = ecoute.hidden = q !== 'note';
    Array.from(note.s.options).forEach((o, i) => { o.textContent = nom(table[i], q === 'min'); });
    const res = table[(p + signe * d + 120) % 12];
    let txt = nom(res, q === 'min');
    if (q === 'note') {
      const m = (Number(octave.s.value) + 1) * 12 + p, sortie = m + signe * d;
      reel = signe === 1 ? m : sortie;
      txt = nom(res, false, Math.floor(sortie / 12) - 1);
    }
    dit.textContent = (signe === 1 ? T.ecritsur : T.onentend).replace('{note}', txt);
  }
  [inst, sens, quoi, note, octave].forEach(x => x.s.addEventListener('change', calcule));
  ecoute.addEventListener('click', () => joue(hz(reel)));
  calcule();
});
