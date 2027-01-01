// Mesure des outils, sans cookie : au premier vrai usage d'un outil sur la page, un seul événement avec le nom de l'outil
// et la langue. Jamais de contenu (valeur, note, tempo, fichier, son).
(function (w) {
  const faits = new Set(), doc = w.document, ici = w.navigator;
  function outil(nom) {
    try {
      if (faits.has(nom)) return;
      faits.add(nom);
      if (ici.doNotTrack === '1' || w.doNotTrack === '1' || ici.globalPrivacyControl) return;
      const envoi = { path: 'outil/' + nom + '/' + doc.documentElement.lang, title: 'outil/' + nom, referrer: '', event: true };
      const part = () => { try { if (w.goatcounter && w.goatcounter.count) w.goatcounter.count(envoi); } catch (e) {} };
      if (w.goatcounter && w.goatcounter.count) return part();
      const s = doc.querySelector('script[data-goatcounter]');   // pas encore chargé : on attend, sans rien bloquer
      if (s) s.addEventListener('load', part, { once: true });
    } catch (e) {}   // la mesure ne doit jamais gêner l'outil
  }
  // un bouton touché, un fichier choisi ou un réglage modifié dans le bloc de l'outil ; le simple affichage ne compte pas
  function suit(zone, nom) {
    ['click', 'change', 'input', 'drop'].forEach(type => zone.addEventListener(type, e => {
      if (type === 'click' && !(e.target.closest && e.target.closest('button, [role="slider"]'))) return;
      outil(nom);
    }, true));
  }
  w.Compte = { outil: outil, suit: suit };
})(window);
