// Commun à toutes les pages : menus qui se ferment, vidéos chargées seulement au clic.
(function () {
  const menus = document.querySelectorAll('.menu, .langs');
  menus.forEach(function (m) {
    m.addEventListener('toggle', function () { if (m.open) menus.forEach(function (o) { if (o !== m) o.open = false; }); });
  });
  document.addEventListener('click', function (e) { menus.forEach(function (m) { if (m.open && !m.contains(e.target)) m.open = false; }); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') menus.forEach(function (m) { if (m.open) { m.open = false; m.querySelector('summary').focus(); } });
  });
  document.querySelectorAll('time[datetime]').forEach(function (t) {
    t.textContent = new Date(t.dateTime + 'T12:00').toLocaleDateString(document.documentElement.lang, { day: 'numeric', month: 'long', year: 'numeric' });
  });
  document.querySelectorAll('.vid').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (e.metaKey || e.ctrlKey || !a.dataset.yt) return;
      e.preventDefault();
      const f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + a.dataset.yt + '?autoplay=1&playsinline=1&rel=0';
      f.title = a.getAttribute('aria-label');
      f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
      f.referrerPolicy = 'strict-origin-when-cross-origin';
      a.querySelector('img').replaceWith(f);
      a.querySelector('.go').remove();
      delete a.dataset.yt;
    });
  });
  // Mur de films : flèches sur ordinateur, le doigt sur téléphone.
  document.querySelectorAll('.mur').forEach(function (m) {
    const f = m.querySelector('.films'), b = m.querySelectorAll('.fleches button'), rtl = getComputedStyle(f).direction === 'rtl' ? -1 : 1;
    function etat() { const x = Math.abs(f.scrollLeft); b[0].disabled = x < 8; b[1].disabled = x > f.scrollWidth - f.clientWidth - 8; }
    b.forEach(function (k) { k.addEventListener('click', function () { f.scrollBy({ left: k.dataset.d * rtl * f.clientWidth * .7, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); }); });
    f.addEventListener('scroll', etat, { passive: true }); addEventListener('resize', etat); etat();
  });
  // Installer : la bonne boutique selon le téléphone. L'adresse « #get » (code à scanner) y mène directement.
  const prendre = document.querySelector('.prendre');
  if (prendre) {
    const ua = navigator.userAgent, ici = /android/i.test(ua) ? prendre.dataset.android : /iphone|ipad|ipod/i.test(ua) ? prendre.dataset.ios : '';
    if (ici && location.hash === '#get') { history.replaceState(null, '', location.pathname); location.href = ici; }
    if (ici) {
      const lieux = document.querySelectorAll('main .stores, footer');
      const voir = function () { const r = [].map.call(lieux, function (s) { return s.getBoundingClientRect(); }); prendre.hidden = r[0].bottom > 0 || r.some(function (x) { return x.top < innerHeight && x.bottom > 0; }); };
      prendre.querySelector('a').href = ici; addEventListener('scroll', voir, { passive: true }); addEventListener('resize', voir); voir();
    }
  }
  // Clips des pages d'apps : chargés et lus seulement quand on les voit, jamais si l'animation est réduite.
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches && !(navigator.connection && navigator.connection.saveData)) {
    const o = new IntersectionObserver(function (l) { l.forEach(function (e) { const v = e.target; if (e.isIntersecting) { if (!v.src) v.src = v.dataset.src; v.play().then(function () { v.classList.add('vu'); }, function () {}); } else v.pause(); }); }, { threshold: .25 });
    document.querySelectorAll('.preuve video, .films video').forEach(function (v) { o.observe(v); });
  }
  // Centre d'aide : recherche dans les titres, questions et mots, sans tenir compte des accents.
  const cherche = document.querySelector('.cherche');
  if (cherche) {
    const net = function (x) { return x.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); };
    const rayons = [].map.call(document.querySelectorAll('.rayon'), function (r) { return [r, [].map.call(r.querySelectorAll('[data-mots]'), function (a) { return [a, net(a.dataset.mots)]; })]; });
    const filtre = function () {
      const q = net(cherche.value).split(/\s+/).filter(Boolean); let total = 0;
      rayons.forEach(function (r) { let n = 0; r[1].forEach(function (a) { const ok = q.every(function (m) { return a[1].includes(m); }); a[0].hidden = !ok; if (ok) n++; }); r[0].hidden = !n; total += n; });
      document.querySelector('.rayons').hidden = q.length > 0; document.querySelector('.rien').hidden = total > 0;
    };
    cherche.addEventListener('input', filtre); if (cherche.value) filtre();
  }
})();
