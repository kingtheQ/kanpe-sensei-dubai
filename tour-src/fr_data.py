# -*- coding: utf-8 -*-
# タスク123 世界の友達とスマホチャット。正本の指示書: TASK.md(キングの設計 2026-11-29)。
#
# 決まり(キング 2026-12-01 回答): 友達Aは「A国で友達になる → 次の国Bに着くとAからチャットが届く → Bの困りごとを一言忠告
#   → Bで実際に起きる → Bで友達のイベント」。友達は旅をして次の国に来ている設定。最後のバンコクの友達だけは、羽田に帰る道で
#   お別れのチャットだけ(困りごと・イベントなし)。国の順は旅の骨組み(ドーハ→ロヴァニエミ→アテネ→ローマ→チューリッヒ→フランクフルト→ロンドン→
#   リスボン→ニューヨーク→ホノルル→シドニー→シンガポール→バンコク→羽田)。「どの国で何が起きるか」は FRIENDS の host/place/art だけ変えれば切り替わる。
#
# 台詞の決まり: 店名・値段・時刻・数字を入れない。個人名は入れない(例外: 友達13人の名前だけ。タスク194・PM決定 2026-12-12。札・チャット・手紙の名前は FRIENDS の name 1か所が正本で、チャットの最初の吹き出し(CHAT の msgs[0])だけ名前を直書きしている)。日本語は画面に出さない(訳は場面データにだけ置く)。チャットの英文は短く、やさしく。
# 忠告は「安全講座」にしない: 誘いのついでの一言。実在の定番の注意だけ(下の出典は docs/sources.md「タスク123」)。
import window_data as W
from window_data import OT
from event_data import ev

T, O = W.T, W.O

# ---- 友達(A)。code=A国のページ接頭辞 / host=チャットが届く次の国 ----
# meet: 友達になる場面を置く(A国のページ)。place=その場所の場面が終わったあと(at=after)。art=背景と立ち位置を借りる既存の場面ID
# tr:   困りごと(host国のページ)。keys=その国の「到着」の場所どれかに入るとき(チャットを読んだあと)。art=借りる場面ID
# evt:  友達のイベント(host国のページ)。keys=その国の「街/滞在」の場所に入るとき(困りごとのあと)。mus=音楽の名前(FRK)
FRIENDS = [
 dict(code='doh', name='Khalid', city='Doha', img='doh-karak', host='rvn', mus='fr_oud',
      meet=dict(key='calley', art='doh_city_t1', bg='calley', x=800),
      tr=dict(keys=['rimmig', 'rbag', 'rlobby', 'rwifi', 'rbus'], art='rvn_bus1', bg='rbus', who='Local woman', png='o-front-woman-blonde-coat'),
      evt=dict(keys=['rvil', 'rpost', 'rsanta', 'rrein', 'rhotel'], art='rvn_village1', bg='rvil', x=1010)),
 dict(code='rvn', name='Aino', city='Rovaniemi', img='friend-rovaniemi', host='ath', mus='fr_bell',
      meet=dict(key='rvil', art='rvn_village1', bg='rvil', x=1010),
      tr=dict(keys=['aimmig', 'ataxi'], art='ath_transit1', bg='ametro', who='Man in the crowd', png='w-front-man-suit-1'),
      evt=dict(keys=['acafe', 'ashop', 'ahotel'], art='ath_shop1', bg='ashop', x=1140)),
 dict(code='ath', name='Eleni', city='Athens', img='friend-athens', host='rom', mus='fr_bouz',
      meet=dict(key='acafe', art='ath_cafe1', bg='acafe', x=300),
      tr=dict(keys=['mbag', 'minfo', 'mtaxi'], art='rom_train1', bg='mtrain', who='Friendly man', png='t-man-dashiki-front'),
      evt=dict(keys=['mcafe', 'mshop', 'mhotel'], art='rom_shop1', bg='mshop', x=1180)),
 dict(code='rom', name='Giulia', city='Rome', img='friend-rome', host='zur', mus='fr_mando',
      meet=dict(key='mcafe', art='rom_cafe1', bg='mcafe', x=420),
      tr=dict(keys=['zarr', 'zlock', 'ztram', 'zinfo'], art='zur_tram1', bg='ztram', who='Ticket checker', png='o-front-officer-green-1'),
      evt=dict(keys=['zcafe', 'zshop', 'zhotel'], art='zur_cafe1', bg='zcafe', x=1130)),
 dict(code='zur', name='Lena', city='Zurich', img='friend-zurich', host='fra', mus='fr_box',
      meet=dict(key='zcafe', art='zur_cafe1', bg='zcafe', x=1130),
      tr=dict(keys=['farr', 'fbakery', 'ftram', 'finfo'], art='fra_bakery1', bg='fbakery', who='Baker', png='t-woman-hijab-front'),
      evt=dict(keys=['fcafe', 'fshop', 'fhotel'], art='fra_shop1', bg='fshop', x=560)),
 dict(code='fra', name='Katja', city='Frankfurt', img='friend-frankfurt', host='lon', mus='fr_polka',
      meet=dict(key='fbakery', art='fra_bakery1', bg='fbakery', x=560),
      tr=dict(keys=['uarr', 'utube', 'uinfo', 'ubag'], art='lon_tube1', bg='utube', who='Commuter', png='w-front-man-suit-1'),
      evt=dict(keys=['ucafe', 'ushop', 'uhotel'], art='lon_cafe1', bg='ucafe', x=1010)),
 dict(code='lon', name='Oliver', city='London', img='friend-london', host='lis', mus='fr_guitar',
      meet=dict(key='ucafe', art='lon_cafe1', bg='ucafe', x=1010),
      tr=dict(keys=['limmig', 'lbag', 'lmetro'], art='lis_metro1', bg='lmetro', who='Metro staff', png='t-man-dashiki-front'),
      evt=dict(keys=['lcafe', 'lshop', 'lhotel'], art='lis_cafe1', bg='lcafe', x=1060)),
 dict(code='lis', name='Tiago', city='Lisbon', img='friend-lisbon', host='nyc', mus='fr_fado',
      meet=dict(key='lcafe', art='lis_cafe1', bg='lcafe', x=1060),
      tr=dict(keys=['nyimmig', 'nybag', 'nycust', 'nytaxi'], art='nyc_taxi1', bg='nytaxi', who='Man with a car', png='t-safari-front'),
      evt=dict(keys=['nycafe', 'nyshop', 'nyhotel'], art='nyc_cafe1', bg='nycafe', x=350)),
 dict(code='nyc', name='Marcus', city='New York', img='friend-newyork', host='hon', mus='fr_jazz',
      meet=dict(key='nycafe', art='nyc_cafe1', bg='nycafe', x=350),
      tr=dict(keys=['hnform', 'hnbag', 'hnlei', 'hntrolley'], art='hnl_trolley1', bg='hntrolley', who='Local aunty', png='t-woman-hijab-front'),
      evt=dict(keys=['hncafe', 'hnshop', 'hnhotel'], art='hnl_x_beach_relax', bg='hncafe', x=1030)),
 dict(code='hon', name='Leilani', city='Honolulu', img='friend-honolulu-yoga', host='syd', mus='fr_calm',
      meet=dict(key='hncafe', art='hnl_cafe1', bg='hncafe', x=1030),
      tr=dict(keys=['simmig1', 'simmig2', 'squar', 'strain'], art='syd_cafe1', bg='scafe', who='Local man', png='t-man-dashiki-front'),
      evt=dict(keys=['scafe', 'sshop', 'shotel'], art='syd_shop1', bg='sshop', x=380)),
 dict(code='syd', name='Liam', city='Sydney', img='friend-sydney', host='sin', mus='fr_cool',
      meet=dict(key='scafe', art='syd_cafe1', bg='scafe', x=230),
      tr=dict(keys=['sgimm1', 'sgimm2', 'sgcust', 'sgmrt'], art='sin_mrt1', bg='sgmrt', who='Station staff', png='w-front-man-suit-1'),
      evt=dict(keys=['sghawk', 'sgstreet', 'sghotel'], art='sin_street1', bg='sgstreet', x=900)),
 dict(code='sin', name='Mei Ling', city='Singapore', img='friend-singapore', host='bkk', mus='fr_penta',
      meet=dict(key='sghawk', art='sin_hawker1', bg='sghawk', x=900),
      tr=dict(keys=['kimm1', 'kimm2', 'ktaxi'], art='bkk_taxi1', bg='ktaxi', who='Tuk-tuk driver', png='t-safari-front'),
      evt=dict(keys=['kpier', 'kcafe', 'khotel'], art='bkk_street1', bg='kpier', x=1030)),
 dict(code='bkk', name='Malee', city='Bangkok', img='friend-bangkok', host='hnd', mus='fr_bell',
      meet=dict(key='kpier', art='bkk_street1', bg='kpier', x=1030),
      tr=None, evt=None),
 # タスク242(キングの指摘12): ナイロビのホテルの歌のショーの歌手を、14人目の友達にする。ショー(nbo_song)が終わったあと、その場(夜のプールサイド)で友達になり、
 #   次の国ドーハに着くとチャットが届く(chost)。ドーハでの困りごと・イベントは作らない(バンコクの友達と同じ「チャットだけ」の形)。
 #   会う所は歌の場面(song.js)の終わり。evGate('song','hsong',…) で起こす(at='song'。ロビーのほかの場面(プール・バー)のあとには起きない)。
 #   絵: 友達の絵が届くまで、歌手の絵(npc/s-stand-front.png)からマイクスタンドの台を除いた仮の絵(npc/fr19h108-nbo.png・fr-nbo.png)。art-fix-list に載せた。
 #   他の13人の声が玉突きで変わらないよう、一覧の最後に置く(voice_data.friend_voices は一覧の順に声を決める)。
 dict(code='nbo', name='Amani', city='Nairobi', img='friend-nairobi', host='doh', chost='doh', mus=None,
      meet=dict(key='hsong', at='song', art=None, bg='npool', x=1060),
      tr=None, evt=None),
]
BY = dict((f['code'], f) for f in FRIENDS)

