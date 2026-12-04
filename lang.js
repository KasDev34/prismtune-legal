// Langue : choix de l'utilisateur, sinon langue du navigateur. Même mémoire sur toutes les pages.
// Langues du site : fr, en, es, de, it, pt, ar (l'arabe s'écrit de droite à gauche, voir style.css).
(function () {
  var html = document.documentElement;
  var LANGS = ['fr', 'en', 'es', 'de', 'it', 'pt', 'ar'];
  function set(l) {
    if (LANGS.indexOf(l) < 0) l = 'en';
    html.lang = l;
    document.querySelectorAll('.lang button').forEach(function (b) {
      b.setAttribute('aria-pressed', b.dataset.set === l ? 'true' : 'false');
    });
  }
  var saved = null;
  try { saved = localStorage.getItem('pt-lang'); } catch (e) {}
  set(saved || (navigator.language || 'en').slice(0, 2).toLowerCase());
  document.querySelectorAll('.lang button').forEach(function (b) {
    b.addEventListener('click', function () {
      set(b.dataset.set);
      try { localStorage.setItem('pt-lang', b.dataset.set); } catch (e) {}
    });
  });
})();
