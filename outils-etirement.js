// Un extrait du studio à quatre vitesses, hauteur gardée, et le schéma de l'étirement. Le son n'est chargé qu'au clic.
(function () {
  const ici = document.currentScript.src;
  Outil.monte('etirement', function (box, T) {
    const { el } = Outil, NS = 'http://www.w3.org/2000/svg', son = new Audio();
    let actif = null;
    const s = (tag, attrs, texte) => { const e = document.createElementNS(NS, tag); Object.entries(attrs).forEach(([k, v]) => e.setAttribute(k, v)); if (texte) e.textContent = texte; return e; };

    // schéma : six morceaux à la suite, puis les mêmes posés sur deux fois plus de temps, chacun servant deux fois
    const dessin = s('svg', { viewBox: '0 0 360 196', role: 'img', 'aria-label': T.schema });
    const L = 28, formes = [10, 16, 12, 34, 22, 14];
    const morceau = (x, y, k, pale) => {
      const g = s('g', { opacity: pale ? .55 : 1 }), h = formes[k], vif = k === 3;
      g.appendChild(s('rect', { x: x + 1, y: y, width: L - 2, height: 44, rx: 2, fill: '#6b2c1c' }));
      let d = 'M' + (x + 3) + ' ' + (y + 22);
      for (let i = 1; i <= 11; i++) d += ' L' + (x + 3 + i * 2) + ' ' + (y + 22 + (i % 2 ? -1 : 1) * h / 2 * (vif ? Math.exp(-i / 4) * 1.2 : .8)).toFixed(1);
      g.appendChild(s('path', { d: d, fill: 'none', stroke: vif ? '#FFB45C' : '#FBF1E8', 'stroke-width': vif ? 2.4 : 1.6 }));
      dessin.appendChild(g);
    };
    const mot = (x, y, t, c, cote) => dessin.appendChild(s('text', { x: x, y: y, 'text-anchor': cote || 'start', fill: c || '#FBF1E8', 'font-size': 15, 'font-weight': 700, direction: 'ltr' }, t));
    mot(12, 16, T.original); mot(12, 106, T.ralenti);
    formes.forEach((_, k) => { morceau(12 + k * L, 26, k); morceau(12 + k * 2 * L, 116, k); morceau(12 + (k * 2 + 1) * L, 116, k, true); });
    mot(348, 184, T.attaque, '#FFB45C', 'end');
    dessin.style.marginBottom = '16px'; box.appendChild(dessin);

    const dit = el('p', { class: 'resultat', role: 'status', text: T.aide }), rang = el('p', { class: 'vitesses' });
    const stop = () => { son.pause(); if (actif) { actif.textContent = actif.dataset.nom; actif.setAttribute('aria-pressed', 'false'); actif = null; } };
    [100, 75, 50, 25].forEach(v => {
      const nom = T.ecouter.replace('{n}', v), b = el('button', { type: 'button', class: 'go-btn', 'aria-pressed': 'false', 'data-nom': nom, text: nom });
      b.style.margin = '0 8px 8px 0';
      b.addEventListener('click', () => {
        if (actif === b) { stop(); dit.textContent = T.aide; return; }
        stop(); actif = b; b.textContent = T.arreter; b.setAttribute('aria-pressed', 'true');
        son.src = new URL('audio/ralenti-' + v + '.mp3', ici).href; son.volume = .8;
        dit.textContent = T.joue.replace('{n}', v);
        son.play().catch(e => { if (e.name !== 'AbortError') { stop(); dit.textContent = T.erreur; } });
      });
      rang.appendChild(b);
    });
    son.addEventListener('ended', () => { stop(); dit.textContent = T.aide; });
    box.appendChild(rang); box.appendChild(dit);
  });
})();
