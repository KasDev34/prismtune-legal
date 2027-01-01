// Calculs communs aux quatre outils (navigateur et test node).
(function (root) {
  const EN = ['C', 'C♯', 'D', 'E♭', 'E', 'F', 'F♯', 'G', 'A♭', 'A', 'B♭', 'B'];
  const FR = ['do', 'do♯', 'ré', 'mi♭', 'mi', 'fa', 'fa♯', 'sol', 'la♭', 'la', 'si♭', 'si'];
  const midi = (pc, octave) => (octave + 1) * 12 + pc;
  const name = (m, lang) => lang === 'fr' ? `${FR[m % 12]} ${Math.floor(m / 12) - 1} (${EN[m % 12]})` : `${EN[m % 12]}${Math.floor(m / 12) - 1}`;
  const freq = m => 440 * Math.pow(2, (m - 69) / 12);

  // Nom d'une tonalité avec son orthographe habituelle (cercle des quintes).
  const KEYS = {
    en: { major: ['C', 'D♭', 'D', 'E♭', 'E', 'F', 'F♯', 'G', 'A♭', 'A', 'B♭', 'B'], minor: ['C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'B♭', 'B'] },
    fr: { major: ['do', 'ré♭', 'ré', 'mi♭', 'mi', 'fa', 'fa♯', 'sol', 'la♭', 'la', 'si♭', 'si'], minor: ['do', 'do♯', 'ré', 'ré♯', 'mi', 'fa', 'fa♯', 'sol', 'sol♯', 'la', 'si♭', 'si'] }
  };
  const keyName = (pc, minor, lang) => KEYS[lang === 'fr' ? 'fr' : 'en'][minor ? 'minor' : 'major'][((pc % 12) + 12) % 12];
  const relative = pc => (pc + 9) % 12;

  // Nom d'une tonalité (v : 0 à 11 majeures, 12 à 23 mineures) déplacée de « pas » demi-tons, avec les mots T de la langue.
  const keyLabel = (T, v, pas) => {
    const q = v >= 12 ? 'mineure' : 'majeure';
    return T['format_tonalite_' + q].replace('{nom}', T['tonalites_' + q + 's'][(((v % 12 + pas) % 12) + 12) % 12]);
  };

  // Décalages qui font rentrer la chanson [songLow, songHigh] dans la voix [voiceLow, voiceHigh].
  function transpose(songLow, songHigh, voiceLow, voiceHigh) {
    if (songLow > songHigh || voiceLow > voiceHigh) return { error: 'order' };
    const min = voiceLow - songLow, max = voiceHigh - songHigh;
    if (min > max) return { fits: false, over: min - max };
    return { fits: true, min, max, best: min > 0 ? min : max < 0 ? max : 0 };
  }

  // Durées d'une valeur en millisecondes, le BPM comptant la noire.
  function durations(bpm) {
    const q = 60000 / bpm;
    return { whole: q * 4, half: q * 2, quarter: q, dottedEighth: q * .75, eighth: q / 2, tripletEighth: q / 3, sixteenth: q / 4 };
  }

  // Tempo à partir des instants des frappes (ms) ; null s'il n'y en a pas assez.
  const tapBpm = t => t.length < 2 ? null : Math.round(60000 * (t.length - 1) / (t[t.length - 1] - t[0]));

  // "2+2+3" → force de chaque clic : 2 début de mesure, 1 début de groupe, 0 les autres.
  function accents(grouping) {
    const out = [];
    grouping.split('+').map(Number).forEach(function (n, g) { for (let i = 0; i < n; i++) out.push(i ? 0 : g ? 1 : 2); });
    return out;
  }

  const api = { EN, FR, midi, name, freq, transpose, durations, tapBpm, accents, keyName, relative, keyLabel };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.Calc = api;
})(this);
