# -*- coding: utf-8 -*-
"""クスコ・マチュピチュ(新しい町 3)の設定。会話は nc_cuz.txt。事実の出典と確認日は research/cusco.md(末尾の追記も)。
リマからの国内線で着くので、入国審査はない。到着の4つの席 = 到着の通路 / 荷物 / 公式タクシーの窓口 / 旧市街への車。"""
CITY = dict(code='cuz', page='cusco', iata='CUZ', ja='クスコ', en='Cusco', nat='ペルー', land='Peru', tz='America/Lima', lat=-13.54, lon=-71.94,
            T=[8.1, 8.1, 8, 7.7, 7.3, 6.7, 6.5, 7.1, 7.9, 8.5, 8.8, 8.4], H=[80, 81, 80, 77, 69, 62, 59, 58, 62, 69, 71, 78],
            ico='🦙', hotel=(330, 'USD'), map=['#d9c3a0'])

PLACES = {
 'simmig1': dict(name='到着の通路', ico='🐢', tip=['到着の通路', '国内線なので入国審査はない・まず、ゆっくり歩く'], amb='lounge'),
 'simmig2': dict(name='荷物の受け取り', ico='🧳', tip=['荷物の受け取り', 'よく似たかばん・名札で確かめる'], amb='lounge'),
 'squar': dict(name='公式タクシーの窓口', ico='🪧', tip=['公式タクシーの窓口', '車・番号・運転手の顔を合わせる'], amb='lounge'),
 'strain': dict(name='旧市街への車', ico='🚕', tip=['旧市街への車', '坂のきらいな車、セニョーラ'], amb='doh-street'),
 'slounge': dict(name='到着ロビー', ico='🌫️', tip=['到着ロビー', '霧でおくれた飛行機を待つ花むこ'], amb='lounge'),
 'apt1': dict(name='空港の窓口と食堂', ico='🗺️', tip=['空港の窓口と食堂', '観光案内・列車の切符・2階の食堂'], amb='lounge'),
 'scafe': dict(name='スリー・モンキーズ・コーヒー', ico='☕', tip=['スリー・モンキーズ・コーヒー', '谷ごとにちがう豆のコーヒー'], amb='cafe'),
 'sshop': dict(name='サン・ペドロ市場', ico='🥔', tip=['サン・ペドロ市場', 'ジュース・芋・薬草'], amb='cafe'),
 'shotel': dict(name='モナステリオ', ico='🏨', tip=['モナステリオ', 'もと修道院のホテル・300年の木がある中庭'], amb='room'),
 'sharbour': dict(name='石のかべの旧市街', ico='🪨', tip=['石のかべの旧市街', '十二角の石・織物・工房の坂・サクサイワマン・星'], amb='rom-street'),
 'sbridge': dict(name='マチュピチュへの列車とバス', ico='🚆', tip=['列車とバス', 'オリャンタイタンボの駅・谷の列車・村のバス'], amb='train'),
 'sbondi': dict(name='マチュピチュ', ico='⛰️', tip=['マチュピチュ', '門・雲の見はらし・道をふさぐリャマ'], amb='nbo-savanna'),
 'scheck': dict(name='チェックイン', ico='🎫', tip=['チェックイン', 'リマで乗りかえて、マイアミへ'], amb='lounge'),
 'sexit': dict(name='保安検査', ico='🛃', tip=['保安検査', '物に話しかける係の人'], amb='lounge'),
 'sgate': dict(name='搭乗口', ico='🛫', tip=['搭乗口', '霧と、鳴らない笛'], amb='lounge'),
 'strs': dict(name='アルパカの服の店', ico='🧣', tip=['アルパカの服の店', '染めていない、毛のままの色'], amb='lounge'),
}
MODE_TITLES = dict(arr='到着の通路・荷物・タクシー・旧市街へ', city='カフェ・市場・ホテル', dep='チェックインから搭乗口まで', opt='石のかべ・マチュピチュへの旅・空港の寄り道')
GATE_MENU = ('Go through security', 'Help the new man', 'This is the security line. What will you do?')