# ---- タスク183: 友達13人の決め台詞(1人1文)。国・仕事・困りごとに即した、その人だけの一文。 ----
# 使う所: ①友達になる場面の最後の友達の台詞(SIG＋連絡先を聞く一言 ASK。旧「Let us keep in touch! ...」13人同文をやめた) ②チャットの返しの既定(CHAT の dflt。旧「Ha ha, nice! ...」の同文をやめた)
#        ③手紙の性格メモ(letter_data.PERSONA に「決め台詞」として足し、手紙にも1回入れる) ④友達になる場面の返し(あいさつ＋CHAT の bye。bye の日本語は BYE_JP)
# 決まり: 個人名・店名・値段・時刻・数字を入れない(英文に数字なし)。13人ぜんぶ別の文。日本語は場面データの訳にだけ置く。
SIG = {
 'doh': ("Come, my friend, the karak is always hot!", "おいで、友だち。カラクはいつも熱いよ！"),
 'rvn': ("Hold your wish gently, and the lantern will carry it.", "願いごとをそっと持って。ランタンが運んでくれるよ。"),
 'ath': ("In Greece, nobody eats alone. Opa!", "ギリシャでは、ひとりでは食べないの。オパ！"),
 'rom': ("One scoop is never enough, my friend!", "ひとすくいじゃ足りないよ、友だち！"),
 'zur': ("Sit down, relax, and let the hot chocolate do the talking.", "座って、ゆっくり。話はホットチョコレートにまかせよう。"),
 'fra': ("A warm pretzel in one hand, and a friend in the other!", "片手に温かいプレッツェル、もう片手に友だち！"),
 'lon': ("If you can hum it, you can sing it. Brilliant!", "ハミングできれば、歌える。すばらしい！"),
 'lis': ("Everything is better with a warm tart and no hurry.", "温かいタルトとのんびり。それだけで全部うまくいくの。"),
 'nyc': ("Slow down, my friend. The sunset is not going anywhere.", "ゆっくりね、友だち。夕日は逃げないよ。"),
 'hon': ("Breathe in, breathe out, and the day gets softer.", "吸って、吐いて。一日がやわらかくなるよ。"),
 'syd': ("Good on you, mate! The next coffee is on me!", "すごいね！次のコーヒーはおごるよ！"),
 'sin': ("Come hungry, and we will do the rest!", "おなかを空かせて来て。あとは任せて！"),
 'bkk': ("A garland is for luck, so wear it today and keep the luck with you.", "花飾りは幸運のおまもり。今日はこれを着けて、幸運を持っていってね。"),
 'nbo': ("Sing it once, and the song stays with you on every road.", "一度歌えば、歌はどの道でもいっしょにいるよ。"),
}
# 連絡先を聞く一言(その人の仕事に即した。「スマホはありますか」の13人同文をやめた)
ASK = {
 'doh': ("Can I message you when the next pot is ready?", "次のポットができたら、メッセージしてもいい？"),
 'rvn': ("May I send you a little light by message, on a long night?", "長い夜には、小さな光をメッセージで送ってもいい？"),
 'ath': ("Give me your number, and I will message you when the table is full.", "番号を教えて。食卓がにぎやかになったら、メッセージするね。"),
 'rom': ("Do you have a phone? I will tell you the best flavor of the day.", "スマホはある？今日いちばんの味を教えるよ。"),
 'zur': ("Shall I message you when a seat by the window is free?", "窓ぎわの席が空いたら、メッセージしようか。"),
 'fra': ("Do you have a phone? I will message you before the next batch.", "スマホはある？次の焼きあがりの前にメッセージするよ。"),
 'lon': ("Can I message you the name of my next song?", "次の曲の名前を、メッセージしてもいい？"),
 'lis': ("Would you like a message when the tarts come out?", "タルトが焼けたら、メッセージしましょうか。"),
 'nyc': ("Want a message when the sun is almost down?", "日がしずむ前に、メッセージしようか？"),
 'hon': ("May I send you a message to remember to breathe?", "息をするのを思い出すメッセージを送ってもいい？"),
 'syd': ("Got a phone? I will message you a coffee heart.", "スマホある？コーヒーのハートをメッセージで送るよ。"),
 'sin': ("Can I message you when the chicken rice is hot?", "チキンライスが熱々になったら、メッセージしていい？"),
 'bkk': ("Shall I message you when you are back in Japan?", "日本にもどったら、メッセージしようか。"),
 'nbo': ("Can I message you when you get to the next city?", "次の町に着いたら、メッセージしてもいい？"),
}
# チャットの最後の一言 bye(CHAT)の日本語。友達になる場面の返しの後ろにつく
BYE_JP = {
 'doh': "あなたのために、熱いカップを取っておくよ。", 'rvn': "いい願いごとを持ってきてね！", 'ath': "オパ！食卓が待っているよ。", 'rom': "デザートの分も空けておいてね！",
 'zur': "席を取っておくよ。", 'fra': "プレッツェルを多めに持っていくよ。", 'lon': "君のために1曲弾くよ。", 'lis': "いちばんおいしいのを取っておくよ。",
 'nyc': "君のために、ゆっくりした曲を吹くよ。", 'hon': "深い呼吸を忘れないでね！", 'syd': "コーヒーにハートを描いてあげるよ。", 'sin': "ごはんは熱々だよ！", 'bkk': "よい空の旅を、友だち！",
 'nbo': "君のために、もう一度歌うね。"}
