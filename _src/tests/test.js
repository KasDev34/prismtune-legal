const assert = require('assert'), C = require('../../outils-calculs.js');
const d = C.durations(120);
assert.strictEqual(d.quarter, 500); assert.strictEqual(d.eighth, 250); assert.strictEqual(d.dottedEighth, 375);
assert.strictEqual(Math.round(C.durations(90).quarter), 667); assert.strictEqual(Math.round(C.durations(140).dottedEighth), 321);
const n = (pc, o) => C.midi(pc, o);
assert.strictEqual(n(9, 4), 69); assert.strictEqual(C.freq(69), 440);
assert.strictEqual(n(4, 4) - n(0, 4), 4); assert.strictEqual(n(7, 4) - n(0, 4), 7); assert.strictEqual(n(0, 5) - n(0, 4), 12);
// Exemple de la page 5 : chanson ré3-sol4, voix la2-mi4.
assert.deepStrictEqual(C.transpose(n(2, 3), n(7, 4), n(9, 2), n(4, 4)), { fits: true, min: -5, max: -3, best: -3 });
assert.deepStrictEqual(C.transpose(n(0, 3), n(0, 5), n(9, 2), n(4, 4)), { fits: false, over: 5 });
assert.strictEqual(C.transpose(n(0, 3), n(0, 4), n(9, 2), n(4, 4)).best, 0);
assert.strictEqual(C.transpose(n(4, 2), n(0, 3), n(9, 2), n(4, 4)).best, 5);
assert.strictEqual(C.transpose(60, 55, 50, 70).error, 'order');
assert.deepStrictEqual(C.accents('2+2+3'), [2, 0, 1, 0, 1, 0, 0]);
assert.deepStrictEqual(C.accents('3+2'), [2, 0, 0, 1, 0]);
assert.strictEqual(C.tapBpm([0, 500, 1000, 1500]), 120); assert.strictEqual(C.tapBpm([0]), null);
// Les douze relatifs, dans l'ordre du cercle des quintes.
const cercle = [...Array(12).keys()].map(i => i * 7 % 12);
assert.deepStrictEqual(cercle.map(p => C.keyName(p, false, 'en') + ' ' + C.keyName(C.relative(p), true, 'en')),
  ['C A', 'G E', 'D B', 'A F♯', 'E C♯', 'B G♯', 'F♯ D♯', 'D♭ B♭', 'A♭ F', 'E♭ C', 'B♭ G', 'F D']);
assert.deepStrictEqual(cercle.map(p => C.keyName(C.relative(p), true, 'fr')), ['la', 'mi', 'si', 'fa♯', 'do♯', 'sol♯', 'ré♯', 'si♭', 'fa', 'do', 'sol', 'ré']);
assert.strictEqual(C.keyName(7 - 3, false, 'fr'), 'mi'); assert.strictEqual(C.keyName(0 - 3, false, 'en'), 'A');
// Toutes les tonalités, déplacées de tous les écarts possibles, dans les 15 langues : jamais de nom manquant.
const lire = typeof readFile === 'function' ? readFile : f => require('fs').readFileSync(f, 'utf8');
let essais = 0;
'en fr es pt de it nl zh ja ko id ru tr pl ar'.split(' ').forEach(l => {
  const T = JSON.parse(lire('_src/mots/' + l + '.json')).tables;
  for (let v = 0; v < 24; v++) for (let pas = -60; pas <= 60; pas++, essais++) {
    const nom = C.keyLabel(T, v, pas);
    assert.strictEqual(/undefined|\{/.test(nom) || nom === '', false);
    assert.strictEqual(nom, C.keyLabel(T, v, pas + 120)); // douze demi-tons de plus : même tonalité
  }
});
assert.strictEqual(essais, 15 * 24 * 121);
// Aide et contact : la page d'accueil, dans chaque langue, ne propose que l'adresse d'aide.
['', 'fr/', 'es/', 'de/', 'it/', 'pt/', 'ar/', 'nl/', 'pl/', 'ru/', 'tr/', 'id/', 'ja/', 'ko/', 'zh/'].forEach(d => {
  const page = lire(d + 'index.html');
  ['faq', 'contact'].forEach(id => {
    const bloc = page.split('<section id="' + id + '"')[1].split('</section>')[0];
    assert.deepStrictEqual([...new Set(bloc.match(/[a-z]+@prismtunestudio\.com/g))], ['support@prismtunestudio.com']);
  });
});
console.log('Calculs : tout est bon.');
