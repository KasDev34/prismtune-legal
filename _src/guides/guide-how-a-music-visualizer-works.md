app: prismtune
related: guide-offline-music-visualizer guide-set-a-music-equalizer guide-mp3-or-flac-blind-test guide-play-mp3-flac-from-iphone-files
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
== id
title: Bagaimana visualizer musik bereaksi terhadap suara?
seo: Cara kerja visualizer musik: coba langsung
desc: Bass, mid, treble, dan attack: putar empat suara, lihat batangnya mengukur secara langsung, lalu bagaimana angka itu menjadi gerakan.
short: Visualizer mengukur suara berkali-kali per detik: seberapa besar energi di nada rendah, tengah, dan tinggi, serta kapan pukulan baru dimulai. Tiap angka lalu menggerakkan sesuatu yang Anda lihat, misalnya tinggi, warna, atau ledakan.
# Coba langsung
@outil analyse
Batang-batang itu bukan animasi rekaman. Browser Anda membuat suaranya, dan halaman ini mengukurnya saat diputar. Empat pukulan mengisi beberapa zona sekaligus dan membuat cakram membesar. Tiga suara panjang naik perlahan, jadi seharusnya tidak ada attack yang terhitung.
Suara rendah sulit terdengar di speaker ponsel, tetapi batangnya tetap menunjukkannya: halaman ini mengukur sinyal sebelum sampai ke speaker.
# Langkah 1: potong suara menjadi zona
Perhitungan bernama transformasi Fourier mengambil irisan suara yang sangat pendek dan menunjukkan berapa banyak tiap frekuensi di dalamnya. Frekuensi lalu dikelompokkan. Di halaman ini, nada rendah berhenti di 250 Hz, nada tengah sampai 4.000 Hz, dan nada tinggi di atasnya. Tiap visualizer memilih batasnya sendiri.
| Zona di halaman ini | Yang sering ada di sana |
| Rendah, di bawah 250 Hz | Kick drum, bas |
| Tengah, 250 sampai 4.000 Hz | Vokal, gitar, piano |
| Tinggi, di atas 4.000 Hz | Simbal, napas, gesekan tajam senar |
Satu alat musik jarang hanya di satu zona. Nada bas juga punya harmonik di nada tengah, dan snare menjangkau nada tinggi.
# Langkah 2: temukan attack
Level memberi tahu seberapa keras. Attack memberi tahu bahwa sesuatu baru saja dimulai. Program membandingkan suara dengan sesaat sebelumnya: lonjakan mendadak dihitung sebagai pukulan. Itu sebabnya nada panjang yang keras bisa mengisi batang tanpa memicu apa pun.
# Langkah 3: tenangkan angkanya
Hasil ukur mentah melompat-lompat. Kalau ditampilkan apa adanya, tampilannya berkedip. Jadi batang naik cepat dan turun pelan, seperti di halaman ini. Visualizer yang baik juga menyesuaikan diri dengan lagu yang pelan, supaya tetap bergerak.
# Langkah 4: ubah angka menjadi gerakan
Di sinilah seniman mengambil alih. Empat ukuran yang sama bisa menaikkan kolom, membelokkan cahaya, atau memecahkan kaca. Di PrismTune, Steel Sea mengangkat ribuan kolom baja menjadi ombak, dan di Prism Shard sebuah gelas kristal pecah saat refrein. Lihat semuanya di [galeri visualizer](visualizers.html).
# Yang diukur PrismTune
PrismTune mengikuti 48 pita frekuensi, dari sekitar 43 Hz sampai 16.500 Hz, hingga sekitar 60 kali per detik. Attack kick, snare, dan hi-hat dicari secara terpisah. Analisisnya berjalan di ponsel, di iPhone dan Android. Untuk memakainya dengan file Anda sendiri, lihat [cara memutar musik offline dengan visualizer](guide-offline-music-visualizer.html).
? Apakah visualizer mengenali alat musiknya?
Bukan berdasarkan nama. Ia melihat energi pada frekuensi tertentu dan awal yang mendadak. Pukulan rendah tampak seperti kick drum, entah memang kick atau bukan.
? Kenapa gambarnya kadang mendahului musik?
Headphone Bluetooth menerima suara dengan jeda, sedangkan gambar langsung tampil. Sebagian pemutar bisa menunda gambar agar pas.
? Kenapa lagu yang pelan tetap menggerakkan batang?
Banyak visualizer menaikkan kepekaannya saat musiknya lembut. Gerakannya jadi mengikuti kontras lagu itu sendiri, bukan pengaturan volume Anda.
== ja
title: 音楽ビジュアライザーはどうやって音に反応するの？
seo: ミュージックビジュアライザーの仕組みを体験
desc: 低音・中音・高音とアタック。4つの音を鳴らしてバーがリアルタイムで測る様子を見ながら、数値が動きに変わる仕組みを解説します。
short: ビジュアライザーは1秒間に何度も音を測っています。低音・中音・高音それぞれのエネルギーと、新しい打音が始まった瞬間です。その数値が、高さ、色、はじける演出など、画面の何かを動かします。
# その場で試す
@outil analyse
このバーは録画したアニメーションではありません。ブラウザが音を作り、ページが再生しながら測っています。4回の打音はいくつもの帯域を一度に満たし、円盤を大きくします。ほかの3つの持続音はゆっくり立ち上がるので、アタックとは数えられないはずです。
低い音はスマホのスピーカーでは聞き取りにくいですが、バーには表示されます。スピーカーに届く前の信号を測っているからです。
# ステップ1：音を帯域に分ける
フーリエ変換という計算で、ごく短い時間の音を切り取り、どの周波数がどれだけ含まれるかを調べます。次に周波数をまとめます。このページでは、低音は250 Hzまで、中音は4,000 Hzまで、その上が高音です。区切り方はビジュアライザーごとに違います。
| このページの帯域 | よく含まれる音 |
| 低音、250 Hz未満 | キック、ベース |
| 中音、250～4,000 Hz | 声、ギター、ピアノ |
| 高音、4,000 Hz超 | シンバル、息づかい、弦のアタックの鋭さ |
楽器が1つの帯域だけに収まることはまれです。ベースの音には中音域の倍音があり、スネアは高音域まで届きます。
# ステップ2：アタックを見つける
レベルは音の大きさを、アタックは何かが今始まったことを示します。プログラムは一瞬前の音と比べ、急に跳ね上がれば打音と数えます。だから大きな持続音は、バーをいっぱいにしても何も発動させないことがあります。
# ステップ3：数値をなめらかにする
生の測定値は激しく上下し、そのまま表示するとちらつきます。そこでこのページのように、バーは速く上がってゆっくり下がります。よいビジュアライザーは静かな曲にも合わせて調整し、きちんと動かします。
# ステップ4：数値を動きに変える
ここからは作り手の出番です。同じ4つの測定値で、柱を立てることも、光を曲げることも、ガラスを割ることもできます。PrismTuneのSteel Seaは何千本もの鋼の柱を波にし、Prism Shardはサビでクリスタルグラスが砕けます。すべて[ビジュアライザー一覧](visualizers.html)で見られます。
# PrismTuneが測るもの
PrismTuneは約43 Hzから16,500 Hzまでの48の帯域を、1秒に最大約60回追いかけます。キック、スネア、ハイハットのアタックは別々に検出します。解析はiPhoneでもAndroidでもスマホ上で行います。自分のファイルで使うには、[オフラインで音楽をビジュアライザー付きで再生する方法](guide-offline-music-visualizer.html)をご覧ください。
? ビジュアライザーは楽器を聞き分けますか？
楽器名は分かりません。ある周波数のエネルギーと急な立ち上がりを見ています。低い打音は、本当はそうでなくてもキックのように扱われます。
? 映像が音楽より先に動くことがあるのはなぜですか？
Bluetoothヘッドホンには音が遅れて届きますが、映像はすぐ表示されます。映像を遅らせて合わせられるプレーヤーもあります。
? 静かな曲でもバーが動くのはなぜですか？
多くのビジュアライザーは音が小さいと感度を上げます。そのため動きは音量設定ではなく、曲そのものの強弱に従います。
== ko
title: 뮤직 비주얼라이저는 어떻게 소리에 반응할까요?
seo: 뮤직 비주얼라이저 원리: 직접 체험하기
desc: 저음, 중음, 고음, 어택. 네 가지 소리를 재생해 막대가 실시간으로 측정하는 걸 보고, 그 숫자가 움직임이 되는 과정을 알아보세요.
short: 비주얼라이저는 소리를 초당 여러 번 측정해요. 저음, 중음, 고음에 에너지가 얼마나 있는지, 새 타격이 언제 시작되는지를요. 그 숫자들이 높이, 색, 터지는 효과 같은 화면 속 무언가를 움직여요.
# 실시간으로 해 보기
@outil analyse
막대는 녹화한 애니메이션이 아니에요. 브라우저가 소리를 만들고, 페이지가 재생하면서 측정해요. 네 번의 타격은 여러 대역을 한꺼번에 채우고 원판을 키워요. 나머지 세 지속음은 천천히 올라오기 때문에 어택으로 세지 않아야 해요.
낮은 소리는 휴대폰 스피커로 잘 안 들리지만 막대에는 보여요. 신호가 스피커에 닿기 전에 측정하기 때문이에요.
# 1단계: 소리를 대역으로 나누기
푸리에 변환이라는 계산은 아주 짧은 소리 조각에 어떤 주파수가 얼마나 들었는지 알려 줘요. 그다음 주파수를 묶어요. 이 페이지에서 저음은 250 Hz까지, 중음은 4,000 Hz까지, 그 위는 고음이에요. 경계는 비주얼라이저마다 달라요.
| 이 페이지의 대역 | 주로 들어 있는 소리 |
| 저음, 250 Hz 미만 | 킥 드럼, 베이스 |
| 중음, 250~4,000 Hz | 목소리, 기타, 피아노 |
| 고음, 4,000 Hz 초과 | 심벌, 숨소리, 현이 긁히는 날카로움 |
악기가 한 대역에만 머무는 일은 드물어요. 베이스 음은 중음대에 배음이 있고, 스네어는 고음까지 닿아요.
# 2단계: 어택 찾아내기
레벨은 얼마나 큰지를, 어택은 무언가 막 시작됐다는 걸 알려 줘요. 프로그램은 방금 전 소리와 비교해서 갑자기 튀어 오르면 타격으로 세요. 그래서 큰 지속음은 막대를 가득 채워도 아무것도 터뜨리지 않을 수 있어요.
# 3단계: 숫자 진정시키기
측정값 그대로는 마구 튀어서 화면이 깜빡여요. 그래서 이 페이지처럼 막대는 빨리 올라가고 천천히 내려와요. 좋은 비주얼라이저는 조용한 곡에도 맞춰 줘서 잘 움직여요.
# 4단계: 숫자를 움직임으로
여기부터는 만드는 사람의 몫이에요. 같은 네 가지 측정값으로 기둥을 세우고, 빛을 휘고, 유리를 깰 수 있어요. PrismTune에서 Steel Sea는 수천 개의 강철 기둥으로 파도를 만들고, Prism Shard에서는 후렴에 크리스털 잔이 산산조각 나요. [비주얼라이저 갤러리](visualizers.html)에서 모두 볼 수 있어요.
# PrismTune이 측정하는 것
PrismTune은 약 43 Hz부터 16,500 Hz까지 48개 대역을 초당 최대 약 60번 따라가요. 킥, 스네어, 하이햇의 어택은 따로 찾아요. 분석은 iPhone과 Android 모두 휴대폰에서 이뤄져요. 내 파일로 쓰는 방법은 [비주얼라이저와 함께 오프라인으로 음악 재생하기](guide-offline-music-visualizer.html)를 참고하세요.
? 비주얼라이저는 악기를 알아보나요?
이름으로 알아보지는 않아요. 특정 주파수의 에너지와 갑작스러운 시작을 볼 뿐이에요. 낮은 타격은 실제가 아니어도 킥 드럼처럼 보여요.
? 화면이 음악보다 앞설 때가 있는 이유는 뭔가요?
블루투스 헤드폰은 소리를 늦게 받는데 화면은 바로 표시돼요. 화면을 늦춰 맞출 수 있는 플레이어도 있어요.
? 조용한 노래에도 막대가 움직이는 이유는 뭔가요?
많은 비주얼라이저는 음악이 작으면 감도를 높여요. 그래서 움직임은 볼륨 설정보다 곡 자체의 강약을 따라가요.
== zh
title: 音乐可视化效果是怎么跟着声音动的？
seo: 音乐可视化原理：频谱怎么跟着节奏跳动
desc: 低频、中频、高频和起音：播放四种声音，看柱条实时测量，再看画面怎样把这些数字变成动作。
short: 可视化程序每秒对声音测量很多次：低频、中频、高频各有多少能量，以及什么时候出现了新的一击。每个数字再去驱动画面里的某样东西，比如高度、颜色或爆发效果。
# 实时试一试
@outil analyse
这些柱条不是录好的动画。声音由你的浏览器生成，页面在播放时实时测量。四连击会同时填满几个频段，并让圆盘变大。另外三个长音是慢慢升起的，所以不应该被算作起音。
低音在手机扬声器上很难听见，但柱条照样能显示：页面是在信号送到扬声器之前测量的。
# 第一步：把声音分成几个频段
一种叫傅里叶变换的计算，取声音的极短一小段，算出里面每个频率各有多少。然后把频率分组。本页的低频到 250 Hz 为止，中频到 4,000 Hz，再往上是高频。每个可视化程序的分界由它自己决定。
| 本页的频段 | 里面通常有什么 |
| 低频，250 Hz 以下 | 底鼓、贝斯 |
| 中频，250 到 4,000 Hz | 人声、吉他、钢琴 |
| 高频，4,000 Hz 以上 | 镲片、气息声、琴弦的擦拨声 |
一件乐器很少只待在一个频段。贝斯的一个音在中频也有泛音，军鼓能一直延伸到高频。
# 第二步：捕捉起音
电平告诉你声音有多响，起音告诉你有东西刚刚开始。程序把当前的声音和前一瞬间比较：突然的跳升就算一击。所以一个很响的长音可以把柱条填满，却什么都不触发。
# 第三步：让数字平稳下来
原始测量值跳来跳去，直接显示会一直闪。所以柱条上升快、下落慢，本页就是这样。好的可视化程序还会适应小声的歌曲，让它们也动起来。
# 第四步：把数字变成动作
这一步就轮到设计者发挥了。同样四个测量值，可以让柱子升起、让光线弯曲，或让玻璃碎裂。在 PrismTune 里，Steel Sea 把成千上万根钢柱掀成波浪，Prism Shard 里的水晶杯会在副歌时碎开。全部效果见[可视化画廊](visualizers.html)。
# PrismTune 测量什么
PrismTune 跟踪约 43 Hz 到 16,500 Hz 的 48 个频带，每秒最多约 60 次。底鼓、军鼓和踩镲的起音分别检测。分析在手机上完成，iPhone 和 Android 都一样。想用自己的文件体验，见[怎么离线播放音乐并看可视化效果](guide-offline-music-visualizer.html)。
? 可视化程序认得出乐器吗？
认不出名字。它看到的是某些频率上的能量和突然的起始。低频的一击看起来像底鼓，不管它到底是不是。
? 为什么画面有时比音乐快？
蓝牙耳机收到声音有延迟，画面却立即显示。有些播放器可以让画面延后来对齐。
? 为什么小声的歌柱条也动？
很多可视化程序在音乐轻的时候会提高灵敏度。这样动作跟随的是歌曲自身的强弱对比，而不是你设的音量。
== ar
title: كيف تتفاعل المرئيات الموسيقية مع الصوت؟
seo: كيف يعمل مُصوِّر الصوت Visualizer: جرّبه مباشرة
desc: المنخفضة والمتوسطة والعالية وبدايات الضربات: شغّل أربعة أصوات وشاهد الأعمدة تقيسها مباشرة، ثم كيف تتحول الأرقام إلى حركة.
short: يقيس مُصوِّر الصوت (Visualizer) الصوت مرات كثيرة في الثانية: مقدار الطاقة في الترددات المنخفضة والمتوسطة والعالية، ومتى تبدأ ضربة جديدة. ثم يحرّك كل رقم من هذه شيئًا تراه، كارتفاع أو لون أو انفجار.
# جرّبه مباشرة
@outil analyse
الأعمدة ليست رسومًا متحركة مسجّلة. متصفحك يصنع الصوت، والصفحة تقيسه أثناء تشغيله. الضربات الأربع تملأ عدة مناطق معًا وتكبّر القرص. أما الأصوات الثلاثة الممدودة فترتفع ببطء، فلا ينبغي أن تُحتسب أيّ ضربة.
الصوت المنخفض يصعب سماعه من مكبّر الهاتف، لكن الأعمدة تعرضه مع ذلك: فالصفحة تقيس الإشارة قبل وصولها إلى المكبّر.
# الخطوة 1: تقسيم الصوت إلى مناطق
حساب يُسمّى تحويل فورييه يأخذ شريحة قصيرة جدًا من الصوت ويبيّن مقدار كل تردد فيها. ثم تُجمَّع الترددات. في هذه الصفحة تنتهي المنخفضة عند ⁦250 Hz⁩، وتمتد المتوسطة حتى ⁦4000 Hz⁩، وتبدأ العالية فوق ذلك. ويختار كل مُصوِّر حدوده.
| المنطقة في هذه الصفحة | ما تجده فيها غالبًا |
| المنخفضة، تحت ⁦250 Hz⁩ | طبل الكيك، الباص |
| المتوسطة، من 250 إلى ⁦4000 Hz⁩ | الأصوات البشرية، الغيتار، البيانو |
| العالية، فوق ⁦4000 Hz⁩ | الصنوج، النَّفَس، لسعة الوتر |
نادرًا ما تبقى الآلة في منطقة واحدة. فلنغمة الباص توافقيات في المتوسطة أيضًا، والسنير يبلغ العالية.
# الخطوة 2: رصد بدايات الضربات
المستوى يخبرك بمدى ارتفاع الصوت. وبداية الضربة تخبرك أن شيئًا بدأ للتو. يقارن البرنامج الصوت بما كان عليه قبل لحظة: القفزة المفاجئة تُحتسب ضربة. لهذا قد تملأ نغمة ممدودة عالية الأعمدة دون أن تُطلق شيئًا.
# الخطوة 3: تهدئة الأرقام
القياسات الخام تتقافز. ولو عُرضت كما هي لارتعشت. لذلك ترتفع الأعمدة بسرعة وتهبط ببطء، كما في هذه الصفحة. والمُصوِّر الجيد يتكيّف أيضًا مع الأغاني الهادئة كي تتحرك هي كذلك.
# الخطوة 4: تحويل الأرقام إلى حركة
هنا يأتي دور الفنان. القياسات الأربعة نفسها يمكنها أن ترفع أعمدة أو تثني الضوء أو تحطّم الزجاج. في PrismTune يرفع مشهد Steel Sea آلاف الأعمدة الفولاذية على شكل أمواج، وفي Prism Shard تتحطّم كأس كريستال عند اللازمة. شاهدها كلها في [معرض المرئيات](visualizers.html).
# ما يقيسه PrismTune
يتابع PrismTune ‏48 نطاقًا، من نحو ⁦43 Hz⁩ إلى ⁦16500 Hz⁩، حتى نحو 60 مرة في الثانية. ويرصد ضربات الكيك والسنير والهاي هات كلًّا على حدة. يجري التحليل على هاتفك، على iPhone وAndroid. لاستعماله مع ملفاتك راجع [كيف تشغّل موسيقاك دون اتصال مع المرئيات](guide-offline-music-visualizer.html).
? هل يتعرّف مُصوِّر الصوت على الآلات؟
ليس بأسمائها. يرى طاقة عند ترددات معينة وبدايات مفاجئة. الضربة المنخفضة تبدو ككيك، سواء كانت كذلك أم لا.
? لماذا تسبق الصورة الموسيقى أحيانًا؟
سمّاعات Bluetooth تتلقى الصوت متأخرًا، بينما تظهر الصورة فورًا. بعض المشغّلات تتيح تأخير الصورة لتتطابقا.
? لماذا تتحرك الأعمدة مع الأغاني الهادئة أيضًا؟
كثير من المُصوِّرات ترفع حساسيتها حين تكون الموسيقى خافتة. فتتبع الحركة تباينات الأغنية نفسها لا إعداد مستوى الصوت لديك.
== pl
title: Jak wizualizator muzyki reaguje na dźwięk?
seo: Jak działa wizualizator muzyki: sprawdź na żywo
desc: Bas, średnica, góra i ataki: włącz cztery dźwięki i patrz, jak słupki mierzą je na żywo, a potem jak scena zamienia liczby w ruch.
short: Wizualizator mierzy dźwięk wiele razy na sekundę: ile energii jest w niskich, średnich i wysokich tonach i kiedy zaczyna się nowe uderzenie. Każda z tych liczb steruje czymś, co widzisz: wysokością, kolorem albo rozbłyskiem.
# Sprawdź na żywo
@outil analyse
Słupki nie są nagraną animacją. Dźwięk tworzy Twoja przeglądarka, a strona mierzy go podczas odtwarzania. Cztery uderzenia wypełniają kilka stref naraz i powiększają krążek. Trzy trzymane dźwięki narastają powoli, więc nie powinny liczyć się jako ataki.
Niski dźwięk słabo słychać z głośnika telefonu, ale słupki i tak go pokazują: strona mierzy sygnał, zanim dotrze do głośnika.
# Krok 1: podział dźwięku na strefy
Obliczenie zwane transformatą Fouriera bierze bardzo krótki wycinek dźwięku i mówi, ile jest w nim każdej częstotliwości. Potem częstotliwości się grupuje. Na tej stronie bas kończy się na 250 Hz, średnica sięga 4000 Hz, a góra zaczyna się powyżej. Każdy wizualizator wybiera własne granice.
| Strefa na tej stronie | Co zwykle tam jest |
| Bas, poniżej 250 Hz | Stopa, bas |
| Średnica, 250–4000 Hz | Głosy, gitara, fortepian |
| Góra, powyżej 4000 Hz | Talerze, oddech, ostrość struny |
Instrument rzadko mieści się w jednej strefie. Dźwięk basu ma też alikwoty w średnicy, a werbel sięga góry.
# Krok 2: wykrywanie ataków
Poziom mówi, jak jest głośno. Atak mówi, że coś się właśnie zaczęło. Program porównuje dźwięk z tym sprzed chwili: nagły skok liczy się jako uderzenie. Dlatego głośny trzymany dźwięk może wypełnić słupki i niczego nie wywołać.
# Krok 3: uspokojenie liczb
Surowe pomiary skaczą. Pokazane wprost, migotałyby. Dlatego słupki rosną szybko i opadają wolno, jak na tej stronie. Dobry wizualizator dostosowuje się też do cichych piosenek, żeby one również się ruszały.
# Krok 4: zamiana liczb w ruch
Tu do pracy siada artysta. Te same cztery pomiary mogą podnosić kolumny, wyginać światło albo rozbijać szkło. W PrismTune scena Steel Sea podnosi falami tysiące stalowych kolumn, a w Prism Shard na refrenie rozpryskuje się kryształowy kieliszek. Wszystkie zobaczysz w [galerii wizualizatorów](visualizers.html).
# Co mierzy PrismTune
PrismTune śledzi 48 pasm, od około 43 Hz do 16 500 Hz, do mniej więcej 60 razy na sekundę. Ataki stopy, werbla i hi-hatu wykrywa osobno. Analiza działa w telefonie, na iPhonie i Androidzie. Jak użyć jej z własnymi plikami, opisuje poradnik [jak słuchać muzyki offline z wizualizatorem](guide-offline-music-visualizer.html).
? Czy wizualizator rozpoznaje instrumenty?
Nie po nazwie. Widzi energię na określonych częstotliwościach i nagłe początki. Niskie uderzenie wygląda jak stopa, nawet jeśli nią nie jest.
? Dlaczego obraz czasem wyprzedza muzykę?
Słuchawki Bluetooth dostają dźwięk z opóźnieniem, a obraz pojawia się od razu. Niektóre odtwarzacze pozwalają opóźnić obraz, by się zgadzał.
? Dlaczego ciche piosenki też ruszają słupkami?
Wiele wizualizatorów zwiększa czułość, gdy muzyka jest cicha. Ruch podąża wtedy za kontrastami samej piosenki, a nie za ustawieniem głośności.
== ru
title: Как визуализатор музыки реагирует на звук?
seo: Как работает визуализатор музыки: попробуйте вживую
desc: Низы, середина, верха и атаки: включите четыре звука и смотрите, как полосы измеряют их вживую и как сцена превращает числа в движение.
short: Визуализатор измеряет звук много раз в секунду: сколько энергии в низких, средних и высоких частотах и когда начинается новый удар. Каждое из этих чисел управляет чем-то видимым — высотой, цветом или вспышкой.
# Попробуйте вживую
@outil analyse
Полосы — не записанная анимация. Звук создаёт ваш браузер, а страница измеряет его во время воспроизведения. Четыре удара заполняют сразу несколько зон и заставляют диск расти. Три тянущихся звука нарастают медленно, поэтому атаки не засчитываются.
Низкий звук плохо слышен через динамик телефона, но полосы всё равно его показывают: страница измеряет сигнал до того, как он попадёт в динамик.
# Шаг 1: разделить звук на зоны
Вычисление под названием «преобразование Фурье» берёт очень короткий отрезок звука и определяет, сколько в нём каждой частоты. Затем частоты объединяют в группы. На этой странице низы заканчиваются на 250 Гц, середина идёт до 4000 Гц, выше начинаются верха. Каждый визуализатор выбирает свои границы.
| Зона на этой странице | Что там обычно находится |
| Низы, до 250 Гц | Бочка, бас |
| Середина, 250–4000 Гц | Голоса, гитара, фортепиано |
| Верха, выше 4000 Гц | Тарелки, дыхание, яркость струны |
Инструмент редко остаётся в одной зоне. У басовой ноты есть обертоны в середине, а малый барабан достаёт до верхов.
# Шаг 2: найти атаки
Уровень говорит, насколько громко. Атака говорит, что что-то только что началось. Программа сравнивает звук с тем, каким он был мгновение назад: резкий скачок считается ударом. Поэтому громкая тянущаяся нота может заполнить полосы и ничего не запустить.
# Шаг 3: успокоить числа
Сырые измерения скачут. Показанные как есть, они бы мерцали. Поэтому полосы растут быстро, а падают медленно, как на этой странице. Хороший визуализатор ещё подстраивается под тихие песни, чтобы и они двигались.
# Шаг 4: превратить числа в движение
Здесь за дело берётся художник. Те же четыре измерения могут поднимать столбы, изгибать свет или разбивать стекло. В PrismTune сцена Steel Sea поднимает волнами тысячи стальных колонн, а в Prism Shard на припеве разлетается хрустальный бокал. Все сцены — в [галерее визуализаторов](visualizers.html).
# Что измеряет PrismTune
PrismTune отслеживает 48 полос, примерно от 43 Гц до 16 500 Гц, до 60 раз в секунду. Атаки бочки, малого барабана и хай-хэта он ищет отдельно. Анализ выполняется на телефоне, на iPhone и Android. Как использовать его со своими файлами — в статье [как слушать музыку офлайн с визуализатором](guide-offline-music-visualizer.html).
? Распознаёт ли визуализатор инструменты?
Не по названиям. Он видит энергию на определённых частотах и резкие начала. Низкий удар выглядит как бочка, даже если это не она.
? Почему картинка иногда опережает музыку?
Bluetooth-наушники получают звук с задержкой, а картинка показывается сразу. Некоторые плееры позволяют задержать изображение, чтобы они совпали.
? Почему полосы двигаются и на тихих песнях?
Многие визуализаторы повышают чувствительность, когда музыка тихая. Тогда движение следует контрастам самой песни, а не вашей настройке громкости.
== tr
title: Müzik görselleştirici sese nasıl tepki verir?
seo: Müzik görselleştirici nasıl çalışır? Canlı deneyin
desc: Baslar, ortalar, tizler ve ataklar: dört sesi çalın, çubukların onları canlı ölçmesini izleyin ve sayıların nasıl harekete dönüştüğünü görün.
short: Görselleştirici sesi saniyede birçok kez ölçer: baslarda, ortalarda ve tizlerde ne kadar enerji olduğunu ve yeni bir vuruşun ne zaman başladığını. Bu sayıların her biri gördüğünüz bir şeyi yönetir: bir yükseklik, bir renk ya da bir patlama.
# Canlı deneyin
@outil analyse
Çubuklar kayıtlı bir animasyon değildir. Sesi tarayıcınız üretir, sayfa da çalarken ölçer. Dört vuruş aynı anda birkaç bölgeyi doldurur ve diski büyütür. Üç uzun ses yavaş yükselir, bu yüzden atak sayılmaz.
Pes ses telefon hoparlöründen zor duyulur ama çubuklar yine de gösterir: sayfa sinyali hoparlöre ulaşmadan ölçer.
# 1. adım: sesi bölgelere ayırmak
Fourier dönüşümü denen bir hesap, sesten çok kısa bir dilim alır ve içinde her frekanstan ne kadar olduğunu söyler. Sonra frekanslar gruplanır. Bu sayfada baslar 250 Hz'de biter, ortalar 4.000 Hz'e kadar çıkar, tizler bunun üstünde başlar. Her görselleştirici kendi sınırlarını seçer.
| Bu sayfadaki bölge | Orada sıkça bulunanlar |
| Baslar, 250 Hz altı | Kick, bas gitar |
| Ortalar, 250-4.000 Hz | Vokaller, gitar, piyano |
| Tizler, 4.000 Hz üstü | Ziller, nefes, telin parlaklığı |
Bir çalgı nadiren tek bölgede kalır. Bir bas notasının ortalarda da doğuşkanları vardır, trampet ise tizlere uzanır.
# 2. adım: atakları yakalamak
Seviye, sesin ne kadar yüksek olduğunu söyler. Atak, bir şeyin az önce başladığını söyler. Program sesi bir an önceki hâliyle karşılaştırır: ani bir sıçrama vuruş sayılır. Bu yüzden yüksek, uzun bir nota hiçbir şeyi tetiklemeden çubukları doldurabilir.
# 3. adım: sayıları yatıştırmak
Ham ölçümler zıplar. Olduğu gibi gösterilse titrerdi. Bu yüzden çubuklar bu sayfadaki gibi hızlı yükselir, yavaş iner. İyi bir görselleştirici kısık şarkılara da uyum sağlar, onlar da hareket eder.
# 4. adım: sayıları harekete dönüştürmek
Burada söz sanatçıya geçer. Aynı dört ölçüm sütunlar yükseltebilir, ışığı bükebilir ya da cam kırabilir. PrismTune'da Steel Sea binlerce çelik sütunu dalga dalga kaldırır, Prism Shard'da ise nakaratta kristal bir kadeh parçalanır. Hepsini [görselleştirici galerisinde](visualizers.html) görün.
# PrismTune neyi ölçer
PrismTune, yaklaşık 43 Hz'den 16.500 Hz'e kadar 48 bandı saniyede en çok 60 kez kadar izler. Kick, trampet ve hi-hat ataklarını ayrı ayrı arar. Analiz telefonunuzda yapılır, iPhone ve Android'de. Kendi dosyalarınızla kullanmak için [çevrimdışı müziğinizi görselleştiriciyle nasıl çalarsınız](guide-offline-music-visualizer.html) yazısına bakın.
? Görselleştirici çalgıları tanır mı?
Adıyla değil. Belirli frekanslardaki enerjiyi ve ani başlangıçları görür. Pes bir vuruş, kick olsun olmasın, kick gibi görünür.
? Görüntü neden bazen müziğin önünde gidiyor?
Bluetooth kulaklıklar sesi gecikmeyle alır, görüntü ise hemen gösterilir. Bazı oynatıcılar görüntüyü geciktirip eşitlemenize izin verir.
? Kısık şarkılarda çubuklar neden yine oynuyor?
Birçok görselleştirici müzik kısıkken hassasiyetini artırır. O zaman hareket, ses ayarınızı değil şarkının kendi iniş çıkışlarını izler.
== de
title: Wie reagiert ein Musik-Visualizer auf den Klang?
seo: Wie ein Musik-Visualizer funktioniert: live testen
desc: Bässe, Mitten, Höhen und Anschläge: Spiel vier Klänge, sieh die Balken live messen und wie eine Szene aus den Zahlen Bewegung macht.
short: Ein Visualizer misst den Klang viele Male pro Sekunde: wie viel Energie in Bässen, Mitten und Höhen steckt und wann ein neuer Schlag beginnt. Jede dieser Zahlen steuert dann etwas Sichtbares, etwa eine Höhe, eine Farbe oder eine Explosion.
# Live ausprobieren
@outil analyse
Die Balken sind keine aufgezeichnete Animation. Dein Browser erzeugt den Klang, und die Seite misst ihn, während er läuft. Die vier Schläge füllen mehrere Bereiche gleichzeitig und lassen die Scheibe wachsen. Die drei gehaltenen Töne schwellen langsam an, dabei sollte kein Anschlag gezählt werden.
Der tiefe Ton ist auf einem Handylautsprecher kaum zu hören, die Balken zeigen ihn trotzdem: Die Seite misst das Signal, bevor es den Lautsprecher erreicht.
# Schritt 1: den Klang in Bereiche teilen
Eine Rechnung namens Fourier-Transformation nimmt ein sehr kurzes Stück Klang und sagt, wie viel von jeder Frequenz darin steckt. Die Frequenzen werden dann gruppiert. Auf dieser Seite reichen die Bässe bis 250 Hz, die Mitten bis 4.000 Hz, darüber beginnen die Höhen. Jeder Visualizer wählt seine eigenen Grenzen.
| Bereich auf dieser Seite | Was dort oft liegt |
| Bässe, unter 250 Hz | Bassdrum, Bass |
| Mitten, 250 bis 4.000 Hz | Stimmen, Gitarre, Klavier |
| Höhen, über 4.000 Hz | Becken, Atem, der Biss einer Saite |
Ein Instrument bleibt selten in nur einem Bereich. Ein Basston hat auch Obertöne in den Mitten, und eine Snare reicht bis in die Höhen.
# Schritt 2: die Anschläge finden
Ein Pegel sagt dir, wie laut es ist. Ein Anschlag sagt dir, dass gerade etwas begonnen hat. Das Programm vergleicht den Klang mit dem Moment davor: Ein plötzlicher Sprung zählt als Schlag. Deshalb kann ein lauter gehaltener Ton die Balken füllen, ohne etwas auszulösen.
# Schritt 3: die Zahlen beruhigen
Rohe Messwerte springen ständig. So gezeigt, würden sie flackern. Darum steigen die Balken schnell und fallen langsam, wie auf dieser Seite. Ein guter Visualizer passt sich auch leisen Songs an, damit auch sie sich bewegen.
# Schritt 4: aus Zahlen Bewegung machen
Hier übernimmt der Künstler. Dieselben vier Messwerte können Säulen heben, Licht biegen oder Glas zerbrechen. In PrismTune türmt Steel Sea Tausende Stahlsäulen zu Wellen auf, und in Prism Shard zerspringt beim Refrain ein Kristallglas. Alle siehst du in der [Visualizer-Galerie](visualizers.html).
# Was PrismTune misst
PrismTune verfolgt 48 Bänder von etwa 43 Hz bis 16.500 Hz, bis zu rund 60-mal pro Sekunde. Die App sucht die Anschläge von Bassdrum, Snare und Hi-Hat getrennt. Die Analyse läuft auf deinem Handy, auf iPhone und Android. Wie du deine eigenen Dateien nutzt, steht unter [Musik offline mit Visualizer abspielen](guide-offline-music-visualizer.html).
? Erkennt ein Visualizer die Instrumente?
Nicht beim Namen. Er sieht Energie bei bestimmten Frequenzen und plötzliche Einsätze. Ein tiefer Schlag sieht wie eine Bassdrum aus, ob er eine ist oder nicht.
? Warum ist das Bild manchmal der Musik voraus?
Bluetooth-Kopfhörer bekommen den Ton verzögert, das Bild erscheint sofort. Manche Player lassen dich das Bild verzögern, damit beides passt.
? Warum bewegen auch leise Songs die Balken?
Viele Visualizer erhöhen die Empfindlichkeit, wenn die Musik leise ist. Die Bewegung folgt dann den Kontrasten des Songs und nicht deiner Lautstärke.
== es
title: ¿Cómo reacciona al sonido un visualizador de música?
seo: Cómo funciona un visualizador de música: pruébalo
desc: Graves, medios, agudos y ataques: pon cuatro sonidos, mira cómo los miden las barras en directo y cómo una escena convierte eso en movimiento.
short: Un visualizador mide el sonido muchas veces por segundo: cuánta energía hay en los graves, los medios y los agudos, y cuándo empieza un golpe nuevo. Cada uno de esos números mueve luego algo que ves, como una altura, un color o una explosión.
# Pruébalo en directo
@outil analyse
Las barras no son una animación grabada. Tu navegador genera el sonido y la página lo mide mientras suena. Los cuatro golpes llenan varias zonas a la vez y hacen crecer el disco. Los tres sonidos mantenidos entran despacio, así que no debería contarse ningún ataque.
El sonido grave apenas se oye en el altavoz del móvil, pero las barras lo muestran igual: la página mide la señal antes de que llegue al altavoz.
# Paso 1: cortar el sonido en zonas
Un cálculo llamado transformada de Fourier toma un trozo muy corto de sonido y dice cuánto contiene de cada frecuencia. Después las frecuencias se agrupan. En esta página, los graves llegan hasta 250 Hz, los medios hasta 4000 Hz y los agudos empiezan por encima. Cada visualizador elige sus límites.
| Zona en esta página | Lo que suele haber ahí |
| Graves, por debajo de 250 Hz | Bombo, bajo |
| Medios, de 250 a 4000 Hz | Voces, guitarra, piano |
| Agudos, por encima de 4000 Hz | Platillos, respiración, el brillo de una cuerda |
Un instrumento casi nunca se queda en una sola zona. Una nota de bajo también tiene armónicos en los medios, y una caja llega a los agudos.
# Paso 2: detectar los ataques
Un nivel te dice lo fuerte que suena. Un ataque te dice que algo acaba de empezar. El programa compara el sonido con cómo era un instante antes: un salto brusco cuenta como un golpe. Por eso una nota larga y fuerte puede llenar las barras sin disparar nada.
# Paso 3: calmar los números
Las medidas en bruto saltan sin parar. Mostradas tal cual, parpadearían. Por eso las barras suben rápido y bajan despacio, como en esta página. Un buen visualizador también se adapta a las canciones suaves, para que ellas también se muevan.
# Paso 4: convertir los números en movimiento
Aquí entra el artista. Las mismas cuatro medidas pueden levantar columnas, curvar la luz o romper cristal. En PrismTune, Steel Sea levanta miles de columnas de acero en olas, y en Prism Shard una copa de cristal estalla en el estribillo. Míralos todos en la [galería de visualizadores](visualizers.html).
# Qué mide PrismTune
PrismTune sigue 48 bandas, desde unos 43 Hz hasta 16.500 Hz, hasta unas 60 veces por segundo. Busca por separado los ataques de bombo, caja y charles. El análisis se hace en tu móvil, en iPhone y Android. Para usarlo con tus archivos, mira [cómo escuchar tu música sin conexión con un visualizador](guide-offline-music-visualizer.html).
? ¿Un visualizador reconoce los instrumentos?
No por su nombre. Ve energía en ciertas frecuencias y arranques bruscos. Un golpe grave parece un bombo, lo sea o no.
? ¿Por qué la imagen a veces va por delante de la música?
Los auriculares Bluetooth reciben el sonido con retraso, mientras que la imagen se muestra al instante. Algunos reproductores permiten retrasar la imagen para que coincidan.
? ¿Por qué las canciones suaves también mueven las barras?
Muchos visualizadores suben la sensibilidad cuando la música es suave. Así el movimiento sigue los contrastes de la canción y no tu volumen.
== it
title: Come fa un visualizer musicale a reagire al suono?
seo: Come funziona un visualizer musicale: provalo dal vivo
desc: Bassi, medi, acuti e attacchi: suona quattro suoni, guarda le barre misurarli dal vivo e come una scena trasforma quei numeri in movimento.
short: Un visualizer misura il suono molte volte al secondo: quanta energia c’è nei bassi, nei medi e negli acuti, e quando parte un nuovo colpo. Ognuno di quei numeri muove poi qualcosa che vedi, come un’altezza, un colore o un’esplosione.
# Provalo dal vivo
@outil analyse
Le barre non sono un’animazione registrata. Il browser crea il suono e la pagina lo misura mentre suona. I quattro colpi riempiono più zone insieme e fanno crescere il disco. I tre suoni tenuti salgono lentamente, quindi non dovrebbe essere contato nessun attacco.
Il suono grave si sente poco sull’altoparlante del telefono, ma le barre lo mostrano comunque: la pagina misura il segnale prima che arrivi all’altoparlante.
# Passo 1: dividere il suono in zone
Un calcolo chiamato trasformata di Fourier prende una fettina brevissima di suono e dice quanto contiene di ogni frequenza. Poi le frequenze vengono raggruppate. In questa pagina i bassi arrivano a 250 Hz, i medi a 4000 Hz e gli acuti iniziano sopra. Ogni visualizer sceglie i propri limiti.
| Zona in questa pagina | Cosa ci si trova spesso |
| Bassi, sotto 250 Hz | Cassa, basso |
| Medi, da 250 a 4000 Hz | Voci, chitarra, pianoforte |
| Acuti, sopra 4000 Hz | Piatti, respiro, il mordente di una corda |
Uno strumento raramente resta in una sola zona. Una nota di basso ha armonici anche nei medi, e un rullante arriva agli acuti.
# Passo 2: trovare gli attacchi
Un livello ti dice quanto è forte. Un attacco ti dice che qualcosa è appena iniziato. Il programma confronta il suono con com’era un istante prima: un salto improvviso conta come colpo. Per questo una nota lunga e forte può riempire le barre senza far scattare nulla.
# Passo 3: calmare i numeri
Le misure grezze saltano di continuo. Mostrate così, sfarfallerebbero. Perciò le barre salgono in fretta e scendono piano, come in questa pagina. Un buon visualizer si adatta anche ai brani tranquilli, così si muovono anche loro.
# Passo 4: trasformare i numeri in movimento
Qui entra l’artista. Le stesse quattro misure possono alzare colonne, curvare la luce o rompere il vetro. In PrismTune, Steel Sea solleva migliaia di colonne d’acciaio in onde, e in Prism Shard un calice di cristallo va in frantumi sul ritornello. Guardali tutti nella [galleria dei visualizer](visualizers.html).
# Cosa misura PrismTune
PrismTune segue 48 bande, da circa 43 Hz a 16.500 Hz, fino a circa 60 volte al secondo. Cerca separatamente gli attacchi di cassa, rullante e charleston. L’analisi avviene sul telefono, su iPhone e Android. Per usarlo con i tuoi file, leggi [come ascoltare musica offline con un visualizer](guide-offline-music-visualizer.html).
? Un visualizer riconosce gli strumenti?
Non per nome. Vede energia a certe frequenze e partenze improvvise. Un colpo grave sembra una cassa, che lo sia o no.
? Perché a volte l’immagine anticipa la musica?
Le cuffie Bluetooth ricevono il suono in ritardo, mentre l’immagine appare subito. Alcuni lettori permettono di ritardare l’immagine per allinearle.
? Perché anche i brani tranquilli muovono le barre?
Molti visualizer aumentano la sensibilità quando la musica è piano. Il movimento segue così i contrasti del brano e non il tuo volume.
== nl
title: Hoe reageert een muziekvisualizer op geluid?
seo: Hoe werkt een muziekvisualizer? Probeer het live
desc: Laag, midden, hoog en aanzetten: speel vier geluiden, zie de balken ze live meten en hoe een scène van die getallen beweging maakt.
short: Een visualizer meet het geluid vele keren per seconde: hoeveel energie er in het laag, midden en hoog zit en wanneer een nieuwe slag begint. Elk van die getallen stuurt daarna iets wat je ziet, zoals een hoogte, een kleur of een uitbarsting.
# Probeer het live
@outil analyse
De balken zijn geen opgenomen animatie. Je browser maakt het geluid en de pagina meet het terwijl het speelt. De vier slagen vullen meerdere zones tegelijk en laten de schijf groeien. De drie aangehouden tonen komen langzaam op, dus er zou geen aanzet geteld moeten worden.
De lage toon is slecht te horen op een telefoonspeaker, maar de balken tonen hem toch: de pagina meet het signaal voordat het de speaker bereikt.
# Stap 1: het geluid in zones verdelen
Een berekening die fouriertransformatie heet, neemt een heel kort stukje geluid en zegt hoeveel van elke frequentie erin zit. Daarna worden de frequenties gegroepeerd. Op deze pagina loopt het laag tot 250 Hz, het midden tot 4.000 Hz en begint het hoog daarboven. Elke visualizer kiest eigen grenzen.
| Zone op deze pagina | Wat je daar vaak vindt |
| Laag, onder 250 Hz | Kickdrum, bas |
| Midden, 250 tot 4.000 Hz | Zang, gitaar, piano |
| Hoog, boven 4.000 Hz | Bekkens, adem, de bite van een snaar |
Een instrument blijft zelden in één zone. Een basnoot heeft ook boventonen in het midden, en een snaredrum reikt tot in het hoog.
# Stap 2: de aanzetten vinden
Een niveau vertelt je hoe hard het is. Een aanzet vertelt je dat er net iets begonnen is. Het programma vergelijkt het geluid met hoe het een ogenblik eerder was: een plotselinge sprong telt als slag. Daarom kan een harde aangehouden noot de balken vullen zonder iets te starten.
# Stap 3: de getallen kalmeren
Ruwe metingen springen voortdurend. Zo getoond zouden ze flikkeren. Daarom stijgen de balken snel en dalen ze langzaam, zoals op deze pagina. Een goede visualizer past zich ook aan zachte nummers aan, zodat die ook bewegen.
# Stap 4: getallen omzetten in beweging
Hier neemt de kunstenaar het over. Dezelfde vier metingen kunnen zuilen optillen, licht buigen of glas breken. In PrismTune stuwt Steel Sea duizenden stalen zuilen op tot golven, en in Prism Shard spat bij het refrein een kristallen glas uiteen. Bekijk ze allemaal in de [visualizergalerij](visualizers.html).
# Wat PrismTune meet
PrismTune volgt 48 banden, van ongeveer 43 Hz tot 16.500 Hz, tot zo’n 60 keer per seconde. De app zoekt apart naar aanzetten van kickdrum, snaredrum en hihat. De analyse draait op je telefoon, op iPhone en Android. Om hem met je eigen bestanden te gebruiken, zie [muziek offline afspelen met een visualizer](guide-offline-music-visualizer.html).
? Herkent een visualizer de instrumenten?
Niet bij naam. Hij ziet energie op bepaalde frequenties en plotselinge inzetten. Een lage slag lijkt op een kickdrum, of het er nu een is of niet.
? Waarom loopt het beeld soms voor op de muziek?
Een bluetoothkoptelefoon krijgt het geluid met vertraging, terwijl het beeld meteen verschijnt. Bij sommige spelers kun je het beeld vertragen zodat ze gelijklopen.
? Waarom bewegen de balken ook bij zachte nummers?
Veel visualizers verhogen hun gevoeligheid als de muziek zacht is. De beweging volgt dan de contrasten van het nummer en niet je volume.
== pt
title: Como um visualizador de música reage ao som?
seo: Como funciona um visualizador de música: teste ao vivo
desc: Graves, médios, agudos e ataques: toque quatro sons, veja as barras medirem ao vivo e como uma cena transforma esses números em movimento.
short: Um visualizador mede o som muitas vezes por segundo: quanta energia há nos graves, médios e agudos, e quando começa uma nova batida. Cada um desses números comanda algo que você vê, como uma altura, uma cor ou uma explosão.
# Teste ao vivo
@outil analyse
As barras não são uma animação gravada. O navegador gera o som e a página mede enquanto ele toca. As quatro batidas enchem várias regiões de uma vez e fazem o disco crescer. Os três sons sustentados entram devagar, então nenhum ataque deve ser contado.
O som grave quase não se ouve no alto-falante do celular, mas as barras o mostram: a página mede o sinal antes de ele chegar ao alto-falante.
# Passo 1: dividir o som em regiões
Um cálculo chamado transformada de Fourier pega um pedaço muito curto de som e diz quanto há de cada frequência nele. Depois as frequências são agrupadas. Nesta página, os graves vão até 250 Hz, os médios até 4.000 Hz e os agudos começam acima disso. Cada visualizador escolhe seus limites.
| Região nesta página | O que costuma estar ali |
| Graves, abaixo de 250 Hz | Bumbo, baixo |
| Médios, de 250 a 4.000 Hz | Vozes, violão, piano |
| Agudos, acima de 4.000 Hz | Pratos, respiração, o brilho de uma corda |
Um instrumento raramente fica numa região só. Uma nota de baixo também tem harmônicos nos médios, e a caixa chega aos agudos.
# Passo 2: encontrar os ataques
Um nível diz o quão alto está o som. Um ataque diz que algo acabou de começar. O programa compara o som com o que era um instante antes: um salto brusco conta como batida. Por isso uma nota longa e forte pode encher as barras sem disparar nada.
# Passo 3: acalmar os números
Medições cruas pulam o tempo todo. Mostradas assim, piscariam. Por isso as barras sobem rápido e descem devagar, como nesta página. Um bom visualizador também se adapta a músicas baixas, para que elas se mexam também.
# Passo 4: transformar números em movimento
Aqui entra o artista. As mesmas quatro medições podem erguer colunas, curvar a luz ou quebrar vidro. No PrismTune, o Steel Sea levanta milhares de colunas de aço em ondas, e no Prism Shard uma taça de cristal se estilhaça no refrão. Veja todos na [galeria de visualizadores](visualizers.html).
# O que o PrismTune mede
O PrismTune acompanha 48 bandas, de cerca de 43 Hz a 16.500 Hz, até cerca de 60 vezes por segundo. Ele procura separadamente os ataques de bumbo, caixa e chimbal. A análise roda no seu celular, no iPhone e no Android. Para usar com seus arquivos, veja [como ouvir música offline com um visualizador](guide-offline-music-visualizer.html).
? Um visualizador reconhece os instrumentos?
Não pelo nome. Ele vê energia em certas frequências e começos bruscos. Uma batida grave parece um bumbo, seja ou não.
? Por que a imagem às vezes vem antes da música?
Fones Bluetooth recebem o som com atraso, enquanto a imagem aparece na hora. Alguns players permitem atrasar a imagem para acertar.
? Por que músicas baixas também mexem as barras?
Muitos visualizadores aumentam a sensibilidade quando a música é suave. Assim o movimento segue os contrastes da música, não o volume que você escolheu.