# 2026-12-26(監査の6位): 連絡先を渡したあとの最初の返し。前は14人とも「Great! Now we are friends.」「Sure! Friends for life.」「You are so kind. Here is my contact.」だった。
#   順番は選択肢と同じ(yes=スマホを見せる / please=連絡を取りあおう / nice=お礼)。このうしろに その人の bye がつく
REACT = {
 'nbo': [("Asante! Now you're in my phone, next to my songs.", "アサンテ！わたしのスマホの、歌のとなりに入れたよ。"),
         ("Of course! Singers need good friends.", "もちろん！歌い手には、いい友だちが要るの。"),
         ("Oh, that makes me want to sing! Here's my number.", "わあ、歌いたくなっちゃう！これがわたしの番号。")],
 'doh': [("Good! Now the tea can call you.", "よし！これでお茶のほうから呼べるね。"),
         ("Always! My door is open.", "いつでもどうぞ！扉は開けておくよ。"),
         ("You honor me! Please, take my number.", "うれしい言葉だなあ！さあ、わたしの番号を。")],
 'rvn': [("Thank you. I'll write to you on a quiet night.", "ありがとう。静かな夜に書くね。"),
         ("Yes. I'd like that a lot.", "はい。とてもうれしい。"),
         ("That's a warm thing to say. Here is my number.", "あたたかい言葉。これが番号。")],
 'ath': [("Bravo! I'll put you under 'family'.", "ブラボー！「家族」のところに入れておくよ。"),
         ("Of course! We ate together, so we're friends.", "もちろん！いっしょに食べたんだから、友だちだよ。"),
         ("Ah, you make me happy! Here is my number.", "ああ、うれしいなあ！これが番号。")],
 'rom': [("Perfetto! I'll send you a lot of gelato photos.", "ペルフェット！ジェラートの写真をいっぱい送るね。"),
         ("Sì, sì! I already like you two.", "シー、シー！ふたりとも、もう大好き。"),
         ("Aww, grazie! Here, my number.", "わあ、グラツィエ！はい、番号。")],
 'zur': [("Thank you. I've saved it.", "ありがとう。登録しました。"),
         ("With pleasure. I answer every message.", "よろこんで。メッセージには必ず返事します。"),
         ("That's lovely to hear. This is my number.", "うれしい言葉です。これが番号です。")],
 'fra': [("Super! I've got it. That was quick!", "ズーパー！入ったよ。早かったね！"),
         ("Yes, let's! I write a lot, so be ready.", "そうしよう！わたし、たくさん書くから覚悟してね。"),
         ("Ha, the pretzel says thanks! Here's my number.", "はは、プレッツェルもお礼を言ってるよ！これが番号。")],
 'lon': [("Brilliant! Got it. I'll text you.", "最高！入ったよ。連絡するね。"),
         ("Let's! It's nice to know you two.", "そうしよう！ふたりと知りあえてよかった。"),
         ("You're very kind. Here, take my number.", "やさしいなあ。はい、ぼくの番号。")],
 'lis': [("Obrigado! I'll write when the oven is on.", "オブリガード！オーブンに火が入ったら書くよ。"),
         ("Yes! I'd like that very much.", "うん！そうできたら、とてもうれしい。"),
         ("Then the tart did its job! This is my number.", "タルトがいい仕事をしたね！これが番号。")],
 'nyc': [("Cool, got it. I don't text much, but I'll try.", "いいね、入ったよ。あんまり送らないほうだけど、がんばる。"),
         ("Yeah, let's. Stay cool, you two.", "ああ、そうしよう。ふたりとも、元気でな。"),
         ("Hey, thanks. That means a lot. Here's my number.", "おお、ありがとう。じんときたよ。これが番号。")],
 'hon': [("Mahalo! I'll keep it short and sweet.", "マハロ！短くてあまい連絡にするね。"),
         ("I'd love that. Slow and easy.", "うれしいな。ゆっくり、のんびりね。"),
         ("How kind. Here is my number, no hurry.", "やさしいね。これが番号、急がなくていいよ。")],
 'syd': [("Too easy! You're in my phone now.", "ばっちり！もうスマホに入ったよ。"),
         ("Legend.", "きみたち、最高。"),
         ("Aw, cheers! Here's my number.", "わあ、ありがとう！これが番号。")],
 'sin': [("Okay, saved! I'll message you first, ah.", "オーケー、入れたよ！わたしから先に送るね。"),
         ("Of course! Friends must eat together.", "もちろん！友だちはいっしょに食べなくちゃ。"),
         ("Wah, thank you! Here, my number.", "わあ、ありがとう！はい、番号。")],
 'bkk': [("Khop khun kha! I'll send you flower photos.", "コップンカー！花の写真を送りますね。"),
         ("Yes, please do! I'd miss you.", "はい、ぜひ！会えないと、さみしいから。"),
         ("So sweet! Here, this is my number.", "なんてやさしいの！はい、これが番号です。")],
}
# タスク159: 場面の友達の絵は3ゾーン法で約1.9頭身にした fr19h<頭px>-<国>.png(作り方 tour-src/art/prep_friends159.py)。チャットのアイコンは元の fr-<国>.png のまま。
# FR19_CHIN = 元絵(高さ210)の上端〜あごの線の下端の画素数(=頭px。整形後も頭は無加工なので同じ)。場面での大きさは chat.js の frArt が「キングの頭×1.04」にそろえる
FR19_CHIN = {'nbo': 108, 'ath': 92, 'bkk': 95, 'doh': 96, 'fra': 92, 'hon': 90, 'lis': 92, 'lon': 95, 'nyc': 95, 'rom': 91, 'rvn': 84, 'sin': 94, 'syd': 92, 'zur': 92}
def fr19(c): return 'fr19h%d-%s' % (FR19_CHIN[c], c)
WINTER_EVT = {'doh': 'fr19h96-doh-winter'}   # 友達のイベントが寒い国(いまはロヴァニエミ・-9℃)のとき、場面では冬の服の絵を使う
def fr19w(c):   # 絵の横幅(PNG の IHDR から読む)。frArt が、ふたりと重ならない立ち位置を決めるのに使う
    import os, struct
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tour', 'assets', 'art', 'npc', fr19(c) + '.png'), 'rb') as f:
        return struct.unpack('>I', f.read(24)[16:20])[0]
HOSTS = ['doh', 'rvn', 'ath', 'rom', 'zur', 'fra', 'lon', 'lis', 'nyc', 'hon', 'syd', 'sin', 'bkk', 'hnd']
# 友達の国コード(と、チャットが届く国のコード)→ ページの id(tour/<id>/。羽田とナイロビは tour/ の nbo)。点検モード(?check=1)の「友達」の入口が、別の都市の場面へ移るために使う
PAGE = {'hnd': 'nbo', 'nbo': 'nbo', 'doh': 'doha', 'rvn': 'rovaniemi', 'ath': 'athens', 'rom': 'rome', 'zur': 'zurich', 'fra': 'frankfurt', 'lon': 'london',
        'lis': 'lisbon', 'nyc': 'newyork', 'hon': 'honolulu', 'syd': 'sydney', 'sin': 'singapore', 'bkk': 'bangkok'}

