// La scène : un même morceau, vu par chaque app. Une seule lueur ambrée passe d’une image à l’autre.
import * as son from './son.js';
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const S = $('.scene'), T = S.dataset, base = new URL('..', import.meta.url).href;
const calme = matchMedia('(prefers-reduced-motion: reduce)').matches, eco = navigator.connection?.saveData;
const plans = Object.fromEntries($$('.vue', S).map(p => [p.dataset.s, p])), liens = $$('.verbes a', S), lueur = $('.lueur', S), parts = $$('.part', S), film = plans.lieu && $('video', plans.lieu);
const etroit = () => innerWidth < 860;
let vue = '', cents = -34, voix = [1, 1, 1], marche = !calme, visible = true, vibre = 0, c3 = null, avant = 0, dprMax = 2, lent = 0, L = { x: 0, y: 0, k: 1 };

// ---- dessins
function toile(s) { const cv = $('canvas', plans[s]), d = Math.min(dprMax, devicePixelRatio), w = cv.clientWidth, h = cv.clientHeight; if (cv.width !== (w * d | 0) || cv.height !== (h * d | 0)) { cv.width = w * d; cv.height = h * d; } const x = cv.getContext('2d'); x.setTransform(d, 0, 0, d, 0, 0); x.clearRect(0, 0, w, h); return [x, w, h]; }
const TEINTE = ['#E8305E', '#FF6A4D', '#FFC97A'], rtl = document.documentElement.dir === 'rtl';
function pistes() {
  const [x, w, h] = toile('pistes'), pt = etroit(), X0 = pt ? 0 : rtl ? 0 : w * .5, L0 = pt ? w : w * .5, tete = X0 + L0 * .34, pas = pt ? 24 : 34, y0 = pt ? 62 : h * .13, H = (pt ? h - 74 : h * .6) / 3, p = son.pos(); let but = null;
  for (let v = 0; v < 3; v++) {
    const y = y0 + (2 - v) * H, on = voix[v]; // l’aigu en haut, la basse en bas
    x.fillStyle = on ? '#1c110c' : '#130d0b'; x.fillRect(X0, y, L0, H - 6);
    x.save(); x.beginPath(); x.rect(X0, y, L0, H - 6); x.clip();
    for (let k = Math.floor(p) - 20; k < p + 40; k++) {
      const n = son.NOTES[((k % son.LONG) + son.LONG) % son.LONG]; if (n.v !== v) continue;
      const X = tete + (k - p) * pas, bas = [48, 60, 67][v], ht = [18, 14, 16][v], e = Math.min(12, H * .13), Y = y + H - 6 - e - (n.n - bas) / ht * (H - 6 - 2 * e) * .8 - H * .06, passe = k <= p, a = Math.max(0, 1 - (p - k) / 6), l = pas * (v ? 1.7 : 3.4);
      x.globalAlpha = on ? (passe ? .28 + .72 * a : .8) : .16; x.fillStyle = passe && a > .5 && on ? '#FFF6EC' : TEINTE[v];
      x.beginPath(); x.moveTo(X, Y); x.lineTo(X + 6, Y - e / 2); x.lineTo(X + l - 6, Y - e / 2); x.lineTo(X + l, Y); x.lineTo(X + l - 6, Y + e / 2); x.lineTo(X + 6, Y + e / 2); x.fill();
      if (v === 0 && passe && p - k < 8) but = Y;
    }
    x.restore(); x.globalAlpha = 1;
  }
  x.fillStyle = '#FBF1E8'; x.fillRect(tete - 1.5, y0 - 12, 3, H * 3 + 18);
  parts.forEach((b, v) => { b.style.top = y0 + (2 - v) * H + 'px'; b.style.left = X0 + 'px'; });
  return { x: tete, y: but ?? y0 + H / 2, k: .8 };
}
function corde(t) {
  const [x, w, h] = toile('corde'), pt = etroit(), cx = pt ? w / 2 : w * (rtl ? .27 : .73), cy = pt ? h * .61 : h * .42, R = pt ? Math.min(h * .35, w * .34) : Math.min(h * .3, w * .2), N = 28, j = Math.abs(cents) <= 3, k = Math.min(1, Math.abs(cents) / 45);
  for (let i = 0; i < N; i++) {
    const a = i / N * 6.2832 - 1.5708, b = (i + 1) / N * 6.2832 - 1.5708, m = (a + b) / 2, cote = Math.cos(m) < 0 ? -1 : 1, q = m + 1.5708, prof = Math.min(q, 6.2832 - q) / Math.PI, lit = j || (cote === Math.sign(cents) && prof < k + .08), r2 = R * .66, rm = R * (.83 + .03 * Math.sin(i * 2.4)), P = (r, z) => [cx + Math.cos(z) * r * 1.1, cy + Math.sin(z) * r], v = .72 + .28 * Math.sin(i * 1.9), vb = 1 + vibre * .08;
    const tri = (A, B, C, l) => { x.beginPath(); x.moveTo(...A); x.lineTo(...B); x.lineTo(...C); x.closePath(); x.fillStyle = lit ? (j ? `hsl(152 62% ${(30 + 34 * l) * vb}%)` : `hsl(347 80% ${(34 + 36 * l) * vb}%)`) : `hsl(345 14% ${9 + 9 * l}%)`; x.fill(); };
    tri(P(R, a), P(R, b), P(rm, m), v); tri(P(R, a), P(rm, m), P(r2, a), v * .72); tri(P(R, b), P(rm, m), P(r2, b), v * .9); tri(P(r2, a), P(r2, b), P(rm, m), v * .5);
  }
  const f = getComputedStyle(document.body).fontFamily; x.textAlign = 'center'; x.direction = 'ltr'; x.fillStyle = '#FBF1E8'; x.font = `800 ${R * .5}px ${f}`; x.fillText(T.note, cx, cy + R * .12);
  x.font = `700 ${Math.max(15, R * .1)}px ${f}`; x.fillStyle = j ? '#7BE3AE' : '#ff9db4'; x.direction = rtl ? 'rtl' : 'ltr'; x.fillText(j ? T.juste : `${cents > 0 ? '+' : '−'}${Math.abs(cents)} ${T.unite}`, cx, cy + R * .32);
  if (!pt) { const X1 = rtl ? 0 : w * .5, X2 = rtl ? w * .5 : w, y = h * .8 - 10, am = vibre * 15 * (marche ? 1 : 0); x.strokeStyle = j ? '#7BE3AE' : '#ff5f80'; x.lineWidth = 3; x.beginPath(); for (let i = 0; i <= 80; i++) { const q = i / 80; x[i ? 'lineTo' : 'moveTo'](X1 + (X2 - X1) * q, y + Math.sin(q * Math.PI) * Math.sin(t * .09) * am); } x.stroke(); }
  const z = -1.5708 + (j ? 0 : cents / 45 * Math.PI * .98); return { x: cx + Math.cos(z) * R * 1.1, y: cy + Math.sin(z) * R, k: 1 };
}
function lieu() { // la fenêtre du chalet, retrouvée dans l’image recadrée
  const v = film, w = v.clientWidth, h = v.clientHeight, e = Math.max(w / 720, h / 1280), o = getComputedStyle(v).objectPosition.split(' ').map(parseFloat);
  return { x: v.offsetLeft + (w - 720 * e) * o[0] / 100 + 720 * e * .474, y: v.offsetTop + (h - 1280 * e) * o[1] / 100 + 1280 * e * .668, k: etroit() ? .7 : 1.1 };
}
function cadre() { const pt = etroit(), seul = !liens.length; c3.cx = pt ? 0 : rtl ? -.46 : .46; c3.cy = pt ? 0 : .02; c3.z = pt ? 11.6 : seul ? 11.6 : 12.4; }
function dessine(t, dt) {
  let b = null;
  if (vue === 'cristal' && c3) { cadre(); c3.dessine(dt); b = { ...c3.pointe(), k: .9 }; } else if (vue === 'pistes') b = pistes(); else if (vue === 'corde') b = corde(t); else if (vue === 'lieu') b = lieu();
  if (!b) { lueur.style.opacity = 0; return; }
  const q = marche && avant ? 1 - Math.exp(-dt * 8) : 1; L.x += (b.x - L.x) * q; L.y += (b.y - L.y) * q; L.k += (b.k - L.k) * q;
  lueur.style.opacity = 1; lueur.style.transform = `translate(${L.x}px, ${L.y}px) scale(${(L.k * (1 + vibre * .25)).toFixed(3)})`;
}
const redessine = () => { if (!marche) dessine(0, 0); };
function boucle(t) {
  if (!marche || !visible) { avant = 0; return; }
  const dt = avant ? Math.min(.05, (t - avant) / 1000) : .016; if (avant && t - avant > 26) { if (++lent > 40 && dprMax > 1) { dprMax = 1; lent = 0; } } else lent = Math.max(0, lent - .5);
  vibre *= Math.exp(-dt * 2.2); dessine(t, dt); avant = t; requestAnimationFrame(boucle);
}
function anime() { const on = marche && visible && !document.hidden; son.roule(on || (son.etat.son && !document.hidden)); if (on && !avant) requestAnimationFrame(boucle); }

