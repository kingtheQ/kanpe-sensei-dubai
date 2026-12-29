# -*- coding: utf-8 -*-
"""マイアミ(新しい町 4)の設定。会話は nc_mia.txt。事実の出典と確認日は research/miami.md(追記つき)。"""
CITY = dict(code='mia', page='miami', iata='MIA', ja='マイアミ', en='Miami', nat='アメリカ', land='the United States', tz='America/New_York', lat=25.79, lon=-80.29,
            T=[20, 21, 22.5, 24.5, 26.5, 28, 28.5, 28.5, 28, 26, 23.5, 21.5], H=[73, 71, 69, 67, 72, 76, 74, 76, 78, 75, 74, 74],
            ico='🦩', hotel=(340, 'USD'), map=['#bfe3dc'])

PLACES = {
 'simmig1': dict(name='入国審査', ico='🛂', tip=['入国審査', '絹の花の廊下と、顔の写真'], amb='nyc-terminal'),
 'simmig2': dict(name='荷物の受け取り', ico='🧳', tip=['荷物の受け取り', '乗りつぐ人も、ここで一度受け取る'], amb='nyc-terminal'),
 'squar': dict(name='税関の犬', ico='🐕', tip=['税関', 'かばんの前で犬がすわったら？'], amb='nyc-terminal'),
 'strain': dict(name='ビーチ行きのバス', ico='🚌', tip=['150番バス', '湾の橋をわたって、ビーチへ'], amb='nbo-outside'),
 'slounge': dict(name='色ガラスの通路', ico='🌈', tip=['色ガラスの通路', 'かべから、鳥の声と海の音'], amb='lounge'),
 'apt1': dict(name='到着側の店と窓口', ico='🥟', tip=['到着側の店と窓口', '揚げ物の店・切符の機械・待ち合わせ'], amb='nyc-terminal'),
 'scafe': dict(name='ベルサイユ', ico='☕', tip=['ベルサイユ', 'キューバのコーヒーの窓口と、鏡の部屋'], amb='cafe'),
 'sshop': dict(name='カジェ・オチョの店', ico='👕', tip=['カジェ・オチョの店', 'ポケット4つのシャツと、手がきの絵はがき'], amb='cafe'),
 'shotel': dict(name='ザ・ベッツィ', ico='🏨', tip=['ザ・ベッツィ', 'ベランダと本棚のある部屋'], amb='nyc-hotel'),
 'sharbour': dict(name='サウスビーチ', ico='🏖️', tip=['サウスビーチ', '見張りの塔・まゆ毛のあるホテル・ふしぎな玉'], amb='hnl-sea'),
 'sbridge': dict(name='リトルハバナの通り', ico='🁫', tip=['リトルハバナの通り', 'ドミノの公園・おばあちゃんのアイス・サルサ'], amb='lis-street'),
 'sbondi': dict(name='海と壁と湿地', ico='🐊', tip=['海と壁と湿地', '湾の船・壁の絵・ワニ・無料の電車・急な雨'], amb='hnl-street'),
 'scheck': dict(name='チェックイン', ico='🎫', tip=['チェックイン', '荷物と席・ダラス行き'], amb='nyc-terminal'),
 'sexit': dict(name='保安検査', ico='🎁', tip=['保安検査', '包んだおくり物は、開けて見る'], amb='nyc-terminal'),
 'sgate': dict(name='貝の廊下', ico='🐚', tip=['搭乗口への廊下', '暗い床に、青銅の貝がら'], amb='lounge'),
 'strs': dict(name='最後のコーヒー', ico='☕', tip=['カフェ・ベルサイユ', '小さなカップを5つ'], amb='lounge'),
}
MODE_TITLES = dict(arr='入国・荷物・税関・バス', city='窓口のコーヒー・シャツの店・ホテル', dep='チェックインから貝の廊下まで', opt='ビーチ・リトルハバナ・壁の絵・湿地')
GATE_MENU = ('Go through security', 'Ask about the line', 'This is the security line. What will you do?')

