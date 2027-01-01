// Fait tourner test.js sans node, avec le JavaScript de macOS :
// /System/Library/Frameworks/JavaScriptCore.framework/Versions/A/Helpers/jsc _src/tests/lance.js   (depuis la racine du site)
globalThis.console = { log: print };
const egal = (a, b) => { if (JSON.stringify(a) !== JSON.stringify(b)) throw new Error('attendu ' + JSON.stringify(b) + ', obtenu ' + JSON.stringify(a)); };
const module = { exports: {} };
load('outils-calculs.js');
globalThis.require = nom => nom === 'assert' ? { strictEqual: egal, deepStrictEqual: egal } : module.exports;
load('_src/tests/test.js');