# zone・tags は、道で会う人の話題の決まり(enc1227_data)と同じ
BGS = {
 'corridor': dict(ja='到着の通路', wall='#dcdcd4', floor='#a8a9a6', out=False, tr=True, zone='hall', tags='G', look='クスコの空港の1階、到着の通路。小さめの空港。矢印の案内板、荷物の受け取りへ続く自動ドア。窓の外に、ぐるりと山。入国審査の窓口は描かない'),
 'bags': dict(ja='荷物の受け取り', wall='#d6d8d6', floor='#9fa19e', out=False, tr=True, zone='hall', tags='G', look='1階の荷物の受け取り。回る台は2つか3つだけ。毛布や大きな布の荷物、緑のスーツケースが2つ'),
 'taxidesk': dict(ja='公式タクシーの窓口', wall='#e2d9c6', floor='#a39d90', out=False, tr=True, zone='hall', tags='XG', look='到着ホールの公式タクシーのカウンター。紙のたば、青いいすが1つと木のいすが1つ。うしろに両替の窓口。会社のマークは描かない'),
 'carstop': dict(ja='空港の車乗り場', wall='#a7cfe8', floor='#a5a29a', out=True, tr=True, zone='stop', tags='GC', look='空港の出口の前。白い古い小型車が1台、よくみがいてある。うしろに茶色と緑の山なみ、強い日ざしと白い雲'),
 'hall': dict(ja='到着ロビー', wall='#e4dccb', floor='#a9a598', out=False, tr=True, zone='hall', tags='SXG', look='到着ロビーの待ついす。便の画面、ガラスの自動ドア。ガラスのむこうは、うすい朝の霧'),
 'iperu': dict(ja='観光案内の窓口', wall='#e9d9b8', floor='#a9a294', out=False, tr=True, zone='hall', tags='XG', look='1階の観光案内の窓口。大きな地図、赤い丸がいっぱいの紙の地図、ペン立て。公のマークは描かない'),
 'railoffice': dict(ja='列車の切符の窓口', wall='#3f6a94', floor='#a3a19a', out=False, tr=True, zone='hall', tags='XG', look='1階の、マチュピチュ行きの列車の切符の窓口。青いかべ、谷と列車の絵(会社のマークなし)、時計、切符の機械'),
 'upcafe': dict(ja='空港2階の食堂', wall='#efe0c4', floor='#b08a5c', out=False, tr=True, zone='airfood', tags='FSXV', look='空港の2階の食堂。木のテーブル、湯気の立つスープ、大きな窓いっぱいに山'),
 'coffee': dict(ja='スリー・モンキーズ・コーヒー', wall='#e8e2d6', floor='#a07d58', out=False, zone='cafe', tags='FMSX', look='Three Monkeys Coffee。かざりの少ない今風の店。木のカウンター、いろいろないれ方の道具、豆の入った3つのびん、大きなスピーカー(店のマークは写さない)'),
 'coffeewin': dict(ja='スリー・モンキーズ 窓ぎわ', wall='#ddd3c0', floor='#96734f', out=False, zone='cafe', tags='FSX', look='同じ店の窓ぎわの席。小さな木のテーブル、コーヒーのカップ、窓の外に石だたみの道と人の足'),
 'juice': dict(ja='サン・ペドロ市場 ジュース', wall='#d9b06a', floor='#a59a88', out=False, zone='foodmarket', tags='FRXG', look='1925年からの Mercado San Pedro。波形の鉄板の屋根と木の骨組み。ジュースの売り場の列、果物の山、台の上のミキサー、背の高いいす'),
 'tubers': dict(ja='サン・ペドロ市場 芋', wall='#c9a57a', floor='#9a8f7e', out=False, zone='foodmarket', tags='FXG', look='同じ市場の芋の売り場。黄色・むらさき・赤・黒の、形のちがう芋を布の上にならべてある。大きな麻袋、はかり'),
 'herbs': dict(ja='サン・ペドロ市場 薬草', wall='#a9b48a', floor='#978f7f', out=False, zone='market', tags='HG', look='同じ市場の薬草の売り場。ひもでしばった緑のたば、ほした葉の入った布袋、天井からの光'),
 'lobby': dict(ja='モナステリオ ロビー', wall='#e6d3ac', floor='#8c5a3a', out=False, zone='lobby', tags='XS', look='Belmond Hotel Monasterio のロビー。1595年からの修道院の石のアーチ、木のとびら、古い大きな絵(実在の作品は写さず、わくと色だけ)、木の机のフロント'),
 'room': dict(ja='モナステリオ スーペリアルーム', wall='#efe3c8', floor='#8a5f3e', out=False, zone='private', look='Monasterio の Superior Room。窓のまわりに手がきの絵のふちどり、緑の雨戸、窓の外は家々の屋根。大きなベッド、角に濃い色の木の戸棚、かべのくぼみに机といす、横に素朴な木のとびら、暖房、奥に大理石の浴室'),
 'cloister': dict(ja='モナステリオ 中庭', wall='#d8c49a', floor='#7da35c', out=True, zone='garden', tags='STPC', look='石のアーチの回廊にかこまれた中庭。芝生、日よけのかさのついた席、まんなかに樹齢300年のセドロの大木が1本(日本の杉とは別の木)'),
 'stonelane': dict(ja='十二角の石の道', wall='#8f8a80', floor='#a39a8a', out=True, zone='street', tags='PQN', look='アトゥン・ルミヨック通り。大きな灰色の石がすきまなくかみ合ったインカのかべ、目の高さに十二角の石。上は白いかべと木のバルコニー。石の前にガラスは描かない'),
 'textile': dict(ja='伝統織物のセンター', wall='#e8d8b8', floor='#9d7a52', out=False, zone='shop', tags='HP', look='Centro de Textiles Tradicionales del Cusco。床で腰ばたを織る場所、赤・青・黄の糸の玉、かべいっぱいの織物、糸をつむぐ道具'),
 'sanblas': dict(ja='サン・ブラスの坂', wall='#ece6da', floor='#a2988a', out=True, zone='street', tags='PCQ', look='サン・ブラスの急な石だたみの細い坂。白いかべと青いとびら、木彫りの工房の戸口、木くずのついた段、遠くに屋根と山'),
 'saqsa': dict(ja='サクサイワマン', wall='#a4cdea', floor='#8fae62', out=True, zone='sight', tags='PCK', look='サクサイワマンの遺跡。人の背の倍もある石が、ぎざぎざに3段。前に広い草地、下にクスコの赤い屋根、大きな白い雲'),
 'dome': dict(ja='プラネタリウムの庭', wall='#1c2444', floor='#3d4a3a', out=True, night=True, zone='sight', tags='P', look='夜の Planetarium Cusco の庭。小さなまるい屋根の建物、望遠鏡2台、星空に天の川、その中の黒いリャマの形、はしに細い三日月'),
 'ollanta': dict(ja='オリャンタイタンボの駅', wall='#a9cbe0', floor='#a59f92', out=True, tr=True, zone='station', tags='SGA', look='谷の小さな駅のホーム。青い列車(会社のマークなし)、荷物をあずける窓口、すぐうしろに切り立った山と段々畑'),
 'train': dict(ja='谷を走る列車', wall='#5f8a78', floor='#6b5a48', out=False, tr=True, zone='ride', tags='SVP', look='Vistadome のような列車の中。天井まで続く大きな窓、むかい合わせの席と小さなテーブル、窓の外は深い谷と白い川と緑の山'),
 'busline': dict(ja='ふもとの村のバス乗り場', wall='#9fc2b2', floor='#9b968c', out=True, tr=True, zone='stop', tags='GUA', look='マチュピチュのふもとの村。川ぞいの道、緑と白の小型バス、店の前をこえてのびる列、頭の上まで緑の山'),
 'mpdoor': dict(ja='マチュピチュの門', wall='#b7cfc4', floor='#a49b8b', out=True, zone='booth', tags='LGT', look='マチュピチュの入口。券を見る窓口が2つ、列のさく、持ちこめない物の絵の案内板、石の細い道がカーブの先へ消えている。遺跡はまだ見えない'),
 'mpview': dict(ja='マチュピチュの見はらし', wall='#e6ecec', floor='#86a866', out=True, zone='nature', tags='VPC', look='上の段からのマチュピチュ。半分は白い雲、雲の切れ間に石の家と段、おくに高くとがった山(ワイナ・ピチュ)。手前は短い草の段'),
 'mpterrace': dict(ja='マチュピチュの段々畑', wall='#b9d8dc', floor='#7fa757', out=True, zone='nature', tags='VPC', look='石で組んだ段々畑のわきの細い道。まんなかに茶色と白のリャマが1頭、まつげが長い。草、石のかべ、下に深い谷'),
 'checkin': dict(ja='チェックイン', wall='#e3dccd', floor='#a6a49c', out=False, tr=True, zone='hall', tags='LXG', look='1階のチェックインのカウンターの列。はかり、案内板、ガラスのむこうに山なみ'),
 'security': dict(ja='保安検査', wall='#d3d7d9', floor='#9b9c99', out=False, tr=True, zone='booth', tags='LG', look='保安検査。トレーの流れる台、金属をさがす門、長い列のさく'),
 'gate': dict(ja='搭乗口', wall='#dfe0da', floor='#a3a29c', out=False, tr=True, zone='hall', tags='SXG', look='搭乗口の待合のいす。大きな窓、霧がはれかけた滑走路と山、赤ちゃんをだいた人のいるいす'),
 'alpacashop': dict(ja='アルパカの服の店', wall='#eadfca', floor='#a9855f', out=False, tr=True, zone='airshop', tags='HXG', look='保安検査のあとの服の店。白・茶・灰色・黒の、染めていない色のセーターが積まれた木の棚、耳つきの灰色のぼうし、茶色のマフラー、織物(会社のマークなし)'),
}

