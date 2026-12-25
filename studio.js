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
  // Clips des pages d'apps : chargés et lus seulement quand on les voit, jamais si l'animation est réduite.
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches && !(navigator.connection && navigator.connection.saveData)) {
    const o = new IntersectionObserver(function (l) { l.forEach(function (e) { const v = e.target; if (e.isIntersecting) { if (!v.src) v.src = v.dataset.src; v.play().catch(function () {}); } else v.pause(); }); }, { threshold: .25 });
    document.querySelectorAll('.preuve video').forEach(function (v) { o.observe(v); });
  }
})();
