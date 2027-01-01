// Test à l'aveugle A/B/X, 10 tirages : A = FLAC, B = MP3, X = l'un des deux au hasard. Sons chargés au premier clic.
(function () {
  const ici = document.currentScript.src, N = 10;
  // chance (0 à 1) d'avoir au moins k bonnes réponses sur n en répondant au hasard
  function chance(k, n) { let c = 1, s = 0; for (let i = 0; i <= n; i++) { if (i >= k) s += c; c = c * (n - i) / (i + 1); } return s / Math.pow(2, n); }
  // Le MP3 commence par un court silence, différent selon les navigateurs : retard (en échantillons) qui superpose au mieux les deux sons.
  function retard(a, b, max) {
    const debut = 4000, n = Math.min(24000, a.length - debut - max, b.length - debut - max); let mieux = Infinity, ou = 0;
    for (let d = 0; d <= max; d++) { let s = 0; for (let i = debut; i < debut + n && s < mieux; i += 5) { const e = a[i] - b[i + d]; s += e * e; } if (s < mieux) { mieux = s; ou = d; } }
    return ou;
  }
  Outil.aveugle = { chance: chance, retard: retard };
  Outil.monte('aveugle', function (box, T) {
    const { el, choix } = Outil, sons = {};
    let ctx, enCours = null, tirage = 0, bon = 0, x = 'A', entendu = false, demande = 0; // Arrêter ou un autre bouton annule ce qui charge encore
    const hasard = () => crypto.getRandomValues(new Uint8Array(1))[0] < 128 ? 'A' : 'B';
    const debit = choix(T.debit, [['128', 'MP3 128 kbit/s'], ['320', 'MP3 320 kbit/s']], '128');
    const bouton = (texte, fn) => { const b = el('button', { type: 'button', class: 'go-btn', text: texte }); b.style.margin = '0 8px 8px 0'; b.addEventListener('click', fn); return b; };
    const jA = bouton(T.jouerA, () => joue('A')), jB = bouton(T.jouerB, () => joue('B')), jX = bouton(T.jouerX, () => joue('X')), jStop = bouton(T.arreter, arrete);
    const rA = bouton(T.estA, () => repond('A')), rB = bouton(T.estB, () => repond('B')), encore = bouton(T.encore, recommence);
    const ou = el('p', { class: 'resultat', role: 'status' }), detail = el('p', { role: 'status' });
    const ecoute = el('p', {}, [jA, jB, jX, jStop]), reponse = el('p', {}, [rA, rB]), fin = el('p', {}, [encore]);
    [debit.boite, ou, ecoute, reponse, detail, fin].forEach(e => box.appendChild(e));

    function lit(nom) { // la promesse est gardée : un son n'est demandé qu'une fois
      return sons[nom] || (sons[nom] = (async () => {
        const r = await fetch(new URL('audio/' + nom, ici).href); if (!r.ok) throw new Error(nom);
        const donnees = await r.arrayBuffer();
        return new Promise((oui, non) => { const p = ctx.decodeAudioData(donnees, oui, non); if (p && p.catch) p.catch(non); });
      })().catch(e => { delete sons[nom]; throw e; }));
    }
    function arrete() { demande++; coupe(); }
    function coupe() { if (!enCours) return; const { src, g } = enCours, t = ctx.currentTime; enCours = null; g.gain.cancelScheduledValues(t); g.gain.setTargetAtTime(0, t, .008); src.stop(t + .05); }
    async function joue(lequel) {
      const n = ++demande;
      try {
        if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
        if (ctx.state === 'suspended') ctx.resume();
        const choisi = debit.s.value, flac = await lit('aveugle.flac'), mp3 = await lit('aveugle-' + choisi + '.mp3');
        if (mp3.retard === undefined) mp3.retard = retard(flac.getChannelData(0), mp3.getChannelData(0), Math.round(ctx.sampleRate * .04)) / ctx.sampleRate;
        if (n !== demande) return;
        coupe();
        // même départ, même durée, mêmes fondus et même volume pour les deux : seul le fichier change
        const reel = lequel === 'X' ? x : lequel, src = ctx.createBufferSource(), g = ctx.createGain(), t = ctx.currentTime + .03, d = flac.duration - .06;
        src.buffer = reel === 'A' ? flac : mp3;
        g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(.8, t + .01); g.gain.setValueAtTime(.8, t + d - .02); g.gain.linearRampToValueAtTime(0, t + d);
        src.connect(g).connect(ctx.destination); src.start(t, reel === 'A' ? 0 : mp3.retard, d);
        enCours = { src: src, g: g };
        if (lequel === 'X' && !entendu) { entendu = true; boutons(); }
      } catch (e) { detail.textContent = T.erreur; }
    }
    function boutons() { const fini = tirage >= N; rA.disabled = rB.disabled = !entendu || fini; reponse.style.opacity = rA.disabled ? .45 : 1; ecoute.hidden = reponse.hidden = fini; fin.hidden = !fini; }
    function repond(r) {
      arrete(); if (r === x) bon++;
      tirage++; x = hasard(); entendu = false;
      if (tirage < N) { ou.textContent = T.tirage.replace('{n}', tirage + 1); detail.textContent = T.note; }
      else {
        const p = chance(bon, N) * 100, ecrit = (p === 100 ? '100' : p.toFixed(1)).replace('.', T.decimale);
        ou.textContent = T.score.replace('{n}', bon); detail.textContent = T.hasard.replace('{p}', ecrit) + ' ' + (p < 5 ? T.entend : T.incertain);
      }
      boutons();
      if (tirage >= N) encore.focus();
    }
    function recommence() { arrete(); tirage = bon = 0; x = hasard(); entendu = false; ou.textContent = T.tirage.replace('{n}', 1); detail.textContent = T.aide; boutons(); }
    debit.s.addEventListener('change', recommence);
    recommence();
  });
})();