# zone・tags は、道で会う人の話題の決まり(enc1227_data)と同じ
BGS = {
 'flowers': dict(ja='税関へ行く、絹の花の廊下', wall='#efd9dc', floor='#a9a6a3', out=False, tr=True, zone='corridor', tags='P', look='マイアミ空港Dの3階、入国審査と税関へ行く長い廊下。かべに、色とりどりの絹の花の大きなかたまりがいくつも。実在の作品の形や言葉は写さず、花のかたまりと色だけ。明るい天井の光、つるつるの床'),
 'immig': dict(ja='入国審査', wall='#cfd8dc', floor='#a3a6a8', out=False, tr=True, zone='booth', tags='LG', look='マイアミ空港の入国審査。ガラスの付いた窓口が横にならび、台の上に小さなカメラ。列の仕切り。青みのある灰色のかべ。国の紋章は描かない'),
 'bags': dict(ja='荷物の受け取り', wall='#d9dcd6', floor='#9ea3a3', out=False, tr=True, zone='hall', tags='G', look='税関の手前の荷物受け取り。長い楕円の回転台、色のちがうスーツケース、荷物用のカート。天井は低め、白い光'),
 'customs': dict(ja='税関の出口', wall='#d5dbe0', floor='#a4a39d', out=False, tr=True, zone='hall', tags='G', look='税関の出口へ続く広い通路。低い検査台、ごみ箱、出口の両びらきのドア。床に、犬が歩くための広い場所'),
 'busstop': dict(ja='空港の駅のバス乗り場', wall='#9fd6ea', floor='#b9b6ae', out=True, tr=True, zone='stop', tags='GC', look='空港の駅(Miami Central Station)のバス乗り場。ドアの開いた市のバスの前側と運転席、車内の荷物棚が見える。青い空、ヤシの木が1本、屋根のひさし。会社のマークなし'),
 'glass': dict(ja='色ガラスの通路', wall='#e8c9d8', floor='#b7a9c4', out=False, tr=True, zone='corridor', tags='P', look='MIAムーバーの乗り場へ続く歩道。片側が、赤・青・黄・緑・オレンジの大きなガラスの板。日の光で、床に色の四角がならぶ。実在の作品の並びは写さない'),
 'carreta': dict(ja='カフェ・ラ・カレタ（到着階）', wall='#f0d9ae', floor='#b59b7a', out=False, tr=True, zone='airfood', tags='FXG', look='中央ターミナルEの1階、到着側のキューバ料理の店 Café La Carreta。ガラスのあたたかいケースに、細長い揚げ物(クロケータ)と四角いパイ(パステリート)。木目のカウンター、小さなカップの山'),
 'machine': dict(ja='空港の駅の切符の機械', wall='#cdd9dd', floor='#9a9fa1', out=False, tr=True, zone='station', tags='SG', look='空港の駅の改札前。カードを出す青い券売機が2台、ベンチ、ガラスごしの電車のホーム'),
 'meet': dict(ja='出むかえのロビー', wall='#dccfb6', floor='#aaa79c', out=False, tr=True, zone='hall', tags='XG', look='到着の出口のロビー。案内の窓口、両びらきの自動ドア、名札を持って待つ人の影。おくに、クリーム色の石に脳サンゴのようなうねり模様のあるかべ(実在の作品は写さず、石の色とうねりだけ)'),
 'window': dict(ja='ベルサイユの窓口（ベンタニータ）', wall='#f3ead2', floor='#b7a68c', out=True, zone='eatshop', tags='FG', look='1971年からのキューバ料理の店 Versailles の外の小さな窓口。クリーム色のかべに横長の窓、外へ出た細い台、銀のコーヒーの機械、指ぬきほどの小さなカップの列、立って飲む人の場所。看板の文字は描かない'),
 'mirrors': dict(ja='ベルサイユ 鏡の部屋', wall='#cfe0c6', floor='#a58a68', out=False, zone='cafe', tags='FMSX', look='Versailles の中の広い席。かべいっぱいの、ふちどりのある大きな鏡、シャンデリア、うすい緑と金、ぎっしりのテーブル。鏡の中にも席が続いて見える。人の顔は描かない'),
 'shirts': dict(ja='グアジャベラの店', wall='#e9d8bb', floor='#9c7650', out=False, zone='shop', tags='H', look='カジェ・オチョの家族の店 Havana Collection。白・水色・うすい黄色・桃色のグアジャベラ(4つのポケットと縦のひだ)が色の順にかかる棚、大きな鏡、古いラジオと白黒写真のある小さな展示の角。写真の顔は分からない大きさで'),
 'cards': dict(ja='絵はがきと絵の店', wall='#f1c79a', floor='#a37b58', out=False, zone='shop', tags='HP', look='手作りの小物の店 D&D Art Gift Shop。回る絵はがきの棚、手がきの小さな絵(ニワトリ・海。実在の絵は写さない)、おくの部屋に画台と、直している途中の額ぶち、絵筆のびん、いすが2つ'),
 'lobby': dict(ja='ザ・ベッツィ ロビー', wall='#f2ecdf', floor='#8a6243', out=False, zone='lobby', tags='XS', look='The Betsy のロビー。白いかべと白いよろい戸、こい茶色の木の床、ヤシの鉢植え、籐のいす、フロントの上に積んだ本、横の部屋にグランドピアノの影'),
 'room': dict(ja='ザ・ベッツィ ベランダの部屋', wall='#c9785a', floor='#6b472f', out=False, zone='private', look='The Betsy の Betsy Balcony(約23㎡)。テラコッタ色のかべ、クルミの木のこい茶色の床、キングサイズのベッド1台に白い寝具、くすんだ青のやわらかい掛け布、机といす、小さな本棚に本、小さな冷蔵庫、大理石の浴室と広い立ちシャワーの入口、ガラスの戸の外に中庭向きの小さなベランダと鉢植え'),
 'library': dict(ja='ザ・ベッツィ 図書室', wall='#d8cdb8', floor='#7a5438', out=False, zone='lobby', tags='SX', look='The Betsy の、いつでも開いている図書室。かべいっぱいの本棚、ひじかけいす、読書灯、小さな丸い机、床に丸めた紙がいくつか'),
 'tower': dict(ja='サウスビーチの見張りの塔', wall='#9bdcee', floor='#f0dcae', out=True, zone='beach', tags='WVPC', look='サウスビーチの白い砂浜と、桃色とクリーム色の木の見張りの塔(足の長い小屋、斜めの板の坂)。塔の上に旗のさお(旗はむらさき)。うすい緑から青へ変わる海、遠くに色のちがう塔がもう1つ'),
 'deco': dict(ja='オーシャンドライブ', wall='#a9e0ea', floor='#c9b9a4', out=True, zone='street', tags='PCT', look='朝のオーシャンドライブ。うすい桃色・水色・クリーム色のアールデコのホテルが3軒ならぶ。窓の上の横長の出っぱり(まゆ毛)、3つに分かれた正面、丸い窓、縦の飾り。手前にヤシと歩道。ホテルの名前は描かない'),
 'orb': dict(ja='大きな玉の路地', wall='#dfe7ea', floor='#b8b2a6', out=True, zone='street', tags='P', look='The Betsy の横の細い路地。3階くらいの高さで、ふたつの白い建物の間に、たまごの形の大きな白い玉がはさまっている。両がわに建物のかべ、細い空、足もとは歩行者の石だたみ'),
 'domino': dict(ja='ドミノ公園', wall='#b7dfe6', floor='#b98f6c', out=True, zone='park', tags='SPT', look='リトルハバナの Domino Park(Máximo Gómez Park)。屋根の下に四角いドミノの台が何台も、いす、木かげ、レンガ色の床、低い柵。遊ぶ年配の人たちの後ろ姿。かべの絵は描かない'),
 'azucar': dict(ja='アイスクリームの店 アスカル', wall='#f6a8b8', floor='#c9a98a', out=False, zone='eatshop', tags='FP', look='カジェ・オチョの Azucar Ice Cream。明るい色で手がきされたかべ(実在の人物や絵は写さず、花と波の模様に)、ガラスのアイスのケース、味見のスプーンのびん、コーンの山'),
 'stage': dict(ja='ボール・アンド・チェーン', wall='#6b4a63', floor='#8b6a48', out=True, zone='bar', tags='SP', night=True, look='1935年からの店 Ball & Chain の中庭。パイナップルの形をした小さな舞台、緑の葉、豆電球の光、木の床のおどる場所、太鼓とギターのいす'),
 'wynwood': dict(ja='ウィンウッド・ウォールズ', wall='#8fd0d6', floor='#b7b5ae', out=True, zone='street', tags='PC', look='壁の絵の広場 Wynwood Walls の、スプレー体験の角。大きなかべに、こちらで作った模様(しま・丸・葉っぱ。実在の作品はぜったいに写さない)、立てかけた白い練習の板、色とりどりのスプレーかん、手ぶくろの箱、芝生'),
 'bay': dict(ja='ビスケーン湾の船の上', wall='#9bd3ec', floor='#d9d2c3', out=True, zone='deck', tags='SWVPC', look='湾をめぐる船の上の階。白い手すり、長いす、半分だけの日よけの屋根。むこうに、水ぎわの大きな白い家と、ガラスのビルの町なみ、赤い鼻の小さな引き船'),
 'marsh': dict(ja='エバーグレーズ シャーク・バレー', wall='#bfe0e6', floor='#a8b06a', out=True, zone='nature', tags='VPWC', look='見わたすかぎりのノコギリ草の湿地と大きな空。舗装の細い道、止まった屋根つきのトラム、道ばたの浅い水とどろ、離れた水ぎわにワニ(丸太そっくり)、遠くに渦まきの坂のある展望塔'),
 'awning': dict(ja='雨やどりのひさし', wall='#8fa6b2', floor='#8d8a86', out=True, zone='street', tags='T', look='通りの店の、しま模様の布のひさしの下。大つぶの雨、ぬれて光る道、水たまり、向かいのパステル色の建物がぼんやり。昼でも夜でも使える暗さの空'),
 'mover': dict(ja='メトロムーバーの車内', wall='#d3e4ea', floor='#8f979b', out=False, zone='ride', tags='SV', look='中心街の高い所を走る、小さな自動の電車の中。大きな前の窓、少しのいすと手すり、窓の外にガラスのビルと湾の水'),
 'checkin': dict(ja='チェックイン（出発階）', wall='#dbe2e2', floor='#a7a59f', out=False, tr=True, zone='hall', tags='LXG', look='マイアミ空港の2階、出発のチェックイン。カウンターの列、荷物のはかり、行き先の画面(文字は描かない)、高い窓の光'),
 'security': dict(ja='保安検査', wall='#d3d8db', floor='#9b9c9a', out=False, tr=True, zone='booth', tags='LG', look='保安検査。灰色の箱の流れる台、体を調べる機械、別の台の上に、リボンをかけた箱。長い列と仕切り'),
 'shells': dict(ja='貝の廊下', wall='#e3dfd3', floor='#3f4446', out=False, tr=True, zone='hall', tags='SPG', look='Dの2階、搭乗口へ続くとても長い廊下。ほとんど黒の人造石(テラゾー)の床に、青銅の貝がらや星の形、海の生きものがちらばって光る。実在の並びは写さない。横に搭乗口のいすと大きな窓'),
 'aircafe': dict(ja='カフェ・ベルサイユ（搭乗口の近く）', wall='#ead9b4', floor='#a39a8a', out=False, tr=True, zone='airfood', tags='FXG', look='Dの搭乗口の近くの Café Versailles。小さなカウンター、銀のコーヒーの機械、小さなカップの塔、パイのケース、いすで眠そうな旅行者の後ろ姿'),
}

