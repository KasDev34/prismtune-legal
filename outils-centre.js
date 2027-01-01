// Le même mixage avant et après le retrait du centre, avec la place de chaque son dans la stéréo. Le son n'est chargé qu'au clic.
(function () {
  const ici = document.currentScript.src;
  Outil.monte('centre', function (box, T) {
    const { el } = Outil, NS = 'http://www.w3.org/2000/svg', son = new Audio();
    let actif = null;
    const s = (tag, attrs, texte) => { const e = document.createElementNS(NS, tag); Object.entries(attrs).forEach(([k, v]) => e.setAttribute(k, v)); if (texte) e.textContent = texte; return e; };
    // place dans la stéréo (0 = gauche, 1 = droite) ; reste = part du son gardée après le calcul, mesurée par fabrication/sons.py
    const SONS = [['melodie', [[.42, .58]], true], ['echo', [[0, 1]], true], ['doublures', [[0, .12], [.88, 1]], true], ['basse', [[.42, .58]]], ['caisse', [[.42, .58]]], ['guitare', [[0, .24]]]];
    const RESTE = { melodie: .07, echo: .56, doublures: .69, basse: .63, caisse: .36, guitare: .53 };
    const dessin = s('svg', { viewBox: '0 0 360 232', role: 'img', 'aria-label': T.schema }), barres = [], X = v => 130 + v * 218;
    [[T.gauche, 130, 'start'], [T.milieu, 239, 'middle'], [T.droite, 348, 'end']].forEach(([t, x, a]) => dessin.appendChild(s('text', { x: x, y: 16, fill: '#D6C7BC', 'font-size': 14, 'text-anchor': a, direction: 'ltr' }, t)));
    dessin.appendChild(s('rect', { x: X(.42), y: 24, width: 218 * .16, height: 204, fill: '#5a2113' }));
    SONS.forEach(([cle, places, voix], k) => {
      const y = 30 + k * 34;
      dessin.appendChild(s('text', { x: 4, y: y + 17, fill: voix ? '#FFB45C' : '#FBF1E8', 'font-size': 15, 'font-weight': 700, direction: 'ltr' }, T.sons[cle]));
      places.forEach(([a, b]) => { const r = s('rect', { x: X(a), y: y, width: X(b) - X(a), height: 24, rx: 2, fill: voix ? '#FFB45C' : '#FBF1E8' }); dessin.appendChild(r); barres.push([r, cle]); });
    });
    const montre = retire => barres.forEach(([r, cle]) => r.setAttribute('opacity', retire ? RESTE[cle] : 1));
    dessin.style.marginBottom = '16px'; box.appendChild(dessin);

    const dit = el('p', { class: 'resultat', role: 'status', text: T.aide }), rang = el('p', {});
    const stop = () => { son.pause(); if (actif) { actif.textContent = actif.dataset.nom; actif.setAttribute('aria-pressed', 'false'); actif = null; } };
    [['melodie', T.seule], ['mixage', T.mixage], ['centre-retire', T.retire]].forEach(([fichier, nom]) => {
      const b = el('button', { type: 'button', class: 'go-btn', 'aria-pressed': 'false', 'data-nom': nom, text: nom });
      b.style.margin = '0 8px 8px 0';
      b.addEventListener('click', () => {
        if (actif === b) { stop(); dit.textContent = T.aide; return; }
        stop(); actif = b; b.textContent = T.arreter; b.setAttribute('aria-pressed', 'true'); montre(fichier === 'centre-retire');
        son.src = new URL('audio/voix-' + fichier + '.mp3', ici).href; son.volume = .8;
        dit.textContent = T.dit[fichier];
        son.play().catch(e => { if (e.name !== 'AbortError') { stop(); dit.textContent = T.erreur; } });
      });
      rang.appendChild(b);
    });
    son.addEventListener('ended', stop);
    box.appendChild(rang); box.appendChild(dit);
  });
})();
