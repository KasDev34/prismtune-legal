// Réglage de la mesure, chargé avant elle : on n'envoie ni les paramètres de campagne (utm) de la page,
// ni ce qui suit « ? » dans l'adresse de provenance.
(function (w) {
  const gc = w.goatcounter = w.goatcounter || {}, sans = a => String(a || '').split(/[?#]/)[0];
  gc.path = sans;
  gc.referrer = sans;
  let lire;
  Object.defineProperty(gc, 'get_data', { configurable: true, enumerable: true, get: () => lire, set: f => { lire = v => Object.assign(f(v), { q: '' }); } });
})(window);
