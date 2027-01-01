// Commun aux outils placés dans les guides : petits éléments et son. Aucun son avant un clic.
window.Outil = (function () {
  let ctx, actuel;
  const NOTES = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 };
  // en arabe, U+200E après « D♭ » évite l'affichage « ♭D »
  const dit = (T, quoi, n) => { const s = T[quoi + (n.includes('♯') ? '_dieses' : '_bemols')][(NOTES[n[0]] + (n.includes('♯') ? 1 : n.includes('♭') ? -1 : 0) + 12) % 12]; return T.code === 'ar' ? s.replace(/([A-G][♯♭])/, '$1\u200e') : s; };
  function el(tag, attrs, enfants) {
    const e = document.createElement(tag);
    Object.entries(attrs || {}).forEach(([k, v]) => { if (k === 'text') e.textContent = v; else e.setAttribute(k, v); });
    (enfants || []).forEach(c => e.appendChild(c));
    return e;
  }
  return {
    el: el,
    // liste déroulante avec son étiquette
    choix: function (titre, options, valeur) {
      const s = el('select');
      options.forEach(o => s.appendChild(el('option', { value: o[0], text: o[1] })));
      if (valeur !== undefined) s.value = valeur;
      return { boite: el('label', {}, [el('span', { text: titre }), s]), s: s };
    },
    // « E♭ » dans la langue de la page : accord (mineur ou non) ou note avec son octave ; les mots viennent de _src/mots
    accord: (T, n, mineur) => T[mineur ? 'format_accord_mineur' : 'format_accord'].replace(/\{nom\}/g, dit(T, 'notes', n)).replace(/\{lettre\}/g, dit(T, 'accords', n)),
    note: (T, n, octave) => { const s = T.format_note.replace(/\{nom\}/g, dit(T, 'notes', n)).replace(/\{lettre\}/g, dit(T, 'accords', n)).replace(/\{octave\}/g, octave); return T.code === 'ar' ? '\u2068' + s + '\u2069' : s; },
    pluriel: (formes, n) => { const k = Object.keys(formes).find(c => { const [a, b] = c.replace('+', '').split('-').map(Number); return a === n || (b && n >= a && n <= b) || (c.endsWith('+') && n >= a); }); return formes[k].replace('{n}', n); },
    hz: function (midi, la) { return (la || 440) * Math.pow(2, (midi - 69) / 12); },
    midi: function (n) { const m = /^([A-G])(♯|♭)?(\d)$/.exec(n); return (Number(m[3]) + 1) * 12 + NOTES[m[1]] + (m[2] === '♯' ? 1 : m[2] ? -1 : 0); },
    joue: function (hz) {
      if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
      if (ctx.state === 'suspended') ctx.resume();
      const t = ctx.currentTime, out = ctx.createGain();
      if (actuel) actuel.gain.setTargetAtTime(0, t, .03);
      actuel = out;
      out.gain.setValueAtTime(0, t); out.gain.linearRampToValueAtTime(.18, t + .02); out.gain.exponentialRampToValueAtTime(.001, t + 2.2);
      out.connect(ctx.destination);
      [[1, .75], [2, .2], [3, .08]].forEach(([rang, force]) => {
        if (hz * rang > ctx.sampleRate / 2) return;
        const o = ctx.createOscillator(), g = ctx.createGain();
        o.frequency.value = hz * rang; g.gain.value = force;
        o.connect(g).connect(out); o.start(t); o.stop(t + 2.3);
      });
    },
    // chaque outil reçoit son bloc et ses textes (_src/outils.json)
    monte: function (nom, faire) { document.querySelectorAll('.outil[data-outil="' + nom + '"]').forEach(box => faire(box, JSON.parse(box.dataset.textes))); }
  };
})();
