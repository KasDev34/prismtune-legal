// Langue du site. Chaque langue a ses propres pages (racine = anglais, fr/, es/, de/, it/, pt/, ar/).
// - Un clic sur une langue est mémorisé (même mémoire sur toutes les pages).
// - Sur une page anglaise de la racine, sans choix mémorisé, on ouvre la page dans la langue du téléphone.
(function () {
  var LANGS = ['fr', 'en', 'es', 'de', 'it', 'pt', 'ar', 'nl', 'pl', 'ru', 'tr', 'id', 'ja', 'ko', 'zh'];
  var saved = null;
  try { saved = localStorage.getItem('pt-lang'); } catch (e) {}
  if (document.documentElement.getAttribute('data-root') === '1') {
    var l = saved || (navigator.language || 'en').slice(0, 2).toLowerCase();
    if (l !== 'en' && LANGS.indexOf(l) >= 0) {
      var page = location.pathname.split('/').pop() || 'index.html';
      location.replace(l + '/' + page + location.search + location.hash);
      return;
    }
  }
  document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('.lang a[hreflang]').forEach(function (a) {
      a.addEventListener('click', function () {
        try { localStorage.setItem('pt-lang', a.getAttribute('hreflang')); } catch (e) {}
      });
    });
  });
})();
