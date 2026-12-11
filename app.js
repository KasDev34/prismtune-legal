// Pages des apps : menu des fonctions par thème (sans JavaScript, tout reste affiché à la suite).
document.querySelectorAll('.feats').forEach(function (box) {
  var feats = [].slice.call(box.querySelectorAll('.feat')), menu = document.createElement('div');
  menu.className = 'fmenu'; menu.setAttribute('role', 'tablist');
  function show(k) {
    feats.forEach(function (f, i) { f.classList.toggle('show', i === k); menu.children[i].setAttribute('aria-selected', i === k); });
  }
  feats.forEach(function (f, i) {
    var b = document.createElement('button'), n = document.createElement('i');
    b.type = 'button'; b.setAttribute('role', 'tab'); b.textContent = f.querySelector('h3').textContent;
    n.textContent = f.querySelectorAll('li').length; b.appendChild(n); f.setAttribute('role', 'tabpanel');
    b.addEventListener('click', function () { show(i); if (menu.scrollWidth > menu.clientWidth) menu.scrollTo({ left: b.offsetLeft - 40, behavior: 'smooth' }); });
    menu.appendChild(b);
  });
  box.insertBefore(menu, box.firstChild); box.classList.add('on'); show(0);
});