def P(ja, en, g, art, mood, look): return dict(ja=ja, en=en, g=g, art=art, mood=mood, look=look)

PEOPLE = {
 'walker': P('到着の通路の係員', 'Airport staff', 'f', 'n1218h118-l_askme', '「空港でいちばんおそい女」がじまん。だれよりもゆっくり歩く', '到着の通路の係員(女・制服・手をうしろで組む)'),
 'pointer': P('ドアを指さす係員', 'Airport guard', 'm', 'n1221h177-b_gchange', '一日じゅう指さしている。無表情で、少しさびしい。娘には仕事をかくしている', '通路の係員(男・制服・うでをのばしてドアを指す)'),
 'bridesister': P('緑のかばんの旅行者', 'Traveler', 'f', 'n1218h154-n_gct', '姉の結婚式のくつを運ぶ心配性。くつに話しかける', '旅行者(女・こまった顔・かどのこわれた緑のかばん)'),
 'taxidesk': P('タクシー窓口の係', 'Taxi desk staff', 'f', 'n1218h201-l_mdesk', '客引きをにらみ返す門番。ぶっきらぼうで、いちばん頼れる', 'タクシー窓口の係(女・黒い上着・うで組み・紙のたば)'),
 'driver': P('古い車の運転手', 'Taxi driver', 'm', 'n1218h201-l_cab', '20年いっしょの車「セニョーラ」を家族のように大事にする', '運転手(男・上着・布で車をみがく)'),
 'groom': P('あした結婚する人', 'Man with flowers', 'm', 'n1218h118-l_cko', '夜明け前から、花たばと「はい」の練習。緑のかばんの旅行者の、姉の結婚相手', 'あした結婚する人(男・黒い上着・少ししおれた小さな花たば)'),
 'iperu': P('観光案内の係', 'Tourist desk staff', 'f', 'n1219h170-s_wharf', '全部教えたくて、がまんできない。地図が赤い丸だらけ', '観光案内の係(女・めがね・赤いペンと地図)'),
 'railsales': P('列車の窓口の係', 'Train ticket staff', 'm', 'n1217h170-m_mouth', 'きちょうめん。むずかしい駅名を、みんなに言わせたい', '列車の窓口の係(男・ベスト・切符と時計)'),
 'soupwoman': P('空港の食堂の人', 'Restaurant staff', 'f', 'n1218h154-n_brk', '着いた日の大盛りは、ぜったいに出さない。母親のような「だめ」', '食堂の人(女・前かけ・メモ帳)'),
 'newguy': P('初日の係員', 'New security staff', 'm', 'n1217h118-f_museum', '働きはじめて8分。声も手もふるえる。すなおによろこぶ', '保安検査の新人(男・新しい制服・紙を両手で持つ)'),
 'barista': P('コーヒーの店員', 'Barista', 'm', 'n1217h185-f_tbill', '豆の話になると止まらない。「ふつう」という言葉にきずつく', 'コーヒーの店員(男・ぼうしと前かけ・豆のびん)'),
 'farmer': P('コーヒー豆の農家の人', 'Coffee farmer', 'm', 'n1221h154-b_pmahout', '自分の豆を飲む顔を見に、夜のバスで来た。はずかしがりで心配性', 'コーヒー農家の人(男・つばの広いぼうし・日焼けした手)'),
 'student': P('ケチュア語を習う学生', 'Student', 'f', 'n1218h116-l_hill', 'おばあさんの言葉を、1日3つずつ取りもどしている', '学生(女・しまのシャツ・スマホを耳に)'),
 'juicelady': P('ジュースの店の人', 'Juice stand owner', 'f', 'n1218h118-l_nata', 'だれでも「わたしの王さま」とよぶ。声が大きく、市場じゅうに実況する', 'ジュースの店の人(女・白い前かけ・果物とミキサー)'),
 'potatolady': P('芋売りのおばあさん', 'Potato seller', 'f', 'n1219h154-s_stroll', '芋の名前を200知っている。芋には冗談を言わない', '芋売りの年配の人(女・カーディガン・前かけに芋)'),
 'herblady': P('薬草の店の人', 'Herb seller', 'f', 'n1218h118-l_belem', '静かで、よく見ている。先に聞く人には心を開く', '薬草の店の人(女・前かけ・緑の草のたば)'),
 'front': P('モナステリオのフロント', 'Hotel front desk', 'f', 'n1218h154-l_front', 'いつも小さな声。中庭の木に毎日あいさつする、まじめなユーモア', 'モナステリオのフロント(女・紺の制服・鍵)'),
 'nightporter': P('夜の係', 'Night porter', 'm', 'n1218h170-n_bell', '9年、夜だけ働く。一行で終わるお話を、ひと晩にひとつ', '夜の係(男・制服・毛布をかかえる)'),
 'gardener': P('中庭の庭師', 'Gardener', 'm', 'n1218h154-n_park', 'ハチドリに2年片思い。花になりきる方法を研究中', '中庭の庭師(男・作業着・ホース)'),
 'stoneguard': P('石の道の見回りの人', 'Stone guard', 'm', 'n139h114-sec_n1', '毎日「11」と言われる。石を守っている理由を、静かに話す', '見回りの人(男・紺の制服・両手はうしろ)'),
 'weaver': P('織り手', 'Weaver', 'f', 'n1221h185-b_pcafe', '手は止めず、口は短い。その日の気持ちを布に織りこむ', '織り手(女・赤い上着と黒いスカート・腰に帯・織物)。土地の服は写真で確かめ、かざりにしない'),
 'carver': P('木彫りの職人', 'Wood carver', 'm', 'n1217h116-z_alley', 'つかれた顔をさがしている。父の工房をついだ', '木彫りの職人(男・前かけ・彫刻刀と木の人形)'),
 'teacher': P('遠足の先生', 'School teacher', 'm', 'n1217h116-m_guide', '23人を何度も数える。かれた声で、まだ授業をあきらめない', '遠足の先生(男・ぼうし・名簿)'),
 'skyguide': P('星の案内の人', 'Star guide', 'f', 'n1217h154-f_goethe', '明るい星より、暗いところが好き。子どものころは暗がりがこわかった', '星の案内の人(女・厚い上着・赤い小さなライト)'),
 'stationstaff': P('駅の荷物の係', 'Station staff', 'f', 'n152h114-rail', 'あずかった荷物に名前をつける。早口で、手ぎわがいい', '駅の荷物の係(女・制服・荷物の札)'),
 'buslady': P('バスの列の係', 'Bus line staff', 'f', 'n1218h201-l_bus', '早足で列をさばく。運転手の弟がじまん', 'バスの列の係(女・制服・切符を切る道具)'),
 'steward': P('列車の乗務員', 'Train steward', 'm', 'n1217h118-f_checkout', '飲み物は得意、ショーは苦手。ドアにぶつかるのがこわい', '列車の乗務員(男・ベスト・セーターを2枚)'),
 'gateman': P('マチュピチュの門の係', 'Gate officer', 'm', 'n153h114-guide', '「だめ」と言うのがつらくて眠れない。最後の一言だけ、うれしそう', '門の係(男・制服・券を読む機械)'),
 'cloudlady': P('年配の旅の人', 'Old traveler', 'f', 'n1219h154-s_hat', '写真を30年、冷蔵庫にはってきた。待つのが上手', '年配の旅の人(女・雨の上着・かばんを前に)'),
 'parkwoman': P('遺跡の係の人', 'Park warden', 'f', 'n1218h185-l_park', 'リャマを同僚とよぶ。せかして失敗したことがある', '遺跡の係の人(女・緑の上着・無線機)'),
 'checkin': P('チェックインの係員', 'Check-in staff', 'f', 'n1218h154-l_card', 'かばんを人のように話す。ふくらんで帰る人を見るのが好き', 'チェックインの係員(女・制服とスカーフ・会社のマークなし)'),
 'security': P('保安検査の係員', 'Security staff', 'm', 'n262h118-hnd_immig', 'はさみや鍵に話しかける。冗談には、冗談だと言いそえる', '保安検査の係員(男・制服・手ぶくろ)'),
 'musician': P('ケーナを吹く人', 'Musician', 'm', 'n1218h154-l_fado', '吹きたいのをがまんしている。弟の誕生日へ向かう', 'ケーナを吹く人(男・黒いシャツ・細長い布の袋)'),
 'alpacalady': P('アルパカの店の人', 'Alpaca shop staff', 'f', 'n1217h185-f_night', 'さわった人の「おおお」を集めている。毛の色を、だれかの背中の話として話す', 'アルパカの店の人(女・ベスト・たたんだセーター)'),
}

