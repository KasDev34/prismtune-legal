// Page PrismPitch : quatre frappes, puis le métronome au même tempo.
import * as son from './son.js';
const S = document.querySelector('.frappe'), D = S.dataset, $ = s => S.querySelector(s), z = $('.zone'), cv = $('canvas'), dit = $('.bas p'), titre = $('.geant span'), rj = $('.rejoue');
let T = [], eclat = [], file = 0, minuteries = []; const demo = [0, 610, 1265, 1850], calme = matchMedia('(prefers-reduced-motion: reduce)').matches;
const rel = t => t.map(x => x - t[0]), moy = t => (t[t.length - 1] - t[0]) / (t.length - 1);
z.addEventListener('click', async () => { // la touche Entrée ou Espace déclenche aussi ce clic
  const n = performance.now(); minuteries.forEach(clearTimeout); if (T.length === 4 || (T.length && n - T[T.length - 1] > 2400)) { T = []; eclat = []; rj.disabled = true; }
  T.push(n); eclat[T.length - 1] = n; await son.allume(true); son.bois(T.length === 1); titre.textContent = [D.t1, D.t2, D.t3][T.length - 1] || '';
  titre.parentNode.classList.toggle('res', T.length === 4);
  if (T.length === 4) { const b = moy(T); titre.textContent = D.res.replace('{n}', Math.round(60000 / b)); dit.textContent = D.fait.replace('{n}', Math.round(Math.max(...rel(T).map((x, i) => Math.abs(x - i * b))))); rj.disabled = false; } anime(); });
rj.onclick = () => { const r = rel(T), b = moy(T); minuteries.forEach(clearTimeout); minuteries = []; const f = (i, q) => minuteries.push(setTimeout(() => { son.bois(!(i % 4)); eclat[i] = performance.now(); anime(); }, q)); r.forEach((x, i) => f(i, x)); for (let i = 0; i < 4; i++) f(i + 4, (4 + i) * b); };
function dessine() {
  const d = Math.min(2, devicePixelRatio), w = cv.clientWidth, h = cv.clientHeight, x = cv.getContext('2d'); if (cv.width !== (w * d | 0) || cv.height !== (h * d | 0)) { cv.width = w * d; cv.height = h * d; } x.setTransform(d, 0, 0, d, 0, 0); x.clearRect(0, 0, w, h);
  const Sz = Math.min(h * .2, w * .085), M = Math.max(Sz + 20, w * .08), n = performance.now(), vrai = T.length > 0, r = vrai ? rel(T) : demo, b = r.length > 1 ? moy(r) : 600, ech = (w - 2 * M) / (T.length === 4 || !vrai ? Math.max(r[r.length - 1], 3 * b) : Math.max(1900, r[r.length - 1]));
  const cri = (X, Y, s, k, seed) => { const N = 7, p = [...Array(N)].map((_, i) => { const a = i / N * 6.283 - 1.57, q = s * (.82 + .18 * Math.sin(i * 2.3 + seed)); return [X + Math.cos(a) * q * .8, Y + Math.sin(a) * q * 1.25]; }), o = [X - s * .12, Y - s * .2]; for (let i = 0; i < N; i++) { const l = .55 + .45 * Math.sin(i * 1.9 + seed + 1) + k * .5; x.beginPath(); x.moveTo(...o); x.lineTo(...p[i]); x.lineTo(...p[(i + 1) % N]); x.closePath(); x.fillStyle = `hsl(346 82% ${Math.min(94, 34 + l * 26)}%)`; x.fill(); } };
  const vif = i => eclat[i] && !calme ? Math.exp(-(n - eclat[i]) / 260) : 0; let bouge = false;
  x.globalAlpha = vrai ? 1 : .42; r.forEach((t, i) => { const k = vif(i); if (k > .02) bouge = true; cri(M + t * ech, h * .33, Sz * (1 + k * .18), k, i); });
  if (r.length === 4) { x.globalAlpha = vrai ? 1 : .3; for (let i = 0; i < 4; i++) { const k = vif(i + 4), X = M + i * b * ech; if (k > .02) bouge = true; x.fillStyle = k > .1 ? '#FFF3E2' : '#FFB45C'; x.fillRect(X - 5, h * .66, 10, h * .22); if (vrai) { x.strokeStyle = '#FFB45C'; x.lineWidth = 2; x.beginPath(); x.moveTo(M + r[i] * ech, h * .33 + Sz * 1.32); x.lineTo(X, h * .66); x.stroke(); } } }
  x.globalAlpha = 1; return bouge;
}
function anime() { if (file) return; const f = () => { file = dessine() ? requestAnimationFrame(f) : 0; }; file = requestAnimationFrame(f); }
new ResizeObserver(anime).observe(cv); anime();