def P(ja, en, g, art, mood, look): return dict(ja=ja, en=en, g=g, art=art, mood=mood, look=look)

PEOPLE = {
 'flowerman': P('花の廊下の係員', 'Hallway staff', 'm', 'n1217h170-m_mouth', '絹の花の番人のつもり。まじめな顔で、毎日同じ冗談を言う', '到着の廊下の案内の人(男・紺のベスト・手で道をしめす)'),
 'officer': P('入国審査官', 'Passport officer', 'f', 'n262h133-hnd_security', 'にこりともしない。でも、人がポケットをさがすのを見るのが、ひそかな楽しみ', '入国審査官(女・紺の制服・髪をまとめる・片方のまゆだけ上がる)'),
 'bagman': P('荷物の係', 'Baggage porter', 'm', 'n1220h154-sg_porter', '顔を見て、かばんの色を当てるのが趣味。緑だけは当たらない', '荷物の係(男・赤い帽子と上着・腕組み)'),
 'dogofficer': P('税関の係官', 'Customs officer', 'm', 'n1221h177-b_gchange', '相棒のビーグルを心から尊敬。自分のまちがいは明るくみとめる', '税関の係官(男・青いシャツ・ひもの先にビーグル犬。犬の青い上着は無地)'),
 'busdriver': P('150番バスの運転手', 'Bus driver', 'f', 'n1218h201-l_bus', 'バスの全員のお母さん。声の大きさが自慢。橋の上でだけ、だまる', '市のバスの運転手(女・紺の制服・腕まくり)'),
 'liftman': P('エレベーターを直す人', 'Elevator repairman', 'm', 'n1221h131-b_riverside', '静かな所が好き。鳥の声と昼ごはんを食べる。仲間にはないしょ', '修理の人(男・作業着・サンドイッチと道具箱)'),
 'croquetagirl': P('カフェ・ラ・カレタの店員', 'Cafe staff', 'f', 'n254h118-a_mcafe', '早口で「なんか」「超」が多い。はいといいえを、いつもまぎらわしく言う', '若い店員(女・茶色の前かけ・トングと紙ぶくろ)'),
 'nurse': P('夜勤明けの看護師', 'Nurse', 'f', 'n1218h201-l_rider', '眠くて、ことばが短い。でも、見すてられない。終点まで寝て帰る', '夜勤明けの看護師(女・水色の仕事着に上着・大きな水筒・目が半分)'),
 'detective': P('案内の窓口の人', 'Information desk', 'f', 'n1218h201-l_mdesk', '迷子を「事件」とよぶ。探偵になりたい。解決したあとが、いちばんうれしい', '案内の窓口の人(女・紺の上着・小さな手帳とえんぴつ)'),
 'windowlady': P('窓口の人', 'Coffee window staff', 'f', 'n1218h118-l_belem', 'だれでも家族にしてしまう。手はとまらない。ひとりで飲む人を、ほうっておけない', 'ベルサイユの窓口の人(女・白い前かけ・銀のポット)'),
 'leaver': P('帰ると言う常連さん', 'Regular customer', 'm', 'n254h154-a_flea', '「もう帰る」と1日5回言う。話はいつも、とちゅう。さみしがり', '年配の常連(男・帽子・車の鍵・小さなカップ)'),
 'waitress': P('鏡の部屋の給仕', 'Waitress', 'f', 'n1218h154-n_brk', '背中を向けていても、鏡で全部見ている。ぶっきらぼうで、めんどう見がいい', '年季の入った給仕(女・白いブラウスと黒いスカート・えんぴつを髪に)'),
 'shirtman': P('シャツの店の主人', 'Shirt shop owner', 'm', 'n1217h116-z_alley', '目で寸法をはかる。亡くなった父の決まりを守る。口数は少なく、ひとことが重い', 'グアジャベラの店の主人(男・白いグアジャベラ・首に巻き尺)'),
 'restorer': P('絵を直す人', 'Art restorer', 'f', 'n1221h185-b_pcafe', 'うっかり者。絵の中の人を、お客さんのように話す。いつも何かをさがしている', '絵を直す人(女・絵の具のついた前かけ・耳に絵筆・鼻に青い点)'),
 'weddingdad': P('花よめのお父さん', "Bride's father", 'm', 'n1217h118-f_checkout', '心配性。おどりが苦手。泣いても「風のせい」と言いはる', '花よめのお父さん(男・きちんとしたベスト・両手にシャツ)'),
 'front': P('ホテルのフロント', 'Hotel front desk', 'f', 'n1218h154-l_front', '何でも本にたとえる。やわらかい声。読みかけの本を、いつも指ではさんでいる', 'ザ・ベッツィのフロント(女・うすい色の上着・本としおり)'),
 'housekeeper': P('客室の係', 'Housekeeper', 'f', 'n1217h193-z_bfast', 'こわがりなのに、おもしろがる。イグアナにも礼儀を求める', '客室の係(女・うすい灰色の制服・タオルの山)'),
 'poet': P('図書室の詩人', 'Poet', 'f', 'n1218h154-n_lib', '大げさ。ひとことを3日さがす。見つけると、子どものようによろこぶ', '泊まっている詩人(女・めがね・ひざに紙・えんぴつ)'),
 'decoguide': P('アールデコの案内人', 'Architecture guide', 'm', 'n1219h154-s_guide', '建物に気分があると信じている。人の顔も、まゆ毛から見る', '歩く案内の人(男・オレンジ色の旗・耳の機械)'),
 'lifeguard': P('海の見張り', 'Lifeguard', 'f', 'n1219h154-s_coast', '海から目をはなさない。同じことを何度でも言う。ほんとうは青い塔がよかった', '海の見張り(女・日よけ帽・笛・日焼けした腕)'),
 'skater': P('寝ころぶ若い人', 'Skater', 'm', 'n1218h154-n_bridge', '質問には、毎回ちがう答えを返す。のんびり屋で、感心するとすぐ負けをみとめる', '路地の若い人(男・黒い帽子・横にスケートボード)'),
 'dominoman': P('ドミノの名人', 'Domino player', 'm', 'n1221h154-b_pmahout', '勝負にきびしい。縁起をかつぐ。祖父の話になると、だまる', 'ドミノの年配の人(男・麦わら帽子・手のひらに札)'),
 'icecreamgirl': P('アイスの店の人', 'Ice cream shop staff', 'f', 'n1218h118-l_nata', '話してくれた人には大盛り。バニラだけの人をゆるさない', 'アスカルの店の人(女・白い前かけ・味見のスプーンの束)'),
 'dancehost': P('おどりの案内の人', 'Dance host', 'm', 'n1218h154-l_fado', '下手な人ほど大かんげい。「何もなし」の一拍を愛している', 'サルサの案内の人(男・黒いシャツ・白いくつ)'),
 'sprayer': P('スプレーの係', 'Spray paint artist', 'f', 'n1220h154-sg_bfly', '自分の絵も消えると知っている。手は速く、心はあっさり', 'スプレー体験の係(女・指が7色・首にマスク)'),
 'captain': P('湾の船の案内', 'Boat guide', 'm', 'n1217h123-z_boat', '冗談は2回言う。妻に頭が上がらない', '船の案内の人(男・船の帽子・マイク)'),
 'gatorguide': P('湿地の案内人', 'Everglades guide', 'm', 'n1220h154-sg_gguide', '声をひそめる。湿地を「川」とよんでほしい。ワニには敬意をはらう', '湿地のトラムの案内人(男・つばの帽子・緑のシャツ・遠くを指さす)'),
 'canelady': P('雨やどりの人', 'Lady with an umbrella', 'f', 'n1219h154-s_hat', '傘を開かない。雨がやむと、少しがっかりする', '雨やどりの年配の人(女・つえ・閉じた傘)'),
 'lawyer': P('背広の弁護士', 'Lawyer', 'm', 'n1218h118-l_cko', '完ぺきに見せたいのに、手に汗。電車をぐるぐる回って気持ちを整える', '背広の弁護士(男・赤いネクタイ・しめった紙の束)'),
 'checkin': P('チェックインの係員', 'Check-in staff', 'm', 'n1218h118-l_out', 'かばんを生きもののように話す。床に広げられた物を、全部おぼえている', 'チェックインの係員(男・制服・会社のマークなし)'),
 'security': P('保安検査の係員', 'Security staff', 'f', 'n139h114-sec_n2', 'もと花屋。包み紙をやぶるのが、何よりつらい', '保安検査の係員(女・紺の制服・うすい手ぶくろ)'),
 'announcer': P('保安検査の列の係', 'Security line staff', 'm', 'n1217h154-m_metro', 'もとラジオの人。何でも実況する。応援されるより、応援したい', '列の係(男・制服と帽子・こぶしをマイクに)'),
 'aircafe': P('カフェ・ベルサイユの店員', 'Airport cafe staff', 'f', 'n254h154-a_freddo', '子どもを5人育てた。眠い人を見ると、ほうっておけない', '搭乗口のカフェの店員(女・黒い前かけ・小さなカップの塔)'),
 'mailman': P('貝を数える人', 'Man counting shells', 'm', 'n1219h123-s_walker', 'もと郵便配達。1つもとばさないのが誇り。めがねは妻の所', '貝を数える旅行者(男・つばの帽子・リュック・下を向く)'),
}

