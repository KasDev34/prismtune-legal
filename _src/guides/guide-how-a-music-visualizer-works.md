app: prismtune
related: guide-offline-music-visualizer
date: 2027-01-01
cree: 2027-01-01
todo: es, de, it, pt, ar, nl, pl, ru, tr, id, ja, ko, zh
== en
title: How does a music visualizer react to sound?
seo: How a music visualizer works: try it live
desc: Lows, mids, highs and attacks: play four sounds and watch the bars measure them live, then see how a scene turns those numbers into movement.
short: A visualizer measures the sound many times a second: how much energy there is in the lows, mids and highs, and when a new hit begins. Each of those numbers then drives something you see, such as a height, a colour or a burst.
# Try it live
@outil analyse
The bars are not a recorded animation. Your browser makes the sound, and the page measures it as it plays. The four hits fill several zones at once and make the disc grow. The three held sounds rise slowly, so no attack should be counted.
The low sound is hard to hear on a phone speaker, but the bars still show it: the page measures the signal before it reaches the speaker.
# Step 1: cut the sound into zones
A calculation called the Fourier transform takes a very short slice of sound and tells how much of each frequency it contains. Frequencies are then grouped. On this page, the lows stop at 250 Hz, the mids go up to 4,000 Hz and the highs start above that. Every visualizer chooses its own limits.
| Zone on this page | What you often find there |
| Lows, below 250 Hz | Kick drum, bass |
| Mids, 250 to 4,000 Hz | Voices, guitar, piano |
| Highs, above 4,000 Hz | Cymbals, breath, the bite of a string |
An instrument rarely stays in one zone. A bass note also has overtones in the mids, and a snare reaches the highs.
# Step 2: spot the attacks
A level tells you how loud it is. An attack tells you that something has just started. The program compares the sound with what it was an instant earlier: a sudden jump counts as a hit. That is why a loud held note can fill the bars without triggering anything.
# Step 3: calm the numbers down
Raw measurements jump about. Shown as they are, they would flicker. So the bars rise fast and fall slowly, as on this page. A good visualizer also adapts to quiet songs, so that they move too.
# Step 4: turn numbers into movement
This is where the artist takes over. The same four measurements can raise columns, bend light or break glass. In PrismTune, Steel Sea raises thousands of steel columns into waves, and in Prism Shard a crystal glass shatters on the chorus. See them all in the [visualizer gallery](visualizers.html).
# What PrismTune measures
PrismTune follows 48 bands, from about 43 Hz to 16,500 Hz, up to about 60 times a second. It looks for kick, snare and hi-hat attacks separately. The analysis runs on your phone, on iPhone and Android. To use it with your own files, see [how to play your music offline with a visualizer](guide-offline-music-visualizer.html).
? Does a visualizer recognise the instruments?
Not by name. It sees energy at certain frequencies and sudden starts. A low hit looks like a kick drum, whether or not it is one.
? Why is the picture sometimes ahead of the music?
Bluetooth headphones receive the sound with a delay, while the picture is shown at once. Some players let you delay the picture to match.
? Why do quiet songs still move the bars?
Many visualizers raise their sensitivity when the music is soft. The movement then follows the song's own contrasts rather than your volume setting.
== fr
title: Comment un visualizer réagit-il au son ?
seo: Comment un visualizer réagit au son : essai en direct
desc: Graves, médiums, aigus, attaques : jouez quatre sons, regardez les barres les mesurer en direct, puis voyez comment une scène en fait des mouvements.
short: Un visualizer mesure le son de nombreuses fois par seconde : combien d'énergie dans les graves, les médiums et les aigus, et à quel moment une nouvelle frappe commence. Chacun de ces nombres pilote ensuite quelque chose que vous voyez, comme une hauteur, une couleur ou un éclat.
# Essayez en direct
@outil analyse
Les barres ne sont pas une animation enregistrée. Votre navigateur fabrique le son, et la page le mesure pendant qu'il joue. Les quatre frappes remplissent plusieurs zones à la fois et font grossir le disque. Les trois sons tenus montent lentement : aucune attaque ne doit être comptée.
Le son grave s'entend mal sur le haut-parleur d'un téléphone, mais les barres le montrent quand même : la page mesure le signal avant le haut-parleur.
# Étape 1 : découper le son en zones
Un calcul appelé transformée de Fourier prend une tranche de son très courte et dit quelle quantité de chaque fréquence elle contient. Les fréquences sont ensuite regroupées. Sur cette page, les graves s'arrêtent à 250 Hz, les médiums vont jusqu'à 4 000 Hz et les aigus commencent au-dessus. Chaque visualizer choisit ses limites.
| Zone sur cette page | Ce qu'on y trouve souvent |
| Graves, sous 250 Hz | Grosse caisse, basse |
| Médiums, de 250 à 4 000 Hz | Voix, guitare, piano |
| Aigus, au-dessus de 4 000 Hz | Cymbales, souffle, attaque brillante d'une corde |
Un instrument reste rarement dans une seule zone. Une note de basse a aussi des harmoniques dans les médiums, et une caisse claire monte jusqu'aux aigus.
# Étape 2 : repérer les attaques
Un niveau dit si le son est fort. Une attaque dit que quelque chose vient de commencer. Le programme compare le son à ce qu'il était un instant plus tôt : un saut brusque compte comme une frappe. Une note tenue et forte peut donc remplir les barres sans rien déclencher.
# Étape 3 : calmer les nombres
Les mesures brutes sautent sans arrêt. Affichées telles quelles, elles clignoteraient. Les barres montent donc vite et redescendent doucement, comme sur cette page. Un bon visualizer s'adapte aussi aux morceaux calmes, pour qu'ils bougent eux aussi.
# Étape 4 : transformer les nombres en mouvement
C'est ici que l'artiste prend la main. Les mêmes mesures peuvent soulever des colonnes, courber la lumière ou briser du verre. Dans PrismTune, Steel Sea soulève des milliers de colonnes d'acier en vagues, et dans Prism Shard un verre de cristal éclate au refrain. Retrouvez-les dans la [galerie des visualizers](visualizers.html).
# Ce que mesure PrismTune
PrismTune suit 48 bandes, d'environ 43 Hz à 16 500 Hz, jusqu'à 60 fois par seconde environ. L'app cherche séparément les attaques de grosse caisse, de caisse claire et de charleston. L'analyse se fait sur votre téléphone, sur iPhone et Android. Pour l'utiliser avec vos fichiers, voyez [comment écouter sa musique hors ligne avec un visualizer](guide-offline-music-visualizer.html).
? Un visualizer reconnaît-il les instruments ?
Pas par leur nom. Il voit de l'énergie à certaines fréquences et des départs brusques. Une frappe grave ressemble à une grosse caisse, que c'en soit une ou non.
? Pourquoi l'image est-elle parfois en avance sur la musique ?
Un casque Bluetooth reçoit le son avec un retard, alors que l'image s'affiche tout de suite. Certains lecteurs permettent de retarder l'image pour les accorder.
? Pourquoi les morceaux calmes font-ils bouger les barres ?
Beaucoup de visualizers augmentent leur sensibilité quand la musique est douce. Le mouvement suit alors les contrastes du morceau plutôt que votre réglage de volume.
