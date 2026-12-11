// Accueil : verre qui déforme l'arrière-plan, goutte qui suit, panneau des quatre apps, vidéo respectueuse des réglages.
(function () {
  var v = document.querySelector('.scene video'), strip = document.querySelector('.apps'), cards = strip.querySelectorAll('.app');
  var calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (calm || (navigator.connection && navigator.connection.saveData)) { v.removeAttribute('autoplay'); v.pause(); v.style.display = 'none'; }

  function bar(sel) {
    var el = document.querySelector(sel), drop = el.querySelector('.drop'), links = el.querySelectorAll('a');
    return { el: el, links: links, to: function (a) {
      drop.style.width = a.offsetWidth + 'px'; drop.style.height = a.offsetHeight + 'px'; drop.style.transform = 'translateX(' + a.offsetLeft + 'px)';
    } };
  }
  var dock = bar('.dock'), tabs = bar('.tabs'), current = 0;
  dock.links.forEach(function (a) { a.addEventListener('mouseenter', function () { dock.to(a); }); a.addEventListener('focus', function () { dock.to(a); }); });

  // Panneau des apps : onglets, glissement du doigt, boutons du haut de page
  function show(i, smooth) { strip.scrollTo({ left: cards[i].offsetLeft - cards[0].offsetLeft, behavior: smooth && !calm ? 'smooth' : 'auto' }); }
  tabs.links.forEach(function (a, i) { a.addEventListener('click', function (e) { e.preventDefault(); show(i, true); }); });
  dock.links.forEach(function (a, i) { a.addEventListener('click', function () { show(i, false); }); });
  strip.addEventListener('scroll', function () {
    var i = Math.round(Math.abs(strip.scrollLeft) / strip.clientWidth);
    if (i !== current) { current = i; tabs.to(tabs.links[i]); }
  }, { passive: true });

  // Réfraction : seuls les navigateurs Chromium savent appliquer un filtre SVG à l'arrière-plan ; ailleurs, verre flou.
  function lens(el, id) {
    if (!navigator.userAgentData) return;
    var w = el.offsetWidth, h = el.offsetHeight, e = 26, old = document.getElementById(id + '-svg');
    if (old) old.remove();
    var m = '<svg xmlns="http://www.w3.org/2000/svg" width="' + w + '" height="' + h + '"><defs><linearGradient id="x"><stop offset="0" stop-color="#f00"/><stop offset="1" stop-color="#000"/></linearGradient><linearGradient id="y" x2="0" y2="1"><stop offset="0" stop-color="#0f0"/><stop offset="1" stop-color="#000"/></linearGradient><filter id="b"><feGaussianBlur stdDeviation="9"/></filter></defs><rect width="100%" height="100%" fill="url(#x)"/><rect width="100%" height="100%" fill="url(#y)" style="mix-blend-mode:screen"/><rect x="' + e / 2 + '" y="' + e / 2 + '" width="' + (w - e) + '" height="' + (h - e) + '" rx="30" fill="#808000" filter="url(#b)"/></svg>';
    var d = document.createElement('div');
    d.id = id + '-svg';
    d.innerHTML = '<svg width="0" height="0" style="position:absolute"><filter id="' + id + '" x="0" y="0" width="' + w + '" height="' + h + '" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB"><feImage href="data:image/svg+xml,' + encodeURIComponent(m) + '" width="' + w + '" height="' + h + '" result="m"/><feDisplacementMap in="SourceGraphic" in2="m" scale="70" xChannelSelector="R" yChannelSelector="G"/></filter></svg>';
    document.body.appendChild(d);
    el.style.backdropFilter = 'blur(3px) url(#' + id + ') saturate(1.4)';
  }
  function layout() { lens(dock.el, 'lens1'); dock.to(dock.links[0]); tabs.to(tabs.links[current]); show(current, false); }
  layout();
  addEventListener('load', layout);
  addEventListener('resize', layout);
})();