FRIEND = dict(name='Danny', g='m', art='n1218h154-l_luzia', head=154, look='友達ダニー(男・黒い短い髪・白いグアジャベラを外に出して着る・手にコーヒーのカップがのった紙のふた)',
 sig=("Slam it down and tell me everything!", "ドミノをたたきつけて、全部話してよ！"),
 ask=("Give me your number. My mom will ask me if you ate.", "番号教えて。ちゃんと食べたかって、うちのママが絶対聞くからさ。"),
 bye_jp='おじさんたちのとなりの席、空けとくね。', nice=("Thank you. Please say hello to your four uncles.", "ありがとう。4人のおじさんたちに、よろしく。"),
 react=[("Dale! Now you are cousin number twenty-one.", "ダレ！これで、いとこの21人目だ。"), ("Yes! I will send you the sunrise, every single day.", "やった！日の出の写真、毎日送るよ。"), ("Wait, my mom is calling. She wants your number, too!", "待って、ママから電話だ。ママも番号ほしいって！")],
 persona="Talkative and warm. Plays dominoes with his four uncles and swims in the ocean every morning. Talks about his family all the time. Says 'Dale!' when something is decided. He slams his dominoes down hard.",
 chat=dict(msgs=["It's Danny! I am in Dallas now. I asked three people where the ocean is. They laughed!", "I have my grandpa's dominoes in the park on top of the road. My uncles counted every tile before I left. Come and play!", "On the train, watch your bag. If someone says it is in the aisle, say: Oh, sorry! I will move it."],
   cands=["I will come and play!", "There is no ocean there!", "Oh, sorry! I will move it."],
   react=[(['domino', 'dominoes', 'play', 'tile'], "Dale! You sit on my left. That is the lucky side."), (['come', 'sure', 'yes', 'ok', 'okay', 'great'], "Yes! I will save you a chair and a snack!"), (['ocean', 'sea', 'beach', 'no'], "No ocean! But the sky is so big that I almost swam in it."), (['move', 'bag', 'sorry', 'thank', 'thanks'], "Good. My mom says manners are free, so take two.")],
   dflt="Ha ha! I will tell my uncles you said that!", bye="I'll save you the chair next to my uncles.", afterT="You moved your bag? My mom would hug you!", afterE="You played so well that I told my uncles you lost. It is safer!"),
 reunion=dict(
  hi=[("Hey! It's me, %s! I have only one coffee today, so I have a free hand!", [("Danny! Give me that hand!", "Here! Careful, it's a little sticky."), ("Where are your uncles?", "At home, talking about my hair!"), ("You look so awake!", "I swam before breakfast. The fish say hi!")]),
      ("No way! Cousin! It's %s, from Miami! My mom said I would find you!", [("Your mom knows everything!", "Everything! It is a little scary."), ("Hello, cousin!", "Ha! You remembered! That makes it official."), ("Did you eat today?", "Hey, that is my mom's question!")]),
      ("I heard a small robot voice, and I ran! It's %s!", [("You heard Lulu?", "From two streets away! She is loud, like family."), ("You are out of breath!", "I stopped to talk to five people on the way."), ("Did you bring dominoes?", "Always. Listen to my pocket. Clack, clack!")])],
  ask=[("What time did you wake up? I saw the sun come up!", [("Very early, too.", "Then you are one of us! Morning people!"), ("Not early. Sorry!", "No problem. The sun comes back tomorrow.")]),
       ("Who did you call today? You have to call somebody!", [("I called my family.", "Good! Tell them Danny says hi."), ("Nobody yet.", "Then call now. I will hold your bag!")]),
       ("Did you share a coffee with anyone here?", [("Yes, with Lulu.", "She drinks coffee? Oh, she just holds it. Cute!"), ("No, I drank it alone.", "Alone? A coffee gets sad that way!")])],
  bye=[("I have to go. My uncle is alone with the good chair!", "Run, Danny! Save the chair!"), ("See you by the water! Slam it down and tell me everything!", "See you, cousin!"), ("Eat something! That is not me, that is my mom.", "Ha ha! I will! Bye!")]),
)
# マイアミに遊びに来ている友達(前の前の町、クスコの友達)
VISITOR = dict(name='Killa', city='Cusco', g='f', art='n1218h116-l_bridge', head=116, look='友達キリャ(女・長いかみ・紺色の織りかけの布・小さな糸つむぎの道具。くつをぬいで手に)', trouble_at='train1', trouble_who='Bus driver', trouble_art='n1218h201-l_bus', event_at='x_tower',
 sig=("Go slowly. The moon does, and she always arrives.", "ゆっくりでいいよ。月もそうだけど、いつもちゃんと着くから。"),
 persona="Quiet and funny in very few words. Learning to weave the night sky. Loves stars and textiles. Says 'Allillanchu?' and never hurries. She has never been by the sea before.",
 chat=dict(msgs=["Allillanchu? It is Killa. I am in Miami. The air here is so thick that I could weave it.", "I am on the beach, by the pink tower. I am waiting for the moon. Come and hold a thread for me.", "The rain here is very quick. If someone says You can stand under here, say: Thank you, you are very kind!"],
   cands=["I will hold the thread!", "I am coming to the pink tower!", "Thank you, you are very kind!"],
   react=[(['thread', 'hold', 'weave', 'moon'], "Good. You have kind hands. Not fast, but kind."), (['come', 'coming', 'sure', 'yes', 'ok', 'okay', 'great', 'beach', 'tower'], "I will wait. Waiting is half of weaving."), (['rain', 'umbrella', 'kind', 'thank', 'thanks'], "Yes. Wet wool is heavy, and it smells like a sheep.")],
   dflt="I will think about that for three days.", bye="I will leave the last row open for you.", afterT="You are dry. Good. My cloth is a little jealous.", afterE="Your knot is an island now. Every sea needs one."),
 reunion=dict(
  hi=[("Allillanchu? It's %s. I saw your shadow first. It walks like you.", [("Killa! My shadow says hello!", "I know. It is more polite than you."), ("How is your night sky?", "It has a sea now, and one small island."), ("I am so happy to see you!", "Me too. This is my happy face.")]),
      ("You are late. Or I am early. It is %s.", [("Were you waiting for me?", "No. I was sitting. It looks the same."), ("Sorry! We got lost!", "Good. Lost people see more."), ("Killa! You are here, too!", "Yes. The world is a small blanket.")]),
      ("I counted the stars last night, and one was missing. It is %s. I think it was you.", [("I am a star?", "A small one. But you are never on time."), ("Did you find it?", "Yes. It was behind a cloud, eating."), ("That is so kind!", "Don't tell the other stars.")])],
  ask=[("What did you hear when the city was quiet?", [("I heard the wind.", "It says the same thing to me. Hello, and goodbye."), ("It was never quiet!", "Then you must listen between the noises.")]),
       ("Is there still some thread on your sleeve? It is mine.", [("Yes, I kept it.", "Good. Now I know where you are."), ("Oh no, I lost it!", "It is all right. It's looking for you.")]),
       ("Do you still hold your cup with two hands?", [("Always. You taught me!", "Good. Then the cup is happy."), ("No. It is so warm here!", "Then do it for the cup.")])],
  bye=[("Go slowly. The moon does, and she always arrives.", "Goodbye, Killa. Slowly!"), ("I am not leaving. I am only walking in front.", "Ha ha! Then we will follow you!"), ("Look up tonight. We will see the same moon.", "I will look for her!")]))
