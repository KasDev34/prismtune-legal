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
// Bas des guides : « À lire ensuite ». Liens vers des guides présents, jamais vers soi, chacun cité au moins 3 fois, tous dans guides.html.
const noms = page => [...new Set(page.match(/href="(?:\.\.\/)?guide-[\w-]+\.html/g).map(h => h.replace(/^href="(\.\.\/)?|\.html$/g, '')))];
const tousGuides = noms(lire('guides.html').split('<main>')[1].split('</main>')[0]);
assert.strictEqual(tousGuides.length >= 38, true);
['', 'fr/', 'es/', 'de/', 'it/', 'pt/', 'ar/', 'nl/', 'pl/', 'ru/', 'tr/', 'id/', 'ja/', 'ko/', 'zh/'].forEach(d => {
  const liste = noms(lire(d + 'guides.html').split('<main>')[1].split('</main>')[0]);
  assert.deepStrictEqual(tousGuides.filter(g => !liste.includes(g)), []);
  const cite = {};
  liste.forEach(g => {
    const bas = lire(d + g + '.html').split('<section class="suite"')[1].split('</section>')[0];
    const lies = bas.split('<div class="a-cote">')[0].match(/href="(?:\.\.\/)?guide-[\w-]+\.html/g).map(h => h.replace(/^href="(\.\.\/)?|\.html$/g, ''));
    assert.strictEqual(lies.length >= 3 && lies.length <= 4 && new Set(lies).size === lies.length, true);
    assert.deepStrictEqual(lies.filter(x => x === g || !liste.includes(x)), []);
    assert.strictEqual(bas.split('href="guides.html"').length, 2);
    assert.strictEqual(bas.includes(String(liste.length)), true);
    lies.forEach(x => { cite[x] = (cite[x] || 0) + 1; });
  });
  assert.deepStrictEqual(liste.filter(g => !(cite[g] >= 3)), []);
});
// Mesure des outils : un seul événement par outil et par page, sans contenu ; l'outil marche sans le service.
const source = lire('outils-compte.js');
function monde(plus) {
  const envois = [], attente = [];
  const w = Object.assign({ navigator: {}, goatcounter: { count: e => envois.push(e) },
    document: { documentElement: { lang: 'fr' }, querySelector: q => q === 'script[data-goatcounter]' ? { addEventListener: (t, f) => attente.push(f) } : null } }, plus);
  new Function('window', source)(w);
  return { w: w, envois: envois, attente: attente };
}
let m = monde();
const ecoute = {}, zone = { addEventListener: (t, f) => { ecoute[t] = f; } };
m.w.Compte.suit(zone, 'accordeur');
assert.strictEqual(m.envois.length, 0); // le simple affichage ne compte pas
ecoute.click({ target: { closest: () => null } }); // un clic à côté des boutons non plus
assert.strictEqual(m.envois.length, 0);
ecoute.click({ target: { closest: () => ({}) } });
ecoute.change({ target: { value: '442', files: ['mon morceau.mp3'] } });
ecoute.input({ target: { value: '120' } });
m.w.Compte.outil('accordeur');
m.w.Compte.outil('metronome');
assert.deepStrictEqual(m.envois, [
  { path: 'outil/accordeur/fr', title: 'outil/accordeur', referrer: '', event: true },
  { path: 'outil/metronome/fr', title: 'outil/metronome', referrer: '', event: true }]);
[{ navigator: { doNotTrack: '1' } }, { navigator: { globalPrivacyControl: true } }].forEach(refus => {
  const x = monde(refus); x.w.Compte.outil('ralentir'); assert.strictEqual(x.envois.length, 0);
});
[{ goatcounter: undefined }, { goatcounter: { count: () => { throw new Error('bloqué'); } } }, { goatcounter: undefined, document: { documentElement: { lang: 'fr' }, querySelector: () => null } }]
  .forEach(absent => monde(absent).w.Compte.outil('ton')); // aucune erreur
m = monde({ goatcounter: undefined }); m.w.Compte.outil('bpm'); // service lent : l'événement part quand il arrive
assert.strictEqual(m.attente.length, 1);
m.w.goatcounter = { count: e => m.envois.push(e) }; m.attente[0]();
assert.strictEqual(m.envois.length, 1);
// Chaque outil appelle la mesure.
['accordeur', 'metronome', 'ralentir'].forEach(n => assert.strictEqual(lire('outils-' + n + '.js').includes("Compte.suit(box, '" + n + "')"), true));
assert.strictEqual(lire('outils-commun.js').includes('Compte.suit(box, nom)'), true);
// Réglage de la mesure : ni campagne (utm) ni requête de provenance ne partent.
const reglage = {};
new Function('window', lire('mesure.js'))(reglage);
reglage.goatcounter.get_data = () => ({ p: '/x', q: '?utm_source=a' }); // ce que fait le script de mesure en arrivant
assert.deepStrictEqual(reglage.goatcounter.get_data(), { p: '/x', q: '' });
assert.strictEqual(reglage.goatcounter.referrer('https://exemple.org/page?q=secret#a'), 'https://exemple.org/page');
assert.strictEqual(reglage.goatcounter.path('/404.html?utm_source=a'), '/404.html');
console.log('Calculs : tout est bon.');
