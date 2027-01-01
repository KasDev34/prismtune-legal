app: prismpractice
related: guide-slow-down-a-song
date: 2027-01-01
cree: 2027-01-01
vue: 2
todo: es, de, it, pt, ar, nl, pl, ru, tr, id, ja, ko, zh
== en
title: Why does slowed-down music sound strange?
seo: Why does slowed-down music sound strange? Hear it
desc: Time stretching keeps the notes but spreads every attack. Hear one excerpt at 100, 75, 50 and 25%, see what changes, and how to work around it.
short: To slow music down without lowering the notes, software has to fill extra time with sound that was never recorded. It stretches and overlaps very short pieces, so sharp sounds such as drum hits and plucked strings are smeared, and more so the slower you go.
# Hear it: one excerpt, four speeds
@outil etirement
The excerpt is ours: a plucked string and a small drum kit, made by computer. Listen to the snare. At 75% it is still crisp. At 25% it turns into a short breath of noise.
We slowed it on a computer with the component that PrismPractice uses on iPhone. The Android app uses a different one, so the texture can differ a little there.
# What we measured
We sent a single snare hit and a pure A at 440 Hz through the same process.
| Speed | Time for the hit to reach its peak | Length of the hit | The A |
| 100% | 1.4 ms | 49 ms | 440 Hz |
| 75% | 3.5 ms | 67 ms | 440 Hz |
| 50% | 3.1 ms | 106 ms | 440 Hz |
| 25% | 8.2 ms | 219 ms | 440 Hz |
The note does not move. The hit does: at 25% it lasts more than four times as long and starts less sharply. These figures describe one sound and one engine. Other songs and other apps will give other numbers.
# Why a tape does not do this
Slow down a tape and everything stretches together, so the music also drops in pitch. At half speed it falls by a whole octave. Keeping the pitch means separating two things that are tied together in the recording, and that is where the side effects come from.
# Which sounds suffer most
- **Drums and plucked strings.** Their character comes from the attack, so the smearing is easy to hear.
- **Consonants.** A sung T or K is a tiny burst of noise, like a soft drum hit.
- **Dense mixes.** When many instruments play at once, their pieces do not all line up.
- **Long held notes.** Strings, organ and pads usually survive better, because little changes from one piece to the next.
# What you can do
- **Slow down only as much as you need.** If 70% is enough to hear the notes, stay there.
- **Go very slow for one question.** Use 25% to find out which note comes next, then go back up to learn the rhythm.
- **Loop a shorter passage.** Two seconds heard ten times often tell you more than ten seconds at a crawl.
- **Start from a good file.** Flaws that hide at full speed are stretched too.
Try it with your own file in our [online slow-down tool](slowdown.html). It uses your browser's own engine, so it may sound different from this page.
# Slow a passage down in PrismPractice
PrismPractice sets the speed from 25 to 200% and loops the passage you choose, on iPhone and Android. It slows down audio files stored on your phone. For a full method, see [how to slow down a song](guide-slow-down-a-song.html).
? Are the notes still right when the song sounds strange?
Yes. In our test an A at 440 Hz stayed at 440 Hz at every speed. What changes is the texture and the sharpness of the attacks.
? What is the slowest speed that still sounds good?
It depends on the music. Held notes can go lower than drums. Listen to the four excerpts above and stop where the attacks get in your way.
? Why does my song get lower when I slow it down?
The player is slowing playback like a tape. Look for an option that keeps or preserves the pitch.
== fr
title: Pourquoi un morceau ralenti sonne-t-il bizarre ?
seo: Pourquoi un morceau ralenti sonne-t-il bizarre ?
desc: L'étirement garde les notes mais étale chaque attaque. Écoutez un extrait à 100, 75, 50 et 25 %, voyez ce qui change et comment faire avec.
short: Pour ralentir la musique sans baisser les notes, le logiciel doit remplir du temps avec un son qui n'a jamais été enregistré. Il étire et superpose de très petits morceaux : les sons secs, comme la batterie ou les cordes pincées, s'étalent, et de plus en plus à mesure que l'on ralentit.
# Écoutez : un extrait, quatre vitesses
@outil etirement
L'extrait est à nous : une corde pincée et une petite batterie, fabriquées par ordinateur. Écoutez la caisse claire. À 75 %, elle reste nette. À 25 %, elle devient un petit souffle.
Nous l'avons ralenti sur un ordinateur avec le composant que PrismPractice utilise sur iPhone. L'app Android en utilise un autre : le grain peut y être un peu différent.
# Ce que nous avons mesuré
Nous avons fait passer un seul coup de caisse claire et un la pur à 440 Hz dans le même traitement.
| Vitesse | Temps pour atteindre la pointe | Durée du coup | Le la |
| 100 % | 1,4 ms | 49 ms | 440 Hz |
| 75 % | 3,5 ms | 67 ms | 440 Hz |
| 50 % | 3,1 ms | 106 ms | 440 Hz |
| 25 % | 8,2 ms | 219 ms | 440 Hz |
La note ne bouge pas. Le coup, si : à 25 %, il dure plus de quatre fois plus longtemps et démarre moins nettement. Ces chiffres décrivent un seul son et un seul moteur. Un autre morceau ou une autre app donnera d'autres valeurs.
# Pourquoi une cassette ne fait pas cela
Quand on ralentit une cassette, tout s'étire ensemble et la musique devient plus grave. À demi-vitesse, elle descend d'une octave entière. Garder la hauteur oblige à séparer deux choses liées dans l'enregistrement, et c'est de là que viennent les défauts.
# Les sons qui souffrent le plus
- **La batterie et les cordes pincées.** Leur caractère tient à l'attaque : l'étalement s'entend vite.
- **Les consonnes.** Un T ou un K chanté est une petite bouffée de bruit, comme un coup de batterie très doux.
- **Les mixages chargés.** Quand beaucoup d'instruments jouent ensemble, leurs morceaux ne se raccordent pas tous bien.
- **Les notes tenues.** Les cordes frottées, l'orgue et les nappes résistent mieux en général, car peu de choses changent d'un morceau au suivant.
# Ce que vous pouvez faire
- **Ralentissez juste ce qu'il faut.** Si 70 % suffit pour distinguer les notes, restez-y.
- **Descendez très bas pour une seule question.** Servez-vous de 25 % pour trouver la note suivante, puis remontez pour apprendre le rythme.
- **Bouclez un passage plus court.** Deux secondes entendues dix fois en disent souvent plus que dix secondes au ralenti extrême.
- **Partez d'un bon fichier.** Les défauts cachés à vitesse normale s'étirent aussi.
Essayez avec votre propre fichier dans notre [outil pour ralentir en ligne](slowdown.html). Il utilise le moteur de votre navigateur : le son peut différer de celui de cette page.
# Ralentir un passage dans PrismPractice
PrismPractice règle la vitesse de 25 à 200 % et met en boucle le passage choisi, sur iPhone et Android. L'app ralentit les fichiers audio enregistrés sur votre téléphone. Pour une méthode complète, voyez [comment ralentir une chanson](guide-slow-down-a-song.html).
? Les notes sont-elles encore justes quand le son est bizarre ?
Oui. Dans notre essai, un la à 440 Hz est resté à 440 Hz à toutes les vitesses. Ce qui change, c'est le grain du son et la netteté des attaques.
? Jusqu'où peut-on ralentir en gardant un bon son ?
Cela dépend de la musique. Des notes tenues supportent mieux le ralenti qu'une batterie. Écoutez les quatre extraits et arrêtez-vous là où les attaques vous gênent.
? Pourquoi ma chanson devient-elle plus grave quand je la ralentis ?
Le lecteur ralentit comme une cassette. Cherchez une option qui garde la hauteur ou la tonalité.