# ---- チャット(host国で届く)。msgs=友達の吹き出し(最後の1つが「さりげない忠告」)。cands=返信の候補(タップ可。声が基本)。
#      react=ゆるいキーワード反応(間違いの指摘はしない)。bye=最後の一言。afterT/afterE=困りごとのあと・イベントのあとに届く一言 ----
CHAT = {
 'doh': dict(
  msgs=["Hello, my friend! It is Khalid from Doha. I came to Rovaniemi too!",
        "Tonight I make hot karak tea by the village fire. Come and get warm!",
        "Oh, and the ice here is slippery. Walk with small steps. If people ask, say: I am OK, thank you!"],
  cands=["Thank you! I will come.", "That sounds great!", "I am OK, thank you!"],
  react=[(['time', 'when'], "After dark. Just look for the fire!"), (['cold', 'warm'], "Yes! Hot tea is the answer."), (['thank', 'thanks'], "You are welcome!"),
         (['come', 'sure', 'great', 'yes', 'ok', 'okay', 'sound'], "Wonderful! I am so happy!")],
  dflt="Ha ha, nice! See you soon!", bye="I will keep a hot cup for you.",
  afterT="You were careful on the ice, right? Good job!", afterE="Thank you for coming! It was so warm and fun."),
 'rvn': dict(
  msgs=["Hi, it is Aino from Rovaniemi. I am in Athens now!",
        "Tonight we light little lanterns and make a wish. Come and join us!",
        "Oh, the metro is crowded. Keep your bag in front. If someone stands too close, say: Please step back!"],
  cands=["I would love to come!", "Thank you! See you tonight.", "Please step back!"],
  react=[(['wish'], "A wish is a good thing to bring!"), (['love', 'come', 'sure', 'yes', 'ok', 'okay', 'great'], "Yay! I am so happy!"), (['thank', 'thanks'], "You are welcome!")],
  dflt="Ha ha, nice! See you tonight!", bye="Bring a good wish!",
  afterT="You kept your bag safe. Well done!", afterE="Did you make a wish? Mine will come true, I think!"),
 'ath': dict(
  msgs=["Hello from Eleni in Athens! I am in Rome now, with a big plate.",
        "Tonight we share little plates and say Opa! Come and eat with us!",
        "A tip: some people put a bracelet on your hand, then want money. Keep your hands free and say: No, thank you!"],
  cands=["That sounds delicious!", "Thank you! I will come.", "No, thank you!"],
  react=[(['delicious', 'hungry', 'eat', 'food'], "Good, because there is a lot!"), (['come', 'sure', 'yes', 'ok', 'okay', 'great'], "Opa! See you there!"), (['no'], "Yes, just like that. Strong and friendly!")],
  dflt="Ha ha, nice! Opa!", bye="Opa! The table is waiting.",
  afterT="Did you say no, thank you? Great!", afterE="Opa! Thank you for coming."),
 'rom': dict(
  msgs=["Ciao! It is Giulia from Rome. I am in Zurich now!",
        "Tonight we taste gelato by the lake. Come and pick your favorite flavor!",
        "One more thing: buy your tram ticket before you get on. If a checker asks, say: Here is my ticket!"],
  cands=["I would love to come!", "Which flavor do you have?", "Here is my ticket!"],
  react=[(['flavor', 'flavour', 'which'], "So many! Lemon, chocolate, strawberry..."), (['love', 'come', 'sure', 'yes', 'ok', 'okay', 'great'], "Bellissimo! See you there!"), (['ticket'], "Yes, exactly. Easy!")],
  dflt="Ha ha, nice! See you at the lake!", bye="Save room for dessert!",
  afterT="Did the checker smile? I knew you had a ticket!", afterE="Thank you for coming. What was your favorite flavor?"),
 'zur': dict(
  msgs=["Hello! It is Lena from Zurich. I am in Frankfurt now!",
        "Tonight we drink hot chocolate and talk. Come and sit with us!",
        "Many small shops here take cash only. If you are not sure, ask: Do you take cards?"],
  cands=["That sounds lovely!", "Thank you! I will come.", "Do you take cards?"],
  react=[(['lovely', 'nice', 'great', 'come', 'sure', 'yes', 'ok', 'okay'], "Lovely! It will be warm and cozy."), (['card', 'cards'], "Yes, that is the question to ask!"), (['thank', 'thanks'], "You are welcome!")],
  dflt="Ha ha, nice! See you tonight!", bye="I will save you a seat.",
  afterT="Good question for the baker, right?", afterE="Thank you for the nice evening!"),
 'fra': dict(
  msgs=["Hi! It is Katja from Frankfurt. I am in London now!",
        "Today we taste warm pretzels in the street. Come and have one!",
        "In the Underground, stand on the right on the escalator. If people say Excuse me, say: Sorry! Go ahead!"],
  cands=["Yes, I will come!", "That sounds yummy!", "Sorry! Go ahead!"],
  react=[(['yummy', 'delicious', 'hungry'], "They are warm and salty. So good!"), (['come', 'sure', 'yes', 'ok', 'okay', 'great'], "Super! See you there!"), (['sorry', 'ahead'], "Ha ha, perfect London manners!")],
  dflt="Ha ha, nice! See you soon!", bye="I will bring extra pretzels.",
  afterT="Right side, right? You are a real Londoner now!", afterE="Thank you for coming! The pretzels are all gone."),
 'lon': dict(
  msgs=["Hello, it is Oliver from London. I am in Lisbon now!",
        "Tonight I play my guitar in the old square near you. Come and listen!",
        "Buy a rechargeable metro card and tap it every time. If the gate will not open, ask: Excuse me, can you help me?"],
  cands=["I would love to listen!", "Thank you! I will come.", "Excuse me, can you help me?"],
  react=[(['song', 'sing', 'play'], "I will play a new one tonight!"), (['love', 'listen', 'come', 'sure', 'yes', 'ok', 'okay', 'great'], "Brilliant! See you there!"), (['help'], "Yes, that is a very useful sentence!")],
  dflt="Ha ha, nice! See you tonight!", bye="I will play one for you.",
  afterT="Did the gate open? Good, you asked for help!", afterE="Thank you for listening. You were a great audience!"),
 'lis': dict(
  msgs=["Ola! It is Tiago from Lisbon. I am in New York now!",
        "This evening we eat little custard tarts in the park. Come and try one!",
        "At the airport, take only a yellow taxi from the official line. If a man offers a ride, say: No, thank you. I will wait in line!"],
  cands=["That sounds sweet!", "Thank you! I will come.", "No, thank you. I will wait in line!"],
  react=[(['sweet', 'tart', 'custard', 'yummy'], "They are warm and sweet. You will love them!"), (['come', 'sure', 'yes', 'ok', 'okay', 'great'], "Obrigado! See you there!"), (['wait', 'line', 'no'], "Yes! Clear and friendly!")],
  dflt="Ha ha, nice! See you soon!", bye="I will save the best one.",
  afterT="Good, you waited in line. Smart!", afterE="Thank you for coming! Sweet times!"),
 'nyc': dict(
  msgs=["Hey! It is Marcus from New York. I am in Honolulu now!",
        "At sunset I play my saxophone on the beach. Come and chill!",
        "The sun is strong here. Use sunscreen and drink water. If you need some, ask: Where can I buy sunscreen?"],
  cands=["That sounds cool!", "Thank you! I will come.", "Where can I buy sunscreen?"],
  react=[(['cool', 'chill', 'relax'], "Yeah, very relaxed. Just the sea and the music."), (['come', 'sure', 'yes', 'ok', 'okay', 'great'], "Nice! See you at sunset!"), (['sunscreen', 'where', 'buy'], "Good question! Ask any shop.")],
  dflt="Ha ha, nice! See you at sunset!", bye="I will play a slow one for you.",
  afterT="Did you find sunscreen? Your skin says thank you!", afterE="Thanks for coming! The sunset was great."),
 'hon': dict(
  msgs=["Aloha! It is Leilani from Honolulu. I am in Sydney now!",
        "Today we do outdoor yoga by the harbour. Easy, slow, and fun. Come and join us!",
        "When you cross the street here, look right first. Cars drive on the left. If someone says Watch out, say: Thank you!"],
  cands=["I would love to join!", "Thank you! I will come.", "Thank you!"],
  react=[(['easy', 'slow', 'fun', 'relax'], "Yes. Just breathe and move a little."), (['love', 'join', 'come', 'sure', 'yes', 'ok', 'okay', 'great'], "Wonderful! See you by the harbour!"), (['thank', 'thanks'], "You are welcome!")],
  dflt="Ha ha, nice! See you by the harbour!", bye="Remember to breathe deeply!",
  afterT="You looked right first. Safe and smart!", afterE="Thank you for breathing with me. Deep breaths every day!"),
 'syd': dict(
  msgs=["G'day! It is Liam from Sydney. I am in Singapore now!",
        "Tonight I show you latte art. Come and make a coffee heart!",
        "Remember: no eating or drinking on the MRT, even water. If the staff say so, say: Sorry! I will put it away!"],
  cands=["That sounds fun!", "Thank you! I will come.", "Sorry! I will put it away!"],
  react=[(['fun', 'heart', 'art', 'coffee'], "Yes! A little heart in the cup."), (['come', 'sure', 'yes', 'ok', 'okay', 'great'], "No worries! See you there!"), (['sorry', 'away'], "Ha ha, that is the polite way!")],
  dflt="Ha ha, nice! See you tonight!", bye="I'll make you a coffee heart.",
  afterT="Water away, right? Perfect!", afterE="Thank you for coming! Your coffee heart was cute."),
 'sin': dict(
  msgs=["Hello! It is Mei Ling from Singapore. I am in Bangkok now!",
        "Tonight we eat chicken rice together by the river. Come and eat with us!",
        "A tip: if a tuk-tuk driver says the palace is closed today, do not believe it. Say: No, thank you. I will check for myself!"],
  cands=["That sounds delicious!", "Thank you! I will come.", "No, thank you. I will check for myself!"],
  react=[(['delicious', 'hungry', 'rice', 'eat'], "Good! There will be plenty."), (['come', 'sure', 'yes', 'ok', 'okay', 'great'], "Great! See you at the river!"), (['check', 'myself', 'no'], "Yes! Smile and walk on.")],
  dflt="Ha ha, nice! See you tonight!", bye="The rice will be hot!",
  afterT="You checked it yourself? Very smart!", afterE="Thank you for coming! The rice was great, right?"),
 'bkk': dict(
  msgs=["Hello, my friend! It is Malee from Bangkok.",
        "You are going home to Japan now. What a long trip! Have a safe flight home.",
        "Come back to Thailand again. I will make you a garland. Bye bye!"],
  cands=["Thank you for everything!", "I will come back!", "See you again!"],
  react=[(['thank', 'thanks'], "You are so welcome!"), (['back', 'again', 'see', 'come'], "I will wait for you with a big smile!")],
  dflt="Ha ha, nice! Take care!", bye="Safe flight, my friend!", afterT="", afterE=""),
 # タスク242: ナイロビの歌手(チャットだけ。ドーハに着いたとき)。ドーハでの困りごと・イベントは無いので、来ない出来事の誘いや、出典の要る注意は書かない
 'nbo': dict(
  msgs=["Hi! It is Amani from Nairobi. Did you get to Doha safely?",
        "I am still singing our song by the pool. I think of the travelers who sang with me.",
        "Enjoy Doha! When you hear a song you like, sing along. Bye for now!"],
  cands=["Yes, we are safe!", "I miss your song!", "Thank you, Amani!"],
  react=[(['safe', 'yes', 'fine', 'ok', 'okay', 'arrived'], "I am so glad!"), (['miss', 'song', 'sing'], "Then sing it, and I will hear you!"), (['thank', 'thanks'], "You are welcome, my friend!")],
  dflt="Ha ha, nice! Keep singing!", bye="I will sing one more for you.", afterT="", afterE=""),
}

