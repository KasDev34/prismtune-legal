// Prélude en do majeur, J.-S. Bach (domaine public), joué ici même note par note. Rien n’est téléchargé ni envoyé.
const M = [[60,64,67,72,76],[60,62,69,74,77],[59,62,67,74,77],[60,64,67,72,76],[60,64,69,76,81],[60,62,66,69,74],[59,62,67,74,79],[59,60,64,67,72],[57,60,64,67,72],[50,57,62,66,72],[55,59,62,67,71]];
const P = [0,1,2,3,4,2,3,4], V = [0,1,1,2,2];
export const NOTES = []; M.forEach((c, m) => { for (let i = 0; i < 16; i++) { const k = P[i % 8]; NOTES.push({ t: m * 16 + i, n: c[k], v: V[k] }); } });
export const LONG = NOTES.length;
let ctx, out, filtre, tampons = {}, base = performance.now(), pos0 = 0, prochain = 0;
export const etat = { rate: 1, voix: [1,1,1], re: 0, sourd: 1, son: false };
const PAS = 60000 / 72 / 4; // double-croche, noire à 72
let arret = true; // à l’arrêt, la position ne bouge plus
export const pos = () => arret ? pos0 : pos0 + (performance.now() - base) / PAS * etat.rate;
export function allure(r) { pos0 = pos(); base = performance.now(); etat.rate = r; }
const ecoute = new Set(); export const quand = f => ecoute.add(f);
function corde(n) { // corde pincée (Karplus-Strong)
  const k = n; if (tampons[k]) return tampons[k];
  const sr = ctx.sampleRate, f = 440 * 2 ** ((n - 69) / 12), N = Math.round(sr / f), L = sr * 2.6 | 0, b = ctx.createBuffer(1, L, sr), d = b.getChannelData(0);
  let last = 0; for (let i = 0; i < N; i++) { last = last * .55 + (Math.random() * 2 - 1) * .45; d[i] = last; }
  const am = .5 * Math.pow(.001, 1 / (f * 3.4)); for (let i = N; i < L; i++) d[i] = am * (d[i - N] + d[i - N + 1]);
  for (let i = 0; i < L; i++) d[i] *= Math.min(1, (L - i) / (sr * .3)); b.juste = f / (sr / (N - .5)); return tampons[k] = b;
}
function joue(note, t) { const s = ctx.createBufferSource(), g = ctx.createGain(), b = corde(note.n); s.buffer = b;
  s.playbackRate.value = b.juste * 2 ** ((note.n % 12 === 2 ? etat.re : 0) / 1200); g.gain.value = .5 * etat.voix[note.v] * (note.v ? .8 : 1.15); s.connect(g).connect(filtre); s.start(t); }
function tic() { const p = pos(), avance = etat.son ? .14 : 0; if (prochain < p - 2) prochain = Math.ceil(p);
  while (prochain < p + avance * 1000 / PAS * etat.rate) { const no = NOTES[((prochain % LONG) + LONG) % LONG], dt = (prochain - p) * PAS / etat.rate;
    if (etat.son) joue(no, ctx.currentTime + Math.max(0, dt) / 1000); setTimeout(() => ecoute.forEach(f => f(no)), Math.max(0, dt)); prochain++; } }
let marche = null;
export function roule(on) { if (on && !marche) { pos0 = pos(); base = performance.now(); prochain = Math.ceil(pos0); marche = setInterval(() => { if (!document.hidden) tic(); }, 25); } else if (!on && marche) { clearInterval(marche); marche = null; pos0 = pos(); arret = true; } if (on) { arret = false; if (ctx && etat.son && ctx.state !== 'running') ctx.resume(); } }
export async function allume(on) { if (!ctx) { ctx = new (window.AudioContext || window.webkitAudioContext)(); out = ctx.createGain(); filtre = ctx.createBiquadFilter(); filtre.type = 'lowpass'; filtre.frequency.value = 9000; const c = ctx.createDynamicsCompressor(); filtre.connect(out).connect(c).connect(ctx.destination); out.gain.value = 0; }
  await ctx.resume(); etat.son = on; out.gain.cancelScheduledValues(0); out.gain.setTargetAtTime(on ? etat.sourd : 0, ctx.currentTime, .12); }
export function musique(niveau, coupe, duree = .8) { etat.sourd = niveau; if (!ctx) return; if (etat.son) out.gain.setTargetAtTime(niveau, ctx.currentTime, duree); filtre.frequency.setTargetAtTime(coupe, ctx.currentTime, duree); }
export function bois(fort) { if (!ctx || !etat.son) return; const o = ctx.createOscillator(), g = ctx.createGain(), t = ctx.currentTime; o.frequency.setValueAtTime(fort ? 1250 : 880, t); o.frequency.exponentialRampToValueAtTime(fort ? 700 : 520, t + .05); g.gain.setValueAtTime(.5, t); g.gain.exponentialRampToValueAtTime(.001, t + .09); o.connect(g).connect(ctx.destination); o.start(); o.stop(t + .1); }
export function pince(midi, cents) { if (!ctx || !etat.son) return; const s = ctx.createBufferSource(), g = ctx.createGain(), b = corde(midi); s.buffer = b; s.playbackRate.value = b.juste * 2 ** (cents / 1200); g.gain.value = .9; s.connect(g).connect(ctx.destination); s.start(); }