FRIEND = dict(name='Killa', g='f', art='n1218h116-l_bridge', head=116, look='友達キリャ(女・長いかみ・紺色の織りかけの布・小さな糸つむぎの道具)',
 sig=("Go slowly. The moon does, and she always arrives.", "ゆっくりでいいよ。月もそうだけど、いつもちゃんと着くから。"),
 ask=("May I have your number? I will send you one star a night.", "番号、教えてくれる？ひと晩にひとつ、星を送るね。"),
 bye_jp='あなたの星を、ひとつとっておくね。', nice=("Thank you. I will remember your night sky.", "ありがとう。あなたの夜空、忘れません。"),
 react=[("Good. Now you are in my phone, under M, for moon friends.", "よし。わたしのスマホの、「月の友だち」のところに入れたよ。"), ("Yes. Quiet people need friends who talk.", "うん。静かな人には、よく話す友だちが要るの。"), ("Then I must finish it. Here is my number.", "それなら、しあげなくちゃね。これが、わたしの番号。")],
 persona="Quiet and funny in very few words. Learning to weave the night sky. Loves stars and textiles. Says 'Allillanchu?' and never hurries.",
 # マイアミの担当(nc_mia.py の VISITOR)の便りと同じ文
 chat={'msgs': ['Allillanchu? It is Killa. I am in Miami. The air here is so thick that I could weave it.', 'I am on the beach, by the pink tower. I am waiting for the moon. Come and hold a thread for me.', 'The rain here is very quick. If someone says You can stand under here, say: Thank you, you are very kind!'], 'cands': ['I will hold the thread!', 'I am coming to the pink tower!', 'Thank you, you are very kind!'], 'react': [(['thread', 'hold', 'weave', 'moon'], 'Good. You have kind hands. Not fast, but kind.'), (['come', 'coming', 'sure', 'yes', 'ok', 'okay', 'great', 'beach', 'tower'], 'I will wait. Waiting is half of weaving.'), (['rain', 'umbrella', 'kind', 'thank', 'thanks'], 'Yes. Wet wool is heavy, and it smells like a sheep.')], 'dflt': 'I will think about that for three days.', 'bye': 'I will leave the last row open for you.', 'afterT': 'You are dry. Good. My cloth is a little jealous.', 'afterE': 'Your knot is an island now. Every sea needs one.'},
 reunion=dict(
  hi=[("Allillanchu? It's me, %s. I saw your orange scarf first.", [("Allillanmi! It is really you!", "The best ones are quiet."), ("Killa! You are so far from home!", "The moon is, too. She is fine.")]),
      ("%s here. Don't sit down yet! ...Okay. No sky on this chair.", [("Ha ha! You remember!", "I check every chair now."), ("How is your cloth?", "It has four stars. Two look like stars.")]),
      ("I was looking up, and there you were. It's %s.", [("I'm not a star!", "No. But you are easy to find."), ("Allillanchu, Killa?", "Allillanmi! You kept my words.")])],
  ask=[("Did you look at the sky last night?", [("Yes, for a minute.", "One minute is a good start."), ("No, I fell asleep.", "It's okay. It will be there tonight.")]),
       ("What is the slowest thing you did today?", [("I ate breakfast slowly.", "Then you are a little bit from Cusco."), ("Nothing. I was in a hurry!", "Then walk to that corner with me. Slowly.")]),
       ("Which color will you remember from this city?", [("Blue, like the sky.", "I will put a little in my cloth."), ("The red roofs.", "Red is hard to make. Good choice.")])],
  bye=[("Paqarinkama. Till tomorrow, somewhere.", "Paqarinkama, Killa!"), ("Go slowly. The moon does, and she always arrives.", "I will! See you!"), ("I have to go. I am never late, only slow.", "Ha ha! Bye, Killa!")]),
)
# クスコに遊びに来ている友達(前の町リマの友達)
VISITOR = dict(name='Mateo', city='Lima', g='m', art='n1221h131-b_riverside', head=131, look='友達マテオ(男・短いかみ・白いシャツ・肩に小さなリュック)',
 trouble_at='quarantine1', trouble_who='Man with car keys', trouble_art='n1218h154-n_bridge', event_at='x_saqsa',
 sig=("Eat first, surf later. Chévere!", "まず食べて、波乗りはあと。チェベレ！"),
 persona="Easygoing surfer from Lima who is learning to cook. Always hungry. Says 'Chévere!' He is out of breath in Cusco and laughs about it.",
 chat=dict(msgs=["Chévere! It is Mateo from Lima. I am in Cusco now, and I can't run!", "I am going up to the giant stones, very slowly. Come and look at the clouds with me!", "At the airport, a man may say Taxi, my friend. Say: No, thank you. We have a car!"],
   cands=["I will come and look at the clouds!", "No, thank you. We have a car!", "Walk slowly, Mateo!"],
   react=[(['cloud', 'clouds', 'look', 'stones'], "Great! Bring your eyes and a snack."), (['come', 'sure', 'yes', 'ok', 'okay', 'great'], "Chévere! See you up there, slowly!"), (['car', 'taxi', 'slowly', 'thank', 'thanks'], "Perfect. You sound like you live here!")],
   dflt="Ha ha! See you up there!", bye="Save me some soup!", afterT="You asked at the right desk. Nice!", afterE="Best clouds of my life. Now, where is lunch?"),
 reunion=dict(
  hi=[("Chévere! It's %s! I took one hill, and the hill won.", [("Mateo! Breathe!", "I am! It's a full-time job!"), ("Allillanchu, Mateo?", "Allillanmi! See? I'm learning!")]),
      ("King! Lulu! It's %s from Lima! Did you eat yet?", [("Yes, but I can eat again!", "That's why we are friends!"), ("Not yet!", "Then why are we standing here?")]),
      ("I know that orange scarf! It's %s!", [("How are the waves, Mateo?", "No waves here. Only stairs!"), ("You climbed all the way up!", "My legs are still asking why!")])],
  ask=[("What is the best thing you ate here?", [("The soup.", "The soup! I want to meet the cook."), ("The potatoes.", "Which one? There are thousands!")]),
       ("Can you walk and talk at the same time here?", [("Yes, now I can.", "Teach me! I can only do one."), ("No, not yet.", "Good. Then let's sit and talk.")]),
       ("What does that cloud look like to you?", [("A fish.", "With lemon, please!"), ("Just a cloud.", "Lulu says that, too!")])],
  bye=[("I smell bread. I have to go!", "Go! Slowly!"), ("Eat first, surf later. Chévere! See you!", "See you, Mateo!"), ("I'll go down now. Down is my favorite direction!", "Ha ha! Take care!")]),
)
FRONT_LETTER = ("Mr. King, one more thing. A letter is waiting for you. It climbed the hill, too.", "キングさま、もうひとつ。お手紙が、お待ちしておりました。この子も、坂をのぼってきたんです。", "You're welcome. It rested on my desk for a day, like everybody else.", "どういたしまして。みなさまと同じで、机の上で1日、休ませておきました。")