# タスク183: チャットの返しの既定(キーワードに当たらなかった返事への一言)は、友達ごとの決め台詞にする(旧は「Ha ha, nice! See you ...!」の同文)
for _c in CHAT:
    CHAT[_c]['dflt'] = SIG[_c][0]

# ---- 場面 ----
# 友達の話者は fr_<code>、困りごとの相手は fr_n_<host>。声(SP)と絵(ART)は chat.js が組み立てる。


def _opt(k, y, jp, rn, rjp):
    return O(k, y, jp, rep=(rn, rjp))


def add(D):
    # ---------------- 友達になる(A国のページ) ----------------
    MEET = {
     'doh': [T("Welcome, my friend! This is karak, strong tea with milk and spice. Please, try it!", "ようこそ、友だち！これはカラク、ミルクとスパイス入りの濃いお茶です。どうぞ飲んでみて！",
               "Thank you! It smells sweet.", "ありがとう！あまい香りがします。"),
             T("Cardamom and sugar! Where are you from?", "カルダモンと砂糖ですよ！どこから来たのですか。",
               "We are from Japan.", "日本から来ました。")],
     'rvn': [T("Hello! Welcome to the village. Do you like my lantern?", "こんにちは！村へようこそ。私のランタン、すてきでしょう？",
               "Yes! It is so pretty.", "はい！とてもきれいです。"),
             T("In the long winter nights, the lantern is my friend. Are you cold?", "長い冬の夜には、ランタンが友だちなんです。寒くないですか。",
               "A little, but I am OK.", "少し。でも大丈夫です。")],
     'ath': [T("Welcome! Today we have fresh bread and lemon potatoes. Hungry?", "いらっしゃい！今日は焼きたてのパンとレモンポテトがあります。おなかは空いていますか。",
               "Yes, very hungry!", "はい、とてもおなかが空いています！"),
             T("Great! In Greece, we always share. Where are you from?", "いいですね！ギリシャでは、いつも分け合います。どちらから？",
               "We are from Japan.", "日本から来ました。")],
     'rom': [T("Ciao! Gelato for you? The pistachio is very good today.", "チャオ！ジェラートはいかが？今日はピスタチオがとてもおいしいですよ。",
               "Yes, please. It looks so good.", "はい、お願いします。とてもおいしそうです。"),
             T("Here you are! Where are you from?", "どうぞ！どちらから？",
               "We are from Japan.", "日本から来ました。")],
     'zur': [T("Good day! Would you like a hot drink? The weather is cold today.", "こんにちは！温かい飲み物はいかがですか。今日は寒いですね。",
               "Yes, a hot chocolate, please.", "はい、ホットチョコレートをお願いします。"),
             T("Certainly. Are you here on holiday?", "もちろん。休暇でいらしたのですか。",
               "Yes, we are traveling around the world.", "はい、世界を旅しています。")],
     'fra': [T("Hello! Fresh pretzels, just out of the oven. Would you like one?", "こんにちは！焼きたてのプレッツェルです。ひとついかがですか。",
               "Yes, please. It smells so good!", "はい、お願いします。いい香りです！"),
             T("Careful, it is warm. Where are you from?", "あつあつですよ。どちらから？",
               "We are from Japan.", "日本から来ました。")],
     'lon': [T("Hello there! Do you like music? I play a little song for the street.", "やあ！音楽は好きですか。街の人に小さな曲を弾いているんです。",
               "Yes, I love it. You play very well!", "はい、大好きです。とても上手ですね！"),
             T("Thank you! Are you visiting London?", "ありがとう！ロンドンに旅行で来たのですか。",
               "Yes, we are traveling around the world.", "はい、世界を旅しています。")],
     'lis': [T("Ola! Would you like a warm custard tart? Fresh from the oven!", "オラ！温かいエッグタルトはいかがですか。焼きたてですよ！",
               "Yes, please. How sweet it looks!", "はい、お願いします。おいしそう！"),
             T("Here you are. Where are you from?", "どうぞ。どちらから来ましたか。",
               "We are from Japan.", "日本から来ました。")],
     'nyc': [T("Hey! Nice to meet you. I play the sax here, between the busy streets.", "やあ！はじめまして。忙しい通りのあいだで、ここでサックスを吹いてるんだ。",
               "Wow, it sounds so cool.", "わあ、とてもかっこいい音です。"),
             T("Thanks! Where are you from?", "ありがとう！どこから来たの？",
               "We are from Japan.", "日本から来ました。")],
     'hon': [T("Aloha! A cold shave ice for you? Take a rest in the shade.", "アロハ！冷たいかき氷はいかが？日かげで休んでいって。",
               "Yes, please. It is so hot today.", "はい、お願いします。今日はとても暑いです。"),
             T("I teach yoga at the beach. Do you ever do yoga?", "私はビーチでヨガを教えているの。ヨガはしますか。",
               "Not yet, but I want to try.", "まだですが、やってみたいです。")],
     'syd': [T("G'day! What can I get you? A flat white, maybe?", "グッデイ！何にしますか。フラットホワイトでどう？",
               "Yes, a flat white, please.", "はい、フラットホワイトをお願いします。"),
             T("No worries. Are you on holiday?", "いいですよ。休暇で来たのですか。",
               "Yes, we are traveling around the world.", "はい、世界を旅しています。")],
     'sin': [T("Hello! Chicken rice? Very popular today. How many people?", "こんにちは！チキンライスですか。今日は大人気です。何人ですか。",
               "Two people, please.", "ふたりです。"),
             T("Please sit here. Where are you from?", "こちらにどうぞ。どちらから？",
               "We are from Japan.", "日本から来ました。")],
     'nbo': [T("Hi! You sang with me tonight. Thank you! Is this your first night in Nairobi?", "こんばんは！今夜いっしょに歌ってくれたね。ありがとう！ナイロビは初めての夜？",
               "Yes, it is our first night.", "はい、最初の夜です。"),
             T("Karibu! That means welcome. Where are you from?", "カリブ！ようこそ、という意味だよ。どこから来たの？",
               "We are from Japan.", "日本から来ました。")],
     'bkk': [T("Hello! Welcome! Would you like a flower garland? It is for good luck.", "こんにちは！ようこそ！花飾りはいかが？幸運のおまもりです。",
               "Yes, it is so beautiful.", "はい、とてもきれいです。"),
             T("Thank you. Where are you from?", "ありがとう。どちらから？",
               "We are from Japan.", "日本から来ました。")],
    }
    MEETOPT = {
     'doh': "Thank you. I will remember your karak.", 'rvn': "Thank you. I will remember your lantern.", 'ath': "Thank you. I will remember this taste.",
     'rom': "Thank you. I will remember your gelato.", 'zur': "Thank you. I will remember this hot chocolate.", 'fra': "Thank you. I will remember this pretzel.",
     'lon': "Thank you. I will remember your song.", 'lis': "Thank you. I will remember this tart.", 'nyc': "Thank you. I will remember your sax.",
     'hon': "Thank you. I will remember this shave ice.", 'syd': "Thank you. I will remember this coffee.", 'sin': "Thank you. I will remember this rice.",
     'bkk': "Thank you. I will remember your flowers.", 'nbo': "Thank you. I will remember your voice."}
    MEETJP = {
     'doh': "ありがとう。あなたのカラク、忘れません。", 'rvn': "ありがとう。あなたのランタン、忘れません。", 'ath': "ありがとう。この味、忘れません。",
     'rom': "ありがとう。あなたのジェラート、忘れません。", 'zur': "ありがとう。このホットチョコレート、忘れません。", 'fra': "ありがとう。このプレッツェル、忘れません。",
     'lon': "ありがとう。あなたの歌、忘れません。", 'lis': "ありがとう。このタルト、忘れません。", 'nyc': "ありがとう。あなたのサックス、忘れません。",
     'hon': "ありがとう。このかき氷、忘れません。", 'syd': "ありがとう。このコーヒー、忘れません。", 'sin': "ありがとう。このチキンライス、忘れません。",
     'bkk': "ありがとう。あなたの花、忘れません。", 'nbo': "ありがとう。あなたの歌声、忘れません。"}   # 内容検証1213: 英文の「〜を忘れない」の物を日本語にも入れる
    for f in FRIENDS:
        c = f['code']
        # タスク183: 最後の友達の台詞は、その人の決め台詞(SIG)＋連絡先を聞く一言(ASK)。返しは、その人の一言(REACT)＋その人の bye(旧13人同文の「I will message you soon!」をやめた)
        bye, byejp = CHAT[c]['bye'], BYE_JP[c]
        pairs = MEET[c] + [OT(SIG[c][0] + " " + ASK[c][0], SIG[c][1] + ASK[c][1], [
            _opt('yes', "Yes! Here is my phone.", "はい！これが私のスマホです。", REACT[c][0][0] + " " + bye, REACT[c][0][1] + byejp),
            _opt('please', "Yes, please. Let's keep in touch!", "はい、ぜひ。連絡を取りあいましょう！", REACT[c][1][0] + " " + bye, REACT[c][1][1] + byejp),
            _opt('nice', MEETOPT[c], MEETJP[c], REACT[c][2][0] + " " + bye, REACT[c][2][1] + byejp)])]
        ev(D, 'fr_%s_meet' % c, f['name'], f['meet']['bg'], 'fr_%s' % c, pairs, fx='ding')

    # ---------------- 困りごと(host国のページ。1往復+反応) ----------------
    def tr(c, npc, npcjp, opts):
        f = BY[c]
        ev(D, 'fr_%s_trouble' % c, f['tr']['who'], f['tr']['bg'], 'fr_n_%s' % f['host'], [OT(npc, npcjp, opts)], fx='ding')

    tr('doh', "Oh! Careful, the ice! Are you OK?", "あっ！氷に気をつけて！大丈夫ですか。", [
        _opt('ok', "I am OK, thank you.", "大丈夫です、ありがとう。", "Good. Small steps, and hold the rail. Welcome to Lapland!", "よかった。小さな歩幅で、手すりにつかまってね。ラップランドへようこそ！"),
        _opt('help', "I slipped. Can you help me?", "すべりました。手伝ってもらえますか。", "Sure. Here is my hand. Stand up slowly.", "もちろん。手をどうぞ。ゆっくり立って。"),
        _opt('always', "Is the ice always like this?", "氷はいつもこうですか。", "In winter, yes! Walk slowly, like a penguin!", "冬はそうです！ペンギンみたいにゆっくり歩いて！")])
    tr('rvn', "Sorry, sorry! It is so crowded. Excuse me, excuse me!", "ごめんなさい！すごく混んでいて。すみません！", [
        _opt('step', "Please step back.", "下がってください。", "Oh, sorry! Yes, yes. I step back. Have a nice day.", "あ、失礼！はいはい、下がります。よい一日を。"),
        _opt('bag', "Excuse me, that is my bag.", "すみません、それは私のかばんです。", "Ah, sorry! My mistake. I will move.", "あ、すみません！勘違いでした。離れます。"),
        _opt('move', "Could you move, please?", "動いていただけますか。", "Sure, sure. A little space for you.", "はい、どうぞ。少し空けますね。")])
    tr('ath', "Hello, friend! Welcome to Rome! A gift for you. Give me your hand!", "こんにちは、友だち！ローマへようこそ！プレゼントです。手を出して！", [
        _opt('no', "No, thank you.", "いいえ、結構です。", "Oh, okay. Have a nice day, my friend!", "あ、そうですか。よい一日を！"),
        _opt('hands', "No, thank you. Please do not touch me.", "結構です。触らないでください。", "Okay, okay. No problem. Goodbye!", "わかったわかった。ではまた！"),
        _opt('how', "Is it free?", "無料ですか。", "Ah... for friends, a small donation. Hmm, no? Okay, goodbye!", "あー…友だちなら少しだけ寄付を。え、だめ？じゃあさよなら！")])
    tr('rom', "Good day. Tickets, please. This is a ticket check.", "こんにちは。切符を拝見します。切符のチェックです。", [
        _opt('ticket', "Here is my ticket.", "これが私の切符です。", "Thank you. That is fine. Have a nice ride!", "ありがとうございます。問題ありません。よい旅を！"),
        _opt('which', "Which one is it? Here you are.", "どれですか。どうぞ。", "Yes, this one. Good. Enjoy Zurich!", "はい、これです。結構です。チューリッヒを楽しんで！"),
        _opt('again', "Sorry, could you say that again?", "すみません、もう一度言ってもらえますか。", "Sure. Your ticket, please. Just show it to me.", "もちろん。切符を見せてください。")])
    tr('zur', "Hello! Pretzels for you? Sorry, cash only here.", "こんにちは！プレッツェルですね？すみません、ここは現金だけです。", [
        _opt('cards', "Do you take cards?", "カードは使えますか。", "Sorry, no cards. But there is a cash machine, just around the corner.", "ごめんなさい、カードはだめです。でも角を曲がったところに現金の機械があります。"),
        _opt('cash', "I have some cash. Here you are.", "現金があります。どうぞ。", "Perfect! Here is your bag. Have a nice day!", "完璧！袋をどうぞ。よい一日を！"),
        _opt('where', "Where can I get cash?", "どこで現金を出せますか。", "At the machine, around the corner. Come back, I will wait!", "角の機械です。戻ってきて、待ってますよ！")])
    tr('fra', "Excuse me! Excuse me, please. People are walking here!", "すみません！通してください。ここは人が歩いているんです！", [
        _opt('sorry', "Sorry! Go ahead.", "すみません！どうぞ。", "Thank you! Have a nice day!", "ありがとう！よい一日を！"),
        _opt('right', "Sorry, I will stand on the right.", "すみません、右に立ちます。", "Perfect. That is the London way. Cheers!", "完璧です。それがロンドン流。ありがとう！"),
        _opt('again', "Sorry, could you say that again?", "すみません、もう一度言ってもらえますか。", "Stand on the right, please. The left is for walking.", "右に立ってください。左は歩く人用です。")])
    tr('lon', "Your gate does not open? Do you have your card?", "改札が開かないのですか。カードはお持ちですか。", [
        _opt('help', "Excuse me, can you help me?", "すみません、手伝ってもらえますか。", "Sure. Touch your card on the reader, like this. Now it opens!", "もちろん。カードを読み取り機にタッチして、こうです。ほら、開きました！"),
        _opt('card', "Yes, I have my card. Here it is.", "はい、カードはあります。これです。", "All right. Touch it on the reader, and wait for the green light.", "いいですね。読み取り機にタッチして、緑のランプを待ってください。"),
        _opt('again', "Sorry, could you say that again?", "すみません、もう一度言ってもらえますか。", "Touch your card on the reader. Then the gate opens.", "カードを読み取り機にタッチ。すると改札が開きます。")])
    tr('lis', "Taxi? Taxi, my friend! I take you to the city. Very easy!", "タクシー？友だち、市内まで乗せますよ。簡単です！", [
        _opt('line', "No, thank you. I will wait in line.", "結構です。列に並んで待ちます。", "Okay, okay. Have a nice day!", "わかりました。よい一日を！"),
        _opt('yellow', "No, thank you. I will take a yellow taxi.", "結構です。黄色いタクシーに乗ります。", "Sure, sure. The line is over there. Goodbye!", "はいはい。列はあっちです。ではまた！"),
        _opt('official', "Are you an official taxi?", "公式のタクシーですか。", "Ah... no. Okay, goodbye!", "あー…いいえ。じゃあさよなら！")])
    tr('nyc', "Whoa, your face is red! Do you have sunscreen?", "おっと、顔が赤いわよ！日焼け止めはある？", [
        _opt('where', "Where can I buy sunscreen?", "日焼け止めはどこで買えますか。", "Any small shop on the street. Buy some and drink water too!", "道ばたのお店ならどこでも。買って、お水も飲んでね！"),
        _opt('yes', "Yes, I do. Thank you.", "はい、あります。ありがとう。", "Great. Put on more, every day. The sun is strong!", "よかった。毎日たっぷり塗ってね。日ざしが強いから！"),
        _opt('water', "It is so hot. I need water.", "とても暑いです。お水がほしいです。", "Sure. There is a water stand right there.", "もちろん。すぐそこに水の売り場があるわ。")])
    tr('hon', "Whoa, watch out! The cars come from the right here!", "うわ、危ない！ここは車が右から来るんだ！", [
        _opt('thanks', "Thank you!", "ありがとう！", "No problem! Look right first, then left. Enjoy Sydney!", "いいってこと！まず右、次に左を見て。シドニーを楽しんで！"),
        _opt('forgot', "Thank you! I forgot.", "ありがとう！忘れていました。", "It happens to everyone. Look right first, okay?", "みんなそうなるよ。まず右を見てね。"),
        _opt('which', "Which way should I look?", "どっちを見ればいいですか。", "Right first, then left. Then walk!", "まず右、次に左。それから渡って！")])
    tr('syd', "Excuse me, sir. No drinking on the train, please.", "すみません、お客さま。電車での飲食はご遠慮ください。", [
        _opt('sorry', "Sorry! I will put it away.", "すみません！しまいます。", "Thank you. Please enjoy it outside the station.", "ありがとうございます。駅の外でお飲みください。"),
        _opt('water', "It is only water. Sorry!", "水だけです。すみません！", "Even water, sir. It is the rule here. Thank you!", "水でもです。ここのきまりです。ありがとう！"),
        _opt('again', "Sorry, could you say that again?", "すみません、もう一度言ってもらえますか。", "No eating or drinking on the train. Please put it away.", "電車内は飲食禁止です。しまってください。")])
    tr('sin', "Hello, my friends! The palace is closed today. I take you to a nice place. Come, come!", "こんにちは、友だち！今日は王宮は休みです。いい場所へ連れていきますよ。さあさあ！", [
        _opt('check', "No, thank you. I will check for myself.", "結構です。自分で確かめます。", "Okay, okay. Have a nice day, my friend!", "わかりました。よい一日を！"),
        _opt('sure', "Really? I will check at the gate. Thank you.", "本当ですか。門で確かめます。ありがとう。", "Hmm... okay. Goodbye, goodbye!", "うーん…わかりました。ではまた！"),
        _opt('again', "Sorry, could you say that again?", "すみません、もう一度言ってもらえますか。", "Closed today! But I know a better place. Very cheap!", "今日は休み！でももっといい場所を知ってるよ。とても安い！")])

    # ---------------- 友達のイベント(host国のページ。3往復) ----------------
    EVT = {
     'doh': [T("It is cold here, so I made hot karak by the fire. Try some!", "ここは寒いから、火のそばで熱いカラクを作ったよ。飲んでみて！", "Thank you! It is so warm.", "ありがとう！とてもあたたかいです。"),
             T("Cardamom and a little sugar. Do you like it?", "カルダモンと少しの砂糖。気に入った？", "I love it. It is sweet and warm.", "大好きです。あまくて温かいです。"),
             T("Very good! Warm tea, warm friends. Come again!", "よかった！温かいお茶、温かい友だち。また来てね！", "Thank you. See you again!", "ありがとう。またね！")],
     'rvn': [T("Welcome! Hold a lantern, and think of a wish.", "ようこそ！ランタンを持って、願いごとを考えて。", "I have a wish. It is a big one.", "願いごとがあります。大きな願いです。"),
             T("Say it softly. The light carries it up.", "そっと言ってみて。光が運んでくれるよ。", "I wish for a happy trip.", "楽しい旅になりますように。"),
             T("Beautiful. Look at the little lights!", "すてき。小さな光を見て！", "They are so pretty. Thank you!", "とてもきれい。ありがとう！")],
     'ath': [T("Welcome! Here, take a little plate. We share everything.", "ようこそ！さあ、小皿をどうぞ。みんなで分けるのよ。", "Thank you. It looks delicious.", "ありがとう。おいしそうです。"),
             T("Try the olives and the bread. Do you like them?", "オリーブとパンを食べてみて。好き？", "Yes, they are very good.", "はい、とてもおいしいです。"),
             T("Now we say it together: Opa! Cheers!", "さあ、みんなで言おう。オパ！乾杯！", "Opa! Cheers!", "オパ！乾杯！")],
     'rom': [T("Welcome! Here are all the flavors. Which one do you want?", "ようこそ！味はこれで全部。どれにする？", "Lemon, please.", "レモンをお願いします。"),
             T("Good choice! One more scoop?", "いい選択！もうひとつ、のせる？", "Yes, chocolate, please.", "はい、チョコレートをお願いします。"),
             T("Here you are. Enjoy it by the water!", "どうぞ。水辺で楽しんで！", "Thank you. It is so good!", "ありがとう。とてもおいしい！")],
     'zur': [T("Welcome! Sit here, by the window. Hot chocolate?", "ようこそ！窓ぎわの席にどうぞ。ホットチョコレートはいかが？", "Yes, please. It is cold outside.", "はい、お願いします。外は寒いです。"),
             T("Here you are, with a little chocolate on the side.", "どうぞ。横に小さなチョコレートもつけたよ。", "Thank you. It smells so sweet.", "ありがとう。とてもあまい香り。"),
             T("Relax and talk. We have all evening.", "ゆっくりおしゃべりしよう。夜はまだ長いよ。", "This is a lovely evening. Thank you!", "すてきな夜です。ありがとう！")],
     'fra': [T("Welcome! Take a warm pretzel. Careful, it is hot!", "ようこそ！温かいプレッツェルをどうぞ。あついから気をつけて！", "Thank you. It smells great.", "ありがとう。いい香りです。"),
             T("Salty outside, soft inside. Do you like it?", "外は塩味、中はふわふわ。気に入った？", "Yes, it is very good.", "はい、とてもおいしいです。"),
             T("In Germany, we eat pretzels with a friend. Cheers!", "ドイツでは、友だちとプレッツェルを食べるの。乾杯！", "Cheers! Thank you.", "乾杯！ありがとう。")],
     'lon': [T("Hello! You came! Please sit down. I play for you now.", "やあ！来てくれたんだね！座って。今から君のために弾くよ。", "Thank you. I am ready.", "ありがとう。準備できています。"),
             T("This song is about friends on a long trip. Please sing with me!", "この曲は、長い旅の友だちの歌。いっしょに歌って！", "I will try. La la la!", "やってみます。ラ・ラ・ラ！"),
             T("Beautiful! You are a great audience!", "すばらしい！いい聴き手だね！", "Thank you. That was wonderful!", "ありがとう。すばらしかったです！")],
     'lis': [T("Welcome! Here, a warm custard tart for you.", "ようこそ！はい、温かいエッグタルトをどうぞ。", "Thank you. It looks so good.", "ありがとう。とてもおいしそう。"),
             T("A little cinnamon on top. Do you like it?", "上に少しシナモンを。どう？", "Yes, it is sweet and warm.", "はい、あまくて温かいです。"),
             T("In Lisbon, we eat these with coffee. Enjoy!", "リスボンでは、コーヒーといっしょに食べるの。どうぞ！", "Thank you. It is delicious!", "ありがとう。おいしい！")],
     'nyc': [T("Hey, you came! Sit down on the sand. The sun is almost down.", "お、来たね！砂の上に座って。もうすぐ日がしずむよ。", "Thank you. What a beautiful sky.", "ありがとう。きれいな空です。"),
             T("This one is slow and soft. Just listen.", "これはゆっくりで、やわらかい曲。ただ聴いて。", "Okay. I will just listen.", "わかりました。聴きます。"),
             T("Nice, right? The sea is my best audience.", "いいだろ？海がいちばんの聴き手さ。", "It is so relaxing. Thank you!", "とてもリラックスできます。ありがとう！")],
     'syd': [T("Welcome! Today I will show you latte art. Look at the milk.", "ようこそ！今日はラテアートを見せるよ。ミルクを見てて。", "Okay. It looks like a little cloud.", "はい。小さな雲みたいです。"),
             T("Pour slowly, then pull. A heart!", "ゆっくり注いで、すっと引く。ハートだよ！", "Wow, it is a heart!", "わあ、ハートです！"),
             T("Your turn! Pour slowly, and smile.", "次は君の番！ゆっくり注いで、笑顔でね。", "I will try. Thank you!", "やってみます。ありがとう！")],
     'sin': [T("Welcome! Sit down. Here is your chicken rice.", "ようこそ！座って。はい、チキンライスだよ。", "Thank you. It smells so good.", "ありがとう。とてもいい香り。"),
             T("Chilli sauce on the side. A little is enough!", "唐辛子ソースは横に。少しで十分だよ！", "Thank you. I will try a little.", "ありがとう。少しだけ試します。"),
             T("Eat together, talk together. That is the best taste.", "いっしょに食べて、いっしょに話す。それが最高の味。", "Delicious! Thank you for the dinner.", "おいしい！夕食をありがとう。")],
    }
    for f in FRIENDS:
        c = f['code']
        if f['evt'] is None or c == 'hon':
            continue
        ev(D, 'fr_%s_event' % c, f['name'], f['evt']['bg'], 'fr_%s' % c, EVT[c], kind='short', frmus=f['mus'])

    # ホノルルのヨガ(キング決定 2026-11-29): 最初に深い呼吸、そのあと立ったままの短い太陽礼拝(腕を上げて伸びる→前屈→戻って手を合わせる)。
    # 床に手をつく・寝転ぶポーズは入れない。英語は短い指示だけ。先生の声に合わせて、本人も体を動かす。
    yoga = [
     T("Welcome! Stand tall, and put your phone down.", "ようこそ！まっすぐ立って、スマホは置いてね。", "Stand tall.", "まっすぐ立ちます。"),
     T("First, we breathe. Slowly, deeply. Breathe in.", "まず呼吸から。ゆっくり、深く。息を吸って。", "Breathe in.", "息を吸う。"),
     T("Good. Now, breathe out.", "いいね。次は、息を吐いて。", "Breathe out.", "息を吐く。"),
     T("Once more. Deep breath in, and slowly out.", "もう一度。深く吸って、ゆっくり吐いて。", "Breathe in. Breathe out.", "吸って、吐いて。"),
     T("Now the first pose. Arms up.", "では最初のポーズ。腕を上げて。", "Arms up.", "腕を上げる。"),
     T("Reach up high. Look at your hands.", "高く伸びて。手を見て。", "Reach up high.", "高く伸びる。"),
     T("Second pose. Slowly, fold forward.", "ふたつめのポーズ。ゆっくり、前に倒して。", "Fold forward.", "前屈します。"),
     T("Hang loose, and breathe out.", "力をぬいて、息を吐いて。", "Breathe out.", "息を吐く。"),
     T("Third pose. Come back up. Hands together.", "みっつめのポーズ。体を起こして。手を合わせて。", "Hands together.", "手を合わせる。"),
     T("Beautiful. One last deep breath. Thank you for breathing with me.", "すてき。最後に深呼吸。いっしょに呼吸してくれてありがとう。", "Thank you. I feel calm.", "ありがとう。落ち着きました。"),
    ]
    ev(D, 'fr_hon_event', BY['hon']['name'], 'sshop', 'fr_hon', yoga, kind='short', frmus='fr_calm')


