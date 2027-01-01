// Ce que voit un visualizer : trois sons et une attaque, analysés pour de vrai dans la page. Rien ne bouge avant un clic.
(function () {
  const BARRES = 24, BAS = 40, HAUT = 16000;
  Outil.monte('analyse', function (box, T) {
    const { el } = Outil, calme = window.matchMedia('(prefers-reduced-motion: reduce)');
    const toile = el('canvas', { role: 'img', 'aria-label': T.schema }), dit = el('p', { class: 'resultat', role: 'status', text: T.aide }), rang = el('p', {});
    toile.style.cssText = 'display:block;width:100%;height:220px;margin:0 0 16px';
    let ctx, ana, sortie, spectre, onde, raf = 0, fin = 0, debut = 0, fixe = false, pics = new Array(BARRES).fill(0), picAttaque = 0, sons = [], niveaux = [], barres = new Array(BARRES).fill(0), attaque = 0, compte = 0, dernier = 0, avant = 0, zones = [0, 0, 0];

    function dessine() {
      const w = toile.clientWidth, h = toile.clientHeight, k = Math.min(devicePixelRatio || 1, 2); if (!w) return;
      if (toile.width !== Math.round(w * k)) { toile.width = Math.round(w * k); toile.height = Math.round(h * k); }
      const c = toile.getContext('2d'), rond = Math.min(64, w * .17), large = w - rond * 2 - 14, pas = large / BARRES, bas = h - 30;
      c.setTransform(k, 0, 0, k, 0, 0); c.clearRect(0, 0, w, h);
      barres.forEach((v, i) => { const f = BAS * Math.pow(HAUT / BAS, (i + .5) / BARRES); c.fillStyle = f < 250 ? '#FF6A4D' : f < 4000 ? '#FFB45C' : '#FBF1E8'; const e = Math.max(3, v * (bas - 8)); c.fillRect(i * pas, bas - e, pas - 3, e); });
      c.fillStyle = '#D6C7BC'; c.font = '600 14px sans-serif'; c.textAlign = 'center';
      const place = f => Math.log(f / BAS) / Math.log(HAUT / BAS) * large;
      c.fillText(T.graves, place(100), h - 8); c.fillText(T.mediums, place(1000), h - 8); c.fillText(T.aigus, place(8000), h - 8);
      const x = w - rond; c.fillText(T.attaque, x, h - 8);
      c.beginPath(); c.arc(x, bas / 2, rond * (.4 + .5 * attaque), 0, 7); c.fillStyle = '#FF6A4D'; c.fill();
    }
    function analyse(maintenant) { // une mesure : 24 barres, l'énergie des trois zones, et les attaques
      const dt = Math.min(.1, (maintenant - avant) / 1000); avant = maintenant;
      ana.getFloatFrequencyData(spectre); ana.getFloatTimeDomainData(onde);
      const hz = ctx.sampleRate / ana.fftSize;
      for (let i = 0; i < BARRES; i++) {
        const a = Math.max(1, Math.floor(BAS * Math.pow(HAUT / BAS, i / BARRES) / hz)), b = Math.max(a + 1, Math.ceil(BAS * Math.pow(HAUT / BAS, (i + 1) / BARRES) / hz));
        let m = -200; for (let j = a; j < b && j < spectre.length; j++) if (spectre[j] > m) m = spectre[j];
        const v = Math.min(1, Math.max(0, (m + 80) / 62));
        barres[i] = v > barres[i] ? barres[i] + (v - barres[i]) * Math.min(1, dt * 18) : Math.max(v, barres[i] - dt * 1.3); // monte vite, redescend doucement
      }
      for (let j = 1; j < spectre.length; j++) { const f = j * hz; if (f >= BAS && f < HAUT) zones[f < 250 ? 0 : f < 4000 ? 1 : 2] += Math.pow(10, spectre[j] / 10); }
      // attaque : le niveau grimpe nettement en moins de 60 ms
      let e = 0; for (let i = onde.length - 512; i < onde.length; i++) e += onde[i] * onde[i]; e = Math.sqrt(e / 512);
      niveaux = niveaux.filter(n => maintenant - n[0] < 60); const creux = niveaux.reduce((m, n) => Math.min(m, n[1]), e); niveaux.push([maintenant, e]);
      attaque = Math.max(0, attaque - dt * 1.8);
      if (e - creux > .05 && maintenant - dernier > 250) { dernier = maintenant; compte++; }
      if (maintenant - dernier < 90) attaque = Math.min(1, attaque + dt * 14);
    }
    function boucle(t) {
      analyse(t);
      if (calme.matches && !fixe) { pics = pics.map((v, i) => Math.max(v, barres[i])); picAttaque = Math.max(picAttaque, attaque); }
      if (!calme.matches) dessine();
      else if (t - debut > 700 && !fixe) { fixe = true; const b = barres, a = attaque; barres = pics; attaque = picAttaque; dessine(); barres = b; attaque = a; } // mouvement réduit : une seule image fixe, le plus haut atteint
      if (ctx.currentTime < fin + (calme.matches ? 0 : .9)) { raf = requestAnimationFrame(boucle); return; }
      raf = 0; const fort = zones.indexOf(Math.max(...zones));
      dit.textContent = T.resultat.replace('{zone}', T.zones[fort]).replace('{n}', compte);
    }
    function prepare() {
      if (!ctx) {
        ctx = new (window.AudioContext || window.webkitAudioContext)(); ana = ctx.createAnalyser(); ana.fftSize = 2048; ana.smoothingTimeConstant = 0;
        spectre = new Float32Array(ana.frequencyBinCount); onde = new Float32Array(ana.fftSize);
        sortie = ctx.createGain(); sortie.gain.value = .5; ana.connect(sortie).connect(ctx.destination);
      }
      if (ctx.state === 'suspended') ctx.resume();
      sons.forEach(([s, g]) => { g.gain.cancelScheduledValues(ctx.currentTime); g.gain.setTargetAtTime(0, ctx.currentTime, .02); try { s.stop(ctx.currentTime + .1); } catch (e) { /* déjà fini */ } }); sons = [];
      niveaux = []; compte = 0; zones = [0, 0, 0]; attaque = 0; dernier = -1e9; fixe = false; pics.fill(0); picAttaque = 0;
    }
    function souffle(d) { const b = ctx.createBuffer(1, Math.ceil(ctx.sampleRate * d), ctx.sampleRate), x = b.getChannelData(0); for (let i = 0; i < x.length; i++) x[i] = Math.random() * 2 - 1; const s = ctx.createBufferSource(); s.buffer = b; return s; }
    function pose(src, force, t, d, monte, filtre) { // un son avec sa montée et sa descente
      const g = ctx.createGain(); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(force, t + monte);
      if (monte < .05) g.gain.exponentialRampToValueAtTime(.0005, t + d); else { g.gain.setValueAtTime(force, t + d - .5); g.gain.linearRampToValueAtTime(0, t + d); }
      if (filtre) { const f = ctx.createBiquadFilter(); f.type = filtre[0]; f.frequency.value = filtre[1]; f.Q.value = filtre[2]; src.connect(f).connect(g); } else src.connect(g);
      g.connect(ana); src.start(t); src.stop(t + d + .02); sons.push([src, g]);
    }
    const note = hz => { const o = ctx.createOscillator(); o.frequency.value = hz; return o; };
    const JEUX = {
      grave: t => { [[90, .3], [180, .1]].forEach(([f, v]) => pose(note(f), v, t, 2.6, .6)); return 2.6; },
      medium: t => { [[600, .16], [900, .1], [1500, .06]].forEach(([f, v]) => pose(note(f), v, t, 2.6, .6)); return 2.6; },
      aigu: t => { pose(souffle(2.7), .3, t, 2.6, .6, ['bandpass', 8000, 2]); return 2.6; },
      attaque: t => { for (let i = 0; i < 4; i++) { pose(souffle(.3), .7, t + i * .7, .16, .002, ['bandpass', 1800, .5]); pose(note(160), .4, t + i * .7, .18, .002); } return 2.4; }
    };
    Object.keys(JEUX).forEach(cle => {
      const b = el('button', { type: 'button', class: 'go-btn', text: T.boutons[cle] }); b.style.margin = '0 8px 8px 0';
      b.addEventListener('click', () => { prepare(); dit.textContent = T.ecoute; const t = ctx.currentTime + .05; fin = t + JEUX[cle](t); debut = avant = performance.now(); if (!raf) raf = requestAnimationFrame(boucle); });
      rang.appendChild(b);
    });
    box.appendChild(toile); box.appendChild(rang); box.appendChild(dit);
    addEventListener('resize', dessine); dessine();
  });
})();