LOCAL_FIN = {'bye': ["Paqarinkama!", "Go slowly!"], 'thanks': ["Sullpayki!"]}
BREAK = [('shop1', 'nokanpe', [3]), ('hotel1', 'nokanpe', [1]), ('dep_checkin1', 'nokanpe', [1]), ('dep_gate1', 'nokanpe', [1])]
NAMES = dict(person='Killa / Mateo / Carlos / Olivia / Tony', place='Cusco / Machu Picchu / Miami / Ollantaytambo / Japan', brand='Monasterio', people='',
             local='allillanchu / allillanmi / sullpayki / tupananchiskama / paqarinkama / llan / tay / lucuma / despacio / señora / maestro')
DREAM_TIP = ('In Cusco, many people speak Quechua. Someone may ask, "Allillanchu?" It means "How are you?" You can answer, "Allillanmi."', 'クスコには、ケチュア語を話す人がたくさんいるよ。「アリリャンチュ？」は「元気ですか」。「アリリャンミ」（元気です）って答えられるんだ。')
FACTS = ["More than four thousand kinds of native potatoes grow in the Andes.",
         "In the Milky Way, the Incas gave names to the dark shapes, too. One of them is a llama.",
         "Each weaving village near Cusco has its own patterns."]
FACT_SRC = ['https://cipotato.org/potato/native-potato-varieties/', 'https://howtoperu.com/answers/cusco-planetarium-and-stargazing-tours-a-low-effort-evening-activity-before-day-trip/', 'https://thekindcraft.com/cusco-peru-textiles-cttc/']
STAYREF = dict(t24='Twenty-four hours up here first, please. Come back after {T}. And walk, do not run.', arr='You have just arrived! Your legs are still in Lima. Go and sit in the sun.',
               tom='Not today. Your plane is tomorrow. Tonight there are stars.', later='You are early. The fog is still asleep, too. Come back later, please.', again='You again! Not today. But you walk more slowly now. Very good.')