# ---- ビルド用: 画面に渡すデータ(英文だけ。日本語は渡さない)と、割りこみの置き場 ----
SLOTS = []
for _f in FRIENDS:
    _c = _f['code']
    SLOTS.append(dict(id='frm_' + _c, vid='fr_%s_meet' % _c, at=_f['meet'].get('at', 'after'), key=_f['meet']['key'], sign=0, fr=_c, k='m'))
    if _f['tr']:
        SLOTS.append(dict(id='frt_' + _c, vid='fr_%s_trouble' % _c, at='enter', key=_f['tr']['keys'][0], keys=_f['tr']['keys'], sign=0, fr=_c, k='t'))
        SLOTS.append(dict(id='fre_' + _c, vid='fr_%s_event' % _c, at='enter', key=_f['evt']['keys'][0], keys=_f['evt']['keys'], sign=0, fr=_c, k='e'))


def chat_host(c):
    # チャットが届く国(ページ)。困りごと・イベントのある友達=host / バンコクの友達=羽田 / chost があればそれ(タスク242 ナイロビの歌手=ドーハ)
    x = BY[c]
    if x.get('chost'): return x['chost']
    return (x['host'] if x['tr'] else 'hnd') if c != 'bkk' else 'hnd'


# タスク242: 場面の絵(ART)を既存の場面から写せない友達(会う所が歌の場面で、DLG に元の場面が無い)は、絵の設定をそのまま渡す。
#   夜のプールサイド(art.js の npoolq と同じ背景・同じふたりの位置)。友達は右に立つ(frArt が頭の大きさと立ち位置をそろえる)
MEET_CFG = {
 'nbo': dict(bg='nairobi-pool-v2.png', mode='wide',
             strips=[dict(img='nairobi-pool-sparkle-strip-v2.png', x=56, y=484, n=4, fw=1148, fh=206, step=.9),
                     dict(img='nairobi-pool-lights-strip.png', x=0, y=0, n=4, fw=1536, fh=960, step=1.6, sync='beat')],
             dep=dict(lulu=dict(n='tk-lulu-back', x=678, by=890, w=170, h=267, sh=84), king=dict(n='tk-king-back', x=838, by=890, w=177, h=298, sh=100),   # タスク250: 標準の大きさ(頭140.5px)・足もとはプールの床の線 y=890(静かなプール nbo_pool と同じ)

                      npcS=dict(fr_nbo=dict(n='fr19h108-nbo', x=1060, by=880, sw=90)), bubble=dict(x=1060, y=520))),
}