// ---- choix de l’app
const vent = ['cimes', 'braises'].map(n => { const a = new Audio(); a.loop = true; a.preload = 'none'; a.src = base + `lieux/${n}.m4a`; a.volume = 0; return a; });
let fondu; function souffle() { const nuit = vue === 'lieu' && son.etat.son; clearInterval(fondu); let pas = 0; if (nuit) vent.forEach(a => a.play().catch(() => {})); fondu = setInterval(() => { let fini = true; const bout = ++pas > 40; // Safari iPhone ignore volume : on coupe quand même au bout de 2 s
     vent.forEach((a, i) => { const but = nuit ? [.8, .5][i] : 0, d = but - a.volume; if (Math.abs(d) > .03 && !bout) { a.volume = Math.max(0, Math.min(1, a.volume + Math.sign(d) * .03)); fini = false; } else if (!but) a.pause(); }); if (fini) clearInterval(fondu); }, 50); }
// Une voix, puis une autre par-dessus : les trois voix du morceau entrent l’une après l’autre.
let tours; function empile() { clearInterval(tours); if (!plans[vue] || !('empile' in plans[vue].dataset)) return; let n = 1; const pose = () => { son.etat.voix = [1, n > 1 ? 1 : 0, n > 2 ? 1 : 0]; }; pose(); tours = setInterval(() => { if (!son.etat.son) return; n = n % 4 + 1; pose(); }, 5000); }
function choisit(s, a) {
  vue = s; S.dataset.scene = s; for (const k in plans) plans[k].classList.toggle('on', k === s); $$('.regl', S).forEach(r => r.classList.toggle('on', r.dataset.s === s));
  if (a) { liens.forEach(l => l.setAttribute('aria-pressed', l === a)); $$('.fiche', S).forEach(f => f.classList.toggle('on', f.id === 'f-' + a.dataset.app)); }
  son.etat.re = s === 'corde' ? cents : 0; son.etat.voix = s === 'pistes' ? voix : [1, 1, 1]; if (s !== 'pistes') vitesse(1);
  const nuit = s === 'lieu'; if (nuit) son.allure(.6); son.musique(nuit ? 0 : 1, nuit ? 400 : 9000, nuit ? 1.6 : .15); if (s === 'corde') son.pince(62, cents);
  for (const k in plans) { const v = $('video', plans[k]); if (v) { if (k === s && marche && !eco) { if (!v.src) v.src = (v.dataset.petit && innerWidth < 860) ? v.dataset.petit : v.dataset.src; v.play().catch(() => {}); } else v.pause(); } }
  empile();
  souffle(); redessine();
}
liens.forEach(l => { l.setAttribute('role', 'button'); l.addEventListener('click', e => { if (e.metaKey || e.ctrlKey) return; e.preventDefault(); choisit(l.dataset.scene, l); }); l.addEventListener('keydown', e => { if (e.key === ' ') { e.preventDefault(); l.click(); } }); });