TEACHERS = dict(
 f=dict(name='Olivia', voice='en-GB-OliviaNeural', trait='ゆっくり歩く人。戸口や扉を数えるのが好き', **{'from': 'England'}, line=[
   "Come in. I'm Olivia. Sit before you speak. That's how we begin.", "I'm from a flat town in England. No hills at all! And you?", "Japan! So you have mountains. You were ready for this place.",
   "All the way around the world? And I get tired going to the market.", "Lovely. One small sentence at a time, like stairs.", "Go gently. Count a door or two for me."]),
 m=dict(name='Tony', voice='en-US-TonyNeural', trait='もと長距離バスの運転手。声は大きいが、ここで「ゆっくり」をおぼえた', **{'from': 'Chicago'}, line=[
   "Hey, hey! I'm Tony! Don't mind the hat, it has ears.", "I'm from Chicago. I drove a bus. Now I walk. You?", "Japan! I hear your buses are on time. I'm jealous.",
   "The whole world! What a route! Who's driving?", "That's it. Say it short, say it proud.", "Mind the step, folks! And come back soon!"]))

# (語, 絵が無いときの絵文字, 形, 組, 日本語の意味=報告用)
WORDS = [
 ('drawer', '🗄️', 'a', 'A', '引き出し'), ('bumps', '🥔', 'pl', 'A', 'でこぼこ'), ('glue', '🧴', 'mass', 'A', 'のり'), ('tongue', '👅', 'a', 'A', '舌'), ('collar', '👔', 'a', 'A', 'えり'), ('eyelashes', '👁️', 'pl', 'A', 'まつげ'), ('eyebrow', '🤨', 'an', 'A', 'まゆ毛'),
 ('bundle', '🌿', 'a', 'B', 'たば'), ('knot', '🪢', 'a', 'B', '結び目'), ('sawdust', '🪵', 'mass', 'B', '木くず'), ('braids', '👧', 'pl', 'B', '三つ編み'), ('dirt', '🟤', 'mass', 'B', '土'), ('broth', '🍲', 'mass', 'B', 'だし・スープ'), ('beak', '🐦', 'a', 'B', 'くちばし'),
 ('loom', '🧵', 'a', 'C', 'はた織りの道具'), ('weaver', '🧶', 'a', 'C', '織り手'), ('spindle', '🪀', 'a', 'C', '糸をつむぐ道具'), ('dye', '🎨', 'mass', 'C', '染料'), ('cedar', '🌳', 'a', 'C', 'セドロの木'), ('constellation', '✨', 'a', 'C', '星座'), ('crescent', '🌙', 'a', 'C', '三日月'),
 ('boulder', '🪨', 'a', 'D', '大きな岩'), ('valley', '🏞️', 'a', 'D', '谷'), ('ridge', '⛰️', 'a', 'D', '山の背・尾根'), ('footpath', '🥾', 'a', 'D', '細い道'), ('crown', '👑', 'a', 'D', '王冠'), ('nostrils', '👃', 'pl', 'D', '鼻の穴'),
]
DRINKS = [('a hand-poured coffee', 'hand-poured coffee', '☕'), ('a coffee with milk', 'coffee with milk', '🥛'), ('a muna tea', 'muna tea', '🌿')]
CAFE_SAY = [("Hello! The music is loud, so speak up! What can I get you?", "Here you go. One {d}. Let it cool, slowly.", "So, how is the {d}? What do you taste?", "Come back when you want another valley!"),
            ("Hey, the bean people! What is it today?", "One {d}. New beans, and they are in a good mood.", "Do you taste something new? Take your time.", "I'll write that on my sign. See you!"),
            ("My favorite noses are back! What will you smell today?", "Here. One {d}, and I drew a small llama for you.", "It looks like a dog? It is a llama. Look again.", "Next time, I will draw the ears better!")]
MENU_Q = "And what goes with it?"
ACK = ["Oh, nice and slow!", "Tell me more.", "That is so Cusco!", "Really? In this thin air?", "I can see it.", "What a good day!", "Ha, I know that hill!", "You remembered that!"]
TOPICS = ["Which hill made you stop today?", "Did you find all twelve corners?", "What did your coffee smell like?", "Did you meet a llama?", "Which potato would you like to be?",
          "What did you see when the clouds opened?", "Did you say a word in Quechua?", "What warm thing did you put on tonight?", "Which color of thread did you like?", "What did you hear in your quiet hotel?"]

