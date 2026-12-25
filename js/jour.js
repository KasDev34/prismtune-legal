// Page PrismFlow : un lieu pour chaque heure. Films et sons ne se chargent qu’à l’écoute (ou sur ordinateur, après l’image).
const S = document.querySelector('.jour'), D = S.dataset, $ = s => S.querySelector(s), L = [...S.querySelectorAll('.mo')], base = new URL('..', import.meta.url).href;
const calme = matchMedia('(prefers-reduced-motion: reduce)').matches, large = matchMedia('(min-width: 860px) and (hover: hover)').matches && !navigator.connection?.saveData;
const bt = $('.ecoute'), et = $('.eteint'), son = new Audio(); son.loop = true; let pret = document.readyState === 'complete', cour = -1, joue = false, noir = false;
const heure = d => d.toLocaleTimeString(document.documentElement.lang, { hour: 'numeric', minute: '2-digit' });
function film() { L.forEach((m, i) => { let v = m.querySelector('video'); if (i !== cour || noir) return v && v.pause(); if (calme || !(joue || (large && pret))) return; if (!v) { v = document.createElement('video'); Object.assign(v, { muted: true, loop: true, playsInline: true, src: `${base}lieux/${m.dataset.lieu}.mp4` }); v.addEventListener('playing', () => v.classList.add('la'), { once: true }); m.querySelector('.ph').after(v); } v.play().catch(() => {}); }); }
function va(i, reel) { cour = i; L.forEach((m, k) => { m.classList.toggle('on', k === i); m.querySelector('.pt').setAttribute('aria-pressed', k === i); }); const m = L[i]; m.querySelector('.ph').loading = 'eager'; m.querySelector('.heure').textContent = reel ? D.ici.replace('{h}', heure(new Date())) : heure(new Date(2026, 0, 1, +m.dataset.h)); if (joue) { son.src = `${base}lieux/${m.dataset.son}.m4a`; son.play().catch(() => {}); } film(); }
L.forEach((m, i) => m.querySelector('.pt').onclick = () => { if (noir) eteint(false); va(i); });
bt.onclick = () => { joue = !joue; bt.classList.toggle('on', joue); bt.querySelector('span').textContent = joue ? D.off : D.on; if (joue) va(cour); else { son.pause(); film(); } };
function eteint(o) { noir = o; S.classList.toggle('nuit', o); et.textContent = o ? D.lumiere : D.nuit; film(); }
et.onclick = () => { if (!noir && !joue) bt.click(); eteint(!noir); };
document.addEventListener('visibilitychange', () => { if (document.hidden) L.forEach(m => m.querySelector('video')?.pause()); else film(); });
if (!pret) addEventListener('load', () => { pret = true; film(); }); // les films passent après les images
const h = new Date().getHours(); let k = L.length - 1; L.forEach((m, i) => { if (h >= +m.dataset.h) k = i; }); va(k, true);