// ---- réglages
const bt = $('.ecoute', S); bt.onclick = async () => { const on = !son.etat.son; await son.allume(on); bt.classList.toggle('on', on); $('span', bt).textContent = on ? T.off : T.on; anime(); souffle(); if (on && vue === 'corde') son.pince(62, cents); };
const ps = $('.pause', S), etatPause = () => { ps.classList.toggle('on', !marche); ps.setAttribute('aria-label', marche ? T.stop : T.go); }; ps.onclick = () => { marche = !marche; etatPause(); const v = plans[vue] && $('video', plans[vue]); if (v) marche ? choisit(vue) : v.pause(); anime(); }; etatPause();
function vitesse(v) { son.allure(v); $$('.vit button', S).forEach(b => b.setAttribute('aria-pressed', +b.dataset.r === v)); }
$$('.vit button', S).forEach(b => b.onclick = () => vitesse(+b.dataset.r));
function pose(v) { voix = v; son.etat.voix = v; parts.forEach((b, i) => b.setAttribute('aria-pressed', !!v[i])); $('.seule', S)?.setAttribute('aria-pressed', v.join() === '1,0,0'); redessine(); }
parts.forEach((b, i) => { plans.pistes.after(b); b.onclick = () => pose(voix.map((m, k) => k === i ? 1 - m : m)); }); const seule = $('.seule', S); if (seule) { seule.onclick = () => pose(voix.join() === '1,0,0' ? [1, 1, 1] : [1, 0, 0]); seule.setAttribute('aria-pressed', false); }
const cur = $('.regl input', S), valeur = () => cur.setAttribute('aria-valuetext', `${T.note} ${cents} ${T.unite}`); if (cur) valeur(); let pince = 0; if (cur) cur.oninput = () => { cents = +cur.value; son.etat.re = cents; $('.dit', S).textContent = Math.abs(cents) <= 3 ? T.juste : cents < 0 ? T.bas : T.haut; valeur(); if (performance.now() - pince > 320) { pince = performance.now(); son.pince(62, cents); vibre = 1; } redessine(); };

// ---- départ
son.quand(n => { c3 && c3.frappe(n.n, n.v); if (vue === 'corde' ? n.n % 12 === 2 : n.v === 0) vibre = 1; });
if (plans.cristal && $('canvas', plans.cristal)) { const { cristal } = await import('./cristal.js'); try { c3 = cristal($('canvas', plans.cristal)); } catch (e) { c3 = null; } if (!c3) plans.cristal.classList.add('photo'); else if (calme) for (const n of [48, 60, 64, 72]) c3.frappe(n, 0); }
new IntersectionObserver(e => { visible = e[0].isIntersecting; if (!visible) avant = 0; anime(); }).observe(S);
document.addEventListener('visibilitychange', () => { avant = 0; if (document.hidden) vent.forEach(a => a.pause()); else souffle(); anime(); }); addEventListener('resize', () => requestAnimationFrame(redessine));
const veut = liens.find(l => l.dataset.app === location.hash.slice(1)) || liens[0]; choisit(veut ? veut.dataset.scene : S.dataset.scene, veut); anime(); document.fonts?.ready.then(redessine);