FRONT_LETTER = ("One more thing, sir. This came for you today. A real letter, with a real stamp.", "それから、キングさま。今日、こちらが届きました。本物の切手をはった、本物のお手紙です。", "My pleasure. I did not read it. But I did smell the paper a little.", "どういたしまして。読んではおりません。紙の香りだけ、少しかぎました。")

LOCAL_FIN = {'bye': ["Dale! Bye!", "Take it easy!"]}
BREAK = [('shop1', 'nokanpe', [4]), ('hotel1', 'nokanpe', [0]), ('dep_checkin1', 'nokanpe', [1]), ('dep_gate1', 'nokanpe', [0])]
NAMES = dict(person='Danny / Killa', place='Miami Beach / Ocean Drive / Little Havana / Cuba / Florida / Everglades / Wynwood', brand='EASY Card / The Betsy / Versailles', people='Cuban / Spanish',
             local='colada / cafecito / cortadito / pastelito / pastelitos / croqueta / croquetas / guayabera / guayaberas / abuela / dale / gracias / salsa / zazaan / zabun / shito shito / allillanchu / allillanmi')
DREAM_TIP = ('In Miami, "Yeah, no" means no, and "No, yeah" means yes. Listen to the last word!', 'マイアミでは「イェー、ノー」が「いいえ」で、「ノー、イェー」が「はい」。最後の言葉を聞けばいいよ！')
FACTS = ["In Miami, one big Cuban coffee called a colada is for sharing. It comes with little cups.",
         "At Domino Park, you can watch on any day. On Fridays, visitors can play, too. Bring your ID.",
         "On Miami Beach, a purple flag means dangerous sea animals are in the water."]
