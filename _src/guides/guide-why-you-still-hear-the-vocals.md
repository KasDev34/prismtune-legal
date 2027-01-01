app: prismpractice
related: guide-remove-vocals-from-a-song guide-make-a-drumless-track guide-why-slowed-music-sounds-strange guide-isolate-the-bass-in-a-song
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
Everything here is ours and made by computer. The melody is a synthetic sound that stands in for a voice. It is not a singer, and a real recording will behave less neatly. Play the melody first, so that you know what to look for in the last version. Use headphones for that last version: on a single speaker, the two sides cancel each other and little but the low end is left.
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
Tout est à nous et fabriqué par ordinateur. La mélodie est un son de synthèse qui tient la place d'une voix. Ce n'est pas un chanteur, et un vrai enregistrement se comportera moins proprement. Commencez par la mélodie : vous saurez quoi chercher dans la dernière version. Mettez un casque pour cette dernière version : sur un haut-parleur unique, les deux côtés s'annulent et il ne reste guère que les graves.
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
== id
title: Kenapa vokalnya masih terdengar?
seo: Kenapa vokal masih terdengar setelah dihilangkan?
desc: Menghapus bagian tengah lagu masih menyisakan gema dan vokal di sisi. Dengarkan pada mix kecil, lihat hasil ukur, dan cari tahu yang membantu.
short: Kebanyakan penghilang vokal cepat membatalkan apa pun yang berada di tengah gambaran stereo. Vokal utama mengecil, tetapi gemanya dan suara yang ditaruh di sisi tetap ada, sedangkan instrumen di tengah seperti snare bisa ikut hilang.
# Dengarkan pada mix kecil
@outil centre
Semua di sini buatan kami sendiri dengan komputer. Melodinya suara sintetis sebagai pengganti vokal. Itu bukan penyanyi, dan rekaman sungguhan tidak akan serapi ini. Putar melodinya dulu supaya Anda tahu apa yang dicari pada versi terakhir. Pakai headphone untuk versi terakhir itu: pada satu speaker, kedua sisi saling membatalkan dan hampir hanya nada rendah yang tersisa.
# Yang tersisa, dalam angka
Setiap bagian mix ini kami lewatkan pada perhitungan yang sama. Turun 6 dB berarti amplitudonya tinggal setengah.
| Suara | Posisi dalam mix | Perubahan |
| Melodi | Tengah | −22,6 dB |
| Gema melodi | Di mana-mana | −5,1 dB |
| Vokal ganda melodi | Jauh di kiri dan kanan | −3,2 dB |
| Bas | Tengah, rendah | −4,0 dB |
| Snare | Tengah | −8,8 dB |
| Gitar | Kiri | −5,5 dB |
Melodinya nyaris hilang, sementara gemanya kehilangan kurang dari setengah amplitudo. "Bayangan" itulah yang Anda dengar. Nilai ini milik mix ini saja. Tiap lagu punya nilainya sendiri.
# Cara 1: menghapus bagian tengah
Lagu stereo punya kanal kiri dan kanan. Vokal yang di-mix di tengah sama persis di keduanya, jadi mengurangkan satu dari yang lain akan membatalkannya. Apa pun yang berbeda antara kiri dan kanan tetap ada. Cara ini cepat, tetapi tidak tahu apa itu vokal. Ia hanya tahu di mana suara ditempatkan.
- **Gema dan reverb tetap ada.** Biasanya berbeda di tiap sisi untuk memberi kesan ruang.
- **Vokal ganda dan backing vocal tetap ada.** Sering sengaja ditaruh di kiri dan kanan.
- **Suara tengah lain ikut hilang.** Snare dan bas sering berada di tengah.
- **File mono tidak bisa.** Kedua sisinya sama, jadi vokal tidak bisa dibedakan dari yang lain.
# Cara 2: memisahkan dengan model
Model yang dilatih dengan banyak lagu mempelajari seperti apa vokal, drum, dan bas, lalu memecah rekaman menjadi beberapa track. Ia bisa mengenali vokal yang tidak di tengah. Butuh komputasi lebih besar, dan masih bisa menyisakan gema di instrumen atau membuat sebagian terdengar tumpul.
# Yang membantu
- **Pakai file stereo.** Pastikan bukan salinan mono.
- **Coba versi lain lagunya.** Mix lain mungkin punya gema vokal lebih sedikit.
- **Sisakan sedikit vokal.** Dipotong habis sering terdengar kosong. Sebagian saja bisa lebih enak diiringi.
- **Bernyanyi atau bermain di atasnya.** Suara Anda sendiri menutupi banyak sisa suara.
- **Untuk karaoke yang bersih, cari versi instrumental resmi.** Tidak ada cara yang bisa membangun ulang sesuatu yang tidak pernah direkam terpisah.
# Cara kerja PrismPractice
PrismPractice memakai cara pertama. Bagian tengah dihapus tetapi nada rendah di tengah, di bawah sekitar 150 Hz, dipertahankan agar bas dan kick tidak lenyap. Anda yang menentukan seberapa banyak, dan prosesnya berjalan di ponsel saat lagu diputar. Mix di atas memakai rumus yang sama dengan kekuatan penuh. Langkahnya ada di [cara menghilangkan vokal dari lagu](guide-remove-vocals-from-a-song.html).
? Kenapa vokalnya terdengar jauh dan penuh gema?
Vokal langsungnya ada di tengah dan sudah dibatalkan. Yang masih terdengar terutama reverb-nya, yang tersebar di kedua sisi.
? Kenapa drum atau basnya jadi lemah?
Mereka berbagi posisi tengah dengan vokal. Dalam mix kami, snare turun 8,8 dB.
? Kenapa lagu saya tidak berubah sama sekali?
Filenya mungkin mono, atau vokalnya tidak di tengah. Coba versi stereo lagunya.
== ja
title: ボーカルを消したのに声が残るのはなぜ？
seo: ボーカルキャンセルしても声が残る理由
desc: 曲のセンターを消しても、残響や左右のコーラスは残ります。小さなミックスで聴き比べ、測定値と役立つ対処法を紹介します。
short: 手軽なボーカル除去の多くは、ステレオの中央にある音を打ち消す方式です。メインの声は小さくなりますが、残響や左右に置かれた声は残り、スネアなど中央の楽器は一緒に消えることがあります。
# 小さなミックスで聴いてみる
@outil centre
ここの音はすべて自作で、コンピューターで作りました。メロディーは声の代わりの合成音です。歌手ではないので、実際の録音はこれほどきれいにはいきません。最後のバージョンで何を聴けばいいか分かるように、まずメロディーを再生してください。その最後のバージョンはヘッドホンで聴きましょう。スピーカー1つだと左右が打ち消し合い、低音くらいしか残りません。
# 何がどれだけ残るか
このミックスの各パートを同じ計算に通しました。6 dB下がると振幅は半分です。
| 音 | ミックス内の位置 | 変化 |
| メロディー | 中央 | −22.6 dB |
| メロディーの残響 | 全体 | −5.1 dB |
| メロディーのダブリング | 左右の端 | −3.2 dB |
| ベース | 中央、低音 | −4.0 dB |
| スネア | 中央 | −8.8 dB |
| ギター | 左 | −5.5 dB |
メロディーはほぼ消えますが、残響の振幅は半分も減っていません。聞こえる「声の影」の正体はこれです。この値はこのミックスのもので、曲ごとに違います。
# 方法1：センターを消す（ボーカルキャンセル）
ステレオの曲には左と右のチャンネルがあります。中央にミックスされた声は左右で同じなので、片方からもう片方を引くと打ち消されます。左右で違う音は残ります。速い方法ですが、何が声かを知っているわけではなく、音の定位を見ているだけです。
- **残響（エコーやリバーブ）は残る。** 広がりを出すため、たいてい左右で違います。
- **ダブリングやコーラスは残る。** わざと左右に置かれることが多いです。
- **中央のほかの音も消える。** スネアやベースは中央にあることがよくあります。
- **モノラルのファイルは処理できない。** 左右が同じなので、声とほかの音を区別できません。
# 方法2：モデルで分離する
たくさんの曲で学習したモデルは、声、ドラム、ベースの特徴を覚えていて、録音をトラックに分けます。中央にない声も見分けられます。計算量は多く、楽器側に残響が残ったり、一部の音がこもったりすることもあります。
# 役立つ対処法
- **ステレオのファイルを使う。** モノラルをコピーしただけのものでないか確認します。
- **別のバージョンを試す。** ミックスによっては声の残響が少ないことがあります。
- **声を少し残す。** 全部消すと中抜けした音になりがちです。少し残すほうが合わせやすいこともあります。
- **上から歌う、弾く。** 自分の音が残った音の大部分を隠します。
- **きれいなカラオケが欲しいなら公式のインストを探す。** 別々に録っていないものは、どんな方法でも復元できません。
# PrismPracticeの方式
PrismPracticeは1つ目の方法を使います。センターを消しつつ、中央の約150 Hz以下の低音は残すので、ベースやキックが消えません。消す量は自分で調整でき、再生しながらスマホ上で処理します。上のミックスは同じ式を最大の強さでかけたものです。手順は[曲からボーカルを消す方法](guide-remove-vocals-from-a-song.html)をご覧ください。
? 声が遠くてエコーだらけに聞こえるのはなぜですか？
中央にあった直接音が打ち消されたからです。聞こえているのは主に左右に広がったリバーブです。
? ドラムやベースが弱くなったのはなぜですか？
声と同じく中央にあるからです。このミックスではスネアが8.8 dB下がりました。
? 自分の曲では何も変わらないのはなぜですか？
ファイルがモノラルか、声が中央にない可能性があります。ステレオ版を試してください。
== ko
title: 보컬을 제거했는데 왜 목소리가 들릴까요?
seo: 보컬 제거해도 목소리가 남는 이유 (MR 제거)
desc: 노래의 가운데 소리를 지워도 잔향과 양옆의 코러스는 남아요. 작은 믹스로 직접 듣고, 측정값과 도움이 되는 방법을 알아보세요.
short: 간단한 보컬 제거 기능은 대부분 스테레오 가운데에 있는 소리를 상쇄해요. 메인 보컬은 작아지지만 잔향과 양옆에 놓인 목소리는 남고, 스네어처럼 가운데 있는 악기는 같이 사라질 수 있어요.
# 작은 믹스로 들어 보기
@outil centre
여기 소리는 모두 직접 컴퓨터로 만들었어요. 멜로디는 목소리를 대신하는 합성음이에요. 가수가 아니라서 실제 녹음은 이렇게 깔끔하지 않아요. 마지막 버전에서 뭘 들어야 할지 알 수 있게 멜로디를 먼저 재생하세요. 그 마지막 버전은 헤드폰으로 들으세요. 스피커 하나로는 양쪽이 서로 상쇄돼 저음 말고는 거의 남지 않아요.
# 얼마나 남는지, 숫자로
이 믹스의 각 파트를 같은 계산에 넣었어요. 6 dB가 떨어지면 진폭이 절반이에요.
| 소리 | 믹스 안의 위치 | 변화 |
| 멜로디 | 가운데 | −22.6 dB |
| 멜로디의 잔향 | 전체에 퍼짐 | −5.1 dB |
| 멜로디의 더블링 | 맨 왼쪽과 오른쪽 | −3.2 dB |
| 베이스 | 가운데, 저음 | −4.0 dB |
| 스네어 | 가운데 | −8.8 dB |
| 기타 | 왼쪽 | −5.5 dB |
멜로디는 거의 사라지지만 잔향은 진폭이 절반도 줄지 않아요. 들리는 '유령 목소리'가 바로 이거예요. 이 값은 이 믹스의 것이고 곡마다 달라요.
# 방법 1: 가운데 소리 지우기
스테레오 곡에는 왼쪽과 오른쪽 채널이 있어요. 가운데에 믹스된 목소리는 양쪽이 똑같아서 한쪽에서 다른 쪽을 빼면 상쇄돼요. 좌우가 다른 소리는 남아요. 빠르지만 무엇이 목소리인지 아는 건 아니고, 소리가 어디에 놓였는지만 봐요.
- **에코와 리버브는 남아요.** 공간감을 주려고 보통 좌우가 달라요.
- **더블링과 백 보컬은 남아요.** 일부러 좌우에 놓는 경우가 많아요.
- **가운데의 다른 소리도 빠져요.** 스네어와 베이스는 자주 가운데에 있어요.
- **모노 파일은 안 돼요.** 양쪽이 같아서 목소리와 나머지를 구별할 수 없어요.
# 방법 2: 모델로 분리하기
많은 곡으로 학습한 모델은 목소리, 드럼, 베이스의 특징을 익혀 녹음을 트랙으로 나눠요. 가운데에 있지 않은 목소리도 알아볼 수 있어요. 계산이 더 많이 필요하고, 그래도 악기 쪽에 잔향이 남거나 일부 소리가 먹먹해질 수 있어요.
# 도움이 되는 방법
- **스테레오 파일을 쓰세요.** 모노를 복사한 파일이 아닌지 확인하세요.
- **다른 버전의 곡을 써 보세요.** 다른 믹스는 보컬 잔향이 적을 수 있어요.
- **목소리를 조금 남기세요.** 다 지우면 속이 빈 듯 들리기 쉬워요. 일부만 지우는 게 따라 하기 더 편할 수 있어요.
- **위에 노래하거나 연주하세요.** 내 소리가 남은 소리를 상당 부분 덮어요.
- **깔끔한 노래방 반주가 필요하면 공식 MR(인스트루멘털)을 찾으세요.** 따로 녹음된 적 없는 것은 어떤 방법으로도 되살릴 수 없어요.
# PrismPractice가 하는 방식
PrismPractice는 첫 번째 방법을 써요. 가운데를 지우되 약 150 Hz 아래의 가운데 저음은 남겨서 베이스와 킥이 사라지지 않아요. 얼마나 지울지 직접 정하고, 처리는 노래가 재생되는 동안 휴대폰에서 이뤄져요. 위의 믹스는 같은 공식을 최대로 적용한 거예요. 순서는 [노래에서 보컬 제거하는 법](guide-remove-vocals-from-a-song.html)을 참고하세요.
? 목소리가 멀게 들리고 에코만 가득한 이유는 뭔가요?
가운데에 있던 직접음이 상쇄됐기 때문이에요. 들리는 건 주로 양쪽에 퍼진 리버브예요.
? 드럼이나 베이스는 왜 약해졌나요?
목소리처럼 가운데에 있기 때문이에요. 이 믹스에서는 스네어가 8.8 dB 줄었어요.
? 제 노래는 왜 아무 변화가 없나요?
파일이 모노이거나 목소리가 가운데에 없을 수 있어요. 스테레오 버전을 써 보세요.
== zh
title: 为什么消除人声后还能听到人声？
seo: 消除人声后为什么还有残留人声？
desc: 去掉歌曲的中置声道，混响和两侧的和声还会留下。用一段小混音亲耳听、看实测数据，了解什么办法有用。
short: 多数快速消人声工具，是抵消掉立体声声场正中间的声音。主唱会变小，但它的回声和摆在两侧的人声会留下，而军鼓这类居中的乐器可能一起被去掉。
# 用一段小混音听一听
@outil centre
这里的一切都是我们自己用电脑做的。旋律是代替人声的合成音色。它不是真人歌手，真实录音的表现不会这么规整。请先单独听旋律，好知道最后那个版本里该听什么。听最后那个版本时请戴耳机：用单个扬声器播放时，左右两边会相互抵消，几乎只剩低频。
# 还剩下多少，用数字说话
我们把这段混音的每个部分都做了同样的计算。下降 6 dB 表示振幅减半。
| 声音 | 在混音中的位置 | 变化 |
| 旋律 | 中间 | −22.6 dB |
| 旋律的回声 | 四处散开 | −5.1 dB |
| 旋律的叠录声部 | 最左和最右 | −3.2 dB |
| 贝斯 | 中间，低频 | −4.0 dB |
| 军鼓 | 中间 | −8.8 dB |
| 吉他 | 左侧 | −5.5 dB |
旋律几乎消失，而它的回声振幅损失还不到一半。你听到的就是这个“影子”。这些数值只属于这段混音，每首歌都不一样。
# 方法一：消除中置声音
立体声歌曲有左、右两个声道。混在正中间的人声在两边完全一样，两边相减就抵消了。左右有差别的部分则保留下来。这个方法很快，但它并不知道什么是人声，只知道声音摆在哪里。
- **回声和混响会留下。** 它们左右通常不一样，用来营造空间感。
- **叠录和和声会留下。** 它们常常被有意摆在左右两边。
- **其他居中的声音也会丢。** 军鼓和贝斯经常在中间。
- **单声道文件没法处理。** 两边一模一样，无从区分人声和其他声音。
# 方法二：用模型分离
用大量歌曲训练出来的模型，学会了人声、鼓和贝斯的样子，再把录音拆成几条音轨。即使人声不在中间，它也能认出来。它需要更多运算，仍可能把回声留在伴奏里，或让某些乐器发闷。
# 哪些办法有用
- **用立体声文件。** 确认它不是单声道的复制版。
- **换一个版本的歌。** 另一种混音的人声混响可能更少。
- **留一点人声。** 全部去掉常常听起来空洞，保留一部分反而更好跟。
- **跟着唱或弹。** 你自己的声音会盖住大部分残留。
- **想要干净的卡拉OK伴奏，就找官方伴奏版。** 从来没有单独录下的东西，什么方法都还原不出来。
# PrismPractice 是怎么做的
PrismPractice 用的是第一种方法。它消除中置声音，但保留中间约 150 Hz 以下的低频，让贝斯和底鼓不至于消失。消除多少由你决定，处理是在手机上边播放边完成的。上面的混音用的是同一个公式、开到最大。具体步骤见[怎么消除歌曲里的人声](guide-remove-vocals-from-a-song.html)。
? 为什么人声听起来很远、全是回声？
直达的人声在中间，已经被抵消了。你听到的主要是它的混响，混响分布在两边。
? 为什么鼓或贝斯变弱了？
它们和人声一样在中间。在我们的混音里，军鼓降了 8.8 dB。
? 为什么我的歌一点变化都没有？
文件可能是单声道的，或者人声不在中间。换这首歌的立体声版本试试。
== ar
title: لماذا ما زلت أسمع صوت المغنّي؟
seo: لماذا يبقى صوت المغنّي مسموعًا بعد إزالته؟
desc: إزالة وسط الأغنية تُبقي الصدى والأصوات على الجانبين. استمع إلى ذلك في مكس صغير مع قياسات، واعرف ما الذي يفيد.
short: معظم أدوات إزالة الغناء السريعة تلغي كل ما يقع في وسط الصورة الستيريو. يخفت الصوت الرئيسي، لكن صداه والأصوات الموضوعة على الجانبين تبقى، وقد تذهب معه آلات الوسط مثل السنير.
# استمع في مكس صغير
@outil centre
كل ما هنا من صنعنا وبالحاسوب. اللحن صوت اصطناعي يقوم مقام الغناء. ليس مغنّيًا، والتسجيل الحقيقي لن يتصرف بهذا الانتظام. شغّل اللحن أولًا لتعرف ما تبحث عنه في النسخة الأخيرة. استعمل السمّاعات لهذه النسخة الأخيرة: على مكبّر واحد يلغي الجانبان أحدهما الآخر ولا يبقى سوى الترددات المنخفضة تقريبًا.
# ما يتبقّى، بالأرقام
مرّرنا كل جزء من هذا المكس في الحساب نفسه. انخفاض ⁦6 dB⁩ يعني نصف السعة.
| الصوت | موضعه في المكس | التغيّر |
| اللحن | الوسط | ‏⁦−22.6 dB⁩ |
| صدى اللحن | في كل مكان | ‏⁦−5.1 dB⁩ |
| نسخ اللحن المضاعفة | أقصى اليسار واليمين | ‏⁦−3.2 dB⁩ |
| الباص | الوسط، منخفض | ‏⁦−4.0 dB⁩ |
| السنير | الوسط | ‏⁦−8.8 dB⁩ |
| الغيتار | اليسار | ‏⁦−5.5 dB⁩ |
يكاد اللحن يختفي بينما يفقد صداه أقل من نصف سعته. هذا الشبح هو ما تسمعه. هذه القيم خاصة بهذا المكس. ولكل أغنية قيمها.
# الطريقة 1: إزالة الوسط
للأغنية الستيريو قناة يسرى وقناة يمنى. الصوت الممزوج في الوسط متطابق في القناتين، فيُلغى عند طرح إحداهما من الأخرى. وكل ما يختلف بين اليسار واليمين يبقى. الطريقة سريعة، لكنها لا تعرف ما هو صوت الإنسان. تعرف فقط أين وُضعت الأصوات.
- **الصدى والـ reverb يبقيان.** فهما عادةً مختلفان في كل جانب لإعطاء إحساس بالمكان.
- **الأصوات المضاعفة والكورال تبقى.** كثيرًا ما توضع يمينًا ويسارًا عن قصد.
- **أصوات الوسط الأخرى تذهب أيضًا.** السنير والباص غالبًا في المنتصف.
- **لا تنجح مع ملف مونو.** الجانبان متطابقان، فلا شيء يميّز الغناء عن غيره.
# الطريقة 2: الفصل بنموذج
يتعلّم نموذج مُدرَّب على أغانٍ كثيرة شكل الأصوات البشرية والطبول والباص، ثم يقسم التسجيل إلى مسارات. يستطيع التعرّف على صوت ليس في الوسط. لكنه يحتاج إلى حساب أكثر، وقد يترك مع ذلك صدى في الآلات أو يُخفت بعضها.
# ما يفيد
- **استعمل ملف ستيريو.** وتأكّد أنه ليس نسخة مونو.
- **جرّب نسخة أخرى من الأغنية.** قد يكون في مكس آخر صدى أقل على الصوت.
- **أبقِ قليلًا من الغناء.** القطع الكامل يبدو غالبًا أجوف. والجزئي قد يكون أسهل للعزف معه.
- **غنِّ أو اعزف فوقه.** صوتك يغطي معظم ما تبقّى.
- **لكاريوكي نظيف ابحث عن النسخة الموسيقية الرسمية.** لا توجد طريقة تعيد بناء ما لم يُسجَّل منفصلًا.
# ما يفعله PrismPractice
يستعمل PrismPractice الطريقة الأولى. يزيل الوسط لكنه يُبقي منخفضات المنتصف، تحت ⁦150 Hz⁩ تقريبًا، كي لا يختفي الباص والكيك. أنت تختار مقدار الإزالة، ويجري ذلك على هاتفك أثناء تشغيل الأغنية. المكس أعلاه يستعمل المعادلة نفسها بكامل قوتها. للخطوات راجع [كيف تزيل الغناء من أغنية](guide-remove-vocals-from-a-song.html).
? لماذا يبدو الصوت بعيدًا ومليئًا بالصدى؟
الصوت المباشر كان في الوسط وقد أُلغي. ما تسمعه هو في الغالب صداه المنتشر على الجانبين.
? لماذا ضعفت الطبول أو الباص؟
لأنها تتقاسم الوسط مع الغناء. في مكسنا فقد السنير ⁦8.8 dB⁩.
? لماذا لا يتغيّر شيء في أغنيتي؟
قد يكون الملف مونو، أو الغناء ليس في الوسط. جرّب نسخة ستيريو من الأغنية.
== pl
title: Dlaczego nadal słychać wokal?
seo: Usunięty wokal nadal słychać? Oto dlaczego
desc: Usunięcie środka piosenki zostawia pogłos i głosy po bokach. Posłuchaj tego na małym miksie z pomiarami i sprawdź, co pomaga.
short: Większość szybkich narzędzi do usuwania wokalu wycina to, co jest pośrodku panoramy stereo. Główny głos cichnie, ale zostaje jego pogłos i głosy rozstawione po bokach, a instrumenty ze środka, na przykład werbel, mogą zniknąć razem z nim.
# Posłuchaj na małym miksie
@outil centre
Wszystko tutaj jest nasze i zrobione na komputerze. Melodia to syntetyczny dźwięk zastępujący głos. To nie wokalista i prawdziwe nagranie zachowa się mniej porządnie. Najpierw włącz melodię, żeby wiedzieć, czego szukać w ostatniej wersji. Do tej ostatniej wersji użyj słuchawek: na jednym głośniku obie strony znoszą się i zostają prawie same niskie tony.
# Co zostaje, w liczbach
Każdą część miksu przepuściliśmy przez to samo obliczenie. Spadek o 6 dB to połowa amplitudy.
| Dźwięk | Miejsce w miksie | Zmiana |
| Melodia | Środek | −22,6 dB |
| Pogłos melodii | Wszędzie | −5,1 dB |
| Duble melodii | Skrajnie w lewo i w prawo | −3,2 dB |
| Bas | Środek, nisko | −4,0 dB |
| Werbel | Środek | −8,8 dB |
| Gitara | Lewa strona | −5,5 dB |
Melodia prawie znika, a jej pogłos traci mniej niż połowę amplitudy. Tego ducha właśnie słyszysz. Te wartości dotyczą tego miksu. Każda piosenka ma własne.
# Metoda 1: usunięcie środka
Piosenka stereo ma kanał lewy i prawy. Głos zmiksowany pośrodku jest w obu identyczny, więc po odjęciu jednego od drugiego znika. Wszystko, co różni lewą stronę od prawej, zostaje. To szybkie, ale metoda nie wie, czym jest głos. Wie tylko, gdzie umieszczono dźwięki.
- **Pogłos i echo zostają.** Zwykle są inne po każdej stronie, by dać wrażenie przestrzeni.
- **Duble i chórki zostają.** Często celowo stawia się je po lewej i prawej.
- **Inne dźwięki ze środka też znikają.** Werbel i bas często są pośrodku.
- **Z plikiem mono się nie uda.** Obie strony są takie same, więc nie ma jak odróżnić głosu od reszty.
# Metoda 2: separacja za pomocą modelu
Model wytrenowany na wielu piosenkach uczy się, jak wyglądają głosy, perkusja i bas, a potem dzieli nagranie na ślady. Potrafi rozpoznać głos poza środkiem. Wymaga więcej obliczeń i nadal może zostawić pogłos w instrumentach albo niektóre przytłumić.
# Co pomaga
- **Użyj pliku stereo.** Sprawdź, czy to nie kopia mono.
- **Spróbuj innej wersji piosenki.** W innym miksie głos może mieć mniej pogłosu.
- **Zostaw trochę głosu.** Pełne wycięcie często brzmi pusto. Przy częściowym łatwiej grać do nagrania.
- **Śpiewaj lub graj na wierzchu.** Twój dźwięk przykryje większość resztek.
- **Do czystego karaoke szukaj oficjalnej wersji instrumentalnej.** Żadna metoda nie odtworzy tego, czego nie nagrano osobno.
# Co robi PrismPractice
PrismPractice korzysta z pierwszej metody. Usuwa środek, ale zachowuje w nim niskie tony, poniżej około 150 Hz, żeby nie zniknęły bas i stopa. Sam wybierasz, ile usunąć, a wszystko dzieje się w telefonie podczas odtwarzania. Miks powyżej używa tego samego wzoru z pełną siłą. Kroki znajdziesz w poradniku [jak usunąć wokal z piosenki](guide-remove-vocals-from-a-song.html).
? Dlaczego głos brzmi jak z daleka i z dużym pogłosem?
Bezpośredni głos był pośrodku i został wycięty. Słyszysz głównie jego pogłos, rozłożony po obu stronach.
? Dlaczego perkusja lub bas osłabły?
Dzielą środek z głosem. W naszym miksie werbel stracił 8,8 dB.
? Dlaczego w mojej piosence nic się nie zmienia?
Plik może być mono albo głos nie jest pośrodku. Spróbuj kopii stereo.
== ru
title: Почему вокал всё ещё слышно?
seo: Почему после удаления вокала голос всё равно слышно?
desc: Если убрать центр песни, останутся эхо и голоса по бокам. Послушайте это на маленьком миксе с измерениями и узнайте, что помогает.
short: Большинство быстрых программ удаления вокала гасят всё, что стоит в центре стереокартины. Ведущий голос становится тише, но его эхо и голоса по бокам остаются, а инструменты в центре, например малый барабан, могут пропасть вместе с ним.
# Послушайте на маленьком миксе
@outil centre
Всё здесь наше и создано на компьютере. Мелодия — синтетический звук вместо голоса. Это не певец, и настоящая запись поведёт себя не так аккуратно. Сначала включите мелодию, чтобы знать, что искать в последнем варианте. Последний вариант слушайте в наушниках: на одном динамике две стороны гасят друг друга и остаются почти одни низы.
# Что остаётся, в цифрах
Мы пропустили каждую часть микса через один и тот же расчёт. Спад на 6 дБ уменьшает амплитуду вдвое.
| Звук | Место в миксе | Изменение |
| Мелодия | Центр | −22,6 дБ |
| Эхо мелодии | Везде | −5,1 дБ |
| Дабл-треки мелодии | Крайние слева и справа | −3,2 дБ |
| Бас | Центр, низы | −4,0 дБ |
| Малый барабан | Центр | −8,8 дБ |
| Гитара | Слева | −5,5 дБ |
Мелодия почти исчезает, а её эхо теряет меньше половины амплитуды. Этот призрак вы и слышите. Значения относятся к этому миксу. У каждой песни они свои.
# Способ 1: убрать центр
У стереозаписи есть левый и правый каналы. Голос, сведённый по центру, в обоих одинаков, поэтому при вычитании одного из другого он гасится. Всё, что слева и справа различается, остаётся. Это быстро, но метод не знает, что такое голос. Он знает только, где расположены звуки.
- **Эхо и реверберация остаются.** Обычно они разные с двух сторон, чтобы создать ощущение пространства.
- **Даблы и бэк-вокал остаются.** Их часто намеренно разводят влево и вправо.
- **Другие звуки из центра тоже уходят.** Малый барабан и бас часто стоят посередине.
- **С моно-файлом не получится.** Обе стороны одинаковы, отделить голос от остального не по чему.
# Способ 2: разделение нейросетевой моделью
Модель, обученная на множестве песен, запоминает, как выглядят голоса, барабаны и бас, и разбивает запись на дорожки. Она может распознать голос, стоящий не в центре. Ей нужно больше вычислений, и всё равно в инструментах может остаться эхо, а некоторые станут глуше.
# Что помогает
- **Берите стереофайл.** Проверьте, что это не моно-копия.
- **Попробуйте другую версию песни.** В другом сведении эха на голосе может быть меньше.
- **Оставьте немного голоса.** Полное вырезание часто звучит пусто. Под частичное играть бывает удобнее.
- **Пойте или играйте поверх.** Ваш собственный звук перекроет большую часть остатков.
- **Для чистого караоке ищите официальный инструментал.** Ни один способ не восстановит то, что не записывалось отдельно.
# Что делает PrismPractice
PrismPractice использует первый способ. Он убирает центр, но сохраняет посередине низы, примерно ниже 150 Гц, чтобы бас и бочка не исчезли. Вы сами выбираете степень удаления, и всё происходит на телефоне во время воспроизведения. В миксе выше применена та же формула на полную силу. Пошагово — в статье [как убрать вокал из песни](guide-remove-vocals-from-a-song.html).
? Почему голос звучит издалека и с сильным эхом?
Прямой голос был в центре и погашен. Вы слышите в основном его реверберацию, разнесённую по обеим сторонам.
? Почему барабаны или бас стали слабее?
Они делят центр с голосом. В нашем миксе малый барабан потерял 8,8 дБ.
? Почему в моей песне ничего не меняется?
Возможно, файл моно или голос не в центре. Попробуйте стереокопию песни.
== tr
title: Vokaller neden hâlâ duyuluyor?
seo: Vokal silindikten sonra ses neden hâlâ duyuluyor?
desc: Şarkının ortasını silmek yankıyı ve yanlardaki sesleri bırakır. Küçük bir miks üzerinde ölçümlerle dinleyin ve neyin işe yaradığını öğrenin.
short: Hızlı vokal silicilerin çoğu, stereo görüntünün ortasındaki her şeyi yok eder. Ana vokal kısılır ama yankısı ve yanlara yerleştirilmiş sesler kalır; ortadaki trampet gibi çalgılar da onunla birlikte gidebilir.
# Küçük bir mikste dinleyin
@outil centre
Buradaki her şey bize ait ve bilgisayarda üretildi. Melodi, vokalin yerini tutan sentetik bir sestir. Şarkıcı değildir; gerçek bir kayıt bu kadar düzenli davranmaz. Son sürümde neyi arayacağınızı bilmek için önce melodiyi çalın. Bu son sürüm için kulaklık kullanın: tek hoparlörde iki taraf birbirini götürür ve geriye neredeyse yalnızca baslar kalır.
# Geriye ne kaldığı, sayılarla
Miksin her parçasını aynı hesaptan geçirdik. 6 dB'lik düşüş genliği yarıya indirir.
| Ses | Miksteki yeri | Değişim |
| Melodi | Orta | −22,6 dB |
| Melodinin yankısı | Her yer | −5,1 dB |
| Melodinin double kayıtları | En sol ve en sağ | −3,2 dB |
| Bas | Orta, pes | −4,0 dB |
| Trampet | Orta | −8,8 dB |
| Gitar | Sol | −5,5 dB |
Melodi neredeyse kaybolurken yankısı genliğinin yarısından azını yitirir. Duyduğunuz hayalet budur. Bu değerler bu mikse aittir. Her şarkının kendi değerleri vardır.
# Yöntem 1: ortayı silmek
Stereo bir şarkının sol ve sağ kanalı vardır. Ortaya yerleştirilen vokal ikisinde de aynıdır; birini diğerinden çıkarınca yok olur. Solla sağ arasında farklı olan her şey kalır. Hızlıdır ama vokalin ne olduğunu bilmez. Yalnızca seslerin nereye yerleştirildiğini bilir.
- **Yankı ve reverb kalır.** Mekân hissi vermek için genellikle iki tarafta farklıdırlar.
- **Double ve geri vokaller kalır.** Çoğu zaman bilerek sola ve sağa yerleştirilirler.
- **Ortadaki diğer sesler de gider.** Trampet ve bas çoğunlukla ortadadır.
- **Mono dosyada işe yaramaz.** İki taraf aynıdır; vokali geri kalandan ayıracak bir şey yoktur.
# Yöntem 2: bir modelle ayırmak
Çok sayıda şarkıyla eğitilmiş bir model vokalin, davulun ve basın neye benzediğini öğrenir, sonra kaydı kanallara ayırır. Ortada olmayan bir vokali tanıyabilir. Daha fazla işlem gücü ister; yine de çalgılarda yankı bırakabilir ya da bazılarını donuklaştırabilir.
# Ne işe yarar
- **Stereo dosya kullanın.** Mono bir kopya olmadığını kontrol edin.
- **Şarkının başka bir sürümünü deneyin.** Başka bir mikste vokaldeki yankı daha az olabilir.
- **Vokalin birazını bırakın.** Tam kesim çoğu zaman içi boş duyulur. Kısmi olanla eşlik etmek daha kolay olabilir.
- **Üstüne söyleyin ya da çalın.** Kendi sesiniz kalanların çoğunu örter.
- **Temiz bir karaoke için resmi enstrümantali arayın.** Ayrı kaydedilmemiş bir şeyi hiçbir yöntem yeniden kuramaz.
# PrismPractice ne yapar
PrismPractice birinci yöntemi kullanır. Ortayı siler ama bas ve kick kaybolmasın diye ortadaki yaklaşık 150 Hz altını korur. Ne kadar silineceğini siz seçersiniz ve işlem, şarkı çalarken telefonunuzda yapılır. Yukarıdaki miks aynı formülü tam güçte kullanır. Adımlar için [bir şarkıdan vokal nasıl silinir](guide-remove-vocals-from-a-song.html) yazısına bakın.
? Vokal neden uzaktan ve yankılı duyuluyor?
Doğrudan ses ortadaydı ve yok edildi. Hâlâ duyduğunuz, çoğunlukla iki tarafa yayılan reverb'üdür.
? Davul ya da bas neden zayıfladı?
Ortayı vokalle paylaşıyorlar. Bizim mikste trampet 8,8 dB kaybetti.
? Şarkımda neden hiçbir şey değişmiyor?
Dosya mono olabilir ya da vokal ortada olmayabilir. Şarkının stereo bir kopyasını deneyin.
== de
title: Warum höre ich den Gesang immer noch?
seo: Gesang entfernt – warum hört man ihn trotzdem noch?
desc: Wer die Mitte eines Songs entfernt, behält Hall und seitliche Stimmen. Hör es an einem kleinen Mix mit Messwerten und erfahre, was hilft.
short: Die meisten schnellen Vocal-Remover löschen alles, was in der Mitte des Stereobilds liegt. Die Hauptstimme wird leiser, aber ihr Hall und seitlich platzierte Stimmen bleiben, und Instrumente in der Mitte, etwa die Snare, können mit verschwinden.
# Hör es an einem kleinen Mix
@outil centre
Alles hier ist von uns und am Computer erzeugt. Die Melodie ist ein synthetischer Klang, der eine Stimme vertritt. Sie ist kein Sänger, und eine echte Aufnahme verhält sich weniger sauber. Spiel zuerst die Melodie, damit du weißt, worauf du in der letzten Fassung achten musst. Nimm für diese letzte Fassung Kopfhörer: Auf einem einzelnen Lautsprecher löschen sich die beiden Seiten aus, und übrig bleibt fast nur der Bassbereich.
# Was übrig bleibt, in Zahlen
Wir haben jeden Teil dieses Mixes durch dieselbe Rechnung geschickt. Ein Abfall um 6 dB halbiert die Amplitude.
| Klang | Platz im Mix | Änderung |
| Melodie | Mitte | −22,6 dB |
| Echo der Melodie | Überall | −5,1 dB |
| Dopplungen der Melodie | Ganz links und rechts | −3,2 dB |
| Bass | Mitte, tief | −4,0 dB |
| Snare | Mitte | −8,8 dB |
| Gitarre | Links | −5,5 dB |
Die Melodie verschwindet fast, während ihr Echo weniger als die halbe Amplitude verliert. Diesen Geist hörst du. Die Werte gelten für diesen Mix. Jeder Song hat seine eigenen.
# Methode 1: die Mitte entfernen
Ein Stereosong hat einen linken und einen rechten Kanal. Eine mittig gemischte Stimme ist in beiden identisch, zieht man also den einen vom anderen ab, löscht sie sich aus. Alles, was sich zwischen links und rechts unterscheidet, bleibt. Das geht schnell, weiß aber nicht, was eine Stimme ist. Es weiß nur, wo Klänge platziert sind.
- **Echo und Hall bleiben.** Sie sind meist auf jeder Seite anders, um Raum zu erzeugen.
- **Dopplungen und Backing Vocals bleiben.** Oft liegen sie absichtlich links und rechts.
- **Andere Klänge in der Mitte gehen mit.** Snare und Bass sitzen häufig mittig.
- **Eine Mono-Datei funktioniert nicht.** Beide Seiten sind gleich, nichts unterscheidet die Stimme vom Rest.
# Methode 2: mit einem Modell trennen
Ein an vielen Songs trainiertes Modell lernt, wie Stimmen, Drums und Bass klingen, und zerlegt die Aufnahme in Spuren. Es kann auch eine Stimme erkennen, die nicht in der Mitte liegt. Es braucht mehr Rechenleistung und kann trotzdem Hall in den Instrumenten lassen oder manche dumpf machen.
# Was hilft
- **Nimm eine Stereodatei.** Prüf, dass es keine Mono-Kopie ist.
- **Probier eine andere Version des Songs.** Ein anderer Mix hat vielleicht weniger Hall auf der Stimme.
- **Lass ein bisschen Stimme drin.** Ganz entfernt klingt es oft hohl. Teilweise entfernt spielt es sich häufig angenehmer dazu.
- **Sing oder spiel darüber.** Dein eigener Klang verdeckt viel von dem, was bleibt.
- **Für sauberes Karaoke such eine offizielle Instrumentalversion.** Keine Methode baut nach, was nie getrennt aufgenommen wurde.
# Was PrismPractice macht
PrismPractice verwendet die erste Methode. Die App entfernt die Mitte, lässt aber deren Bässe unter etwa 150 Hz stehen, damit Bass und Bassdrum nicht verschwinden. Du wählst, wie viel entfernt wird, und alles passiert auf deinem Handy, während der Song läuft. Der Mix oben nutzt dieselbe Formel in voller Stärke. Die Schritte findest du unter [wie man den Gesang aus einem Song entfernt](guide-remove-vocals-from-a-song.html).
? Warum klingt die Stimme weit weg und voller Hall?
Die direkte Stimme lag in der Mitte und wurde ausgelöscht. Du hörst vor allem noch ihren Hall, der auf beide Seiten verteilt ist.
? Warum sind Drums oder Bass schwächer geworden?
Sie teilen sich die Mitte mit der Stimme. In unserem Mix hat die Snare 8,8 dB verloren.
? Warum ändert sich bei meinem Song nichts?
Die Datei ist vielleicht mono, oder die Stimme liegt nicht in der Mitte. Probier eine Stereokopie des Songs.
== es
title: ¿Por qué se sigue oyendo la voz?
seo: ¿Por qué sigo oyendo la voz después de quitarla?
desc: Al quitar el centro de una canción quedan el eco y las voces de los lados. Escúchalo en una mezcla pequeña, con medidas, y mira qué ayuda.
short: La mayoría de los quitavoces rápidos anulan lo que está en el centro de la imagen estéreo. La voz principal baja, pero su eco y las voces colocadas a los lados se quedan, y los instrumentos centrados, como la caja, pueden irse con ella.
# Escúchalo en una mezcla pequeña
@outil centre
Aquí todo es nuestro y está hecho por ordenador. La melodía es un sonido sintético que hace de voz. No es un cantante, y una grabación real se portará peor. Escucha primero la melodía, para saber qué buscar en la última versión. Usa auriculares para esa última versión: en un solo altavoz los dos lados se anulan y apenas quedan los graves.
# Lo que queda, en cifras
Pasamos cada parte de esta mezcla por el mismo cálculo. Una bajada de 6 dB reduce la amplitud a la mitad.
| Sonido | Posición en la mezcla | Cambio |
| Melodía | Centro | −22,6 dB |
| Eco de la melodía | En todas partes | −5,1 dB |
| Dobles de la melodía | Extremo izquierdo y derecho | −3,2 dB |
| Bajo | Centro, grave | −4,0 dB |
| Caja | Centro | −8,8 dB |
| Guitarra | Izquierda | −5,5 dB |
La melodía casi desaparece, pero su eco pierde menos de la mitad de la amplitud. Ese fantasma es lo que oyes. Estos valores son de esta mezcla. Cada canción tiene los suyos.
# Método 1: quitar el centro
Una canción en estéreo tiene canal izquierdo y canal derecho. Una voz mezclada en el centro es idéntica en los dos, así que al restar uno del otro se anula. Todo lo que sea distinto entre izquierda y derecha se queda. Es rápido, pero no sabe lo que es una voz. Solo sabe dónde están colocados los sonidos.
- **El eco y la reverb se quedan.** Suelen ser distintos en cada lado, para dar sensación de espacio.
- **Las dobles y los coros se quedan.** Muchas veces se abren a izquierda y derecha a propósito.
- **Otros sonidos del centro también se van.** La caja y el bajo suelen estar en medio.
- **Con un archivo mono no funciona.** Los dos lados son iguales, así que nada distingue la voz del resto.
# Método 2: separar con un modelo
Un modelo entrenado con muchas canciones aprende cómo son las voces, la batería y el bajo, y divide la grabación en pistas. Puede reconocer una voz que no está en el centro. Necesita más cálculo, y aun así puede dejar eco en los instrumentos o apagar alguno.
# Qué ayuda
- **Usa un archivo estéreo.** Comprueba que no sea una copia en mono.
- **Prueba otra versión de la canción.** Otra mezcla puede tener menos eco en la voz.
- **Deja un poco de voz.** Un recorte total suele sonar hueco. Uno parcial puede ser más cómodo para tocar encima.
- **Canta o toca por encima.** Tu propio sonido tapa buena parte de lo que queda.
- **Para un karaoke limpio, busca una versión instrumental oficial.** Ningún método reconstruye lo que nunca se grabó por separado.
# Lo que hace PrismPractice
PrismPractice usa el primer método. Quita el centro pero conserva los graves del medio, por debajo de unos 150 Hz, para que el bajo y el bombo no desaparezcan. Tú eliges cuánto quitar, y todo ocurre en tu móvil mientras suena la canción. La mezcla de arriba usa la misma fórmula al máximo. Para ver los pasos, mira [cómo quitar la voz de una canción](guide-remove-vocals-from-a-song.html).
? ¿Por qué la voz suena lejana y llena de eco?
La voz directa estaba en el centro y se ha anulado. Lo que aún oyes es sobre todo su reverb, repartida por los dos lados.
? ¿Por qué la batería o el bajo han perdido fuerza?
Comparten el centro con la voz. En nuestra mezcla, la caja perdió 8,8 dB.
? ¿Por qué no cambia nada en mi canción?
Puede que el archivo sea mono o que la voz no esté en el centro. Prueba con una copia estéreo de la canción.
== it
title: Perché si sente ancora la voce?
seo: Perché sento ancora la voce dopo averla tolta?
desc: Togliendo il centro di un brano restano l’eco e le voci ai lati. Ascoltalo su un piccolo mix, con le misure, e scopri cosa aiuta.
short: La maggior parte dei rimuovi-voce rapidi cancella ciò che sta al centro dell’immagine stereo. La voce principale si abbassa, ma l’eco e le voci ai lati restano, e gli strumenti al centro, come il rullante, possono sparire con lei.
# Ascoltalo su un piccolo mix
@outil centre
Qui è tutto nostro e fatto al computer. La melodia è un suono sintetico che fa le veci di una voce. Non è un cantante, e una registrazione vera si comporterà in modo meno pulito. Ascolta prima la melodia, così sai cosa cercare nell’ultima versione. Usa le cuffie per quest’ultima versione: su un solo altoparlante i due lati si annullano e restano quasi solo i bassi.
# Cosa resta, in numeri
Abbiamo fatto passare ogni parte di questo mix nello stesso calcolo. Un calo di 6 dB dimezza l’ampiezza.
| Suono | Posizione nel mix | Variazione |
| Melodia | Centro | −22,6 dB |
| Eco della melodia | Ovunque | −5,1 dB |
| Raddoppi della melodia | Tutto a sinistra e a destra | −3,2 dB |
| Basso | Centro, grave | −4,0 dB |
| Rullante | Centro | −8,8 dB |
| Chitarra | Sinistra | −5,5 dB |
La melodia quasi sparisce, mentre l’eco perde meno di metà dell’ampiezza. È quel fantasma che senti. Questi valori valgono per questo mix. Ogni brano ha i suoi.
# Metodo 1: togliere il centro
Un brano stereo ha un canale sinistro e uno destro. Una voce mixata al centro è identica nei due, quindi sottraendo l’uno dall’altro si annulla. Tutto ciò che differisce tra sinistra e destra resta. È veloce, ma non sa cosa sia una voce. Sa solo dove sono posizionati i suoni.
- **Eco e riverbero restano.** Di solito sono diversi sui due lati, per dare spazio.
- **Raddoppi e cori restano.** Spesso sono aperti a sinistra e a destra apposta.
- **Se ne vanno anche altri suoni al centro.** Rullante e basso stanno spesso in mezzo.
- **Un file mono non funziona.** I due lati sono uguali, quindi niente distingue la voce dal resto.
# Metodo 2: separare con un modello
Un modello addestrato su molti brani impara come sono fatte voci, batteria e basso, poi divide la registrazione in tracce. Può riconoscere una voce che non sta al centro. Richiede più calcolo e può comunque lasciare eco negli strumenti o spegnerne alcuni.
# Cosa aiuta
- **Usa un file stereo.** Controlla che non sia una copia mono.
- **Prova un’altra versione del brano.** Un altro mix può avere meno eco sulla voce.
- **Lascia un po’ di voce.** Un taglio totale suona spesso vuoto. Uno parziale può essere più comodo per suonarci sopra.
- **Canta o suona sopra.** Il tuo suono copre buona parte di quello che resta.
- **Per un karaoke pulito, cerca una versione strumentale ufficiale.** Nessun metodo ricostruisce ciò che non è mai stato registrato a parte.
# Cosa fa PrismPractice
PrismPractice usa il primo metodo. Toglie il centro ma ne conserva i bassi, sotto i 150 Hz circa, così basso e cassa non spariscono. Scegli tu quanto togliere, e tutto avviene sul telefono mentre il brano suona. Il mix qui sopra usa la stessa formula al massimo. Per i passaggi, leggi [come togliere la voce da una canzone](guide-remove-vocals-from-a-song.html).
? Perché la voce sembra lontana e piena di eco?
La voce diretta era al centro ed è stata cancellata. Senti ancora soprattutto il suo riverbero, distribuito sui due lati.
? Perché la batteria o il basso si sono indeboliti?
Dividono il centro con la voce. Nel nostro mix il rullante ha perso 8,8 dB.
? Perché sul mio brano non cambia niente?
Il file può essere mono, o la voce non è al centro. Prova con una copia stereo del brano.
== nl
title: Waarom hoor ik de zang nog?
seo: Waarom hoor ik de zang nog na het verwijderen?
desc: Haal je het midden van een nummer weg, dan blijven galm en zijstemmen over. Hoor het op een kleine mix, met metingen, en zie wat helpt.
short: De meeste snelle vocal removers heffen op wat in het midden van het stereobeeld zit. De leadzang wordt zachter, maar de galm en stemmen aan de zijkanten blijven, en instrumenten in het midden, zoals de snare, kunnen meeverdwijnen.
# Hoor het op een kleine mix
@outil centre
Alles hier is van ons en met de computer gemaakt. De melodie is een synthetische klank die voor een stem staat. Het is geen zanger, en een echte opname gedraagt zich minder netjes. Speel eerst de melodie, dan weet je waar je in de laatste versie op moet letten. Gebruik voor die laatste versie een koptelefoon: op één speaker heffen de twee kanten elkaar op en blijft er vooral laag over.
# Wat overblijft, in cijfers
We haalden elk deel van deze mix door dezelfde berekening. Een daling van 6 dB halveert de amplitude.
| Klank | Plek in de mix | Verandering |
| Melodie | Midden | −22,6 dB |
| Echo van de melodie | Overal | −5,1 dB |
| Dubbelingen van de melodie | Helemaal links en rechts | −3,2 dB |
| Bas | Midden, laag | −4,0 dB |
| Snaredrum | Midden | −8,8 dB |
| Gitaar | Links | −5,5 dB |
De melodie verdwijnt bijna, terwijl de echo minder dan de helft van zijn amplitude verliest. Dat spook hoor je. Deze waarden horen bij deze mix. Elk nummer heeft zijn eigen.
# Methode 1: het midden weghalen
Een stereonummer heeft een linker- en een rechterkanaal. Een stem in het midden van de mix is in beide gelijk, dus trek je het ene van het andere af, dan valt die weg. Alles wat links en rechts verschilt, blijft. Het is snel, maar het weet niet wat een stem is. Het weet alleen waar klanken staan.
- **Echo en galm blijven.** Die zijn links en rechts meestal verschillend, voor ruimte.
- **Dubbelingen en achtergrondzang blijven.** Ze staan vaak met opzet links en rechts.
- **Andere klanken in het midden gaan mee.** Snare en bas zitten vaak centraal.
- **Een monobestand werkt niet.** Beide kanten zijn gelijk, dus niets onderscheidt de stem van de rest.
# Methode 2: scheiden met een model
Een model dat op veel nummers is getraind, leert hoe zang, drums en bas klinken en splitst de opname in sporen. Het kan ook een stem herkennen die niet in het midden zit. Het vraagt meer rekenkracht en kan nog steeds galm in de instrumenten laten of sommige dof maken.
# Wat helpt
- **Gebruik een stereobestand.** Controleer dat het geen monokopie is.
- **Probeer een andere versie van het nummer.** Een andere mix heeft misschien minder galm op de stem.
- **Laat een beetje zang staan.** Alles weghalen klinkt vaak hol. Gedeeltelijk kan prettiger zijn om mee te spelen.
- **Zing of speel eroverheen.** Je eigen geluid dekt veel af van wat overblijft.
- **Zoek voor nette karaoke een officiële instrumentale versie.** Geen methode bouwt na wat nooit apart is opgenomen.
# Wat PrismPractice doet
PrismPractice gebruikt de eerste methode. De app haalt het midden weg maar houdt daar het laag, onder ongeveer 150 Hz, zodat bas en kickdrum niet verdwijnen. Jij kiest hoeveel je weghaalt, en alles gebeurt op je telefoon terwijl het nummer speelt. De mix hierboven gebruikt dezelfde formule op volle sterkte. De stappen staan in [hoe je de zang uit een nummer haalt](guide-remove-vocals-from-a-song.html).
? Waarom klinkt de stem ver weg en vol galm?
De directe stem zat in het midden en is weggevallen. Je hoort vooral nog de galm, die over beide kanten verdeeld is.
? Waarom zijn de drums of de bas zwakker geworden?
Ze delen het midden met de stem. In onze mix verloor de snare 8,8 dB.
? Waarom verandert er niets aan mijn nummer?
Het bestand is misschien mono, of de stem zit niet in het midden. Probeer een stereokopie van het nummer.
== pt
title: Por que ainda dá para ouvir a voz?
seo: Por que ainda ouço a voz depois de removê-la?
desc: Remover o centro da música deixa o eco e as vozes dos lados. Ouça em uma mixagem pequena, com medições, e veja o que ajuda.
short: A maioria dos removedores de voz rápidos cancela o que está no centro da imagem estéreo. A voz principal baixa, mas o eco dela e as vozes colocadas nos lados ficam, e instrumentos do centro, como a caixa, podem ir junto.
# Ouça em uma mixagem pequena
@outil centre
Tudo aqui é nosso e feito no computador. A melodia é um som sintético que faz o papel de voz. Não é um cantor, e uma gravação real vai se comportar com menos limpeza. Toque primeiro a melodia, para saber o que procurar na última versão. Use fones para essa última versão: em um único alto-falante os dois lados se cancelam e sobram quase só os graves.
# O que sobra, em números
Passamos cada parte desta mixagem pelo mesmo cálculo. Uma queda de 6 dB corta a amplitude pela metade.
| Som | Lugar na mixagem | Mudança |
| Melodia | Centro | −22,6 dB |
| Eco da melodia | Em todo lugar | −5,1 dB |
| Dobras da melodia | Bem à esquerda e à direita | −3,2 dB |
| Baixo | Centro, grave | −4,0 dB |
| Caixa | Centro | −8,8 dB |
| Violão | Esquerda | −5,5 dB |
A melodia quase some, mas o eco dela perde menos da metade da amplitude. É esse fantasma que você ouve. Esses valores são desta mixagem. Cada música tem os seus.
# Método 1: remover o centro
Uma música estéreo tem um canal esquerdo e um direito. Uma voz mixada no meio é idêntica nos dois, então subtrair um do outro a cancela. Tudo o que for diferente entre esquerda e direita fica. É rápido, mas não sabe o que é uma voz. Só sabe onde os sons estão posicionados.
- **Eco e reverb ficam.** Em geral são diferentes de cada lado, para dar sensação de espaço.
- **Dobras e backing vocals ficam.** Muitas vezes são abertos para os lados de propósito.
- **Outros sons do centro também somem.** A caixa e o baixo costumam estar no meio.
- **Arquivo mono não funciona.** Os dois lados são iguais, então nada separa a voz do resto.
# Método 2: separar com um modelo
Um modelo treinado com muitas músicas aprende como são vozes, bateria e baixo, e divide a gravação em faixas. Ele consegue reconhecer uma voz que não está no centro. Exige mais processamento e ainda pode deixar eco nos instrumentos ou abafar alguns.
# O que ajuda
- **Use um arquivo estéreo.** Confira se não é uma cópia mono.
- **Tente outra versão da música.** Outra mixagem pode ter menos eco na voz.
- **Deixe um pouco da voz.** Um corte total costuma soar oco. Um corte parcial pode ser mais fácil para tocar junto.
- **Cante ou toque por cima.** Seu próprio som cobre boa parte do que sobra.
- **Para um karaokê limpo, procure uma versão instrumental oficial.** Nenhum método reconstrói o que nunca foi gravado separado.
# O que o PrismPractice faz
O PrismPractice usa o primeiro método. Ele remove o centro, mas mantém os graves do meio, abaixo de cerca de 150 Hz, para o baixo e o bumbo não sumirem. Você escolhe quanto remover, e tudo acontece no seu celular enquanto a música toca. A mixagem acima usa a mesma fórmula no máximo. Para o passo a passo, veja [como tirar a voz de uma música](guide-remove-vocals-from-a-song.html).
? Por que a voz parece distante e cheia de eco?
A voz direta estava no centro e foi cancelada. O que você ainda ouve é principalmente o reverb dela, espalhado pelos dois lados.
? Por que a bateria ou o baixo ficaram mais fracos?
Eles dividem o centro com a voz. Na nossa mixagem, a caixa perdeu 8,8 dB.
? Por que nada muda na minha música?
O arquivo pode ser mono, ou a voz pode não estar no centro. Tente uma cópia estéreo da música.
