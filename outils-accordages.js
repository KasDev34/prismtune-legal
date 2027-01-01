// Accordages : un bouton son par corde, et de combien la détendre.
Outil.monte('accordages', function (box, T) {
  const { el, choix, note, hz, midi, joue, pluriel } = Outil;
  const STANDARD = ['E2', 'A2', 'D3', 'G3', 'B3', 'E4'];
  const ACCORDAGES = { half: ['E♭2', 'A♭2', 'D♭3', 'G♭3', 'B♭3', 'E♭4'], dadgad: ['D2', 'A2', 'D3', 'G3', 'A3', 'D4'], openg: ['D2', 'G2', 'D3', 'G3', 'B3', 'D4'],
    opend: ['D2', 'A2', 'D3', 'F♯3', 'A3', 'D4'], dropc: ['C2', 'G2', 'C3', 'F3', 'A3', 'D4'], standard: STANDARD };
  const c = choix(T.accordage, Object.keys(ACCORDAGES).map(k => [k, T['acc_' + k]]), 'half');
  const liste = el('ul', { class: 'cordes' });
  box.appendChild(c.boite); box.appendChild(liste);
  function dessine() {
    liste.textContent = '';
    ACCORDAGES[c.s.value].forEach((n, i) => {
      const ecart = midi(STANDARD[i]) - midi(n);
      const b = el('button', { type: 'button', text: T.corde.replace('{n}', 6 - i).replace('{note}', note(T, n.slice(0, -1), n.slice(-1))) });
      b.addEventListener('click', () => joue(hz(midi(n))));
      liste.appendChild(el('li', {}, [b, el('span', { text: ecart === 0 ? T.garder : pluriel(T.baisser, ecart) })]));
    });
  }
  c.s.addEventListener('change', dessine);
  dessine();
});