def chat_data():
    f = {}
    scn = {}
    for x in FRIENDS:
        c = x['code']
        d = CHAT[c]
        f[c] = dict(name=x['name'], host=chat_host(c), msgs=d['msgs'], cands=d['cands'], react=[[k, t] for k, t in d['react']],
                    dflt=d['dflt'], bye=d['bye'], afterT=d['afterT'], afterE=d['afterE'])
        scn['fr_%s_meet' % c] = dict(art=x['meet']['art'], png=fr19(c), hd=FR19_CHIN[c], w=fr19w(c), sp='fr_' + c, sw=90)
        if c in MEET_CFG: scn['fr_%s_meet' % c]['cfg'] = MEET_CFG[c]
        if x['tr']:
            scn['fr_%s_trouble' % c] = dict(art=x['tr']['art'], png=x['tr']['png'], sp='fr_n_' + x['host'], sw=80)
            scn['fr_%s_event' % c] = dict(art=x['evt']['art'], png=WINTER_EVT.get(c, fr19(c)), hd=FR19_CHIN[c], w=fr19w(c), sp='fr_' + c, sw=90)   # 2026-12-15: 雪のロヴァニエミの広場に立つドーハの友達は冬のコート版(見た目だけ。頭・大きさ・幅は同じ)
    return dict(f=f, hosts=HOSTS, scn=scn, pg=PAGE)


def page_scenes(dl, code):
    # そのページ(code)に置く fr_ の場面: 友達になる場面=その国のページ / 困りごと・イベント=チャットが届く次の国のページ
    out = {}
    for x in FRIENDS:
        c = x['code']
        if c == code:
            out['fr_%s_meet' % c] = dl['fr_%s_meet' % c]
        if x['tr'] and x['host'] == code:
            out['fr_%s_trouble' % c] = dl['fr_%s_trouble' % c]
            out['fr_%s_event' % c] = dl['fr_%s_event' % c]
    return out