FACT_SRC = ['https://www.miamiandbeaches.com/restaurants/best-cuban-coffee-shops-in-miami', 'https://www.wlrn.org/arts-culture/2025-03-11/miami-domino-park-latino-communities', 'https://www.miamibeachfl.gov/city-hall/fire/ocean-rescue/']
STAYREF = dict(t24='Twenty-four hours here first, please. Come back after {T}. You have not even been in the rain yet.', arr='You just landed! Your ticket needs one full day here. Go and share a coffee.',
               tom='Not today. Your flight is tomorrow. The beach is still open, you know.', later='You are too early for your flight. Even your bag looks surprised.', again='You again? It is still not today. Go and get wet!')

TEACHERS = dict(
 f=dict(name='Cora', voice='en-US-CoraNeural', trait='寒がりで、いつもカーディガン。ひかえめな冗談を言う', **{'from': 'Boston'}, line=[
   "Hi, I'm Cora. Yes, a cardigan, in Miami. Feel this air conditioner!", "I'm from Boston. I came here to be warm. And you?", "Japan! Four seasons! We have summer, and Tuesday.",
   "All the way around? Please tell me you packed light.", "Good. Tell me what somebody did, and I will ask you why.", "Bye now. Walk in the shade, and wave at an iguana for me."]),
 m=dict(name='Brandon', voice='en-US-BrandonNeural', trait='山育ちで、30歳で泳ぎをおぼえた。失敗談が得意', **{'from': 'Colorado'}, line=[
   "Hey, I'm Brandon. The chair with the towel is the dry one.", "I'm from Colorado. Big mountains, no beach. And you?", "Japan! Mountains and a sea. That's not fair!",
   "The whole planet? I got tired walking from my car.", "Great. If you make a mistake, make it loud. I do.", "Nice talking. Watch out for my bike by the door."]))

# (語, 絵が無いときの絵文字, 形, 組, 日本語の意味=報告用)
WORDS = [
 ('hallway', '🚪', 'a', 'A', '廊下'), ('elbow', '💪', 'an', 'A', 'ひじ'), ('lawyer', '👨‍💼', 'a', 'A', '弁護士'), ('calculator', '🧮', 'a', 'A', '計算機'), ('sweat', '💦', 'mass', 'A', '汗'), ('detective', '🕵️', 'a', 'A', '探偵'), ('peel', '🍌', 'a', 'A', '(果物の)皮'),
 ('shade', '⛱️', 'mass', 'B', '日かげ'), ('courtyard', '🏛️', 'a', 'B', '中庭'), ('sunburn', '🥵', 'a', 'B', '日焼け'), ('pleats', '👔', 'pl', 'B', '(服の)ひだ'), ('armchair', '🛋️', 'an', 'B', 'ひじかけいす'), ('claws', '🦎', 'pl', 'B', '(動物の)つめ'), ('wrist', '⌚', 'a', 'B', '手首'),
 ('swamp', '🐊', 'a', 'C', '沼'), ('snout', '🐽', 'a', 'C', '(動物の)長い鼻先'), ('cookbook', '📖', 'a', 'C', '料理の本'), ('plantain', '🍌', 'a', 'C', '料理用のバナナ'), ('crust', '🥧', 'a', 'C', 'パイの皮'), ('thunderstorm', '⛈️', 'a', 'C', '雷雨'), ('hem', '👗', 'a', 'C', '(服の)すそ'),
 ('thimble', '🧵', 'a', 'D', '指ぬき'), ('scallop', '🐚', 'a', 'D', 'ホタテ貝'), ('tugboat', '🚢', 'a', 'D', '引き船'), ('tears', '😢', 'pl', 'D', '涙'), ('dimples', '😊', 'pl', 'D', 'えくぼ'), ('heat', '🥵', 'mass', 'D', '暑さ'), ('ledges', '🏢', 'pl', 'D', '(窓の上などの)出っぱり'),
]
DRINKS = [('a cafe con leche', 'cafe con leche', '☕'), ('a cortadito', 'cortadito', '☕'), ('a cafecito', 'cafecito', '☕')]
CAFE_SAY = [("Hey, mi amor. Coffee, or a very good excuse?", "There. One {d}. Two sips, not one.", "How is your {d}? Did it wake up your ears?", "Good. Now go and talk to somebody!"),
            ("Look, it is my cousin! What are we drinking?", "One {d}, with extra sugar and extra gossip.", "Still drinking? You are the slowest cousin I have.", "Dale! Say hello to the ocean."),
            ("I started yours when I saw your shoes. Right?", "Here is your {d}. My mother made me make it again. It is better now.", "Everything okay? You look like you want one more.", "Come back before you miss me.")]
MENU_Q = "Okay, honey, what else?"
ACK = ["No, yeah!", "Get out of here!", "Ay, that's a good one!", "My aunt said the same thing.", "Now that is a story!", "I can see it!", "You did? Wow.", "Okay, now I'm jealous."]
TOPICS = ["Who did you share your coffee with?", "What color was the flag at the beach?", "Did the rain catch you today?", "What did you put in your shirt pocket?", "Did you see something green on your balcony?",
          "Which building had the best eyebrows?", "Did anybody call you cousin yet?", "What would you paint on a big wall?", "Did you dance, or only your feet?", "How close is too close to an alligator?"]