STALK = dict(
 sets={2: [('hello', "Do you come here a lot?", "Every day. My legs come alone now.", "Smart legs!"), ('seat', "Is this seat free?", "Yes. It only looks busy because of my hat.", "Thank you. Nice hat!")],
       3: [('tips', "How do you walk up these hills?", "I stop for the view. Even when there is none.", "Ha ha! I will do that, too."), ('local', "Did you grow up here?", "Yes, on the steepest street. My mother threw me my lunch.", "Did you catch it?"), ('weather', "Is it going to rain?", "Look at that dog. He is going home. So, yes.", "I trust the dog.")],
       4: [('wait', "Are you waiting for someone?", "My brother. He said five minutes, one hour ago.", "Then he is almost here!"), ('praise', "I like your blanket.", "My aunt wove it. She says it remembers her.", "It has beautiful colors."), ('hello', "How is your day going?", "Good. I went up the hill, and I came down again.", "That is a full day!"), ('place', "What is that bell?", "That one is for lunch, I think. I hope.", "I hope so, too!")],
       5: [('place', "Who lives behind that blue door?", "A man with seven clocks.", "Is he always on time?", "Never. Every clock is different.", "I want to meet him!"),
           ('weather', "How is it hot and cold on the same day?", "The sun is close here, and so is the night.", "What do you wear?", "Everything. Then I take it off, one by one.", "I will copy you!"),
           ('tips', "What should I do on my last day?", "Sit where you sat on your first day.", "Why the same place?", "The place is the same. You are not.", "I like that a lot."),
           ('local', "Do you know everybody here?", "No. But I know all their dogs.", "Which dog is the boss?", "The small one. Always the small one.", "Lulu will be happy to hear that!")],
       6: [('hello', "You look happy today.", "My sheep had a baby this morning.", "Really? What is its name?", "It is black, so my son says Snow.", "I love your son!"),
           ('tips', "What are you making?", "A bag for my sister. It has her river on it.", "Which river is hers?", "The one she fell into.", "She will never forget it!"),
           ('weather', "Do you like the cold nights?", "Yes. The whole family sits in one room.", "What do you do there?", "We talk about people who are not there.", "That sounds warm!"),
           ('local', "What is the best view in the city?", "My window, at five in the morning.", "What can you see?", "Smoke, roofs, and one man who is late.", "Every day the same man?")]},
 close="Good talking with you. Go slowly!",
 bye=["Stop at the corner and breathe. Bye!", "You listen well. See you!", "Say hello to a llama for me!", "Next time, tell me about your hills!", "There he is, my brother! Goodbye!"],
 first_ft=("Oh, it's you! Sit, get your breath back.", "Thank you! That hill was long."),
 talk={2: [(["And you? What brought you up here?", "It is a good hat for this cold. What brought you up here?"], "I came to see the old stones."), ("The stones! Did you count the corners of the famous one?", "Yes. I counted eleven, and then twelve."), ("Everybody says eleven first. Where will you go tomorrow?", "To Machu Picchu, on the train.")],
       3: [(["Then you will be fine. Did you go to Machu Picchu?", "Only the soup, never! Did you go to Machu Picchu?", "He is never wrong. Did you go to Machu Picchu?"], "Yes. At first, everything was white."), ("The clouds! And then?", "They opened, and nobody said a word."), ("I went once, with my school. Did you see a llama?", "Yes. He stood on the path, and we waited.")],
       4: [(["Almost! He says that, too. So, what are you taking home from Cusco?", "She will like you. So, what are you taking home from Cusco?", "Very full! So, what are you taking home from Cusco?", "We are hungry people. So, what are you taking home from Cusco?"], "A small cloth from the weaving center."), ("Good. Did you meet the person who made it?", "Yes. Her hands never stopped."), ("They never do. And what did you learn here?", "I learned to walk slowly."), ("Then you learned the most difficult thing. Where next?", "Miami. It is hot, and it is by the sea.")]})
TROUBLE = []
CITY_ASK = [("Did you find the stone with twelve corners?", [("Yes! I counted twice.", "Twice! I needed four times."), ("I found eleven.", "Ha! Me, too. Where is the last one?")]),
            ("Can you climb the hills without stopping?", [("No way!", "Same here. I love every bench."), ("Almost!", "You must be part llama!")])]
TRIP = dict(air_in='', air_out='LATAM', day_in='Cusco. Everybody walks slowly here.', day_out='Cusco. Down from the mountains to Miami today.', line='Cusco. One step, one breath.',
            night=['We landed close to the clouds. Hello, Cusco!', 'The old house said tok, tok, and we slept.'], album=['We came up to Cusco, very slowly.', 'We had a whole day near the sky.'])
STAMP = ['#7cc4ee', '................', '...........w....', '....g.....www...', '...ggg..........', '..ggggg..k.k....', '.ggGgggg.TTT....', 'ggGGgsgggTkT....', 'gGGssssggTT.....', 'GGsswsssgTTTTTT.', 'GssssssssTTwTTT.', 'GGGGGGGGGT.T.TT.', 'GGGGGGGGGGGGGGGG']
NEXT_LETTER = dict(c='Miami', f='the little coffee window', t="Hello, King and Lulu!\nI hear you are flying down from the mountains.\nIt is warm here, and the sea is very close.\nTake off your sweaters. I will keep a small coffee for you!",
                   j="キング、ルル、こんにちは！\n山の上から、飛んでおりてくるんだってね。\nこっちはあたたかくて、海がすぐそこだよ。\nセーターはぬいでおいで。小さなコーヒーをとっておくね！", jf='小さなコーヒーの窓口より')
PRAISE = ("You take your time with every word. That is how we speak up here.", "ひとつひとつの言葉に、ちゃんと時間をかけているね。ここの人の話し方だよ。")
CARL = dict(genre='思い出', item='letter', look=['💌', 'A HILL LETTER'], ja='奥さんとの思い出（クスコの坂）', have='My wife wrote this one in Cusco. Will you read it?',
            paper=['My dear, we climbed the long hill today.', 'You stopped five times, and you said, "Look at that view."', 'Three times, there was only a wall.', 'I looked at every wall with you.', 'They were the best walls in the world.'],
            thanks=[['smile', 'Only a wall! So she knew. She always knew I was tired.'], ['smile', 'The best walls in the world... Yes. Thank you for reading it.']])
MUSIC = ('quena', 'soft', 'djembe', 'アンデスの縦笛ケーナと、低い太鼓のような音')
VOICE_INTRO = '専用ロケールなし → 代替：en-US＋en-GB'
VOICE_ROWS = [('入国審査官', 'en-US-DavisNeural', '男・落ち着いた'), ('空港係員', 'en-US-SaraNeural', '女・中堅'), ('ホテル受付', 'en-GB-SoniaNeural', '女・落ち着いた'), ('カフェ店員', 'en-US-JasonNeural', '男・若手'), ('タクシー運転手', 'en-US-RogerNeural', '男・年配'), ('店員', 'en-US-MichelleNeural', '女・中堅')]
VOICE_STD, VOICE_LOCAL = ('en-US', 'en-GB', 'en-CA', 'en-AU'), ('en-US', 'en-GB', 'en-IE')

