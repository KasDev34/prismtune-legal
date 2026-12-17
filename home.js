// Accueil : Prism Spectrum et panneau des quatre apps.
(function () {
  // Sur téléphone ou en mode économie de données, seule l’image du cadre est chargée.
  const spectrum = document.querySelector('.phone video');
  const desktop = matchMedia('(min-width: 821px) and (hover: hover) and (prefers-reduced-motion: no-preference)');
  function updateSpectrum() {
    if (desktop.matches && !navigator.connection?.saveData) {
      spectrum.src = spectrum.dataset.src;
      spectrum.play().catch(() => spectrum.removeAttribute('src'));
    } else if (spectrum.hasAttribute('src')) {
      spectrum.removeAttribute('src');
      spectrum.load();
    }
  }
  updateSpectrum();
  desktop.addEventListener('change', updateSpectrum);

  // Panneau des apps : onglets, glissement du doigt, boutons du haut de page.
  const strip = document.querySelector('.apps');
  const cards = strip.querySelectorAll('.app');
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const tabs = document.querySelectorAll('.tabs a');
  const drop = document.querySelector('.tabs .drop');
  let current = 0;
  function markTab() {
    const link = tabs[current];
    drop.style.width = link.offsetWidth + 'px';
    drop.style.height = link.offsetHeight + 'px';
    drop.style.transform = 'translateX(' + link.offsetLeft + 'px)';
  }

  function show(i, smooth) {
    strip.scrollTo({
      left: cards[i].offsetLeft - cards[0].offsetLeft,
      behavior: smooth && !calm.matches ? 'smooth' : 'auto'
    });
  }
  tabs.forEach(function (a, i) { a.addEventListener('click', function (e) { e.preventDefault(); show(i, true); }); });
  document.querySelectorAll('.dock a').forEach(function (a, i) { a.addEventListener('click', function () { show(i, false); }); });
  strip.addEventListener('scroll', function () {
    const i = Math.min(cards.length - 1, Math.round(Math.abs(strip.scrollLeft) / strip.clientWidth));
    if (i !== current) { current = i; markTab(); }
  }, { passive: true });

  function layout() { markTab(); show(current, false); }
  layout();
  addEventListener('load', layout);
  addEventListener('resize', layout);
})();