STALK = dict(
 sets={2: [('hello', "Is this window always so loud?", "Loud? This is the quiet hour.", "Then I want to hear the loud one!"), ('seat', "Is there space for one more elbow?", "For a small elbow, yes.", "Mine is very small. Thank you!")],
       3: [('tips', "What should a beginner order?", "A cortadito. A little milk, a little mercy.", "Mercy sounds good to me!"), ('local', "Is that a domino in your hand?", "It is my lucky one. The table is missing it.", "Then somebody is looking for you!"), ('weather', "Will it rain today, do you think?", "Yes. No. Both, before lunch.", "I will bring half an umbrella!")],
       4: [('wait', "Is your coffee ready?", "It was. My brother drank it.", "You need a faster hand!"), ('praise', "What a great shirt! So many pockets.", "Keys here. Candy here. And this one... I forgot.", "Maybe there is candy in all of them!"), ('hello', "How is your day going?", "I washed my car. So now it will rain.", "Thank you! I love the rain."), ('place', "Why is everybody hugging?", "They said goodbye. That was half an hour ago.", "Then I have time for another coffee!")],
       5: [('place', "What is that rooster doing on the corner?", "He is a statue. But he looks at me.", "Does he look at everybody?", "Only at people with bread.", "I am hiding mine right now!"),
           ('weather', "Aren't you hot in that jacket?", "Outside, yes. Inside, it is winter.", "Oh! The air conditioner!", "I keep a scarf in my car, too.", "In Miami! I will remember that."),
           ('tips', "How do you eat this without a mess?", "Lean forward, like you are bowing.", "I am from Japan. I can bow!", "Ha! Then you were born for pastelitos.", "My shirt will thank you."),
           ('local', "Do you come here every day?", "Only when I am awake.", "What is the best thing about it?", "Nobody asks why I am here.", "Oh. I just did, sorry!")],
       6: [('hello', "You are smiling at your phone.", "My mother sent a photo of her thumb.", "Her thumb? Why?", "She thinks it is the cat.", "Tell her it is a lovely cat!"),
           ('tips', "Which beach do you like best?", "The one where I forget my shoes.", "You forget your shoes?", "Three times. The sea has good shoes now.", "I will tie mine to my bag!"),
           ('weather', "Listen! Was that thunder?", "It is only saying hello.", "It has a very big voice!", "Wait for the smell. Wet street, warm bread.", "Oh, you are right. How nice!"),
           ('local', "What are you two arguing about?", "The best sandwich in town. For nine years.", "Who is winning?", "The sandwich.", "Then I will ask the sandwich!")]},
 close="Good talk, cousin. Dale!",
 bye=["Drink water, wear a hat, call your mother!", "I'm leaving. Really. In a minute!", "Watch the street. The rain is coming back!", "Save a pocket for something good!", "If you see my brother, that was my coffee!"],
 first_ft=("Look who is here! Come, put your elbows down.", "Thank you! Is this my side?"),
 talk={2: [(["Come back in an hour, then! So, what brings you to Miami?", "Put it right here. So, what brings you to Miami?"], "We are flying around the world, one city at a time."), ("Around the world! And your bag, is it still talking to you?", "It got wet in the rain. We are not friends now."), ("Ha! It will dry. The sun here is good at saying sorry. Where will you go first?", "To the beach. I want to see a tower that is pink.")],
       3: [(["Good. Mercy first, courage later. Did you find your pink tower?", "They know where I am. I'm never far. Did you find your pink tower?", "Ha! The other half is mine. Did you find your pink tower?"], "Yes! But the flag was purple, so we only sat."), ("Smart. The sand is the best part, I say. Did you build something?", "A castle. The sea came and took it home."), ("She collects them. Don't be sad. What did you do with the rest of the day?", "I learned to dance with only my feet.")],
       4: [(["I need a slower brother! And you, did you see an alligator?", "I found a bus ticket from last summer. And you, did you see an alligator?", "Then I washed it for you! And you, did you see an alligator?", "You have time for two! And you, did you see an alligator?"], "I saw a log. Then the log looked at me."), ("They all start as logs! Were you close?", "No, far away. I counted my toes anyway."), ("Good habit. And where does your bag want to go now?", "To Dallas. I hear I need a good hat there."), ("Then take a hat, and take this. One pastelito, for the plane.", "It will not live that long. Thank you!")]})
TROUBLE = []
CITY_ASK = [("Did the rain in Miami catch you, too?", [("Yes! We were so wet!", "Me too! My shoes sang all day."), ("No, we waited under a roof.", "Smart! I ran. The rain was faster.")]),
            ("Did you share a coffee at the little window?", [("Yes, with five people!", "Ha! I still get messages from mine."), ("I drank it all alone.", "Oh no! Did you sleep that night?")])]
TRIP = dict(air_in='LATAM', air_out='American Airlines', day_in='Miami. Sweet coffee, sudden rain, and a pink tower.', day_out='Miami. A short flight to Dallas today.', line='Miami. Coffee first, then the ocean.',
            night=['A room full of silk flowers said hello. Hi, Miami!', 'The rain came, said one thing, and left.'], album=['We came to Miami.', 'We had a whole day between the sea and the street.'])
STAMP = ['#7cc4ee', '................', '.......p........', '.......pp.......', '.yy....k........', '.yy..pppppp.....', '....pppppppp....', '.....wwwwww.....', '.....wwkkww.....', '....ttttttttt...', '.....t....t..t..', 'bbb..t....t...tb', 'TTTTTTTTTTTTTTTT']
NEXT_LETTER = {'c': 'Dallas', 'f': 'the fire keeper at the smoky lunch place', 't': 'Hello from Dallas!\nOur fire has been awake all night, waiting for you.\nWalk slow, say hi to everybody, and come hungry.\nP.S. Your coat will smell like us for a week. Sorry!', 'j': 'ダラスから、こんにちは！\nうちの火は、ひと晩じゅう起きて、おふたりを待っています。\nゆっくり歩いて、みんなにあいさつして、おなかをすかせて来てね。\n追伸\u3000コートは1週間、うちのにおいがします。ごめんなさい！', 'jf': '煙の香りの食堂の、火の番より'}
PRAISE = ("You ask, you laugh, you share your coffee. You talk like one of us now!", "聞いて、笑って、コーヒーを分ける。もう、わたしたちの仲間の話し方よ！")
CARL = dict(genre='写真のうら', item='post', look=['📷', 'BACK OF A PHOTO'], ja='奥さんが書いた、写真のうらのひとこと（マイアミの日焼け）', have='An old photo from Miami. My wife wrote on the back. Can you read it for me?',
            paper=['The day you slept on the beach.', 'Only half of your face was in the shade.', 'So you were red on the left and white on the right.', 'Why did I not wake you?', 'You looked so happy. And I was laughing.'],
            thanks=[['smile', 'Red on the left! The waiter called me Mister Flag all week.'], ['smile', 'She was laughing... Yes. I heard it in my sleep. Thank you.']])
MUSIC = ('tres', 'pluck', 'clapsticks', '3組の弦の小さなギター(トレス)と、拍子木のような音(クラーベ)')
VOICE_INTRO = 'en-US の声で(スペイン語の混ざる英語の専用の声なし)'
VOICE_ROWS = [('入国審査官', 'en-US-ElizabethNeural', '女・落ち着いた'), ('空港係員', 'en-US-ChristopherNeural', '男・中堅'), ('ホテル受付', 'en-US-MichelleNeural', '女・中堅'), ('カフェ店員', 'en-US-MonicaNeural', '女・中堅'), ('タクシー運転手', 'en-US-JaneNeural', '女・中堅'), ('店員', 'en-US-DavisNeural', '男・中堅')]
VOICE_STD, VOICE_LOCAL = ('en-US', 'en-CA', 'en-GB', 'en-AU'), ('en-US', 'en-CA')