# ---- 先生とのフリートーク(試作2の形: talkq1228_data.py の行の書き方) ----
TALKQ = dict(f='''There you are! Sit first, then talk.|Hello again. You're breathing better today, I can hear it.|That's a gentle one.|I'll carry that home with me.|Oh, that suits you.
I counted the doors on my way here and forgot the number! ;; What *did* you *count* on your way here? ;; I counted the steps./I counted the dogs./I counted the doors. ;; You counted {things} on your way last time. *Did* you *count* again today? ;; Yes, I counted again. ;; but I lost the number
A lady at the market gave me a potato to hold. Only to hold! ;; What *did* you *hold* in your hands today? ;; I held a warm cup./I held a hat./I held a potato. ;; You held {something} in your hands. *Did* you *take* it with you? ;; Yes, I took it with me. ;; because I liked it
It's sunny at noon here and freezing at six! ;; What *did* you *pack* in your bag this morning? ;; I packed a jacket./I packed some water./I packed a scarf. ;; You packed {something} last time. *Did* you *pack* it again today? ;; Yes, I packed it again. ;; because the evening is cold
There's a blue door on my street, and it never opens. ;; What door *did* you *pass* on your walk? ;; I passed a blue door./I passed a tiny door./I passed an open door. ;; You passed {a door} on your walk. *Did* you *knock* on it? ;; Yes, I knocked on it. ;; but nobody came
The train follows the river all the way down the valley. ;; What *did* you *follow* on this trip? ;; I followed a river./I followed a map./I followed a llama. ;; You followed {something} on this trip. *Did* you *follow* it back again? ;; Yes, I followed it back. ;; so I was not lost
A cloud came into my garden and stayed for tea. ;; What shape *did* you *notice* in the clouds? ;; I noticed a llama./I noticed a boat./I noticed a fish. ;; You noticed {a shape} in the clouds. *Did* you *notice* a new one today? ;; Yes, I noticed a new one. ;; and it was funny
My neighbour learned one English word, and now he says it to his cat! ;; What word *did* you *teach* someone? ;; I taught a Japanese word./I taught the word hello./I taught my name. ;; You taught someone a word last time. *Did* they *say* it back? ;; Yes, they said it back. ;; and we laughed
One small rule in this house. We go up the stairs one at a time, slowly. ;; Where *do* you *slow* down? ;; I slow down on the stairs./I slow down on a hill./I slow down in a market. ;; I told you about our stairs last time. *Did* you *slow* down today? ;; Yes, I slowed down. ;; because the view was nice''',
 m='''Look who made it up the hill! All aboard!|Hey, my favorite passengers! Take any seat.|Now that's a good stop.|I'd drive a long way for that.|Ha! Put it on the map.
I said good morning to a llama. He looked at my hat. ;; What *did* you *say* to an animal? ;; I said hello./I said good boy./I said excuse me. ;; You said something nice to an animal. *Did* it *look* at you? ;; Yes, it looked at me. ;; and it walked away
My suitcase rolled down the whole street, and a dog ran after it! ;; What *did* you *chase* once? ;; I chased a bus./I chased my hat./I chased a train. ;; You chased {something} once! *Did* you *catch* it? ;; Yes, I caught it. ;; but I was so tired
My driver has a name for his car. I love that! ;; What *do* you *call* your bag? ;; I call it my friend./I call it Big Blue./I call it nothing. ;; You told me what you call your bag! *Did* you *carry* it up here today? ;; Yes, I carried it up here. ;; and it was heavy
I fell asleep on the train and woke up inside a cloud. ;; Where *did* you *fall* asleep on this trip? ;; I fell asleep on a train./I fell asleep on a bus./I fell asleep in a chair. ;; You fell asleep {somewhere} on this trip. *Did* you *miss* your stop? ;; Yes, I missed my stop. ;; but it was fine
Bought a hat with ears. I'm never taking it off! ;; What *do* you *put* on first when it gets cold? ;; I put on a hat./I put on a scarf./I put on two sweaters. ;; You put on {something warm} when it gets cold. *Did* you *put* it on this morning? ;; Yes, I put it on this morning. ;; so I was warm
I used to drive fast. Then I met this hill, and the hill said no. ;; What *did* you *do* slowly today? ;; I did my shopping slowly./I did my walk slowly./I did everything slowly. ;; You did {something} slowly last time. *Did* you *do* it slowly again? ;; Yes, I did it slowly again. ;; and it felt good
Somebody left one glove on my fence. It's waving at me! ;; What *did* you *leave* in a hotel once? ;; I left a book in a hotel./I left my hat in a hotel./I left one sock in a hotel. ;; You left {something} in a hotel once. *Did* they *send* it back? ;; Yes, they sent it back. ;; so I was lucky
House rule, folks. It's one big table, so nobody sits alone. ;; What *do* you *share* with a friend? ;; I share my snacks./I share my umbrella./I share my music. ;; You share {something} with a friend. *Did* you *share* it this week? ;; Yes, I shared it. ;; because it was too big''')
TALK_KEEP = 'llama alpaca potato potatoes door doors steps cloud clouds glove sock blanket snacks sweaters flute jacket soup'
TALK_PAST = 'count:counted hold:held pack:packed pass:passed knock:knocked notice:noticed teach:taught slow:slowed chase:chased share:shared follow:followed'
TALK_NOD = dict(f='uk', m='us')

# ---- 前の町・次の町(名前だけ)。prev2=2つ前 prev=1つ前(乗り継ぎ) next=次 ----
NEIGHBORS = dict(prev2=('マドリード', 'Madrid', -3.57, 40.49), prev=('リマ', 'Lima', -77.11, -12.02), next=('マイアミ', 'Miami', -80.29, 25.79), air='LATAM')
# リマの担当(nc_lim.py の NEXT_LETTER)と同じ手紙
THIS_LETTER = {'c': 'Cusco', 'f': 'the juice lady at the market', 't': 'Hello from Cusco, my king!\nWe are very high up, so please walk slowly.\nDrink water, eat a little, and bring a warm hat.\nI will keep a chair for you. No ice, right?', 'j': 'クスコから、こんにちは、わたしの王さま！\nここはとても高いところだから、ゆっくり歩いてね。\n水を飲んで、食事は少なめに、あたたかいぼうしを持ってきて。\nいすをひとつ、とっておくよ。氷はなし、だよね？', 'jf': '市場のジュース屋より'}

# ルルのおっちょこちょい(後半の町は2つ。寄り道の場面の、選択のない番のあと)
CLUMSY = [('x_train', 3, 'I practiced the turn, too. Now I am facing the wall.'), ('x_mp_cloud', 3, 'I said good morning to somebody. It was a coat on a rock.')]
