app: prismpractice
related: guide-remove-vocals-from-a-song
date: 2027-01-01
cree: 2027-01-01
vue: son
todo: es, de, it, pt, ar, nl, pl, ru, tr, id, ja, ko, zh
== en
title: Why can I still hear the vocals?
seo: Why can I still hear the vocals after removing them?
desc: Removing the centre of a song leaves the echo and the voices at the sides. Hear it on a small mix, with measurements, and learn what helps.
short: Most quick vocal removers cancel whatever is in the centre of the stereo image. The lead voice drops, but its echo and any voices placed at the sides stay, and centred instruments such as the snare can go with it.
# Hear it on a small mix
@outil centre
Everything here is ours and made by computer. The melody is a synthetic sound that stands in for a voice. It is not a singer, and a real recording will behave less neatly. Play the melody first, so that you know what to look for in the last version. Use headphones: on a single speaker, the two sides cancel each other and little but the low end is left.
# What is left, in numbers
We ran each part of this mix through the same calculation. A drop of 6 dB halves the amplitude.
| Sound | Place in the mix | Change |
| Melody | Centre | −22.6 dB |
| Echo of the melody | Everywhere | −5.1 dB |
| Doubles of the melody | Far left and right | −3.2 dB |
| Bass | Centre, low | −4.0 dB |
| Snare | Centre | −8.8 dB |
| Guitar | Left | −5.5 dB |
The melody nearly disappears while its echo loses less than half its amplitude. That ghost is what you hear. These values belong to this mix. Each song gives its own.
# Method 1: removing the centre
A stereo song has a left and a right channel. A voice mixed in the middle is identical in both, so subtracting one from the other cancels it. Anything that differs between left and right remains. This is quick, but it does not know what a voice is. It only knows where sounds are placed.
- **Echo and reverb stay.** They are usually different on each side, to give a sense of space.
- **Doubles and backing vocals stay.** They are often placed left and right on purpose.
- **Other centred sounds go too.** The snare and the bass are often in the middle.
- **A mono file cannot work.** Both sides are the same, so there is nothing to tell the voice from the rest.
# Method 2: separating with a model
A model trained on many songs learns what voices, drums and bass look like, then splits the recording into tracks. It can recognise a voice that is not in the centre. It needs more computing, and it can still leave echo in the instruments or dull some of them.
# What helps
- **Use a stereo file.** Check that it is not a mono copy.
- **Try another version of the song.** Another mix may have less echo on the voice.
- **Keep a little of the voice.** A full cut often sounds hollow. A partial one can be easier to play along with.
- **Sing or play over it.** Your own sound covers much of what remains.
- **For a clean karaoke, look for an official instrumental.** No method rebuilds what was never recorded separately.
# What PrismPractice does
PrismPractice uses the first method. It removes the centre but keeps the lows in the middle, below about 150 Hz, so that the bass and kick do not vanish. You choose how much to remove, and it happens on your phone while the song plays. The mix above uses the same formula at full strength. For the steps, see [how to remove the vocals from a song](guide-remove-vocals-from-a-song.html).
? Why does the voice sound far away and full of echo?
The direct voice was in the centre and has been cancelled. What you still hear is mostly its reverb, which is spread across both sides.
? Why did the drums or the bass get weaker?
They share the centre with the voice. In our mix the snare lost 8.8 dB.
? Why does nothing change on my song?
The file may be mono, or the voice may not be in the centre. Try a stereo copy of the song.
== fr
title: Pourquoi entend-on encore la voix ?
seo: Pourquoi entend-on encore la voix après l'avoir retirée ?
desc: Retirer le centre d'un morceau laisse l'écho et les voix des côtés. Écoutez-le sur un petit mixage, avec des mesures, et voyez ce qui aide.
short: La plupart des outils rapides annulent ce qui se trouve au centre de l'image stéréo. La voix principale baisse, mais son écho et les voix placées sur les côtés restent, et des instruments du centre, comme la caisse claire, peuvent partir avec elle.
# Écoutez sur un petit mixage
@outil centre
Tout est à nous et fabriqué par ordinateur. La mélodie est un son de synthèse qui tient la place d'une voix. Ce n'est pas un chanteur, et un vrai enregistrement se comportera moins proprement. Commencez par la mélodie : vous saurez quoi chercher dans la dernière version. Mettez un casque : sur un haut-parleur unique, les deux côtés s'annulent et il ne reste guère que les graves.
# Ce qui reste, en chiffres
Nous avons fait passer chaque partie de ce mixage dans le même calcul. Une baisse de 6 dB divise par deux l'amplitude.
| Son | Place dans le mixage | Changement |
| Mélodie | Centre | −22,6 dB |
| Écho de la mélodie | Partout | −5,1 dB |
| Doublures de la mélodie | Tout à gauche et à droite | −3,2 dB |
| Basse | Centre, grave | −4,0 dB |
| Caisse claire | Centre | −8,8 dB |
| Guitare | Gauche | −5,5 dB |
La mélodie disparaît presque, alors que son écho perd moins de la moitié de son amplitude. C'est ce fantôme que vous entendez. Ces valeurs sont celles de ce mixage : chaque morceau a les siennes.
# Méthode 1 : retirer le centre
Un morceau stéréo a un canal gauche et un canal droit. Une voix mixée au milieu est identique dans les deux : en soustrayant l'un de l'autre, on l'annule. Tout ce qui diffère entre la gauche et la droite reste. C'est rapide, mais ce calcul ne sait pas ce qu'est une voix. Il sait seulement où les sons sont placés.
- **L'écho et la réverbération restent.** Ils sont en général différents de chaque côté, pour donner de l'espace.
- **Les doublures et les chœurs restent.** On les place souvent exprès à gauche et à droite.
- **D'autres sons du centre partent aussi.** La caisse claire et la basse sont souvent au milieu.
- **Un fichier mono ne peut pas marcher.** Les deux côtés sont identiques : rien ne distingue la voix du reste.
# Méthode 2 : séparer avec un modèle
Un modèle entraîné sur beaucoup de morceaux apprend à quoi ressemblent les voix, la batterie et la basse, puis découpe l'enregistrement en pistes. Il peut reconnaître une voix qui n'est pas au centre. Il demande plus de calcul, et peut lui aussi laisser de l'écho dans les instruments ou en ternir certains.
# Ce qui aide
- **Prenez un fichier stéréo.** Vérifiez que ce n'est pas une copie mono.
- **Essayez une autre version du morceau.** Un autre mixage peut avoir moins d'écho sur la voix.
- **Gardez un peu de voix.** Un retrait complet sonne souvent creux. Un retrait partiel peut être plus agréable pour jouer avec.
- **Chantez ou jouez par-dessus.** Votre propre son couvre une bonne partie de ce qui reste.
- **Pour un karaoké propre, cherchez une version instrumentale officielle.** Aucune méthode ne recrée ce qui n'a pas été enregistré à part.
# Ce que fait PrismPractice
PrismPractice utilise la première méthode. L'app retire le centre mais garde ses graves, sous 150 Hz environ, pour que la basse et la grosse caisse ne disparaissent pas. Vous choisissez la part à retirer, et tout se fait sur votre téléphone pendant la lecture. Le mixage ci-dessus utilise la même formule, au maximum. Pour les étapes, voyez [comment retirer la voix d'une chanson](guide-remove-vocals-from-a-song.html).
? Pourquoi la voix semble-t-elle lointaine et pleine d'écho ?
La voix directe était au centre et a été annulée. Vous entendez surtout sa réverbération, répartie sur les deux côtés.
? Pourquoi la batterie ou la basse a-t-elle baissé ?
Elle partage le centre avec la voix. Dans notre mixage, la caisse claire a perdu 8,8 dB.
? Pourquoi rien ne change sur mon morceau ?
Le fichier est peut-être en mono, ou la voix n'est pas au centre. Essayez une copie stéréo du morceau.