# ---- 先生とのフリートーク(試作2の形: talkq1228_data.py の行の書き方) ----
TALKQ = dict(f='''You're back, and I found a second cardigan!|There you are. I saved you the seat without the cold air.|Oh, that's a good one.|Hm! I did not see that coming.|I'm writing that on my hand.
I brought six sweaters to Miami. The shops here are colder than Boston! ;; What *did* you *pack* and never use? ;; I packed a sweater./I packed an umbrella./I packed a big book. ;; You packed {something} and never used it. *Did* you *need* it today? ;; Yes, I needed it today. ;; because the shop was cold
There is a rooster on the corner, and he is taller than me! ;; What funny statue *did* you *pass* on the street? ;; I passed a big rooster./I passed a stone lion./I passed a fat cat. ;; You passed {something funny} on the street. *Did* you *pose* with it? ;; Yes, I posed with it. ;; and people laughed
My neighbor puts coffee in five cups and knocks on every door. ;; What *do* you *share* with your neighbors? ;; I share fruit./I share my umbrella./I share only a smile. ;; You share {something} with your neighbors. *Did* you *share* anything here? ;; Yes, I shared a coffee. ;; so I made a friend
A lizard ran over my foot, and I sang a very high note. ;; What *did* you *scream* at last? ;; I screamed at a bug./I screamed at a movie./I screamed at a big wave. ;; You screamed at {something}. *Did* it *scare* you again? ;; No, it didn't scare me again. ;; but I was ready
I keep broken shells in a jar. The perfect ones are too proud. ;; What *do* you *collect* on a trip? ;; I collect tickets./I collect small stones./I collect funny photos. ;; You collect {things} on a trip. *Did* you *add* one here? ;; Yes, I added one here. ;; and it is in my pocket
The hotels here look like cakes. I want to eat the yellow one! ;; What color *do* you *pick* for a house? ;; I pick yellow./I pick blue./I pick white. ;; You picked {a color} for your house. *Did* you *spot* one like that? ;; Yes, I spotted one. ;; but it was a bank
My aunt lost a game to a six year old. She wants to play again! ;; Who *did* you *beat* at a game? ;; I beat my brother./I beat my friend./I beat nobody. ;; You told me who you beat at a game. *Did* they *ask* to play again? ;; Yes, they asked to play again. ;; so I said yes
One small house rule. This old door is heavy after rain, so we push it together. ;; What *did* you *push* today? ;; I pushed a heavy door./I pushed a cart./I pushed the wrong button. ;; I told you about our heavy door. *Did* you *push* it alone today? ;; Yes, I pushed it alone. ;; but it was slow''',
 m='''Hey, look at that, dry shoes this time!|You made it! I was talking to the plant.|Ha! I would do that, too.|Now I need to sit down.|That beats my story.
I went fishing this morning, and I got a boot. Just the left one! ;; What *did* you *catch* one time? ;; I caught a fish./I caught a baseball./I caught a bus. ;; You caught {something} one time. *Did* you *catch* anything here? ;; Yes, I caught the bus. ;; but I ran a lot
I could not swim until I was thirty. A little girl taught me. ;; What *did* you *learn* late? ;; I learned to cook late./I learned to swim late./I learned to ride a bike late. ;; You learned something late, like me. *Did* you *enjoy* it this year? ;; Yes, I enjoyed it this year. ;; because nobody was looking
The wind took my hat to the bay. I think a pelican has it now. ;; What *did* the wind *steal* from you? ;; The wind stole my hat./The wind stole my map./The wind stole my umbrella. ;; The wind stole {something} from you. *Did* you *chase* it? ;; Yes, I chased it. ;; and it was fast
The rain left a lake in front of my door. I took the long way, over the fence! ;; What *did* you *jump* over today? ;; I jumped over some water./I jumped over a bag./I jumped over a sleeping dog. ;; You jumped over {something} last time. *Did* you *land* on your feet? ;; Yes, I landed on my feet. ;; so I was proud
The lady next door throws mangoes over my wall. It is raining lunch! ;; What *do* you *grow* at home? ;; I grow tomatoes./I grow flowers./I grow one small tree. ;; You grow {something} at home. *Did* someone *water* it this week? ;; Yes, my friend watered it. ;; because I am here
I made a chair. It has three good legs and one opinion. ;; What *did* you *build* as a kid? ;; I built a sandcastle./I built a small boat./I built a box for my cat. ;; You built {something} as a kid. *Did* it *break*? ;; Yes, it broke. ;; but I loved it
They painted a giant bird on my street. It looks into my kitchen. ;; What *can* you *paint*? ;; I can paint a cat./I can paint a fish./I can paint only a circle. ;; You can paint {something}. *Did* you *show* it to a friend? ;; Yes, I showed it to a friend. ;; and he said it was a potato
Now, one serious thing. Sandy shoes stay on the mat, or the floor bites. ;; What *did* you *shake* off your shoes? ;; I shook off some sand./I shook off some water./I shook off a leaf. ;; I told you about the sandy shoes. *Did* you *shake* them today? ;; Yes, I shook them today. ;; so the floor is clean''')
TALK_KEEP = 'statue rooster sweater umbrella tickets boot baseball mangoes sandcastle circle leaf button cart lizard bug'
TALK_PAST = 'pack:packed pass:passed pose:posed share:shared scream:screamed scare:scared collect:collected add:added spot:spotted beat:beat push:pushed steal:stole chase:chased land:landed water:watered build:built paint:painted shake:shook'
TALK_NOD = dict(f='us', m='us')

# ---- 前の町・次の町(名前だけ)。prev2=2つ前 prev=1つ前(乗り継ぎ) next=次 ----
NEIGHBORS = dict(prev2=('クスコ', 'Cusco', -71.94, -13.54), prev=('リマ', 'Lima', -77.11, -12.02), next=('ダラス', 'Dallas', -97.04, 32.90), air='LATAM')
THIS_LETTER = {'c': 'Miami', 'f': 'the little coffee window', 't': 'Hello, King and Lulu!\nI hear you are flying down from the mountains.\nIt is warm here, and the sea is very close.\nTake off your sweaters. I will keep a small coffee for you!', 'j': 'キング、ルル、こんにちは！\n山の上から、飛んでおりてくるんだってね。\nこっちはあたたかくて、海がすぐそこだよ。\nセーターはぬいでおいで。小さなコーヒーをとっておくね！', 'jf': '小さなコーヒーの窓口より'}

# ルルのおっちょこちょい(後半の町は2つ。寄り道の場面の、選択のない番のあと)
CLUMSY = [('x_azucar', 3, 'I told our ice cream to stay out of the sun. Too late.'), ('x_wynwood', 3, 'I painted, too. I painted my foot. It is very modern.')]
