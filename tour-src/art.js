/* =====================================================   場面の絵(タスク028): 枠なし・フルブリードの新しい絵の場面
   - 新しい背景(1536×960)を #sceneA に描く。古い背景(320×150のドット)の場面は今までどおり #scene に描く
   - 人物は キング確定版のスプライト(足もとの芝・縁の黄緑は素材づくりで除去済み)。歩行は「進む方向を向いたコマだけ」
       キング右歩き = walk-12/18 を左右反転 / ルル右歩き = walk-10→17→23→17 / 左歩きはその逆(キングは元の向き、ルルは反転)
   - 場面ごとの置き場は ART に書く。背景を足すときは: 画像を tour/assets/art/ に置く → ART に1項目 → artIdFor で場面と結ぶ
   ============================================================ */
var ARTBASE='/*ARTBASE*/';
var cvA=$('sceneA'),ca=cvA.getContext('2d');ca.imageSmoothingEnabled=false;
var ARTI={},ARTFAIL={},ARTSHOW=0,AW=1536,AH=960,ARTWALK=180,ARTRND=0;   /* ARTRND: 場面に入るたびに決める 0〜2 の乱数(strips の imgs[...] から1枚を選ぶ。ロヴァニエミのホテルのオーロラの3段階) */
/* 場面の置き場。mode: wide=ワイド(人物は小さめ、キング124px) / room=室内(背景も人物も2倍、キング248px)
   base=足もとの高さ、lulu/king/suit=立つ位置(ルルが左・キングが右。グアムと同じ)、npc=相手(いつもの顔のドット)の位置と大きさ */
var ART={
 /* ナイロビの英会話カフェ(タスク068・試作): 人なしの背景(1536×960)。通常プレイの地図の寄り道(タスク203。チェックモードも同じ)から入る。先生(キング制作)は中央の丸テーブルの奥席に座る(素材 teacher-sit-front.png の ×0.791・NEAREST。アフロ幅156px=キングのキャップ幅118pxの1.32倍。
    座席の基準 中心 x=800・底辺 y=706)。下半身はテーブルの天板で隠れる(y=648より下は描かない=同梱プレビューと同じ画素)。キング(左・x=672)とルル(右・x=928.5)は手前の席に後ろ姿(hall-*-back を 148×248・129×200 に拡大。足もと y=932。影なし。= 同梱プレビューの画素。※並びはプレビューどおりで、docs/rules.md の「ルルが左・キングが右」とは逆)。
    strips: 湯気(全面・4コマ・ゆっくり。over=カップはテーブルの手前にあるので人物の手前に重ねる)・ペンダントランプ(全面・4コマ・ゆるやかな明滅)・窓の外を通る人の影((996,172)・4コマ・ゆっくり)。背景に焼き込まない別素材 */
 eikai:{bg:'nairobi-eikaiwa-cafe-v1.png',mode:'wide',
  strips:[{img:'nairobi-eikaiwa-cafe-lamps-strip.png',x:0,y:0,n:4,fw:1536,fh:960,step:.7},{img:'nairobi-eikaiwa-cafe-window-strip.png',x:996,y:172,n:4,fw:200,fh:320,step:1.6},
   {img:'nairobi-eikaiwa-cafe-steam-strip.png',x:0,y:0,n:4,fw:1536,fh:960,step:.9,over:1}],
  dep:{lulu:{n:'hall-lulu-back',x:928,by:932,w:129,h:200},king:{n:'hall-king-back',x:672,by:932,w:148,h:248},
   people:[{n:'@teacher-sit-front',x:800,by:706,z:.791,clipY:648,sit:1,spk:1}],bubble:{x:800,y:400},cup:{x:805,by:736}}},
 /* ナイロビのタクシー乗り場(タスク051): 朝の屋外。人なしの背景(1536×960。黄色の公式タクシーが並ぶ到着カーブ)。歩道(y≥775)に立つ。fx は無し(昼の絵なので、夜の星・ガラスのきらめきは出さない)。
    people=縁石の手前の歩道の右はし(係員・ふたりの動線と重ねない)。*/
 nairobi:{bg:'nairobi-taxi-v1.png',mode:'wide',base:926,lulu:300,king:470,suit:575,npc:{x:1060,px:9,slide:1},fx:'',npcZ:{taxi_staff:2.6,driver:2.6},npcS:{taxi_staff:'n139h56-taxi_staff',driver:'n139h56-driver'},
  people:[{n:'t-backpacker-front',x:1250,by:890,sw:79,z:2.58},{n:'t-man-thobe-front',x:1440,by:925,sw:79,z:2.58}]},
 /* ナイロビのSIMの店(タスク051): 人なしの背景(JKIA到着ロビー。中央が Safaricom の緑カウンター、左 Telkom・右 airtel)。ふたりはカウンターの手前の床に立つ(足もと y=900)。
    店員は中央のカウンターの向こう(カウンターの高さ y=500 で切る。入国審査・タクシーと同じ npc/npcS の方式)。
    strips=背景の上・人物より奥に重ねる動き(汎用。{img,x,y,n,fw,fh,step}: 左上(x,y)に n コマの横並びの1コマ(fw×fh)を step 秒ごとに切り替える)。回転台=足もと中心(1264,896)、OPEN看板=(704,524)から128×48。
    people=Telkom と airtel の前(背景の床の楕円の位置)。回転台(x 1204..1324)・店員・ふたりと重ねない */
 simshop:{bg:'nairobi-sim-v1.png',mode:'wide',base:900,lulu:700,king:860,suit:965,npc:{x:768,top:372,clip:500},fx:'',npcP:{sim_staff:{top:343},sim_staff2:{top:343}},npcZ:{sim_staff:2.3,sim_staff2:2.3},npcS:{sim_staff:'n139h56-sim_staff',sim_staff2:'n139h56-sim_staff2'},
  strips:[{img:'nairobi-sim-spinner-strip.png',x:1204,y:596,n:4,fw:120,fh:300,step:.5},{img:'nairobi-sim-blink-strip.png',x:704,y:524,n:2,fw:128,fh:48,step:1}],
  people:[{n:'t-safari-front',x:218,by:702,sw:85,z:2.3},{n:'t-woman-hijab-front',x:1430,by:712,sw:79,z:2.3}]},
 /* ナイロビのホテルの部屋(タスク051): 到着の夜、部屋で休む場面(nbo_room)。人なしの背景をフルブリード。ふたりは後ろ姿(足もと y=884)。075で室内基準に拡大: キング148×248(旧 68×114)・ルル129×200(旧 66×102)=カフェ eikai の主人公と同値。素材を NEAREST で拡大して置く(artSwayZ)。タスク140: ベッドの上に見えていたので、部屋の左側の床へ(ルル x=170・キング x=340。ベッドの左端は y=884 で x≈497)。影(sh)は拡大に合わせた幅(ルル57・キング78=旧 29/36 を表示倍率にそろえた)。人は置かない。
    tv=壁のTV画面の矩形(1536×960座標)。今回は何も映さない。将来の映画場面のために名前つきで記録しておく */
 nroom:{bg:'nairobi-hotel-room-v2.png',mode:'wide',hall:{lulu:{n:'hall-lulu-back',x:170,by:884,w:129,h:200,sh:57},king:{n:'hall-king-back',x:340,by:884,w:148,h:248,sh:78}},tv:{x:1448,y:116,w:88,h:162}},
 hotel:{bg:'hotel-front.png',mode:'room',base:895,lulu:250,king:450,suit:560,npc:{x:1290,px:15,top:262,clip:412},fx:'hotel',npcZ:{c_front:1.07},npcP:{c_front:{top:249}},npcS:{c_front:'o-front-woman-blonde-suit'}},
 /* ドーハのコルニーシュ(タスク070): 朝・人なしの背景(1536×960)。絵に文字は一切なし。対象は bg ccorn の4場面(doh_city_c1/c2/c3・doh_ev_j_ask。結びは doha 側 artIdFor だけ)。
    ふたりは右の端から歩いて入り、ルル x=1060・キング x=1180(足もと y=884)で止まる(dir:-1)。スーツケースは左どなり。相手は左の広い舗道(ベンチの手前)。
    strips=別素材(背景には舟もきらめきも描いていない): ダウ舟(その場で2コマ揺れる。船体は手すり y=516 より上の水面)・水面のきらめき(4コマ)。
    実画が表示される間は、コード描画(BGS.ccorn)の舟・波は出ない(実画が読めないときだけ、そちらに落ちる) */
 dcorn:{bg:'doha-corniche-v1.png',mode:'wide',base:884,dir:-1,lulu:1060,king:1180,suit:960,npc:{x:800,px:12,slide:1},fx:'',npcZ:{c_student:1},npcS:{c_boat:'n131-doh-dhow-captain',c_student:'doha-corniche-student-front',ev_tourist:'doha-corniche-traveler-front'},npcP:{c_student:{x:420,by:752,still:1,keep1222:1},ev_tourist:{x:790,by:824,still:1,keep1222:1}},
  strips:[{img:'doha-corniche-sparkle-strip.png',x:0,y:372,n:4,fw:1536,fh:192,step:.5},{img:'doha-corniche-dhow-strip.png',x:700,y:258,n:2,fw:512,fh:256,step:.8}]},
 /* 賢者の広間(タスク221・キング決定 2026-12-14): 描き直した人なしの背景 sage-hall-bg-v2.png(768×480を2倍。描き方は tour-src/art/sage221/draw_sage_hall.py)。
    一段高い壇の玉座の前に賢者(足もと y=600)・赤い絨毯・柱・ステンドグラスの世界地図・左に地球儀・右に声を記憶する水晶の台座。シャンデリアは無し。
    ルル(左)とキング(右)は絨毯の手前に後ろ姿で小さく立ち、賢者を見上げる(040 と同じ位置)。
    globe=地球儀の球だけの16コマ(72px。2倍=144px)を period 秒で1回転。背景には球を描いていない(読めないときは背景の青い円だけ)。
    strips=ろうそくの炎(1つぶん4コマ・14×32)を炎の数(12)だけ並べる。コマの速さを少しずつ変えて、揺れが揃わない(メラメラ)。背景には炎を描いていない。
    crystal=水晶(タスク116。コードで描く。声が返るあいだ強く光る。冒頭で預けた声が最後に返ってくる場所)。台座の上面 y=524 */
 sage:{bg:'sage-hall-bg-v2.png',mode:'wide',
  strips:[[518,540,.12],[1006,540,.15],[594,540,.13],[930,540,.17],[406,628,.14],[1118,628,.11],[178,628,.16],[1346,628,.13],[74,268,.18],[1450,268,.12],[350,776,.15],[1174,776,.14]].map(function(a){return{img:'sage-hall-flame-v2.png',x:a[0],y:a[1],n:4,fw:14,fh:32,step:a[2]}}),
  hall:{sage:{n:'hall-sage',x:768,by:600},lulu:{n:'hall-lulu-back',x:733,by:905},king:{n:'hall-king-back',x:803,by:905},
  globe:{img:'sage-hall-globe-v2.png',x:228,y:356,n:16,fw:72,z:2,period:8},
  crystal:{x:1236,by:524}}},
 /* 夢の場面(タスク229・キング決定 2026-12-14): 賢者の広間(ART.sage)と同じ配置・同じ粒のまま、夢の色にした背景 sage-dream-bg-v1.png(描き方は tour-src/art/dream229/draw_dream.py)。
    人物は広間と同じ素材(賢者 hall-sage・ルル/キングの後ろ姿 hall-*-back)。炎は青白い夢の炎(sage-dream-flame-v1)、地球儀は夢の色(sage-dream-globe-v1)。
    水晶は広間と同じ artCrystal(116 の DREC.glow)。words=1: 夢で練習する言葉(save.missed から選んだ語)が、水晶から浮かんで広間を流れる(artDreamWords) */
 dream:{bg:'sage-dream-bg-v1.png',mode:'wide',
  strips:[[518,540,.12],[1006,540,.15],[594,540,.13],[930,540,.17],[406,628,.14],[1118,628,.11],[178,628,.16],[1346,628,.13],[74,268,.18],[1450,268,.12],[350,776,.15],[1174,776,.14]].map(function(a){return{img:'sage-dream-flame-v1.png',x:a[0],y:a[1],n:4,fw:14,fh:32,step:a[2]*1.6}}),
  hall:{sage:{n:'hall-sage',x:768,by:600},lulu:{n:'hall-lulu-back',x:733,by:905},king:{n:'hall-king-back',x:803,by:905},
  globe:{img:'sage-dream-globe-v1.png',x:228,y:356,n:16,fw:72,z:2,period:14},
  crystal:{x:1236,by:524},words:1}},
 /* 世界一周デスク(タスク130): HIS 世界一周旅行デスクがモデルの人なしの背景(ticket-place-v1.png 1536×960)。賢者のあと・窓口の会話の前の1枚(win_desk)だけ。
    ふたりは賢者の広間と同じ後ろ姿でカウンターの手前の床に立つ(ルルが左・キングが右)。窓口の本体の絵(ticket)とは別 */
 deskrtw:{bg:'ticket-place-v1.png',mode:'wide',hall:{lulu:{n:'hall-lulu-back',x:733,by:905},king:{n:'hall-king-back',x:803,by:905}}},
 /* チケット売り場=旅行代理店の一室(タスク041): 人なし・航路なしの背景をフルブリード(028)。係員はカウンターの向こうの中央に大人の大きさ(室内の基準273px)で、カウンターの高さで切って下は隠す。
    ルル(左)とキング(右)は絨毯の上に後ろ姿で寄って立つ(室内の基準の大きさ。素材のまま)。中心の間隔136px・体の横幅は131＋136pxで、すき間は約3px。
    route=壁の地図に航路を引く場面(窓口の「線を引く」会話 bg:'rtmap')だけの設定。bgFix=アニメが描けなかったときの静止画(089: 旧ルートの絵は実際のルートと食い違うので、航路なしの絵に落とす)。
    cities=地図の上の都市の位置(1536×960の座標。地図の枠の内側は x340..1200, y92..478)。segs=区間(出発,到着,横ずれ)。横ずれ -860 は、地図の左はしから出て右はしに入る西まわり */
 ticket:{bg:'ticket-office-bg-clean-noroute.png',mode:'room',tk:{bgFix:'ticket-office-bg-clean-noroute.png',
  clerk:{n:'tk-desk-rtw-f',x:768,top:420,clip:596},clerkS:{n:'n139h114-desk_star'},by:{desk_star:'n139h114-desk_star',desk_ow:'n139h114-desk_ow',desk_rtw:'tk-desk-rtw-f'},   /* タスク225: 係員は日本人スタッフ(desk_*)。世界一周の窓口(desk_rtw・女性の声)は同じ人の青い制服(tk-desk-rtw-f)。話し相手のいない窓口の場面もこの人 */lulu:{n:'tk-lulu-back',x:699,by:920},king:{n:'tk-king-back',x:835,by:920},
  route:{x0:340,x1:1200,D:.8,sp:15,
   /* 089: 1周目の実際のルート(16区間)。都市の位置は壁の地図(絵)の大陸の上に置いた目安。tag=区間番号の札の位置(絵の座標)。ヨーロッパは都市が近いので、札を輪のように外へ出して線でつなぐ */
   cities:{tok:[1080,193],nbo:[784,237],doh:[905,204],rov:[808,136],ath:[826,164],rom:[806,160],zur:[790,152],fra:[798,142],lon:[766,140],lis:[760,162],nyc:[532,166],hon:[392,206],syd:[1062,333],sin:[1000,256],bkk:[968,222],gum:[1128,268]},
   segs:[['tok','nbo',0],['nbo','doh',0],['doh','rov',0],['rov','ath',0],['ath','rom',0],['rom','zur',0],['zur','fra',0],['fra','lon',0],['lon','lis',0],['lis','nyc',0],['nyc','hon',0],['hon','syd',-860],['syd','sin',0],['sin','bkk',0],['bkk','gum',0],['gum','tok',0]],
   tag:{2:[868,250],3:[886,112],4:[846,112],5:[868,160],6:[804,196],7:[796,106],8:[742,108],9:[722,164],10:[650,140]}}}},
 /* 入国審査(タスク031): 人なしの背景。キングとルルは右の端から歩いて入り、いちばん右の列(Visitors)のおわりに立つ(dir:-1 = 左へ歩く)。ルルが左・キングが右 */
 immig:{bg:'nairobi-immigration.png',mode:'wide',base:690,dir:-1,lulu:1290,king:1360,suit:1250,
  /* 窓口の係官(頭と肩だけ。大人の高さ136pxに縮めた絵)。lead=話し相手の係官の窓口。sw=話し相手が officer2(女性)のとき入れ替わる絵 */
  booths:[{n:'o-front-officer-green-1',x:215,top:395,clip:488,s:1.25},{n:'o-front-officer-blue',x:585,top:395,clip:488,s:1.25,sw:'o-front-officer-green-1'},
   {n:'o-front-officer-green-2',x:951,top:395,clip:488,s:1.25},{n:'o-front-officer-green-passport',x:1319,top:395,clip:488,s:1.25,so:1.3,lead:1,sw:'o-front-officer-blue',by:{officer:'n139h56-officer',officer2:'n139h56-officer2'}}],
  /* 並ぶ人(後ろ姿)と歩く人(正面)。x=足もとの中心、by=足もとの高さ。高さは大人=キングの約1.1倍(136px。素材を縮めた w- の絵)。奥の人から順に描く */
  crowd:[['back-family',217,686],['back-man-suit-1',215,789],['back-maasai',216,894],
   ['back-backpacker',585,684],['back-woman-hijab',585,788],['back-man-suit-2',584,892],
   ['back-man-thobe',952,684],['back-couple-red',952,786],['back-woman-blonde-suit',952,892],
   ['back-man-dashiki',1320,792],['back-couple-colorful',1321,896],
   ['front-safari',399,947,'walk'],['front-pilot-fa',1119,946,'walk']],
  /* タスク237: 並ぶ人・歩く人の頭をキングの頭(70px)の約1.04倍にそろえる倍率(素材の頭: 後ろ姿 44〜54px・前向き 56px) */
  crowdZ:{'*':1.46,'back-man-suit-1':1.65,'back-maasai':1.52,'back-backpacker':1.52,'back-woman-hijab':1.35,'back-man-thobe':1.4,'front-safari':1.3,'front-pilot-fa':1.3}},
 /* ドーハの入国審査・出国審査(タスク064): bg が dimmig で vid が doh_ の場面だけ(ナイロビの immig・羽田の同名 bg は対象外)。人なしの背景(1536×960。窓口3つ・表示灯)。
    係官は3窓口とも同一の絵(o-front-officer-blue)を ×0.93(表示 51×127)にして、top=511・clip=600 で頭と肩だけ見せる(頭56px)。話し相手の窓口(lead)は dimmig=中央・dimmig2(別の窓口)=右。
    2026-12-24(キング「左右の黒人のスタッフが顔だけデカくて変なので真ん中のスタッフとおなじくらいに」): 話し相手でない窓口の青い制服の係官は 2.72 → 2.34 倍。
    話し相手専用の絵(n139h52-d_officer・d_officer2。2.83倍)と、帽子の上〜あごの高さ(約136px)・肩の見える高さをそろえた。窓の中の位置(top 412・clip 600)は同じ
    表示灯の緑ランプは strips で1秒ごとに点滅(2コマ。背景の上・人物より奥)。キングとルルは右から歩いて入り、行列のロープの右に立つ(ルルが左・キングが右)。ロープの中の並ぶ人は後ろ姿 */
 dimmig:{bg:'doha-immigration-v1.png',mode:'wide',base:818,dir:-1,lulu:956,king:1055,suit:1157,
  strips:[{img:'doha-immigration-lights-strip.png',x:0,y:300,n:2,fw:1536,fh:64,step:1}],
  booths:[{n:'o-front-officer-blue',x:320,top:412,clip:600,s:2.34},{n:'o-front-officer-blue',x:768,top:412,clip:600,s:2.34,lead:1,so:2.83,by:{d_officer:'n139h52-d_officer'}},{n:'o-front-officer-blue',x:1216,top:412,clip:600,s:2.34}],
  glass:{c:'rgba(190,215,226,.22)',r:[[128,380,385,220],[576,380,385,220],[1024,380,385,220]]},
  crowd:[['t2-backpacker-back',190,845],['t2-man-thobe-back',452,845]],crowdZ:{'t2-backpacker-back':1.29,'t2-man-thobe-back':1.29}},
 dimmig2:{bg:'doha-immigration-v1.png',mode:'wide',base:818,dir:-1,lulu:956,king:1055,suit:1157,
  strips:[{img:'doha-immigration-lights-strip.png',x:0,y:300,n:2,fw:1536,fh:64,step:1}],
  booths:[{n:'o-front-officer-blue',x:320,top:412,clip:600,s:2.34},{n:'o-front-officer-blue',x:768,top:412,clip:600,s:2.34},{n:'o-front-officer-blue',x:1216,top:412,clip:600,s:2.34,lead:1,so:2.83,by:{d_officer2:'n139h52-d_officer2'}}],
  glass:{c:'rgba(190,215,226,.22)',r:[[128,380,385,220],[576,380,385,220],[1024,380,385,220]]},
  crowd:[['t2-backpacker-back',190,845],['t2-man-thobe-back',452,845]],crowdZ:{'t2-backpacker-back':1.29,'t2-man-thobe-back':1.29}},
 /* 羽田の出発ゲート(タスク043): 人なしの背景をフルブリード。券で絵が出し分けられる(oneworld=DOHA・Qatar Airways / Star=ISTANBUL・Turkish Airlines)。
    ルル(左・102px)とキング(右・114px)は広間と同じ後ろ姿で、足もとは y=884。相手の係員は絵には出さず(声だけ)、話すときカウンターの上に「…」を出す(bubble)。
    秘密イベント(ルルの拾い物)は、この場面を遊び終えたとき 保存の keep に入るだけで、絵にも画面にも何も出さない(予告しない) */
 /* タスク225: 羽田の出発ゲートに係員(日本の空港スタッフ)を出す。ゲートのカウンター(左)の右どなりに全身で立つ(足もと y=690・×0.4=キングより少し小さく。キングより奥)。
    絵はチケット売り場の日本人スタッフ(n139h114-desk_*)と同じ人で、制服の色だけ航空会社に合わせる(Qatar=えんじ / Turkish=赤)。声の性別に合わせて話者ごとに絵を選ぶ。
    話し相手が係員でない場面(hnd_return の落とし物の持ち主)は出さない(skip) */
 hgate_ow:{bg:'haneda-departure-gate-v2-ow.png',mode:'wide',hall:{lulu:{n:'hall-lulu-back',x:690,by:884},king:{n:'hall-king-back',x:760,by:884},bubble:{x:250,y:552},
  staff:{x:430,by:690,z:.456,sp:{gate_agent:'hgate-staff-ow-f',gate_agent2:'n139h114-desk_ow'},skip:['hnd_return']}}},
 hgate_st:{bg:'haneda-departure-gate-v2-star.png',mode:'wide',hall:{lulu:{n:'hall-lulu-back',x:690,by:884},king:{n:'hall-king-back',x:760,by:884},bubble:{x:250,y:552},
  staff:{x:430,by:690,z:.456,sp:{gate_agent:'n139h114-desk_star',gate_agent2:'hgate-staff-st-m'},skip:['hnd_return']}}},
 /* 羽田のチェックイン・Turkish(タスク055): 人なしの背景(1536×960)。係員(タスク225から日本人スタッフ n139h114-desk_star。前は tk-clerk-star)はカウンター3番の前に全身で立つ(足もと y=700)。ベルトの荷物は別素材で、係員の右どなりのベルト(x1132〜1234・面 y=606)の上を横へ動く(背景に焼き込まない)。
    ルル(左)とキング(右)は室内の大きさの後ろ姿(tk-)。足もと y=884。影は同梱プレビューと同じ(shF:1)。oneworld 側(checkinQ)は対象外 */
 hcheckin_st:{bg:'haneda-turkish-checkin-v1.png',mode:'wide',dep:{shF:1,lulu:{n:'tk-lulu-back',x:716,by:884},king:{n:'tk-king-back',x:800,by:884},
  npcS:{tk_checkin:{n:'n139h114-desk_star',x:1024,by:700,sw:150}},bubble:{x:1024,y:400},
  fx:[{k:'shuttle',img:'haneda-checkin-belt-bag.png',x0:1132,x1:1234,w:80,h:96,by:606,v:20,wait:2}]}},
 /* 羽田の出発・残り5場面(タスク067)。結びは本編側の artIdFor だけ(ドーハ側ビルドには入れない)。配置の正本=素材パックの配置プレビュー。背景はどれも人なし(1536×960)。
    hcheckin_ow=Qatar側のチェックイン(bg checkinQ・vid が hnd_ のときだけ。ナイロビの checkinQ は ncheckin のまま)。055 のターキッシュ側と対の形(係員はタスク225から日本人スタッフ n139h114-desk_ow(前は紺スーツ tk-clerk)・足もと y=700。ベルトの荷物は別素材)。 */
 hcheckin_ow:{bg:'haneda-checkin-qatar-v1.png',mode:'wide',dep:{shF:1,lulu:{n:'tk-lulu-back',x:716,by:884},king:{n:'tk-king-back',x:800,by:884},
  npcS:{qr_checkin:{n:'n139h114-desk_ow',x:1024,by:700,sw:150}},bubble:{x:1024,y:400},
  fx:[{k:'shuttle',img:'haneda-checkin-qatar-belt-bag.png',x0:1132,x1:1234,w:80,h:96,by:606,v:20,wait:2}]}},
 /* 保安検査(bg security・vid が hnd_ のときだけ。ナイロビの nsec とは別の絵)。トレイは別素材(strips)をベルトの上に重ねる(底がベルト面 y=636)。
    タスク225: 看板を日本語が上の「保安検査場 / Security Checkpoint」に描き直した v2。係員(ドーハ・アテネと同じ o2-front-officer-blue)と並ぶ人(ナイロビの旅行者2人)は外した。
    2026-12-22(キング実機指摘): 日本の空港の女性スタッフの絵が届いた。ふたりの向かい側・X線の先の床の線(足もと y=764)に全身で立つ */
 hsec:{bg:'haneda-security-v2.png',mode:'wide',strips:[{img:'haneda-security-trays-strip.png',x:0,y:504,n:4,fw:1536,fh:144,step:1}],
  dep:{lulu:{n:'hall-lulu-back',x:690,by:884,w:153,h:236,sh:78},king:{n:'hall-king-back',x:774,by:884,w:158,h:264,sh:82},npcS:{sec_n1:{n:'n262h133-hnd_security',x:1040,by:764,sw:100}},bubble:{x:1330,y:560}}},
 /* 出国審査(bg immigH・vid が hnd_ のときだけ)。窓口は3つ(中心 x=320/768/1216・ガラス帯 y380〜600・カウンター上端 y=600)。係官は中央の窓口の中に頭と肩だけ(top=482・clip=600。入国審査 immig と同じ booths の作法。絵はプレビューから切り出した hexit-officer=幅97。既存の o2-front-officer-blue は110幅で合わない)。
    青いスーツケースも既存の artSuit(四角い箱)ではなく、プレビューの絵(hexit-suitcase。suitImg)。
    ふたりは中央の窓口の前に正面の立ち姿(歩いて入らない: dist を極小にして止まった状態から)。青いスーツケースはキングの右 x=862。表示灯は別素材(strips・1秒ごと) */
 /* タスク225: 看板を「出国審査 / Departure Immigration」に描き直した v2。窓口の係官3人(アテネ・ローマと同じ hexit-officer)と並ぶ人(ナイロビの旅行者)は外し、
    2026-12-22(キング実機指摘): 日本の空港の男性係官の絵が届いた。中央の窓口の中に上半身だけ(カウンター上端 y=600 で切る)。
    キングの後ろ姿に隠れないように、係官は窓口の右寄り x=880、ふたりは少し左(ルル 636→575・キング 760→710・スーツケース 862→812) */
 hexit:{bg:'haneda-exit-immigration-v2.png',mode:'wide',base:812,dist:.001,lulu:575,king:710,lh:196,kh:264,suit:812,suitImg:{n:'hexit-suitcase',x:812},   /* タスク243: ルルの高さ 236→196・位置 662→636(小さくなってキングの後ろに隠れないように)。ルルの頭がキングの0.77倍で、ほかの前向きの場面(0.64倍)より大きかった */
  strips:[{img:'haneda-exit-lights-strip.png',x:0,y:300,n:2,fw:1536,fh:64,step:1}],booths:[{n:'n262h118-hnd_immig',x:880,top:406,s:1.16,clip:600,lead:1,reg:1}]},
 /* 機内の会話場面(bg cabinQ=えんじ色の座席 / cabinT=赤いヘッドレスト・vid が hnd_plane_ のときだけ。048 の cabinseat・機内食 cabinmeal とは別の絵)。
    客室乗務員は ca-front を高さ274にした絵(npc/ca-front-274。頭105px＝この場面のキングの頭100pxの1.05倍)で通路に立つ(中心 x=1000・足もと y=896)。座席の画面と読書灯の明滅は別素材(全面・2社共通) */
 hcabin_ow:{bg:'haneda-cabin-qatar-pax-v1.png',mode:'wide',strips:[{img:'haneda-cabin-lights-strip.png',x:0,y:0,n:2,fw:1536,fh:960,step:1}],
  dep:{lulu:{n:'tk-lulu-back',x:596,by:896,w:172,h:269,sh:73},king:{n:'tk-king-back',x:712,by:896,w:178,h:300,sh:92},npcS:{qr_crew:{n:'ca-front-274',x:1000,by:896,sw:195,z:1.3}},bubble:{x:1000,y:610}}},
 /* ナイロビのカフェ2軒(タスク085-F): bg javaK=Java House / artK=Artcaffe(vid が nbo_java と nbo_art)。1536×960・人なし。
    店員(t-cafe-java 189×300 / t-cafe-art 192×300)はカウンターの向こう: x=768, top=220 から clip=520(カウンター上面)まで描き、腰から下は描かない(npc 方式=dep の clerk)。
    タスク139の続き: 3人(cafe_staff・3・4)は絵の腰(上から180px)をカウンター天板の上端 y=508 に合わせ、下半身は描かない(tops=328・clips=508)。
    主人公は hall 方式: ルル x=716・キング x=800、ともに by=884(キング w148 h248 / ルル w140 h234。tk-*-back を拡大)。吹き出しは x=768, y=200。
    pay=支払いの演出(061 の payFg)をカウンター(上面 y≈510)の上に出すための原点と倍率(旧画面の座標×k を足した位置) */
 javaK:{bg:'nairobi-cafe-java-v1.png',mode:'wide',dep:{lulu:{n:'tk-lulu-back',x:716,by:884,w:140,h:234},king:{n:'tk-king-back',x:800,by:884,w:148,h:248},
  clerk:{x:768,top:220,clip:520,tops:{cafe_staff:328},clips:{cafe_staff:508},idle:'cafe_staff'},npcS:{cafe_staff:'n139h120-cafe_staff',cafe_staff2:{n:'t-cafe-java',x:1030,by:816,sw:110,z:.8}},bubble:{x:768,y:200},pay:{ox:380,oy:324,k:3}}},   /* 直しパック 2026-12-22(キング実機): 隣のお客さん(cafe_staff2)がカウンターの上に立って見えた(カウンター越しの係員の枠に全身を置いていた)→ 店の床・キングの右どなり(右のテーブルの手前)に立たせる。店員(cafe_staff)は、話していない番もカウンターの向こうにいる(idle) */
 artK:{bg:'nairobi-cafe-art-v1.png',mode:'wide',dep:{lulu:{n:'tk-lulu-back',x:716,by:884,w:140,h:234},king:{n:'tk-king-back',x:800,by:884,w:148,h:248},
  clerk:{x:768,top:220,clip:520,tops:{cafe_staff3:328,cafe_staff4:328},clips:{cafe_staff3:508,cafe_staff4:508}},npcS:{cafe_staff3:'n139h120-cafe_staff3',cafe_staff4:'n139h120-cafe_staff4'},bubble:{x:768,y:200},pay:{ox:380,oy:324,k:3}}},
 /* ナイロビ便の機内(タスク085-G): bg cabinQ・vid が nbo_ のとき(nbo_plane1/2)。bg は乗客入り haneda-cabin-qatar-pax-v1.png、配置・strips は hcabin_ow と同じ。 */
 cabinQ:{bg:'haneda-cabin-qatar-pax-v1.png',mode:'wide',strips:[{img:'haneda-cabin-lights-strip.png',x:0,y:0,n:2,fw:1536,fh:960,step:1}],
  dep:{lulu:{n:'tk-lulu-back',x:596,by:896,w:172,h:269,sh:73},king:{n:'tk-king-back',x:712,by:896,w:178,h:300,sh:92},npcS:{qr_crew:{n:'n139h114-qr_crew',x:1000,by:896,sw:195,z:1.3},qr_crew2:{n:'n139h114-qr_crew2',x:1000,by:896,sw:195,z:1.3}},bubble:{x:1000,y:610}}},
 hcabin_st:{bg:'haneda-cabin-turkish-pax-v1.png',mode:'wide',strips:[{img:'haneda-cabin-lights-strip.png',x:0,y:0,n:2,fw:1536,fh:960,step:1}],
  dep:{lulu:{n:'tk-lulu-back',x:596,by:896,w:172,h:269,sh:73},king:{n:'tk-king-back',x:712,by:896,w:178,h:300,sh:92},npcS:{tk_crew:{n:'ca-front-274',x:1000,by:896,sw:195,z:1.3}},bubble:{x:1000,y:610}}},
 /* ナイロビの手荷物受け取り(タスク045): 人なしの背景(主ベルトは荷物も中央の島も描かない版)に、荷物6個が楕円の経路を1周 period 秒でまわる。
    ベルトの形(中心 cx,cy・経路の半径 rx,ry)は素材の絵(768×480)の半分の大きさの座標で書く。荷物は 2倍の NEAREST の粒のまま、2画素単位で動く。
    描く順: 奥の半分(sin<0)の荷物 → 中央の島 → 手前の半分の荷物 → ふたり。荷物は奥ほど小さく暗い(絵の段階 lv=13 を sin で引く)。手前では左→右、奥では右→左。
    ルル(左)とキング(右)は広間と同じ後ろ姿で、足もとは y=884(素材の静止画と同じ)。stopFor=この場面ではベルトを止める(雨もりの出来事「ベルトが止まった」) */
 bagclaim:{bg:'nairobi-baggage-base.png',mode:'wide',hall:{lulu:{n:'hall-lulu-back',x:716,by:884},king:{n:'hall-king-back',x:800,by:884},bubble:{x:1210,y:540}},
  belt:{isl:'nairobi-baggage-island.png',ix:552,iy:602,bags:'nairobi-baggage-bags.png',cw:112,ch:104,ax:56,ay:92,lv:13,n:6,cx:400,cy:330,rx:178,ry:28,period:24,stopFor:['nbo_ev_b_leak'],hero:{i:1,vid:'nbo_bag1',also:['nbo_ev_b_leak'],line:2,th:1.1,tpre:10,creep:.25,ease:1.2,hide:4}},
  /* 同じ便の旅行者(タスク047): nbo_bag1 の5往復のあいだ、ベルトの右端の横に立ち続ける(出入り・移動なし)。n=縮めた素材(126px)、x=足もとの中心、by=足もとの高さ、sw=影の幅(配置の正本プレビューから測定)。絵が読めないときは SP.traveler のドット絵で描く */
  staff:{vid:'nbo_bag2',n:'n139h56-bag_staff2',x:1040,by:884,sw:60,bub:{x:1060,y:746}},
  trav:{vid:'nbo_bag1',n:'t-backpacker-front',x:1065,by:840,sw:79,bub:{x:1085,y:688}},   /* bub=話している相手の頭の上の「…」(ルルと同じ x+20・頭の上26px)。
     キングの決定(2026-12-14): 旅行者はベルトの上でなく、ベルトの手前の床に立つ(足もと by 708→840。ベルトの縁の下端は約 y=786)。キングの足もと(884)との差44px=同じ足もとの線。頭56px÷キングの頭54px=1.037倍(基準1.0〜1.1)・全身126÷114=1.105倍(基準0.97以上) */
  wet:{vid:'nbo_ev_b_leak',n:'t-man-dashiki-front',sp:'ev_wet',x:1065,by:840,sw:79,bub:{x:1085,y:688}}},   /* キングの決定(2026-12-14): 雨もりの場面は、今ある絵の男性(声はケニアの男性 ev_wet)を話し相手として同じ床に立たせる。新しい絵は作らない。頭56px=キングの1.037倍・全身1.105倍 */
 /* ナイロビのホテルのロビー・歌手のイベント(タスク049): 人なしの背景(夜のロビー。右はしの肘かけ椅子のあるラウンジの隅)をフルブリード。
    歌手(正面・大人の高さ136px)はラウンジの隅の手前に立ち、歌っているあいだ 音符(♪)がのぼる(notes)。ルル(左)とキング(右)は広間と同じ後ろ姿で、歌手のほうを向いて少し離れて立つ。 */
 /* ホテルの歌場面(タスク060): 歌場面版の背景(nairobi-hotel-lobby-song-v1.png。受付前の赤カーペットの上に低い木の台とマイクスタンド)。通常のロビー(nlobby)は変えず、歌場面(nbo_song)だけがこちらを使う。
    座標は 1536×960。配置の正本=素材パックの配置プレビュー(tour-src/art/ref-song060/)から実測した値。歌手は台の上(中心 x=790・足もと y=734・高さ236)。
    観客5人は後ろ姿を半円に(people。奥=足もとの小さい順に描く。足と影は動かさず上半身だけ小さく揺れる)。ルル(左)とキング(右)は観客の中央(中心 708 / 844.5・足もと 948)。
    ダシキの男性は、プレビューでも手前のバックパッカーとマサイの陰にほぼ隠れる(見えるのは左はしだけ) */
 nsong:{bg:'nairobi-hotel-lobby-song-v1.png',mode:'wide',
  hall:{sage:{n:'hall-singer-stage',x:790,by:734},lulu:{n:'tk-lulu-back',x:708,by:948,rx:60,bx:46},king:{n:'tk-king-back',x:844,by:948,rx:64},notes:1},
  people:[{n:'a-back-safari',x:494,by:872,sw:150},{n:'a-back-thobe',x:584,by:898,sw:140},{n:'a-back-dashiki',x:1000,by:905,sw:138},{n:'a-back-backpacker',x:990,by:888,sw:118},{n:'a-back-maasai',x:1075,by:862,sw:128}]},
 /* ホテルのロビー・通常版(タスク066): 受付のスタッフがホテルを案内する場面(案内の3択=hub)。060の歌場面版(nsong)は使わなくなったが、設定と絵は残す。
    スタッフ(tk-clerk)は受付カウンターの向こうに立つ: 頭と肩〜カウンターの上(clip)まで描き、腰より上だけ小さく揺れる(037)。ルル(左)・キング(右)は足もとを赤いカーペットの手前に。 */
 nlobby:{bg:'nairobi-hotel-lobby-v1.png',mode:'wide',
  hall:{lulu:{n:'tk-lulu-back',x:700,by:934,rx:60,bx:46},king:{n:'tk-king-back',x:840,by:938,rx:64},clerk:{n:'tk-clerk',x:775,top:352,clip:498}}},
 /* プールサイドのショータイム(タスク066): 人なしの背景(nairobi-pool-v2.png)に、歌手・観客5人・ルル・キングを足もとの浅い順(奥→手前)に重ねる(stage)。
    座標は 1536×960 で、素材パックの配置の正本(プレビュー)どおり。歌手は高さ250(344から NEAREST で縮小)・中心 x=790・足もと y=734(台の上面の前端)。足と影は動かさない(037)。
    歌っているあいだは、テーマ曲の拍(beats)ごとに立つ絵・歌う絵(sing1/sing2)を切りかえる。観客5人は高さ250(後ろ姿)・ルル(712,886)・キング(838,890)は等倍。
    strips: 水面のきらめき(ゆっくり)と、窓・電飾・バーの照明(lights。sync='beat' = 曲が鳴っているあいだは曲の再生位置の拍に合わせて切りかえ、鳴っていないときはゆっくり明滅) */
 npool:{bg:'nairobi-pool-v2.png',mode:'wide',
  strips:[{img:'nairobi-pool-sparkle-strip-v2.png',x:56,y:484,n:4,fw:1148,fh:206,step:.9},{img:'nairobi-pool-lights-strip.png',x:0,y:0,n:4,fw:1536,fh:960,step:1.6,sync:'beat'}],
  stage:{spot:1,singer:{f:'s-stand-front',a:'s-stand-sing1',b:'s-stand-sing2',x:790,by:734,notes:1},
   people:[{n:'b-back-maasai',x:1142,by:856,sw:128},{n:'b-back-safari',x:462,by:864,sw:150},{n:'b-back-backpacker',x:1064,by:868,sw:118},{n:'b-back-thobe',x:585,by:900,sw:140},{n:'b-back-dashiki',x:960,by:906,sw:138}],
   lulu:{n:'tk-lulu-back',x:712,by:886,rx:60,bx:46},king:{n:'tk-king-back',x:838,by:890,rx:64}}},
 /* 静かなプール(タスク077): ロビーの案内「The swimming pool」の行き先 nbo_pool1。背景は同じ(nairobi-pool-v2.png・人なし)・既存の2ストリップも同じ(水面のきらめき/照明)。歌手と観客は置かず、ルルとキングだけ。
    ふたりの足もとは npool の stage 配置と同じ(ルル x=712・by=886／キング x=838・by=890、後ろ姿)。曲は鳴らないので、照明ストリップ(sync='beat')はゆっくり明滅のまま。
    既存の npool(ショータイム・歌場面)の定義は変えない(別定義で分ける)。 */
 npoolq:{bg:'nairobi-pool-v2.png',mode:'wide',
  strips:[{img:'nairobi-pool-sparkle-strip-v2.png',x:56,y:484,n:4,fw:1148,fh:206,step:.9},{img:'nairobi-pool-lights-strip.png',x:0,y:0,n:4,fw:1536,fh:960,step:1.6,sync:'beat'}],
  hall:{lulu:{n:'tk-lulu-back',x:712,by:886,rx:60,bx:46},king:{n:'tk-king-back',x:838,by:890,rx:64}}},
 /* 昼のプール(タスク117): 静かなプール nbo_pool1 の朝・昼版。背景は PM 素材 nairobi-pool-day-v1.png(1536×960・人なし。夜版 nairobi-pool-v2.png と同じ構図)。夜版の照明ストリップ(窓・電飾の明滅)は夜の絵なので昼は使わず、水面のきらめきだけ重ねる。ふたりの足もとは npoolq と同じ。
    夕・夜は npoolq(夜版)。artIdFor が TOD.isDay()(朝・昼)で npoolD / npoolq を選ぶ。 */
 npoolD:{bg:'nairobi-pool-day-v1.png',mode:'wide',
  strips:[{img:'nairobi-pool-sparkle-strip-v2.png',x:56,y:484,n:4,fw:1148,fh:206,step:.9}],
  hall:{lulu:{n:'tk-lulu-back',x:712,by:886,rx:60,bx:46},king:{n:'tk-king-back',x:838,by:890,rx:64}}},
 /* 閉まっているバー(タスク117): nbo_bar_q(朝・昼)。背景は nbar と同じ(nairobi-balcony-bar-v1.png)。照明の明滅(夜の明かり)・カーテンの動き・バーテンダーは外す(「アレ、いない？」)。ルル・キングは nbar と同じ位置・大きさ。 */
 nbarQ:{bg:'nairobi-balcony-bar-v1.png',mode:'wide',
  hall:{lulu:{n:'tk-lulu-back',x:712,by:908,w:129,h:200},king:{n:'tk-king-back',x:838,by:912,w:148,h:248}}},
 /* バルコニーバル(タスク077・077b確定): 場面 nbo_bar1。背景 nairobi-balcony-bar-v1.png(1536×960・人なし・文字なし)。動くものは背景に描き込まず別ストリップ:
    lights=フェストゥーン・ペンダントの明かりの明滅+窓と星の瞬き(全画面 4コマ・fw1536 fh960・(0,0))／curtain=バーの右の赤いカーテンの揺れ(4コマ・96×490・(1120,88)。背景側には棒だけ)。
    ルル・キングは室内基準の大きさ指定の後ろ姿(ルル129×200・キング148×248。075 の nroom と同じ「素材を拡大して置く」見え方。影なし=同梱プレビューと同じ画素。足もと ルル y=908・キング y=912)。
    バーテンダー(tk-bartender 135×278。PM素材 npc-front-man-suit-2 を表示サイズにした同梱ファイルがそのまま正本)はカウンターの向こう: top=350 から clip=500(カウンター上面)まで描き、腰から下は描かない。上半身だけ小さく揺れる。
    座標はすべて背景の画素から測定済みの確定値(同梱プレビューが配置の正本)。切り替えは song_data.py の BAR_READY の1か所 */
 nbar:{bg:'nairobi-balcony-bar-v1.png',mode:'wide',
  strips:[{img:'nairobi-balcony-bar-lights-strip.png',x:0,y:0,n:4,fw:1536,fh:960,step:1.1},{img:'nairobi-balcony-bar-curtain-strip.png',x:1120,y:88,n:4,fw:96,fh:490,step:1.4}],
  hall:{lulu:{n:'tk-lulu-back',x:712,by:908,w:129,h:200},king:{n:'tk-king-back',x:838,by:912,w:148,h:248}},
  bartender:{n:'tk-bartender',x:784,top:350,clip:500}},
 /* 機内の対面アップ(タスク048): 1日目の最初の長距離便。CAアナウンス・イベントの2場面。背景は人なし(cabin-close-bg)と、食事のあと(cabin-close-meal。ふたりは絵に描かれている)。
    cabinseat=CAが席に来る場面とマイク画面: キング・ルルは座った上半身。既存の室内の絵(room-king-idle / room-lulu-idle)を、食事の絵(cabin-close-meal)より小さめの 約1.82倍(NEAREST。タスク063: キングの頭がCAの1.2倍以内になるよう2.17から下げた)・頭の中心の横位置はそのまま、テーブルの上端に腰が来る高さ(x,y=左上)で重ね、
      テーブルの上端(clip=585)で切る(テーブルは背景の絵)。CAは正面の絵(npc/ca-front・139×266)を同じ倍率で、右の通路側に立たせる(足もと by)。話しているとき「…」を出す。
    cabinmeal=食事の場面: 背景の絵そのまま。ルルが話しているとき、ルルの頭の上に「…」を出す(bubble) */
 cabinseat:{bg:'cabin-close-bg.png',mode:'room',seat:{king:{x:855,y:227,s:1.82},lulu:{x:468,y:263,s:1.83},clip:585,ca:{n:'ca-front',x:1345,by:800,s:2.17,clip:690}}},
 cabinmeal:{bg:'cabin-close-meal.png',mode:'room',meal:{bubble:{x:672,y:176}}}};

/* ナイロビ出発まわり(タスク054)。ほかの場面と同じく、絵は 1536×960 の座標。mode:'wide' は歩く人物の絵の読み込み用(この場面では歩かない)。
   背景は人なし。ルル(左)とキング(右)は室内の大きさの後ろ姿(tk-)。立つ旅行者は室内の大きさ(t2-=高さ252px)。係員はカウンターの高さで切って下は描かない。
   場面ごとの配置は、背景の画素から測った値(カウンターの上端・ベルトの面・床の線)に合わせてある */
var TLU='tk-lulu-back',TKG='tk-king-back';
/* チェックイン: 赤いカウンター7〜10番。係員(1)は8番、(2)は「となりのカウンター」の9番。カウンターの上端(濃い灰のふた)は y=528。荷物は8番/9番の右どなりのベルト(x 814〜920 / 1130〜1236, 面は y=604) */
ART.ncheckin1={bg:'nairobi-checkin-v1.png',mode:'wide',dep:{lulu:{n:TLU,x:690,by:925},king:{n:TKG,x:790,by:925},clerk:{x:709,top:388,clip:528,keep1222:1},
 npcS:{qr_checkin:'n139h114-qr_checkin',qr_checkin2:'n139h114-qr_checkin2'},bubble:{x:709,y:372},
 fx:[{k:'shuttle',img:'nairobi-checkin-belt-bag.png',x0:814,x1:920,w:80,h:96,by:604,v:20,wait:2}],
 people:[{n:'t2-safari-back',x:200,by:940},{n:'t2-man-thobe-back',x:330,by:945},{n:'t2-woman-hijab-front',x:1390,by:940}]}};
ART.ncheckin2={bg:'nairobi-checkin-v1.png',mode:'wide',dep:{lulu:{n:TLU,x:1006,by:925},king:{n:TKG,x:1106,by:925},clerk:{x:1025,top:388,clip:528,keep1222:1},
 npcS:{qr_checkin:'n139h114-qr_checkin',qr_checkin2:'n139h114-qr_checkin2'},bubble:{x:1025,y:372},
 fx:[{k:'shuttle',img:'nairobi-checkin-belt-bag.png',x0:1130,x1:1236,w:80,h:96,by:604,v:20,wait:2}],
 people:[{n:'t2-maasai-back',x:200,by:940},{n:'t2-backpacker-back',x:330,by:945},{n:'t2-man-dashiki-front',x:1390,by:940}]}};

/* 保安検査: 左の手前のベルト(x 0〜528・面 y=648)は X線の機械へ入り、右のベルト(x 862〜1258)は機械から出てくる。トレイは両はしで切る */
var SECQ=function(it,it2){return [{k:'queue',img:'nairobi-security-items.png',x0:0,x1:528,by:648,v:14,gap:150,items:it},{k:'queue',img:'nairobi-security-items.png',x0:862,x1:1258,by:648,v:14,gap:150,items:it2}]};
ART.nsec1={bg:'nairobi-security-v1.png',mode:'wide',dep:{lulu:{n:TLU,x:700,by:930},king:{n:TKG,x:800,by:930},bubble:{x:1215,y:400},
 npcS:{sec_n1:{n:'n139h114-sec_n1',x:1215,by:730,sw:140},sec_n2:{n:'n139h114-sec_n2',x:1215,by:730,sw:130}},
 fx:SECQ([{c:2,s:0,x:60},{c:3,s:0,x:260}],[{c:1,s:0,x:900},{c:4,s:0,x:1100}]),
 people:[{n:'t2-safari-back',x:200,by:950},{n:'t2-woman-hijab-back',x:330,by:955}]}};
ART.nsec2={bg:'nairobi-security-v1.png',mode:'wide',dep:{lulu:{n:TLU,x:700,by:930},king:{n:TKG,x:800,by:930},bubble:{x:1215,y:400},
 npcS:{sec_n1:{n:'n139h114-sec_n1',x:1215,by:730,sw:140},sec_n2:{n:'n139h114-sec_n2',x:1215,by:730,sw:130}},
 fx:SECQ([{c:4,s:0,x:80},{c:0,s:0,x:300}],[{c:5,s:0,x:880},{c:2,s:0,x:1120}]),
 people:[{n:'t2-maasai-back',x:200,by:950},{n:'t2-backpacker-back',x:330,by:955}]}};
/* 免税店: 広告画面は左の棚のテレビ(外枠 x 300〜477 / y 280〜393)。レジのカウンターの上端は y=602(右の棚の下) */
var DFAD={k:'strip',img:'nairobi-dutyfree-screen-strip.png',x:301,y:281,fw:176,fh:112,n:3,every:2.5};
ART.nduty1={bg:'nairobi-dutyfree-v1.png',mode:'wide',dep:{lulu:{n:TLU,x:1130,by:935},king:{n:TKG,x:1240,by:935},clerk:{x:1280,top:417,clip:602},
 npcS:{duty_staff:'n139h114-duty_staff',duty_staff2:'n139h114-duty_staff2',ev_trav3:{n:'t2-woman-hijab-front',x:1010,by:900}},bubble:{x:1280,y:400},fx:[DFAD],
 people:[{n:'t2-man-thobe-back',x:170,by:930},{n:'t2-maasai-back',x:300,by:940}]}};   /* 直しパック 2026-12-22: 割りこみの旅行者(ev_trav3=ヒジャブの女性)と同じ人が後ろ姿でも立っていた → マサイの人に */
ART.nduty2={bg:'nairobi-dutyfree-v1.png',mode:'wide',dep:{lulu:{n:TLU,x:1130,by:935},king:{n:TKG,x:1240,by:935},clerk:{x:1280,top:417,clip:602},
 npcS:{duty_staff:'n139h114-duty_staff',duty_staff2:'n139h114-duty_staff2'},bubble:{x:1280,y:400},fx:[{k:'strip',img:'nairobi-dutyfree-screen-strip.png',x:301,y:281,fw:176,fh:112,n:3,every:2.5,ph:2.5}],
 people:[{n:'t2-safari-back',x:170,by:930},{n:'t2-backpacker-back',x:300,by:940}]}};

/* ラウンジ: 座る人6人の配置・ポーズ・向きは正本プレビュー(nairobi-lounge-v2-preview2.png)から測った値(sit は座面に足が着く全身。影なし)。
   時計の針の中心(850,222)(954,222)(1058,222)・TV画面 x826〜1082 / y348〜476。丸ブースのマサイ男性だけ、正本どおり手前のテーブルが下半身を隠す(after) */
var LOUNGEFX=[{k:'clock',img:'nairobi-lounge-clock-hands.png',fw:64,fh:64,n:12,every:1,c:[[850,222],[954,222],[1058,222]],off:[0,4,8]},
 {k:'strip',img:'nairobi-lounge-tv-strip.png',x:826,y:348,fw:256,fh:128,n:4,every:2.5}];
/* 直しパック 2026-12-22(キング実機): 「人が多く重なる・受付の人が壁のテレビに埋まる・座る人と立つ人の大きさが合わない・キングとルルがでかい」。
   - 大きさ: 背景の倍率(ARTBG253 nairobi-lounge-v2 = .77)で、全員を素材そのままの大きさにもどす(座る絵 104×198 は、椅子・ソファの足の底に足裏が合う作り。by=椅子の足の底)。
   - 人数: 6人 → 4人。重なっていたサファリ帽(手前左の椅子)とトーブ(赤いソファ)を外し、ダシキの人はオレンジのソファの右寄りへ(後ろのソファの人と重ならない)。
   - 受付: 背景に受付の机が無い(TVの下の棚をカウンターにしていたのでTVに埋まって見えた)→ 受付の人は床に全身で立つ(右の壁ぎわ・絵の前)。ふたりは入口がわ(右上の空いた床)に立つ。
   - となりのお客さんの場面(nlounge2)は、ふたりがソファの手前(中央下の空いた床)に立つ。
   床の空き(背景の画素から測定): 上の帯 y630〜710・x786〜1535 / 中央下 y830〜950・x710〜1000。 */
var LOUNGEPPL=[{id:'hijab',sit:1,n:'t-woman-hijab-sit-front',x:576,by:720},{id:'dashiki',sit:1,n:'t-man-dashiki-sit-front',x:712,by:848},
 {id:'maasai',sit:1,n:'t-maasai-sit-front',x:1305,by:882,after:{img:'nairobi-lounge-front-054.png',x:1256,y:667}},{id:'backpacker',sit:1,n:'t-backpacker-sit-front',x:1380,by:950}];
ART.nlounge1={bg:'nairobi-lounge-v2.png',mode:'wide',dep:{noLay252:1,lulu:{n:TLU,x:1060,by:684},king:{n:TKG,x:1220,by:684},
 npcS:{lounge_staff:{n:'n139h114-lounge_staff',x:1448,by:650,sw:100}},bubble:{x:1448,y:380},fx:LOUNGEFX,people:LOUNGEPPL}};
ART.nlounge2={bg:'nairobi-lounge-v2.png',mode:'wide',dep:{noLay252:1,lulu:{n:TLU,x:820,by:930},king:{n:TKG,x:980,by:930},
 npcS:{lounge_guest:{p:'dashiki'}},bubble:{x:712,y:620},fx:LOUNGEFX,people:LOUNGEPPL.map(function(q){return Object.assign({},q)})}};
/* ゲート: 窓の外の飛行機=重ね絵を左へゆっくりタキシング(柱・桟の手前には出ない)。FIDS は (1184,356) に静止。受付の机(14番)の上端は y=660 */
var GATEFX=[{k:'plane',img:'nairobi-gate-plane.png',dx0:70,span:320,v:8,fade:2.5,pause:3,clip:[22,86,1490,506],front:[[760,86,27,506],[1140,86,26,506],[1218,86,39,506],[380,86,26,506],[280,86,42,506],[0,336,1536,16]]},
 {k:'still',img:'nairobi-gate-fids.png',x:1184,y:356}];
ART.ngate1={bg:'nairobi-gate-v1.png',mode:'wide',dep:{lulu:{n:TLU,x:700,by:940},king:{n:TKG,x:800,by:940},clerk:{x:1290,top:480,clip:660},
 npcS:{gate_agent:'n139h114-gate_agent',gate_agent2:'n139h114-gate_agent2'},bubble:{x:1290,y:470},fx:GATEFX,
 people:[{n:'t2-safari-back',x:140,by:950},{n:'t2-man-thobe-back',x:1440,by:950}]}};
ART.ngate2={bg:'nairobi-gate-v1.png',mode:'wide',dep:{lulu:{n:TLU,x:700,by:940},king:{n:TKG,x:800,by:940},clerk:{x:1290,top:480,clip:660},
 npcS:{gate_agent:'n139h114-gate_agent',gate_agent2:'n139h114-gate_agent2'},bubble:{x:1290,y:470},fx:GATEFX,
 people:[{n:'t2-maasai-back',x:140,by:950},{n:'t2-man-dashiki-back',x:1440,by:950}]}};
/* ナイロビの滞在(タスク058): サファリ(nbo_safari)とマサイマーケット(nbo_market)。背景は人なし・動物なし・布なし(1536×960 フルブリード)。配置の正本は同梱プレビュー(docs/materials/058/*-preview.png)。
   ルル(左)とキング(右)は広間と同じ後ろ姿(hall-lulu-back x=716・hall-king-back x=800、足もと y=884)。プレビューの画素と一致するまで測った位置(最大一致 100%)。
   fx の fauna=動物の別素材(透過PNG)。x=足もとの中心、by=足もとの高さ。影はプレビューと同じ(背景の色を 0.75 倍にする楕円・12行・幅=sw・中心 sx)。
   時間だけで小さく揺れる(足と影は動かず、上半身だけ)。奥の動物から順に描く。ガイド・店の人は素材の旅行者(t-safari-front / t-maasai-front)で、話すとき「…」を出す。
   cloths=マーケットの中央の屋台に吊るした布。2コマ(112×168)をゆっくり切り替えて、布が風にゆれる。 */
var FAUNA=function(n,x,by,sw,per,amp,sx){return {k:'fauna',img:'nairobi-safari-'+n+'.png',x:x,by:by,sw:sw,sx:sx,per:per,amp:amp}};
ART.nsafari={bg:'nairobi-safari-v1.png',mode:'wide',dep:{shF:1,lulu:{n:'hall-lulu-back',x:716,by:884},king:{n:'hall-king-back',x:800,by:884},
 npcS:{safari_guide:{n:'t-safari-front',x:1000,by:850,sw:79}},
 fx:[FAUNA('giraffe',1090,660,178,.6,3,1060),FAUNA('ostrich',590,690,129,1.3,3),FAUNA('zebra',380,700,233,.9,3),FAUNA('gazelle',830,730,149,1.1,3),FAUNA('rhino',1250,730,237,.45,2),FAUNA('lion',250,760,237,.5,2)]}};
ART.nmarket={bg:'nairobi-market-v1.png',mode:'wide',dep:{shF:'rgba(3,10,21,.4)',lulu:{n:'hall-lulu-back',x:716,by:884},king:{n:'hall-king-back',x:800,by:884},
 npcS:{market_vendor:{n:'t-maasai-front',x:900,by:596,sw:79,z:2.14}},
 fx:[{k:'strip',img:'nairobi-market-cloths-strip.png',x:704,y:326,fw:112,fh:168,n:2,every:1.4}]}};
/* 店番イベント1回目(タスク120): ナイロビの雑貨屋。背景はマサイマーケットと同じ(nairobi-market-v1)。店主は同梱の専用絵(中央の屋台の中・足もと y=560)、客はふたりの右の床に立つ。
   ふたり(ルル左・キング右)の位置と布の揺れは nmarket と同じ。ルルは最後までいる。 */
ART.nzakka={bg:'nairobi-market-v1.png',mode:'wide',dep:{shF:'rgba(3,10,21,.4)',lulu:{n:'hall-lulu-back',x:716,by:884},king:{n:'hall-king-back',x:800,by:884},
 npcS:{nbo_keeper:{n:'nbo-zakka-keeper',x:770,by:560,sw:80,z:2.14},nbo_c1:{n:'t-man-dashiki-front',x:1010,by:850,sw:79},nbo_c2:{n:'t-woman-hijab-front',x:1010,by:850,sw:79},
  nbo_c3:{n:'t-backpacker-front',x:1010,by:850,sw:79},nbo_c4:{n:'t-safari-front',x:1010,by:850,sw:79}},
 fx:[{k:'strip',img:'nairobi-market-cloths-strip.png',x:704,y:326,fw:112,fh:168,n:2,every:1.4}]}};
/* アテネ(タスク090 到着 / タスク091 街・出発): 人なしの背景(1536×960)。ふたりは後ろ姿(足もと y=884。ルルが左 x=700・キングが右 x=836。ロヴァニエミと同じ大きさ)。
   相手の人物は既存の素材の流用(アテネ専用の人物素材はまだ無い)。画像が読めないときは build.py の BGA(コード描画)にもどる。
   到着(athens-arrival-v2・093で v1→v2): 窓口は5つ(6〜10番。ガラス y432〜585・カウンター上面 y=585・中央=8番 x=769)。入国審査の係官は窓口の中(頭〜カウンターの高さ y=585 で切る)。客引きと運転手・地下鉄の係員は、ふたりの右の床に立つ(客引き=話し相手が替わるので同じ画面に2人)。
   街(athens-street-v2): 左がタベルナ(戸口 x30〜240・y660〜880・メニュー板 y775〜)・右がおみやげの壁(x1212〜)。店員は戸口の前(x150・足もと y775)、おみやげ屋の人は右の壁ぎわの石畳(x1140・足もと y915)。ホテル(athens-hotel-v2)は手前が一面のベッド(y745〜)なので、3人はベッドの奥の縁(足もと y=752)に立つ。
   出発(athens-departure-v2): 受付は1本(カウンター上面 y=595・看板の隙間 x=775)。チェックインの係員は看板「123」と「eTicket」の間でカウンターの向こう(y=595 で切る)。出国審査の列と搭乗口の係員は、ふたりの右に立つ。 */
ART.athimm1={bg:'athens-arrival-v2.png',mode:'wide',dep:{lulu:{n:TLU,x:688,by:884,w:138,h:215,sh:84},king:{n:TKG,x:846,by:884,w:143,h:240,sh:98},clerk:{x:769,top:425,clip:585,zs:{a_officer:1.27}},npcS:{a_officer:'hexit-officer'},bubble:{x:769,y:417}}};
ART.athimm2={bg:'athens-arrival-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},clerk:{x:769,top:412,clip:585,zs:{a_officer2:2.35}},npcS:{a_officer2:'o-front-officer-blue'},bubble:{x:769,y:417}}};   /* 2026-12-24(キング「ドーハとアテネ」): 2.73→2.35。頭だけ浮いて見えた(あごでカウンターに切れていた)→ 窓の中に帽子〜肩まで。描く倍率は約2.0(ドーハの左右の係官と同じ考え方)・頭はキングの0.90倍 */
ART.athtaxi={bg:'athens-arrival-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},people:[{id:'tout',n:'n144h56-a_tout',x:1040,by:890,sw:90},{id:'drv',n:'n144h56-a_driver',x:1250,by:850,sw:70}],npcS:{a_tout:{p:'tout',n:'n144h56-a_tout'},a_driver:{p:'drv',n:'n144h56-a_driver'}}}};
ART.athmetro={bg:'athens-arrival-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{a_metro:{n:'o-front-officer-blue',x:1040,by:890,sw:70},a_metro2:{n:'t-backpacker-front',x:1040,by:890,sw:79}}}};
ART.athcafe={bg:'athens-street-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{a_waiter:{n:'w-front-man-dashiki',x:150,by:775,sw:90},a_waiter2:{n:'n254h116-a_waiter2',x:1050,by:890,sw:70},a_family:{n:'n254h123-a_family',x:1080,by:890,sw:234},a_bill:{n:'w-front-man-dashiki',x:150,by:775,sw:90},a_acro:{n:'o-front-officer-green-1',x:1050,by:890,sw:70},a_guard:{n:'o-front-officer-blue',x:1050,by:890,sw:70},a_view:{n:'t-backpacker-front',x:1050,by:890,sw:79},a_mdesk:{n:'o-front-woman-blonde-suit',x:1050,by:890,sw:70},a_mcafe:{n:'w-front-man-suit-1',x:1000,by:890,sw:70},a_plaka:{n:'n254h123-a_plaka',x:1050,by:890,sw:64},a_cat:{n:'o-front-woman-blonde-coat',x:1050,by:890,sw:70},a_lyca:{n:'t-safari-front',x:1050,by:890,sw:79},a_freddo:{n:'o-front-woman-blonde-suit',x:1050,by:890,sw:70}}}};
ART.athshop={bg:'athens-street-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{a_shop:{n:'t-woman-hijab-front',x:1140,by:915,sw:79},a_olive:{n:'w-front-man-dashiki',x:1140,by:860,sw:90},a_fish:{n:'t-safari-front',x:1140,by:890,sw:79},a_flea:{n:'t-woman-hijab-front',x:1140,by:915,sw:79}}}};
/* 2026-12-16 アテネの部屋 v4(おちゃが実写真から描き直した完成素材。無加工): 床の帯の上端 y=840 → 3人の足裏は y=865(850〜880)。大きさは他の都市と同じ決め方(artBigLay)のまま変えない。
   窓(ガラス x440〜712・y262〜562)の外を、雲 athens-hotel-cloud.png(144×80)が ゆっくり右へ流れてループ(ovl の drift。窓の中だけ・上端 y=256 前後・神殿は隠しすぎない)。アテネの部屋を使う場面は ath_hotel1(チェックイン)・ath_hotel2(朝食=朝)・ath_hotel3(チェックアウト)・ath_x_hotel_roof(屋上の人)の4つ全部がこの ART.athhotel(別の部屋絵は持たない)。 */
ART.athhotel={bg:'athens-hotel-v4.png',mode:'wide',ovl:[{k:'drift',img:'athens-hotel-cloud.png',w:144,h:80,x0:440,y0:262,x1:712,y1:562,y:256,t:60,over:0}],dep:{lulu:{n:'hall-lulu-back',x:640,by:865},king:{n:'hall-king-back',x:776,by:865},npcS:{a_front:{n:'w-front-man-suit-1',x:1010,by:865,sw:70},a_bfast:{n:'o-front-woman-blonde-suit',x:1010,by:865,sw:70},a_checkout:{n:'w-front-man-suit-1',x:1010,by:865,sw:70},a_roof:{n:'o-front-woman-blonde-coat',x:1010,by:865,sw:70}}}};
/* 2026-12-17 アテネの完成背景13枚のうち12枚(おちゃの素材。無加工。tour-src/art/prep_athens_overlays.py は動くものの別素材だけ作る)。README-指示書.md の対応表どおり:
   athens-acropolis-entrance=ath_x_acro_ticket/ath_x_acro_guard(athacro) / athens-acropolis-view=ath_x_acro_view(athview) / athens-museum-desk=ath_x_museum_desk(athmdesk) / athens-museum-cafe=ath_x_museum_cafe(athmcafe)
   / athens-anafiotika=ath_x_anafi_cat(athanafi・猫は別素材) / athens-lycabettus-sunset=ath_x_lyca_sunset(athlyca・夕日と雲は別素材) / athens-market=ath_x_market_olive/ath_x_market_fish(athmarket)
   / athens-flea-market=ath_x_mona_flea(athflea) / athens-freddo-cafe=ath_x_coffee_freddo(athfreddo) / athens-hotel-breakfast=ath_hotel2(athbfast) / athens-hotel-lobby=ath_hotel3(athlobby) / athens-hotel-roof=ath_x_hotel_roof(athroof)。
   人物の大きさは背景の物(ドア・カウンター・机・窓・柱・手すり)に合わせる=ARTBG253 の f(キングの頭 140.5px×f)。足もとは背景ごとの床の線(by)1本。話し相手は同じ線に立ち、ふたりが相手の方を向く(artFace253)。
   カウンター越しの係員(clerk)は、カウンターの手前の縁(clip)で切る。頭は 118px(タスク237の決めごと: カウンター越しの人の頭は120px以下)=118÷(素材の頭px×f) の zs(art253 が f を掛けて 118px になる)。 */
ART.athacro={bg:'athens-acropolis-entrance.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:600,by:905},king:{n:'hall-king-back',x:748,by:905},npcS:{a_acro:{n:'n254h123-a_acro',x:1060,by:905,sw:85},a_guard:{n:'n254h123-a_guard',x:1060,by:905,sw:109}}}};
ART.athview={bg:'athens-acropolis-view.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:905},king:{n:'hall-king-back',x:836,by:905},npcS:{a_view:{n:'t-backpacker-front',x:1120,by:905,sw:79}}}};
ART.athmdesk={bg:'athens-museum-desk.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:540,by:905},king:{n:'hall-king-back',x:640,by:905},clerk:{x:900,top:521,clip:656,zs:{a_mdesk:1}},npcS:{a_mdesk:'n254h118-a_mdesk'},bubble:{x:900,y:470}}};
ART.athmcafe={bg:'athens-museum-cafe.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:640,by:905},king:{n:'hall-king-back',x:760,by:905},clerk:{x:370,top:513,clip:648,zs:{a_mcafe:1}},npcS:{a_mcafe:'n254h118-a_mcafe'},bubble:{x:370,y:466}}};
ART.athanafi={bg:'athens-anafiotika.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:600,by:905},king:{n:'hall-king-back',x:748,by:905},npcS:{a_cat:{n:'n254h116-a_cat',x:1040,by:905,sw:92}},cat254:{img:'athens-cat-v1.png',x:1175,by:905,sw:60}}};
ART.athlyca={bg:'athens-lycabettus-sunset.png',mode:'wide',
 ovl:[{k:'drift',img:'athens-lycabettus-cloud-1.png',w:224,h:64,x0:0,y0:60,x1:1536,y1:200,y:92,t:240,over:0},{k:'drift',img:'athens-lycabettus-cloud-2.png',w:176,h:48,x0:0,y0:60,x1:1536,y1:200,y:150,t:360,over:0}],
 strips:[{img:'athens-lycabettus-sun-strip.png',x:604,y:366,n:6,fw:192,fh:192,step:3}],
 dep:{lulu:{n:'hall-lulu-back',x:700,by:905},king:{n:'hall-king-back',x:836,by:905},npcS:{a_lyca:{n:'n254h131-a_lyca',x:1120,by:905,sw:83}}}};
ART.athmarket={bg:'athens-market.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:935},king:{n:'hall-king-back',x:700,by:935},clerk:{x:1285,top:511,clip:634,zs:{a_olive:1/1.1,a_fish:1/1.1},tops:{a_fish:521}},npcS:{a_olive:'n254h118-a_olive',a_fish:'n254h118-a_fish'},bubble:{x:1285,y:450}}};
ART.athflea={bg:'athens-flea-market.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:500,by:905},king:{n:'hall-king-back',x:640,by:905},npcS:{a_flea:{n:'n254h154-a_flea',x:1080,by:905,sw:183}}}};
ART.athfreddo={bg:'athens-freddo-cafe.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:600,by:895},king:{n:'hall-king-back',x:748,by:895},npcS:{a_freddo:{n:'n254h154-a_freddo',x:1060,by:895,sw:78}}}};
ART.athbfast={bg:'athens-hotel-breakfast.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:600,by:890},king:{n:'hall-king-back',x:748,by:890},npcS:{a_bfast:{n:'n254h154-a_hotel',x:1000,by:890,sw:76}}}};
ART.athlobby={bg:'athens-hotel-lobby.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:480,by:905},king:{n:'hall-king-back',x:620,by:905},clerk:{x:900,top:457,clip:592,zs:{a_checkout:1}},npcS:{a_checkout:'n254h118-a_hotelc'},bubble:{x:900,y:410}}};
ART.athroof={bg:'athens-hotel-roof.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:600,by:905},king:{n:'hall-king-back',x:748,by:905},npcS:{a_roof:{n:'o-front-woman-blonde-coat',x:1060,by:905,sw:105}}}};
ART.athck={bg:'athens-departure-v2.png',mode:'wide',dep:{lulu:{n:TLU,x:688,by:884,w:138,h:215,sh:84},king:{n:TKG,x:846,by:884,w:143,h:240,sh:98},clerk:{x:775,top:473,clip:595},npcS:{a_ck:'hexit-officer'},bubble:{x:775,y:433}}};
ART.athdep={bg:'athens-departure-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{a_dep:{n:'o-front-officer-blue',x:1160,by:890,sw:70},a_gate:{n:'w-front-pilot-fa',x:1160,by:890,sw:80}}}};
/* ローマ(タスク094 到着4・街3・出発3): 人なしの背景(1536×960・v2)。ふたりは後ろ姿(足もと y=884。ルルが左 x=700・キングが右 x=836。アテネと同じ大きさ)。相手の人物は既存の素材の流用。画像が読めないときは build.py の BGM(コード描画)にもどる。
   到着(rome-arrival-v2): 左に手荷物の窓口(カウンター x40〜418・上面 y=524。係員はカウンターの向こう x=229・y=524 で切る)、中央〜右に「Nastro · Belt 12」のベルト(y568〜)。客引き・案内係・乗り場の係・運転手・窓口の人は、ふたりの右の床(y>713)に立つ。
   街(rome-street。2026-12-17 完成背景に差し替え。旧 v2 の説明): 左がジェラテリア(戸口 x265〜378・y785〜858。店員は戸口の前 x=300・足もと y=860)・右がトラットリアの前の石畳(おみやげ屋の人 x=1180・足もと y=940)。ホテル(rome-hotel-v2)の3人は木の床(y≥876)に立つ(足もと y=900)。
   出発(rome-departure-v2): 切符の窓口「Biglietti · TICKETS」(x678〜1025・窓の中の暗い面 y622〜745)に駅員が立つ(y=745 で切る・x=765)。発車標(x96〜1154・y52〜420)の右半分「Partenze」の中身は背景に描いていないので、別素材 rome-departure-board-strip.png(420×240・2コマ・1秒ごと)を (714,142) に重ねる(fx strip。行き先だけ・時刻は「--:--」・ホーム番号は出ない=テルミニでは発車の少し前に出る)。
   車内の場面(rom_dep_train1)は、右のホーム(x≥1180・y≥690)に停まった電車のそばで、ふたりが乗客・車掌と話す。 */
ART.rombag={bg:'rome-arrival-v2.png',mode:'wide',dep:{lulu:{n:TLU,x:688,by:884,w:138,h:215,sh:84},king:{n:TKG,x:846,by:884,w:143,h:240,sh:98},clerk:{x:229,top:367,clip:530,zs:{m_bag:1.27}},npcS:{m_bag:'hexit-officer'},bubble:{x:229,y:370}}};
ART.rominfo={bg:'rome-arrival-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},people:[{id:'tout',n:'n144h56-m_tout',x:1040,by:890,sw:90},{id:'info',n:'n144h56-m_info',x:1250,by:880,sw:70}],npcS:{m_tout:{p:'tout',n:'n144h56-m_tout'},m_info:{p:'info',n:'n144h56-m_info'}}}};
ART.romtaxi={bg:'rome-arrival-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},people:[{id:'rank',n:'n144h56-m_rank',x:1040,by:890,sw:70},{id:'drv',n:'n144h56-m_driver',x:1250,by:880,sw:70}],npcS:{m_rank:{p:'rank',n:'n144h56-m_rank'},m_driver:{p:'drv',n:'n144h56-m_driver'}}}};
ART.romtrain={bg:'rome-arrival-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{m_rail:{n:'o-front-officer-green-1',x:1100,by:890,sw:70}}}};
ART.romcafe={bg:'rome-street.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:900},king:{n:'hall-king-back',x:836,by:900},npcS:{m_gelato:{n:'w-front-man-dashiki',x:330,by:900,sw:90},m_trat:{n:'n1217h116-m_trat',x:1250,by:900,sw:104},m_neighbor:{n:'n1217h116-m_neighbor',x:1250,by:900,sw:152},m_bill:{n:'w-front-man-dashiki',x:1250,by:900,sw:90},m_gelato2:{n:'n1217h116-m_gelato2',x:330,by:900,sw:88},m_guide:{n:'n1217h116-m_guide',x:1050,by:900,sw:87}}}};
ART.romshop={bg:'rome-street.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:900},king:{n:'hall-king-back',x:836,by:900},npcS:{m_shop:{n:'t-woman-hijab-front',x:1250,by:900,sw:79}}}};
ART.romhotel={bg:'rome-hotel-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:640,by:900},king:{n:'hall-king-back',x:776,by:900},npcS:{m_front:{n:'w-front-man-suit-1',x:1010,by:900,sw:70}}}};
ART.romdtick={bg:'rome-departure-v2.png',mode:'wide',dep:{lulu:{n:TLU,x:900,by:884,w:138,h:215,sh:84},king:{n:TKG,x:1058,by:884,w:143,h:240,sh:98},clerk:{x:765,top:620,clip:745,zs:{m_tk:1.06}},npcS:{m_tk:'hexit-officer'},bubble:{x:765,y:588}}};
ART.romdplat={bg:'rome-departure-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},fx:[{k:'strip',img:'rome-departure-board-strip.png',x:714,y:142,fw:420,fh:240,n:2,every:1}],npcS:{m_board:{n:'o-front-officer-blue',x:1010,by:900,sw:70}}}};
ART.romdtrain={bg:'rome-departure-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1020,by:884},king:{n:'hall-king-back',x:1150,by:884},people:[{id:'pax',n:'n144h52-m_pax',x:1290,by:889,sw:79},{id:'cond',n:'n144h54-m_cond',x:1410,by:889,sw:80}],npcS:{m_pax:{p:'pax',n:'n144h52-m_pax'},m_cond:{p:'cond',n:'n144h54-m_cond'}}}};
/* 2026-12-17 ローマの完成背景10枚(おちゃの rome-bg-pack。無加工。webp は png に変換しただけで画素は同じ)。README-指示書.md と「ローマ ボリューム増量 実装報告」の『背景が足りない場面』の表の対応どおり:
   rome-mouth=rom_x_mouth_truth(rommouth) / rome-underground=rom_x_underground(romunder) / rome-keyhole=rom_x_keyhole(romkey) / rome-market=rom_x_market_testaccio(rommarket)
   / rome-forum-sunset=rom_x_forum_view・rom_x_evening_walk(romforum) / rome-trevi=rom_x_trevi_coin・rom_x_ev_lulu_coin(romtrevi) / rome-terrace=rom_x_hotel_terrace(romterrace)
   / rome-breakfast=rom_hotel_breakfast・rom_hotel_checkout(rombfast) / rome-bar=rom_bar_standing・rom_bar_coperto(rombar) / rome-metro=rom_metro_validate(rommetro)。
   足もとは背景ごとの床の線(by)1本・倍率は ARTBG253(キングの頭 140.5px×f)・ふたりは後ろ姿(hall-*-back)で、話し相手はふたりの横に立てばタスク254(artRS254)が奥へ立たせ直す。
   カウンター越しの係員(rombar)は、カウンターの手前の縁(clip)で切る。頭は 118px(タスク237の決めごと)=118÷(素材の頭px×f) の zs(art253 が f を掛けて 118px になる)。素材の頭px: o-front-woman-blonde-suit は 112。 */
ART.rommouth={bg:'rome-mouth.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1248,by:905},king:{n:'hall-king-back',x:1384,by:905},npcS:{m_mouth:{n:'n1217h170-m_mouth',x:1090,by:905,sw:131}}}};
ART.romunder={bg:'rome-underground.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:420,by:905},king:{n:'hall-king-back',x:556,by:905},npcS:{m_under:{n:'n1217h116-m_under',x:1010,by:905,sw:92}}}};
ART.romkey={bg:'rome-keyhole.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1220,by:905},king:{n:'hall-king-back',x:1356,by:905},npcS:{m_keyhole:{n:'n1217h201-m_keyhole',x:1080,by:905,sw:146}}}};
ART.rommarket={bg:'rome-market.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:935},king:{n:'hall-king-back',x:700,by:935},npcS:{m_market:{n:'n1217h170-m_market',x:1040,by:935,sw:112}}}};
ART.romforum={bg:'rome-forum-sunset.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:480,by:905},king:{n:'hall-king-back',x:640,by:905},npcS:{m_forum:{n:'n1217h154-m_forum',x:232,by:905,sw:130},m_walk:{n:'o-front-woman-blonde-coat',x:232,by:905,sw:70}}}};
ART.romtrevi={bg:'rome-trevi.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},npcS:{m_coin:{n:'n1217h116-m_coin',x:1060,by:905,sw:101},m_coin2:{n:'n1217h116-m_coin2',x:1060,by:905,sw:135}}}};
ART.romterrace={bg:'rome-terrace.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:420,by:905},king:{n:'hall-king-back',x:548,by:905},npcS:{m_terrace:{n:'n1217h123-m_terrace',x:820,by:905,sw:85}}}};
ART.rombfast={bg:'rome-breakfast.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:460,by:900},king:{n:'hall-king-back',x:600,by:900},npcS:{m_bfast:{n:'n1217h154-m_bfast',x:860,by:900,sw:99},m_checkout:{n:'w-front-man-suit-1',x:860,by:900,sw:70}}}};
ART.rombar={bg:'rome-bar.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:480,by:905},king:{n:'hall-king-back',x:620,by:905},clerk:{x:800,top:536,clip:640,zs:{m_barista:.925,m_bar2:.95}},npcS:{m_barista:'n1217h116-m_barista',m_bar2:'o-front-woman-blonde-coat'},bubble:{x:800,y:454}}};
ART.rommetro={bg:'rome-metro.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:640,by:905},king:{n:'hall-king-back',x:780,by:905},npcS:{m_metro:{n:'n1217h154-m_metro',x:1060,by:905,sw:101}}}};
/*ZURFRA1217*/
/* 2026-12-17 チューリッヒ・フランクフルトの完成背景28枚(おちゃの zurich-frankfurt-bg-pack。無加工・webp→png の可逆変換)。数値は tour-src/art/gen_zurfra_art1217.py の1か所(このブロックはそこから作る)。
   ふたりは後ろ姿(hall-*-back)・足もとは背景ごとの床の線 by・倍率は ARTBG253。話し相手は立つ人(足もとはふたりより60px奥=タスク254)か、カウンター・売り台の向こう(clerk。頭は118px)。
   豆ちび(zurpiert・fragoethf)= 風景を眺める特別な場面だけ。wide の小さい人物が右から歩いて登場して止まる。通常サイズの場面(zurpier・fragoeth ほか)は立ったまま。 */
ART.zurwshop={bg:'zur-shop.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:450,by:905},king:{n:'hall-king-back',x:590,by:905},clerk:{x:1180,top:410,clip:600,zs:{z_watch: 1.003, z_choc: 1.003}},npcS:{z_watch:'n1217h107-z_watch',z_choc:'n1217h107-z_choc'},bubble:{x:1180,y:328}}};
ART.zurchoc={bg:'zur-chocolate.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:900,by:905},king:{n:'hall-king-back',x:1040,by:905},clerk:{x:1260,top:450,clip:640,zs:{z_lindt: 1.0, z_choc2: 1.0}},npcS:{z_lindt:'n1217h118-z_lindt',z_choc2:'n1217h118-z_choc2'},bubble:{x:1260,y:368}}};
ART.zurfond={bg:'zur-fondue.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1010,by:905},king:{n:'hall-king-back',x:1150,by:905},npcS:{z_fondue:{n:'n1217h193-z_fondue',x:640,by:845,sw:144},z_fneigh:{n:'n1217h193-z_fneigh',x:640,by:845,sw:150},z_fbill:{n:'n1217h193-z_fbill',x:640,by:845,sw:138}}}};
ART.zurbf={bg:'zur-breakfast.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:330,by:905},king:{n:'hall-king-back',x:470,by:905},npcS:{z_bfast:{n:'n1217h193-z_bfast',x:840,by:845,sw:99}}}};
ART.zurlob={bg:'zur-lobby.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:420,by:905},king:{n:'hall-king-back',x:560,by:905},clerk:{x:760,top:392,clip:582,zs:{z_checkout: 1.003}},npcS:{z_checkout:'n1217h107-z_checkout'},bubble:{x:760,y:310}}};
ART.zurlind={bg:'zur-lindenhof.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},npcS:{z_linden:{n:'n1217h123-z_linden',x:900,by:845,sw:88}}}};
ART.zurgross={bg:'zur-grossmunster.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},npcS:{z_gross:{n:'n1217h131-z_gross',x:900,by:845,sw:88}}}};
ART.zurfrau={bg:'zur-fraumunster.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1130,by:905},king:{n:'hall-king-back',x:1270,by:905},npcS:{z_frau:{n:'n1217h123-z_frau',x:1440,by:845,sw:80}}}};
ART.zuralley={bg:'zur-alley.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:300,by:905},king:{n:'hall-king-back',x:440,by:905},npcS:{z_alley:{n:'n1217h116-z_alley',x:640,by:845,sw:130}}}};
ART.zurpier={bg:'zur-pier.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:780,by:905},king:{n:'hall-king-back',x:920,by:905},npcS:{z_boat:{n:'n1217h123-z_boat',x:1120,by:845,sw:126}}}};
ART.zurlakec={bg:'zur-lake-cafe.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},npcS:{z_lake:{n:'n1217h116-z_lake',x:900,by:845,sw:69}}}};
ART.zurmkt={bg:'zur-market.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:480,by:905},king:{n:'hall-king-back',x:620,by:905},clerk:{x:860,top:515,clip:705,zs:{z_cheese: 0.998}},npcS:{z_cheese:'n1217h152-z_cheese'},bubble:{x:860,y:433}}};
ART.zurcorr={bg:'zur-corridor.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},npcS:{z_quiet:{n:'n1217h170-z_quiet',x:900,by:845,sw:115}}}};
ART.fratav={bg:'fra-tavern.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:480,by:905},king:{n:'hall-king-back',x:620,by:905},npcS:{f_tavern:{n:'n1217h185-f_tavern',x:940,by:845,sw:117},f_gruene:{n:'n1217h185-f_gruene',x:940,by:845,sw:150},f_bench:{n:'n1217h185-f_bench',x:940,by:845,sw:247},f_tbill:{n:'n1217h185-f_tbill',x:940,by:845,sw:148}}}};
ART.fraroem={bg:'fra-romer.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},clerk:{x:1280,top:480,clip:670,zs:{f_stand: 1.25}},npcS:{f_square:{n:'n1217h123-f_square',x:960,by:845,sw:104},f_stand:'n1217h118-f_stand'},bubble:{x:1280,y:398}}};
ART.fratst={bg:'fra-tram-stop.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:785},king:{n:'hall-king-back',x:700,by:785},npcS:{f_machine:{n:'n1217h116-f_machine',x:900,by:725,sw:87},f_tram:{n:'n145h56-f_tram',x:900,by:725,sw:79}}}};
ART.fratrm={bg:'fra-tram.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},npcS:{f_lost:{n:'n1217h185-f_lost',x:900,by:845,sw:168}}}};
ART.framkt={bg:'fra-market.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:460,by:905},king:{n:'hall-king-back',x:600,by:905},clerk:{x:820,top:500,clip:690,zs:{f_fruit: 1.176, f_wurst: 1.176, f_cheese: 1.176}},npcS:{f_fruit:'n1217h118-f_fruit',f_wurst:'n1217h118-f_wurst',f_cheese:'n1217h118-f_cheese'},bubble:{x:820,y:418}}};
ART.frabridge={bg:'fra-iron-bridge.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:915},king:{n:'hall-king-back',x:700,by:915},npcS:{f_bridge:{n:'n1217h185-f_bridge',x:990,by:855,sw:133}}}};
ART.fragoeth={bg:'fra-goethe.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1000,by:930},king:{n:'hall-king-back',x:1140,by:930},npcS:{f_goethe:{n:'n1217h154-f_goethe',x:770,by:870,sw:98}}}};
ART.framus={bg:'fra-museum.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:330,by:905},king:{n:'hall-king-back',x:470,by:905},clerk:{x:650,top:430,clip:620,zs:{f_museum: 1.0}},npcS:{f_museum:'n1217h118-f_museum'},bubble:{x:650,y:348}}};
ART.fratkt={bg:'fra-observation-ticket.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:240,by:905},king:{n:'hall-king-back',x:380,by:905},clerk:{x:520,top:475,clip:665,zs:{f_tower: 1.176}},npcS:{f_tower:'n1217h118-f_tower'},bubble:{x:520,y:393}}};
ART.fradeck={bg:'fra-observation-deck.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},npcS:{f_deck:{n:'n1217h131-f_deck',x:900,by:845,sw:90}}}};
ART.franite={bg:'fra-night-window.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:905},king:{n:'hall-king-back',x:840,by:905},npcS:{f_night:{n:'n1217h185-f_night',x:1040,by:845,sw:106}}}};
ART.frabf={bg:'fra-breakfast.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1000,by:905},king:{n:'hall-king-back',x:1140,by:905},npcS:{f_bfast:{n:'n1217h193-f_bfast',x:620,by:845,sw:97}}}};
ART.fralob={bg:'fra-lobby.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:400,by:905},king:{n:'hall-king-back',x:540,by:905},clerk:{x:760,top:372,clip:562,zs:{f_checkout: 1.0}},npcS:{f_checkout:'n1217h118-f_checkout'},bubble:{x:760,y:290}}};
ART.zurpiert={bg:'zur-pier-tiny.png',mode:'wide',base:820,dir:-1,lulu:1290,king:1400,nosuit:1,suit:0,fx:''};
ART.fragoethf={bg:'fra-goethe-full.png',mode:'wide',base:905,dir:-1,lulu:660,king:800,nosuit:1,suit:0,fx:''};
/*ZURFRA1217-END*/
/*LONLIS1218*/
/* 2026-12-18 ロンドン17場面・リスボン20場面の完成背景37枚(キング承認済み v2=粗いビット感の版。無加工・webp→png の可逆変換)と、話し相手39人の専用の絵(n1218h<頭px>-<話者>。tour-src/art/prep_lonlis_chars1218.py)。
   数値は tour-src/art/gen_lonlis_art1218.py の1か所(このブロックはそこから作る)。ふたりは後ろ姿(hall-*-back)・足もとは背景ごとの床の線 by・倍率は ARTBG253。
   話し相手は立つ人(足もとはふたりより60px奥=タスク254)か、カウンター・売り台の向こう(clerk。頭は118px)。リス・カラス・クジャクは別素材(背景に描き込まれていない)。 */
ART.lntube={bg:'lon-tube.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:330,by:900},king:{n:'hall-king-back',x:470,by:900},npcS:{l_platform:{n:'n1218h154-l_platform',x:900,by:840,sw:133}}}};
ART.lnfish={bg:'lon-fish-chips.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:420,by:930},king:{n:'hall-king-back',x:560,by:930},clerk:{x:1100,top:385,clip:575,zs:{l_chippy: 0.909}},npcS:{l_chippy:'n1218h118-l_chippy'},bubble:{x:1100,y:303}}};
ART.lnpub={bg:'lon-pub.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:330,by:935},king:{n:'hall-king-back',x:470,by:935},clerk:{x:1060,top:410,clip:600,zs:{l_pub: 0.909}},npcS:{l_pub:'n1218h118-l_pub'},bubble:{x:1060,y:328}}};
ART.lnkebab={bg:'lon-kebab.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:200,by:930},king:{n:'hall-king-back',x:340,by:930},clerk:{x:760,top:380,clip:570,zs:{l_kebab: 0.909}},npcS:{l_kebab:'n1218h118-l_kebab'},bubble:{x:760,y:298}}};
ART.lncheese={bg:'lon-borough-cheese.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:940},king:{n:'hall-king-back',x:700,by:940},clerk:{x:1000,top:410,clip:600,zs:{l_cheese: 0.909}},npcS:{l_cheese:'n1218h118-l_cheese'},bubble:{x:1000,y:328}}};
ART.lnlead={bg:'lon-leadenhall.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:330,by:905},king:{n:'hall-king-back',x:470,by:905},npcS:{l_lead:{n:'n1218h185-l_lead',x:1000,by:845,sw:118}}}};
ART.lnbf={bg:'lon-hotel-breakfast.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:690,by:905},king:{n:'hall-king-back',x:830,by:905},npcS:{l_bfast:{n:'n1218h193-l_bfast',x:1130,by:845,sw:171}}}};
ART.lnlob={bg:'lon-hotel-lobby.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:520,by:925},king:{n:'hall-king-back',x:660,by:925},clerk:{x:1040,top:365,clip:555,zs:{l_out: 0.909}},npcS:{l_out:'n1218h118-l_out'},bubble:{x:1040,y:283}}};
ART.lnmuse={bg:'lon-museum-entrance.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:930},king:{n:'hall-king-back',x:700,by:930},npcS:{l_mdesk:{n:'n1218h201-l_mdesk',x:1160,by:870,sw:162}}}};
ART.lngall={bg:'lon-museum-gallery.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:760,by:935},king:{n:'hall-king-back',x:900,by:935},npcS:{l_mlost:{n:'n1218h201-l_mlost',x:1200,by:875,sw:176}}}};
ART.lnben={bg:'lon-big-ben.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:930},king:{n:'hall-king-back',x:700,by:930},npcS:{l_bigben:{n:'n1218h123-l_bigben',x:1100,by:870,sw:129}}}};
ART.lnpark={bg:'lon-park.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1000,by:920},king:{n:'hall-king-back',x:1140,by:920},npcS:{l_park:{n:'n1218h185-l_park',x:250,by:860,sw:131}}}};
ART.lntower={bg:'lon-tower.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:920},king:{n:'hall-king-back',x:840,by:920},npcS:{l_yeoman:{n:'n1218h131-l_yeoman',x:1180,by:860,sw:117}}}};
ART.lntbr={bg:'lon-tower-bridge.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:920},king:{n:'hall-king-back',x:840,by:920},npcS:{l_tbridge:{n:'n1218h131-l_tbridge',x:1180,by:860,sw:97}}}};
ART.lntaxi={bg:'lon-taxi.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:925},king:{n:'hall-king-back',x:840,by:925},npcS:{l_cab:{n:'n1218h201-l_cab',x:1200,by:865,sw:192}}}};
ART.lntea={bg:'lon-afternoon-tea.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:150,by:900},king:{n:'hall-king-back',x:290,by:900},npcS:{l_tea:{n:'n1218h201-l_tea',x:1330,by:840,sw:181}}}};
ART.lnbus={bg:'lon-bus.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:200,by:925},king:{n:'hall-king-back',x:340,by:925},npcS:{l_bus:{n:'n1218h201-l_bus',x:1180,by:865,sw:161}}}};
ART.lsmetro={bg:'lis-metro.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:520,by:930},king:{n:'hall-king-back',x:660,by:930},npcS:{l_card:{n:'n1218h154-l_card',x:1020,by:870,sw:125}}}};
ART.lsnata={bg:'lis-nata.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:230,by:930},king:{n:'hall-king-back',x:370,by:930},clerk:{x:1280,top:410,clip:600,zs:{l_nata: 1.0}},npcS:{l_nata:'n1218h118-l_nata'},bubble:{x:1280,y:328}}};
ART.lssard={bg:'lis-sardines.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:250,by:935},king:{n:'hall-king-back',x:390,by:935},clerk:{x:1200,top:385,clip:575,zs:{l_sardine: 0.909}},npcS:{l_sardine:'n1218h118-l_sardine'},bubble:{x:1200,y:303}}};
ART.lsmkt={bg:'lis-market.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1150,by:930},king:{n:'hall-king-back',x:1290,by:930},clerk:{x:740,top:500,clip:690,zs:{l_market: 1.0}},npcS:{l_market:'n1218h118-l_market'},bubble:{x:740,y:418}}};
ART.lstins={bg:'lis-tinned-fish.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:300,by:935},king:{n:'hall-king-back',x:440,by:935},clerk:{x:960,top:514,clip:704,zs:{l_tins: 0.909}},npcS:{l_tins:'n1218h118-l_tins'},bubble:{x:960,y:432}}};
ART.lsbf={bg:'lis-hotel-breakfast.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:200,by:940},king:{n:'hall-king-back',x:340,by:940},clerk:{x:940,top:500,clip:690,zs:{l_brk: 0.909}},npcS:{l_brk:'n1218h118-l_brk'},bubble:{x:940,y:418}}};
ART.lslob={bg:'lis-hotel-lobby.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:500,by:925},king:{n:'hall-king-back',x:640,by:925},clerk:{x:1050,top:430,clip:620,zs:{l_cko: 0.909}},npcS:{l_cko:'n1218h118-l_cko'},bubble:{x:1050,y:348}}};
ART.lstrams={bg:'lis-tram-stop.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:250,by:935},king:{n:'hall-king-back',x:390,by:935},npcS:{l_tram:{n:'n1218h116-l_tram',x:700,by:875,sw:104}}}};
ART.lstrami={bg:'lis-tram-inside.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:330,by:935},king:{n:'hall-king-back',x:470,by:935},npcS:{l_rider:{n:'n1218h201-l_rider',x:1050,by:875,sw:190}}}};
ART.lsview={bg:'lis-view.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:930},king:{n:'hall-king-back',x:700,by:930},npcS:{l_luzia:{n:'n1218h154-l_luzia',x:1200,by:870,sw:148}}}};
ART.lscastle={bg:'lis-castle.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:925},king:{n:'hall-king-back',x:840,by:925},npcS:{l_castle:{n:'n1218h116-l_castle',x:1230,by:865,sw:79}}}};
ART.lsfadom={bg:'lis-fado-museum.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:330,by:930},king:{n:'hall-king-back',x:470,by:930},clerk:{x:1230,top:440,clip:630,zs:{l_fmuseum: 1.0}},npcS:{l_fmuseum:'n1218h118-l_fmuseum'},bubble:{x:1230,y:358}}};
ART.lsfadoh={bg:'lis-fado-house.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:935},king:{n:'hall-king-back',x:840,by:935},npcS:{l_fado:{n:'n1218h154-l_fado',x:1060,by:875,sw:105}}}};
ART.lsbnata={bg:'lis-belem-nata.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:930},king:{n:'hall-king-back',x:700,by:930},clerk:{x:1300,top:390,clip:580,zs:{l_belem: 0.909}},npcS:{l_belem:'n1218h118-l_belem'},bubble:{x:1300,y:308}}};
ART.lsbtower={bg:'lis-belem-tower.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:620,by:840},king:{n:'hall-king-back',x:760,by:840},npcS:{l_tower:{n:'n1218h116-l_tower',x:1080,by:780,sw:120}}}};
ART.lsbridge={bg:'lis-river-bridge.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:945},king:{n:'hall-king-back',x:840,by:945},npcS:{l_bridge:{n:'n1218h116-l_bridge',x:1180,by:885,sw:97}}}};
ART.lsferry={bg:'lis-ferry.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:480,by:930},king:{n:'hall-king-back',x:620,by:930},npcS:{l_ferry:{n:'n1218h116-l_ferry',x:1100,by:870,sw:68}}}};
ART.lshill={bg:'lis-hill.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1000,by:920},king:{n:'hall-king-back',x:1140,by:920},npcS:{l_hill:{n:'n1218h116-l_hill',x:700,by:860,sw:99}}}};
ART.lsinfo={bg:'lis-airport-info.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:240,by:930},king:{n:'hall-king-back',x:380,by:930},clerk:{x:760,top:380,clip:570,zs:{l_askme: 0.909}},npcS:{l_askme:'n1218h118-l_askme'},bubble:{x:760,y:298}}};
ART.lstax={bg:'lis-airport-taxfree.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:300,by:925},king:{n:'hall-king-back',x:440,by:925},npcS:{l_taxfree:{n:'n1218h185-l_taxfree',x:900,by:865,sw:171}}}};
/*LONLIS1218-END*/
/*NYC1218*/
/* 2026-12-18 ニューヨーク21場面の完成背景(キング作成 newyork-art-pack-20261218。無加工・webp→png の可逆変換)と、話し相手20人の専用の絵(n1218h<頭px>-<話者>。tour-src/art/prep_nyc_chars1218.py)。
   数値は tour-src/art/gen_nyc_art1218.py の1か所(このブロックはそこから作る)。ふたりは後ろ姿(hall-*-back)・足もとは背景ごとの床の線 by・倍率は ARTBG253。
   話し相手は立つ人(足もとはふたりより60px奥=タスク254)か、カウンター・売り台・座席の向こう(clerk。頭は118px)。
   nvpizza = トランプタワー1階のカフェ席(豆キング=ふたりを小さく出す・席の高さ clipY で下を切って座って見せる)。nvskate = スケート場(skate.js のミニゲームの背景・人物の登録)。nvpier = 自由の女神の▶選択画面(ハブ nyliberty。場面ではないので _NID ではなく artIdFor の S.hub で選ぶ) */
ART.nvtaxi={bg:'nyc-taxi.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:925},king:{n:'hall-king-back',x:840,by:925},clerk:{x:1200,top:610,clip:800,zs:{n_cab: 1.053}},npcS:{n_cab:'n1218h118-n_cab'},bubble:{x:1200,y:528}}};
ART.nvbagel={bg:'nyc-bagel.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:420,by:945},king:{n:'hall-king-back',x:560,by:945},clerk:{x:1130,top:600,clip:790,zs:{n_bagel: 1.0}},npcS:{n_bagel:'n1218h118-n_bagel'},bubble:{x:1130,y:518}}};
ART.nvbell={bg:'nyc-hotel-front.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:520,by:925},king:{n:'hall-king-back',x:660,by:925},npcS:{n_bell:{n:'n1218h170-n_bell',x:1100,by:865,sw:166}}}};
ART.nvbrk={bg:'nyc-hotel-breakfast.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:600,by:930},king:{n:'hall-king-back',x:740,by:930},npcS:{n_brk:{n:'n1218h154-n_brk',x:1150,by:870,sw:83}}}};
ART.nvout={bg:'nyc-hotel-lobby.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:520,by:925},king:{n:'hall-king-back',x:660,by:925},clerk:{x:1040,top:370,clip:560,zs:{n_out: 0.909}},npcS:{n_out:'n1218h118-n_out'},bubble:{x:1040,y:288}}};
ART.nvusher={bg:'nyc-theatre.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:935},king:{n:'hall-king-back',x:700,by:935},npcS:{n_usher:{n:'n1218h131-n_usher',x:1230,by:875,sw:131}}}};
ART.nvbox={bg:'nyc-boxoffice.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:420,by:950},king:{n:'hall-king-back',x:560,by:950},clerk:{x:1050,top:620,clip:810,zs:{n_box: 1.0}},npcS:{n_box:'n1218h118-n_box'},bubble:{x:1050,y:538}}};
ART.nvgospel={bg:'nyc-gospel.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:440,by:945},king:{n:'hall-king-back',x:580,by:945},npcS:{n_church:{n:'n1218h154-n_church',x:1080,by:885,sw:144}}}};
ART.nvlions={bg:'nyc-library-lions.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:420,by:925},king:{n:'hall-king-back',x:560,by:925},npcS:{n_lib:{n:'n1218h154-n_lib',x:1150,by:865,sw:136}}}};
ART.nvpooh={bg:'nyc-library-pooh.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:260,by:945},king:{n:'hall-king-back',x:400,by:945},npcS:{n_pooh:{n:'n1218h170-n_pooh',x:1260,by:890,sw:119}}}};
ART.nvferry={bg:'nyc-ferry.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:640,by:950},king:{n:'hall-king-back',x:780,by:950},npcS:{n_ferry:{n:'n1218h154-n_ferry',x:1000,by:890,sw:170}}}};
ART.nvisland={bg:'nyc-liberty-island.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:420,by:945},king:{n:'hall-king-back',x:560,by:945},npcS:{n_ranger:{n:'n1218h154-n_ranger',x:1250,by:885,sw:137}}}};
ART.nvbridge={bg:'nyc-brooklyn-bridge.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},npcS:{n_bridge:{n:'n1218h154-n_bridge',x:1180,by:845,sw:150}}}};
ART.nvnight={bg:'nyc-night-skyline.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:420,by:935},king:{n:'hall-king-back',x:560,by:935},npcS:{n_night:{n:'n1218h154-n_night',x:1150,by:876,sw:145}}}};
ART.nvpark={bg:'nyc-central-park.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},npcS:{n_park:{n:'n1218h154-n_park',x:1100,by:845,sw:167}}}};
ART.nvwhisper={bg:'nyc-whisper.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:520,by:925},king:{n:'hall-king-back',x:660,by:925},npcS:{n_gct:{n:'n1218h154-n_gct',x:1270,by:865,sw:157}}}};
ART.nvwelcome={bg:'nyc-airport-info.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:640,by:925},king:{n:'hall-king-back',x:780,by:925},clerk:{x:1290,top:405,clip:595,zs:{n_welcome: 1.0}},npcS:{n_welcome:'n1218h118-n_welcome'},bubble:{x:1290,y:323}}};
ART.nvgate={bg:'nyc-airport-gate.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:420,by:900},king:{n:'hall-king-back',x:560,by:900},npcS:{n_gateag:{n:'n1218h154-n_gateag',x:1000,by:840,sw:121}}}};
ART.nvskate={bg:'nyc-skate-rink.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:300,by:925},king:{n:'hall-king-back',x:440,by:925},npcS:{n_skate:{n:'n1218h154-n_skate',x:330,by:850,sw:102}}}};
ART.nvpier={bg:'nyc-liberty-pier.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:925},king:{n:'hall-king-back',x:700,by:925},npcS:{}}};
ART.nvpizza={bg:'nyc-pizza.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:720,by:840,w:87,h:134,sh:0,clipY:790},king:{n:'hall-king-back',x:830,by:840,w:89,h:150,sh:0,clipY:790},npcS:{n_pizza:{n:'n1218h78-n_pizza',x:1140,by:780,sw:69}}}};
/*NYC1218-END*/
/*SYD1219*/
/* 2026-12-19 シドニー21枚の完成背景(キング作成 シドニー素材パック。単調化見本v2の情報量の新版。無加工・webp→png の可逆変換)と、話し相手19人の専用の絵(n1219h<頭px>-<話者>。tour-src/art/prep_syd_chars1219.py)。
   数値は tour-src/art/gen_syd_art1219.py の1か所(このブロックはそこから作る)。ふたりは後ろ姿(hall-*-back)・足もとは背景ごとの床の線 by・倍率は ARTBG253。
   話し相手は立つ人(足もとはふたりより60px奥=タスク254)か、カウンターの向こう(clerk。頭は118px)。
   豆ちび(sydflagsw・sydchipsw)= ボンダイ昼・夕方の広い版。豆キング・豆ルルが横から歩いて登場する風景の場面(導入文とGOの間)。GOのあとは svflags・svchips(アップ版・通常サイズの会話) */
ART.svcoffee={bg:'syd-coffee-shop.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},clerk:{x:900,top:430,clip:620,zs:{s_coffee: 1.0}},npcS:{s_coffee:'n1219h118-s_coffee'},bubble:{x:900,y:348}}};
ART.svpie={bg:'syd-pie-shop.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},npcS:{s_pie:{n:'n1219h154-s_pie',x:1100,by:845,sw:174}}}};
ART.svhat={bg:'syd-hat-shop.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},npcS:{s_hat:{n:'n1219h154-s_hat',x:1100,by:845,sw:127}}}};
ART.svpost={bg:'syd-post-office.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},clerk:{x:840,top:355,clip:545,zs:{s_post: 0.909}},npcS:{s_post:'n1219h118-s_post'},bubble:{x:840,y:273}}};
ART.svbfast={bg:'syd-hotel-breakfast.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:480,by:905},king:{n:'hall-king-back',x:620,by:905},npcS:{s_bfast:{n:'n1219h154-s_bfast',x:1380,by:845,sw:108}}}};
ART.svlobby={bg:'syd-hotel-lobby.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},clerk:{x:820,top:325,clip:515,zs:{s_cko: 1.0}},npcS:{s_cko:'n1219h118-s_cko'},bubble:{x:820,y:243}}};
ART.svlounge={bg:'syd-arrival-lounge.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:520,by:890},king:{n:'hall-king-back',x:660,by:890},npcS:{s_lounge:{n:'n1219h116-s_lounge',x:1050,by:830,sw:63}}}};
ART.svwharf={bg:'syd-circular-quay-wharf.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},npcS:{s_wharf:{n:'n1219h170-s_wharf',x:1000,by:845,sw:137}}}};
ART.svsteps={bg:'syd-opera-steps.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},npcS:{s_guide:{n:'n1219h154-s_guide',x:1000,by:845,sw:169}}}};
ART.svchair={bg:'syd-mrs-macquarie-chair.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:260,by:915},king:{n:'hall-king-back',x:400,by:915},npcS:{s_photo:{n:'n1219h154-s_photo',x:1180,by:855,sw:132}}}};
ART.svmanly={bg:'syd-manly-ferry-deck.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:320,by:930},king:{n:'hall-king-back',x:450,by:930},npcS:{s_deck:{n:'n1219h139-s_deck',x:740,by:880,sw:121}}}};
ART.svopnight={bg:'syd-opera-night.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:940},king:{n:'hall-king-back',x:700,by:940},npcS:{s_stroll:{n:'n1219h154-s_stroll',x:1050,by:940,sw:215}}}};
ART.svbridge={bg:'syd-harbour-bridge-walkway.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:910},king:{n:'hall-king-back',x:700,by:910},npcS:{s_walker:{n:'n1219h123-s_walker',x:1000,by:850,sw:142}}}};
ART.svmarket={bg:'syd-rocks-market.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:540,by:905},king:{n:'hall-king-back',x:680,by:905},npcS:{s_market:{n:'n1219h154-s_market',x:900,by:845,sw:135}}}};
ART.svobs={bg:'syd-observatory-hill-night.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:420,by:905},king:{n:'hall-king-back',x:560,by:905},npcS:{s_astro:{n:'n1219h154-s_astro',x:1000,by:845,sw:127}}}};
ART.svcoast={bg:'syd-coastwalk-cliff.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},npcS:{s_coast:{n:'n1219h154-s_coast',x:1000,by:845,sw:133}}}};
ART.svflags={bg:'syd-bondi-flags-close.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:900},king:{n:'hall-king-back',x:700,by:900},npcS:{s_lifeguard:{n:'n1219h154-s_lifeguard',x:1000,by:840,sw:149}}}};
ART.svchips={bg:'syd-bondi-evening-close.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:540,by:905},king:{n:'hall-king-back',x:680,by:905},npcS:{s_chips:{n:'n1219h154-s_chips',x:1000,by:845,sw:172}}}};
ART.svtrs={bg:'syd-trs-counter.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:520,by:905},king:{n:'hall-king-back',x:660,by:905},clerk:{x:1050,top:315,clip:505,zs:{s_trs: 1.176}},npcS:{s_trs:'n1219h118-s_trs'},bubble:{x:1050,y:233}}};
ART.sydflagsw={bg:'syd-bondi-flags.png',mode:'wide',base:880,dir:-1,lulu:640,king:780,nosuit:1,suit:0,fx:''};
ART.sydchipsw={bg:'syd-bondi-evening.png',mode:'wide',base:890,dir:-1,lulu:640,king:780,nosuit:1,suit:0,fx:''};
/*SYD1219-END*/
/*SIN1220*/
/* 2026-12-20 シンガポール19枚の完成背景(キング作成 singapore-art-pack-20261220。無加工・webp→png の可逆変換。ジュエルは追加素材の暗い背景 sin-jewel-bg-dark と滝の重ね絵 sin-jewel-waterfall-overlay)と、
   話し相手19人の専用の絵(n1220h<頭px>-<話者>。tour-src/art/prep_sin_chars1220.py)。数値は tour-src/art/gen_sin_art1220.py の1か所(このブロックはそこから作る)。
   ふたりは後ろ姿(hall-*-back)・足もとは背景ごとの床の線 by・倍率は ARTBG253。話し相手は立つ人(足もとはふたりより60px奥=タスク254)か、カウンターの向こう(clerk。頭は118px)か、座る人(sit)。
   ホテル: 吹き抜け(フロント)gvfront・gvcko・gvrooms0・gvfridge0 / 部屋 gvroom1〜3 は係の人を置かない(キング)。どの場面・どの番でどの絵かは build.py の artIdFor(_GSW)。
   ジュエルの滝 gvjewel: ovl の vortex(art.js artOvl)= 滝の重ね絵に、上下のグラデーションの色(青→紫→ピンク→青)を時間でゆっくり回してかける。 */
ART.gvfront={bg:'sin-scarlet-atrium.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:460,by:905},king:{n:'hall-king-back',x:600,by:905},clerk:{x:900,top:342,clip:532,zs:{sg_front: 1.035}},npcS:{sg_front:'n153h114-front'},bubble:{x:900,y:260}}};
ART.gvcko={bg:'sin-scarlet-atrium.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:460,by:905},king:{n:'hall-king-back',x:600,by:905},clerk:{x:900,top:342,clip:532,zs:{sg_cko: 1.0}},npcS:{sg_cko:'n1220h118-sg_cko'},bubble:{x:900,y:260}}};
ART.gvrooms0={bg:'sin-scarlet-atrium.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:460,by:905},king:{n:'hall-king-back',x:600,by:905},npcS:{sg_rooms:{n:'n1220h154-sg_rooms',x:1060,by:845,sw:120}}}};
ART.gvfridge0={bg:'sin-scarlet-atrium.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:460,by:905},king:{n:'hall-king-back',x:600,by:905},npcS:{sg_porter:{n:'n1220h154-sg_porter',x:1060,by:845,sw:216}}}};
ART.gvroom1={bg:'sin-scarlet-room-balcony.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:360,by:935},king:{n:'hall-king-back',x:500,by:935},npcS:{}}};
ART.gvroom2={bg:'sin-scarlet-room-bath.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:480,by:925},king:{n:'hall-king-back',x:620,by:925},npcS:{}}};
ART.gvroom3={bg:'sin-scarlet-room-quiet.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1080,by:925},king:{n:'hall-king-back',x:1220,by:925},npcS:{}}};
ART.gvlaksa={bg:'sin-hawker-laksa.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:460,by:935},king:{n:'hall-king-back',x:600,by:935},clerk:{x:1000,top:493,clip:683,zs:{sg_laksa: 1.0}},npcS:{sg_laksa:'n1220h118-sg_laksa'},bubble:{x:1000,y:411}}};
ART.gvkopi={bg:'sin-hawker-kopi.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:420,by:910},king:{n:'hall-king-back',x:560,by:910},clerk:{x:1230,top:493,clip:683,zs:{sg_kopi: 1.0}},npcS:{sg_kopi:'n1220h118-sg_kopi'},bubble:{x:1230,y:411}}};
ART.gvhawk1={bg:'sin-hawker-tables.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:440,by:950},king:{n:'hall-king-back',x:580,by:950},npcS:{sg_hawk:{n:'n153h56-hawk',x:1060,by:890,sw:71}}}};
ART.gvtray={bg:'sin-hawker-tables.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:440,by:950},king:{n:'hall-king-back',x:580,by:950},npcS:{sg_table:{n:'n1220h154-sg_table',x:1060,by:890,sw:160}}}};
ART.gvmerl1={bg:'sin-merlion-day.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:420,by:890},king:{n:'hall-king-back',x:560,by:890},npcS:{sg_pass:{n:'n153h56-pass',x:1050,by:830,sw:64}}}};
ART.gvpose={bg:'sin-merlion-day.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:420,by:890},king:{n:'hall-king-back',x:560,by:890},npcS:{sg_poser:{n:'n1220h154-sg_poser',x:1050,by:830,sw:99,fl1223:1}}}};
ART.gvtree={bg:'sin-supertree-day.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:460,by:905},king:{n:'hall-king-back',x:600,by:905},npcS:{sg_gguide:{n:'n1220h154-sg_gguide',x:1050,by:845,sw:149}}}};
ART.gvtreen={bg:'sin-supertree-night.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:460,by:915},king:{n:'hall-king-back',x:600,by:915},npcS:{sg_show:{n:'n1220h154-sg_show',x:1050,by:855,sw:139}}}};
ART.gvdome={bg:'sin-mist-dome.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:460,by:948},king:{n:'hall-king-back',x:600,by:948},npcS:{sg_dome:{n:'n1220h154-sg_dome',x:1100,by:888,sw:123}}}};
ART.gvrope={bg:'sin-ropeway-station.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:460,by:930},king:{n:'hall-king-back',x:600,by:930},npcS:{sg_cable:{n:'n1220h154-sg_cable',x:1100,by:870,sw:160}}}};
ART.gvgondola={bg:'sin-gondola-interior.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:460,by:950},king:{n:'hall-king-back',x:600,by:950},npcS:{sg_rider:{n:'n1220h139-sg_rider',x:1050,by:890,sw:123}}}};
ART.gvbeach={bg:'sin-sentosa-beach.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:460,by:915},king:{n:'hall-king-back',x:600,by:915},npcS:{sg_tram:{n:'n1220h154-sg_tram',x:1050,by:855,sw:136}}}};
ART.gvmrt={bg:'sin-mrt-interior.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:420,by:905},king:{n:'hall-king-back',x:560,by:905},npcS:{sg_commuter:{n:'n1220h170-sg_commuter',x:1050,by:845,sw:141}}}};
ART.gvkatong={bg:'sin-katong.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:460,by:900},king:{n:'hall-king-back',x:600,by:900},npcS:{sg_katong:{n:'n1220h154-sg_katong',x:1050,by:840,sw:119}}}};
ART.gvbfly={bg:'sin-butterfly-garden.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:460,by:905},king:{n:'hall-king-back',x:600,by:905},npcS:{sg_bfly:{n:'n1220h154-sg_bfly',x:1050,by:845,sw:112}}}};
ART.gvjewel={bg:'sin-jewel-bg-dark.png',mode:'wide',ovl:[{k:'vortex',img:'sin-jewel-waterfall-overlay.png',x:0,y:0,bx:448,by:224,bw:644,bh:604,per:18,over:0}],dep:{lulu:{n:'hall-lulu-back',x:420,by:905},king:{n:'hall-king-back',x:560,by:905},npcS:{sg_jewel:{n:'n1220h154-sg_jewel',x:1180,by:845,sw:113}}}};
ART.gvtix={bg:'sin-airport-counter.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:420,by:905},king:{n:'hall-king-back',x:560,by:905},clerk:{x:1150,top:395,clip:585,zs:{sg_counter: 0.909}},npcS:{sg_counter:'n1220h118-sg_counter'},bubble:{x:1150,y:313}}};
/*SIN1220-END*/
/*BKKPTY1221*/
/* 2026-12-21 バンコク15枚＋パタヤ11枚の完成背景(キング作成 バンコク素材 v9・パタヤ素材 最終合体パック。無加工・webp→png の可逆変換)と、話し相手24人の専用の絵(n1221h<頭px>-<話者>。tour-src/art/prep_bkkpty_chars1221.py)。
   数値は tour-src/art/gen_bkkpty_art1221.py の1か所(このブロックはそこから作る)。ふたりは後ろ姿(hall-*-back)・足もとは背景ごとの床の線 by・倍率は ARTBG253。話し相手は正面の絵のまま、立つ人(足もとはふたりより60px奥)か、カウンターの向こう(clerk。頭は118px)。
   ホテルはパタヤだけ: ptfront・ptcko=フロント / ptroom=キッチン付きの客室(係の人を置かない) / ptpool=プール。bkgan=ガネーシャ(手前のネズミ像を隠さない・床の中央の空き)。
   ptele=象: 重ね絵 pty-elephant-overlay.png(ovl ride)と、背の座席のふたり・首の象使い(dep.ride)が、いっしょに上下にゆっくり揺れる。bkgrab0→ptygrab=Grab(1往復目は街の道・2往復目から車内。build.py の artIdFor)。 */
ART.bkocean={bg:'bkk-airport-ocean.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:180,by:940},king:{n:'hall-king-back',x:320,by:940},npcS:{b_ocean:{n:'n1221h154-b_ocean',x:1330,by:880,sw:113}}}};
ART.bkyaksha={bg:'bkk-airport-yaksha.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:880,by:925},king:{n:'hall-king-back',x:1020,by:925},npcS:{b_yaksha:{n:'n1221h154-b_yaksha',x:1320,by:865,sw:141}}}};
ART.bkbus2={bg:'bkk-bus-change.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:880,by:935},king:{n:'hall-king-back',x:1041,by:935},npcS:{b_gchange:{n:'n1221h177-b_gchange',x:1380,by:875,sw:161}}}};
ART.bkbus1={bg:'bkk-bus-counter.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:760,by:920},king:{n:'hall-king-back',x:900,by:920},clerk:{x:1208,top:422,clip:612,zs:{b_gticket: 1.0}},npcS:{b_gticket:'n1221h118-b_gticket'},bubble:{x:1208,y:340}}};
ART.bkgrab0={bg:'bkk-car-traffic.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:925},king:{n:'hall-king-back',x:672,by:925},npcS:{b_grab:{n:'n1221h123-b_grab',x:960,by:877,sw:149}}}};
ART.bkchom={bg:'bkk-chom-arun.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1090,by:935},king:{n:'hall-king-back',x:1230,by:935},npcS:{b_chom:{n:'n1221h154-b_chom',x:800,by:875,sw:127}}}};
ART.bkgan={bg:'bkk-ganesha.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:620,by:945},king:{n:'hall-king-back',x:760,by:945},npcS:{b_gtemple:{n:'n1221h154-b_gtemple',x:935,by:885,sw:101}}}};
ART.bkmarble={bg:'bkk-marble-temple.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:940,by:940},king:{n:'hall-king-back',x:1052,by:940},npcS:{b_marble:{n:'n1221h123-b_marble',x:1260,by:892,sw:86}}}};
ART.bkmnight={bg:'bkk-massage-night.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:330,by:950},king:{n:'hall-king-back',x:484,by:950},npcS:{b_mthai:{n:'n1221h170-b_mthai',x:1060,by:890,sw:145}}}};
ART.bkmschool={bg:'bkk-massage-school.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:520,by:935},king:{n:'hall-king-back',x:660,by:935},npcS:{b_mfoot:{n:'n1221h154-b_mfoot',x:1000,by:875,sw:119}}}};
ART.bkpalace={bg:'bkk-palace-gate.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:470,by:935},king:{n:'hall-king-back',x:610,by:935},npcS:{b_palace:{n:'n1221h154-b_palace',x:870,by:875,sw:152}}}};
ART.bkriver={bg:'bkk-river-night.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:330,by:950},king:{n:'hall-king-back',x:449,by:950},npcS:{b_riverside:{n:'n1221h131-b_riverside',x:1250,by:899,sw:114}}}};
ART.bkstall1={bg:'bkk-stall.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:110,by:950},king:{n:'hall-king-back',x:250,by:950},clerk:{x:1400,top:400,clip:590,zs:{b_tomyum: 1.0}},npcS:{b_tomyum:'n1221h118-b_tomyum'},bubble:{x:1400,y:318}}};
ART.bkstall2={bg:'bkk-stall.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:110,by:950},king:{n:'hall-king-back',x:250,by:950},clerk:{x:1400,top:400,clip:590,zs:{b_curry: 1.0}},npcS:{b_curry:'n1221h118-b_curry'},bubble:{x:1400,y:318}}};
ART.bkarun={bg:'bkk-wat-arun-base.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:220,by:940},king:{n:'hall-king-back',x:360,by:940},npcS:{b_arun:{n:'n1221h154-b_arun',x:1140,by:880,sw:217}}}};
ART.bkpho={bg:'bkk-wat-pho.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:960,by:945},king:{n:'hall-king-back',x:1100,by:945},npcS:{b_pho:{n:'n1221h154-b_pho',x:1360,by:885,sw:135}}}};
ART.ptsunset={bg:'pty-beach-sunset.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:860},king:{n:'hall-king-back',x:686,by:860},npcS:{b_psunset:{n:'t-man-dashiki-back',x:1010,by:800,sw:50}}}};
ART.ptele={bg:'pty-elephant-river.png',mode:'wide',ovl:[{k:'ride',img:'pty-elephant-overlay.png',x:330,y:130,dw:877,dh:674,per:2.6,amp:4,over:1}],dep:{ride:{per:2.6,amp:4},lulu:{n:'tk-lulu-back',x:800,by:306,w:170,h:267},king:{n:'tk-king-back',x:880,by:306,w:177,h:298},npcS:{b_pmahout:{n:'n1221h154-b_pmahout',x:622,by:322,sw:0,sit:1}}}};
ART.ptxchg={bg:'pty-exchange.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:300,by:955},king:{n:'hall-king-back',x:440,by:955},clerk:{x:1250,top:505,clip:695,zs:{b_pxchg: 1.0}},npcS:{b_pxchg:'n1221h118-b_pxchg'},bubble:{x:1250,y:423}}};
ART.ptygrab={bg:'pty-grab-car.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:830,by:905},king:{n:'hall-king-back',x:966,by:905},clerk:{x:290,top:96,clip:198,zs:{b_grab: 0.959}},npcS:{b_grab:'n1221h123-b_grab'},bubble:{x:420,y:150}}};
ART.ptfront={bg:'pty-hotel-lobby.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:290,by:935},king:{n:'hall-king-back',x:444,by:935},clerk:{x:800,top:345,clip:535,zs:{b_front: 1.916}},npcS:{b_front:'n152h56-front'},bubble:{x:800,y:263}}};
ART.ptcko={bg:'pty-hotel-lobby.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:290,by:935},king:{n:'hall-king-back',x:444,by:935},clerk:{x:800,top:345,clip:535,zs:{b_cko: 0.909}},npcS:{b_cko:'n1221h118-b_cko'},bubble:{x:800,y:263}}};
ART.ptpool={bg:'pty-hotel-pool.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1090,by:660},king:{n:'hall-king-back',x:1202,by:660},npcS:{b_pool:{n:'ca-back',x:620,by:600,sw:101}}}};
ART.ptroom={bg:'pty-hotel-room.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1100,by:945},king:{n:'hall-king-back',x:1261,by:945},npcS:{}}};
ART.ptlarn={bg:'pty-kolan-beach.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:520,by:905},king:{n:'hall-king-back',x:660,by:905},npcS:{b_plarn:{n:'n1221h154-b_plarn',x:1020,by:845,sw:161}}}};
ART.ptcafe={bg:'pty-riverside-cafe.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:120,by:940},king:{n:'hall-king-back',x:288,by:940},npcS:{b_pcafe:{n:'n1221h185-b_pcafe',x:1400,by:880,sw:123}}}};
ART.pttruth={bg:'pty-sanctuary.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1010,by:925},king:{n:'hall-king-back',x:1136,by:925},npcS:{b_ptruth:{n:'n1221h139-b_ptruth',x:1390,by:871,sw:176}}}};
ART.pttiger={bg:'pty-tiger-park.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:880,by:952},king:{n:'hall-king-back',x:1020,by:952},npcS:{b_ptiger:{n:'n1221h154-b_ptiger',x:1400,by:892,sw:158}}}};
/*BKKPTY1221-END*/
/* チューリッヒ(タスク096 到着4・街3・出発3): 人なしの背景(1536×960)。到着も出発も鉄道(Zürich HB)。ふたりは後ろ姿(足もと y=884。ルルが左 x=700・キングが右 x=836。アテネと同じ大きさ)。
   相手の人物は既存の素材の流用(チューリッヒ専用の人物素材はまだ無い)。画像が読めないときは build.py の BGZ(コード描画)にもどる。
   到着(zurich-arrival-v1): 床は y=712〜。相手はふたりの右の床に立つ。発車標(zur_dep_board1)は fx の still(zurich-board-fra-v1.png=フランクフルト行きの1行。Fernverkehr の最初の行 x=232,y=226 に重ねる。時刻は出さない)。
   街(zurich-street-v1): トラム乗り場(zur_tram1)・カフェ(右の手前のテーブル)・おみやげ屋(左のキオスクの前)。ホテル(zurich-hotel-v1)は部屋の床(ラグの上 y≈925)。
   2026-12-16 チューリッヒ増量: 新しい話者19人は、同じ背景の今までの相手と同じ立ち位置(おみやげ屋は直した後の x360・足もと884)に、既存の人物素材を流用して置く。足りない背景・人物の絵は zur-volume-report-v1.md の一覧
   出発(zurich-departure-v1): ホームホール。床は y=660〜。窓口の係員と、列車の中の乗客・車掌(zur_dep_train1)はふたりの右に立つ。 */
ART.zurarr1={bg:'zurich-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{z_info:{n:'n145h56-z_info',x:1040,by:890,sw:70}}}};
ART.zurlock={bg:'zurich-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{z_locker:{n:'n145h56-z_locker',x:1040,by:890,sw:70}}}};
ART.zurtram={bg:'zurich-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{z_tram:{n:'n145h56-z_tram',x:1040,by:890,sw:70},z_zone:{n:'n1217h131-z_zone',x:1040,by:890,sw:97},z_lost:{n:'n1217h131-z_lost',x:1040,by:890,sw:126}}}};
ART.zurinfo={bg:'zurich-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{z_info2:{n:'n145h114-z_info2',x:1040,by:890,sw:70}}}};
ART.zurcafe={bg:'zurich-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{z_waiter:{n:'n145h56-z_waiter',x:1130,by:880,sw:70}}}};
ART.zurshop={bg:'zurich-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{z_shop:{n:'n145h114-z_shop',x:300,by:800,sw:70}}}};
ART.zurhotel={bg:'zurich-hotel-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:960,by:925},king:{n:'hall-king-back',x:1096,by:925},npcS:{z_front:{n:'n145h56-z_front',x:1310,by:925,sw:70}}}};
ART.zurboard={bg:'zurich-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},fx:[{k:'still',img:'zurich-board-fra-v1.png',x:232,y:226}],npcS:{z_board:{n:'n145h114-z_board',x:1040,by:890,sw:70}}}};
ART.zurticket={bg:'zurich-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{z_window:{n:'n145h114-z_window',x:1040,by:890,sw:70}}}};
ART.zurtrain={bg:'zurich-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{z_pass:{n:'n145h56-z_pass',x:1040,by:890,sw:80},z_conductor:{n:'n145h56-z_conductor',x:1160,by:890,sw:70}}}};
/* ロンドン(タスク098 到着4・街3・出発3): 人なしの背景(1536×960・v1。PM制作の実写真を下絵に描き直した版)。ふたりは後ろ姿(足もと y=884。ルルが左 x=700・キングが右 x=836。ローマと同じ大きさ)。相手の人物は既存の素材の流用。画像が読めないときは build.py の BGL(コード描画)にもどる。
   到着(london-arrival-v1): 大屋根の下にユーロスター2本(x300〜600・x936〜1238・床は y≥680)。ふたりは2本の間の床(x600〜936)に立つ。相手は右の床(x=1380)か左の床(x=230)。
   街(london-street-v1): コヴェント・ガーデンの石畳(y≥660)。カフェのパラソル(x700〜1330・y630〜770)の手前に相手が立つ(カフェ x=1010・おみやげ屋 x=1250)。
   ホテル(london-hotel-v1): 下半分はベッド(x120〜1120・y≥760)なので、ふたりは右のカーペット(x≥1120)に立つ(x=1190・1326・足もと y=940)。フロントの人はさらに右(x=1455)。
   出発(london-departure-v1): 出発ホールの床(y≥688)。右の案内板2枚(x1060〜1510・y428〜602)の中身は背景に描いていないので、別素材 london-departure-board-strip.png(460×180・2コマ・1秒ごと)を (1055,422) に重ねる(fx strip。
   行き先だけ・時刻は「--:--」・ゲートは「Wait in lounge」=ヒースローは搭乗口を出発の少し前に出す)。相手は x=1000(ふたりの右・案内板の左)。 */
ART.lonarr={bg:'london-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{l_guide:{n:'n146h56-lon_guide',x:1380,by:890,sw:66}}}};
ART.lontube={bg:'london-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{l_tube:{n:'n146h56-lon_tube',x:1380,by:890,sw:70}}}};
ART.loninfo={bg:'london-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{l_info:{n:'n146h56-lon_info',x:1380,by:890,sw:80},l_rain:{n:'n1218h154-l_rain',x:1380,by:890,sw:159}}}};
ART.lonbag={bg:'london-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{l_lug:{n:'n146h56-lon_lug',x:230,by:890,sw:72}}}};
ART.loncafe={bg:'london-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{l_cafe:{n:'n146h56-lon_cafe',x:1010,by:890,sw:73}}}};
ART.lonshop={bg:'london-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{l_shop:{n:'n146h56-lon_shop',x:1250,by:930,sw:83}}}};
ART.lonhotel={bg:'london-hotel-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1006,by:940},king:{n:'hall-king-back',x:1142,by:940},npcS:{l_front:{n:'n1218h154-l_front',x:1380,by:945,sw:111},l_night:{n:'o-front-woman-blonde-suit',x:1380,by:945,sw:70}}}};   /* タスク159: 大きい見え方(142の big2)にするため、ふたりをベッドの足もとの手前(x1006/1142)・フロントの人を右のカーペット(x1380)へ。フロントの人は頭56px×2.6=146px(キングの頭140pxの1.04倍) */
ART.londboard={bg:'london-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},fx:[{k:'strip',img:'london-departure-board-strip.png',x:1055,y:422,fw:460,fh:180,n:2,every:1}],npcS:{l_board:{n:'n146h56-lon_board',x:1000,by:900,sw:62}}}};
ART.londtick={bg:'london-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{l_ck:{n:'n146h56-lon_ck',x:1000,by:900,sw:68}}}};
ART.londgate={bg:'london-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{l_sec:{n:'n146h56-lon_sec',x:1000,by:900,sw:66}}}};
/* バンコク(タスク104 到着4・街3・出発3): 人なしの背景(1536×960・v1。PM制作の実写真を下絵に描き直した版。ホテルだけ v2=Avani+ Riverside Bangkok Hotel の Panorama River View Room)。ふたりは後ろ姿(足もと y=884。ルルが左 x=700・キングが右 x=836)。相手の人物は既存の素材の流用。画像が読めないときは build.py の BGBK(コード描画)にもどる。
   到着(bangkok-arrival-v1): 入国審査ホール。ブース(y450〜660)の手前の床(y≥660)にふたりが立つ。相手は右の床(x=1380)。入国審査・列の案内・タクシー乗り場の案内・空港の電車の場面で同じ背景を使う(乗り場・駅の絵は無く、ホールのまま。ロンドンの到着と同じ扱い)。
   街(bangkok-street-v1): ヤオワラートの通りの路面(y≥580)。右にパッタイの屋台(x1080〜1500・y420〜900)。相手は屋台の左(x=1030・足もと y=930)。船着き場は「通りの先」の扱いで、同じ背景に係員が立つ(川とワット・アルンを見せる場面はこのタスクでは作らない)。
   ホテル(bangkok-hotel-v2): 下半分はベッド(x168〜730・y≥560)なので、ふたりは窓の手前の床(x=520・656)に立ち、フロント係は右(x=860)。
   出発(bangkok-departure-v1・夜): 出発ホールの床(y≥712)。右の案内柱「P」の行の枠(x1370〜1440・y488〜628)は中身を描いていないので、別素材 bangkok-departure-board-strip.png(70×140・2コマ・1秒ごと。羽田の行が点滅・時刻とゲート番号は出さない)を (1370,488) に重ねる。
   SAT-1行きの無人電車は動くものなので背景に描かず、別素材 bangkok-sat1-train-strip.png(496×44・3両つなぎ)を、窓ガラスの帯(y286〜330)に左から右へ走らせる(fx shuttle。x0=0〜x1=1536・v=140px/秒・走り終えて5秒あく)。どちらも bkk_dep_gate1 だけ。作り方: tour-src/art/prep_bangkok_overlays.py。 */
ART.bkkimm1={bg:'bangkok-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{b_immig:{n:'n152h56-immig',x:1380,by:890,sw:70}}}};
ART.bkkimm2={bg:'bangkok-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{b_guide:{n:'n152h56-guide',x:1380,by:890,sw:70}}}};
ART.bkktaxi={bg:'bangkok-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{b_tguide:{n:'n152h56-tguide',x:1380,by:890,sw:80},b_driver:{n:'n152h56-driver',x:1380,by:890,sw:70},b_pbus:{n:'ca-back',x:1380,by:890,sw:70}}}};
ART.bkkrail={bg:'bangkok-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{b_rail:{n:'n152h114-rail',x:1380,by:890,sw:70}}}};
ART.bkkpier={bg:'bangkok-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{b_pier:{n:'n152h114-pier',x:1030,by:930,sw:70}}}};
ART.bkkcafe={bg:'bangkok-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{b_cafe:{n:'n152h56-cafe',x:1030,by:930,sw:90},b_grab:{n:'t-man-dashiki-back',x:1030,by:930,sw:79}}}};
ART.bkkhotel={bg:'bangkok-hotel-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:520,by:884},king:{n:'hall-king-back',x:656,by:884},npcS:{b_boat:{n:'t-backpacker-back',x:860,by:884,sw:79}}}};
ART.bkkdcheck={bg:'bangkok-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{b_ck:{n:'n152h56-ck',x:1000,by:900,sw:80}}}};
ART.bkkdtax={bg:'bangkok-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{b_tax:{n:'n152h114-tax',x:1000,by:900,sw:70}}}};
ART.bkkdgate={bg:'bangkok-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},fx:[{k:'strip',img:'bangkok-departure-board-strip.png',x:1370,y:488,fw:70,fh:140,n:2,every:1},{k:'shuttle',img:'bangkok-sat1-train-strip.png',x0:0,x1:1536,w:496,h:44,by:330,v:140,wait:5}],npcS:{b_sat:{n:'n152h56-sat',x:1000,by:900,sw:70}}}};
/* ロヴァニエミの到着ロビー(タスク065): 人なしの背景(1536×960。天窓の光が床に描く北極圏ラインが主役)に、オーロラの別素材(4コマ。1コマ1376×172)を左上(80,128)=窓帯の空の部分に重ねる。
   ふたりは後ろ姿で足もと y=884(ルルが左 x=700・キングが右 x=836。ラインの手前。配置の正本は同梱の rovaniemi-arrivals-preview.png)。
   話し相手(rvn_lobby1/2)は、ふたりの右(トロリーとウェルカム看板のあいだの床)に立つ。キャンバスの上から2番目の重ね(背景→オーロラ→人)。 */
ART.rvnlobby={bg:'rovaniemi-arrivals-v1.png',mode:'wide',strips:[{img:'rovaniemi-aurora-strip.png',x:80,y:128,n:4,fw:1376,fh:172,step:1.2}],
 dep:{shF:'rgba(3,10,21,.4)',lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},
  npcS:{r_greeter:{n:'t-backpacker-front',x:1010,by:890,sw:79},r_local:{n:'n131-rvn-staff',x:1010,by:890,sw:70}}}};
/* ロヴァニエミの村の広場・郵便局の実画(タスク072): 人なしの背景(1536×960)。ふたりは後ろ姿で足もと y=884(配置の正本は同梱プレビュー rovaniemi-village-preview.png / rovaniemi-postoffice-preview.png)。
   広場: オーロラ(80,16)・煙(328,136)・雪のきらめき(168,660)。郵便局: 暖炉の炎(132,524)。strip は汎用の仕組み(065 の rvnlobby と同じ)。話し相手は、ふたりの右の床に立つ。画像が読めないときは build.py の BGS.rvil / rpost(コード描画)にもどる。 */
ART.rvillage={bg:'rovaniemi-village-square-v1.png',mode:'wide',strips:[{img:'rovaniemi-aurora-strip.png',x:80,y:16,n:4,fw:1376,fh:172,step:1.2},{img:'rovaniemi-village-smoke-strip.png',x:328,y:136,n:4,fw:160,fh:120,step:.8},{img:'rovaniemi-village-sparkle-strip.png',x:168,y:660,n:4,fw:1200,fh:240,step:.6}],
 dep:{shF:'rgba(3,10,21,.4)',lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},
  npcS:{r_vguide:{n:'o-front-woman-blonde-coat',x:1010,by:890,sw:70},r_vwoman:{n:'t-backpacker-front',x:1010,by:890,sw:79}}}};
/* 店番イベント2回目(タスク120): ロヴァニエミのお土産屋(村の広場の小さな丸太小屋の前)。背景・オーロラ・煙・きらめきは rvillage と同じ。
   店主は同梱の専用絵(小屋の入口の前・足もと y=600)。客はふたりの右の床。ルルは途中でいなくなる(OUT.lvis=0)ので、キングだけが残る。 */
ART.rsouv={bg:'rovaniemi-village-square-v1.png',mode:'wide',strips:ART.rvillage.strips,
 dep:{shF:'rgba(3,10,21,.4)',lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},
  npcS:{rvn_keeper:{n:'rvn-souvenir-keeper',x:725,by:604,sw:76,z:2.14},rvn_c1:{n:'t-woman-hijab-front',x:1010,by:890,sw:79},rvn_c2:{n:'t-backpacker-front',x:1010,by:890,sw:79},
   rvn_c3:{n:'o-front-woman-blonde-coat',x:1010,by:890,sw:70},rvn_c4:{n:'rvn-family-x2',x:1010,by:890,sw:130}}}};
ART.rpostoffice={bg:'rovaniemi-postoffice-v1.png',mode:'wide',strips:[{img:'rovaniemi-postoffice-flames-strip.png',x:132,y:524,n:4,fw:120,fh:148,step:.35}],
 dep:{shF:'rgba(20,8,2,.35)',lulu:{n:'hall-lulu-back',x:660,by:884},king:{n:'hall-king-back',x:800,by:884},
  npcS:{r_postclerk:{n:'o-front-woman-blonde-suit',x:980,by:890,sw:70},r_poststand:{n:'n1217h131-z_lost',x:980,by:890,sw:126}}}};
/* ロヴァニエミの背景3枚(2026-12-15 キング実機指摘。ビット感・平面版 *-bit.png。足裏は床の帯の線に合わせる): ホテルの部屋(rhotel。サンタの村ガラスイグルー)・サンタの部屋(rsanta)・空港チェックインカウンター(rchk)。
   人物は室内の大きさ(cast:'room'。キング248px・頭140px)。同じ足もとの線の人の頭はキングの頭の 1.00〜1.10 倍(タスク237)。
   rhotel: 床の帯 y≥896。足もと y=928。ガラス天井(三角。窓の高さ y<352)の外に、別素材で雪(16コマ・0.35秒。ガラスの範囲だけ)を重ねる(背景には描かない)。オーロラはここには出さない(2026-12-16: ロビーの会話は「星だけ」。結果が決まる前の場面にランダムで出すと台詞と食い違うため)。窓のオーロラは結果(1=星だけ・2=うすい・3=濃い)に合わせて rvnnight.js が別素材で出す。
   rsanta: 赤いラグ y816〜900。足もと y=892。暖炉の炎は別素材(4コマ・0.18秒。暖炉の口の中 (436,596) 200×108。背景に描かれた炎を消して描き直した不透明のはめ込み)。サンタは頭145px(キングの頭140pxの1.04倍)・赤い椅子の前(x=950)。ふたりは右の机の前(ルル x=1210・キング x=1360。右から歩いて入る)=炎をかくさない。
   rchk: 床の帯 y≥848(板の継ぎ目 884・908・936)。足もと y=908。係員はカウンターの向こう(カウンター天板 y=572 で切る)。1人目は右のカウンター(x=1130)・2人目(となり)は真ん中のカウンター(x=770) */
ART.rhotel={bg:'rovaniemi-hotel-room-bit.png',mode:'wide',cast:'room',walkH:264,base:928,lulu:480,king:620,nosuit:1,npc:{x:960,px:24},fx:'',
 npcS:{r_hfront:'n153h114-guide',r_nguest:'n131s-rvn-blanket'},npcZ:{r_hfront:1.25,r_nguest:6},   /* 夜の旅行者(毛布の人。頭25px×6=150px=キングの頭140pxの1.07倍。粒は整数倍のまま) */
 strips:[{img:'rovaniemi-hotel-snow-strip.png',x:0,y:0,n:16,fw:1536,fh:352,step:.35}]};
ART.rchk={bg:'rovaniemi-airport-counter-bit.png',mode:'wide',cast:'room',walkH:264,base:908,dir:-1,lulu:1000,king:1140,suit:1250,npc:{x:1130,px:12,top:420,clip:572},fx:'',
 npcS:{r_ck1:'n139h114-desk_ow',r_ck2:'n139h114-desk_star'},npcP:{r_ck1:{x:1130,top:420},r_ck2:{x:770,top:420}}};
/* タスク251(キング 2026-12-16): ロヴァニエミの背景5枚を、おちゃが実写真から描き直した完成素材(v2・v4)に入れ替え(加工しない): 保安検査場(rsec)・ギフトショップ Napapiirin Lahja(rshop)・レストラン Ahkio(rahk)・出発ゲート(rgate)・サンタの部屋(rsanta。v4=暖炉・ツリー・ガーランドあり。炎は描かれていない)。いずれも正面の壁+まっすぐな床。
   足もとの線は指示書の数値どおり: 保安 y=720(テーブル・装置の脚の底)・ギフト y=780(床の境目)・Ahkio y=875(テーブル・椅子の脚の底 870〜880)・ゲート y=875(870〜880)・サンタ y=830(ラグ上端 820付近〜椅子の脚)。
   人物は室内の大きさ(キング248px・頭140px)。スタッフは頭114pxの絵を npcZ 1.25 で頭142px(キングの1.02倍)にそろえる(巨大化・ちび化しない)。サンタは頭をキング以上(npcZ 1.2 で頭174px=1.24倍)。ルルが左・キングが右(右から歩いて入る)。
   別素材(ovl。指示書の数値): 保安=トレーとバッグ(幅340・トレーの底 y=642・中心 x=700 を通る。ベルトの上を左から右へ横に動き、機械の口 x=860 で消える)・ギフト=トムテ人形(66×144 を (700,496)。棚板に足をつけ、足もとを軸に上へいくほど大きくゆらゆら)・Ahkio=サーモンスープ(幅144・中心 x=768・器の底 y=662=中央テーブルの天板。湯気だけ揺れる)・ゲート=窓の雪(窓ガラスの中だけをゆっくり下へ流してループ。型紙 rovaniemi-gate-snow-glassmask-v2.png。看板・枠・室内には出ない)・サンタ=炎(200×225・中心 x=545・底 y=775 を暖炉の口に重ねて揺らす)。すべて最近傍(ぼかさない)・整数画素。 */
ART.rsec={bg:'rovaniemi-security-v2.png',mode:'wide',cast:'room',walkH:264,base:720,dir:-1,lulu:1150,king:1290,nosuit:1,npc:{x:1010,px:24},fx:'',
 npcS:{r_sec1:'n139h114-sec_n1',r_sec2:'n139h114-sec_n2'},npcZ:{r_sec1:1.25,r_sec2:1.25},
 ovl:[{k:'tray',img:'rovaniemi-security-tray-bag-v2.png',w:640,h:236,dw:340,bot:642,x0:495,x1:860,t:10,over:0}]};
ART.rshop={bg:'rovaniemi-giftshop-v2.png',mode:'wide',cast:'room',walkH:264,base:780,dir:-1,lulu:1020,king:1160,nosuit:1,npc:{x:640,px:24},fx:'',
 npcS:{r_shop1:'n145h114-z_shop',r_shop2:'n139h114-qr_checkin2'},npcZ:{r_shop1:1.25,r_shop2:1.25},
 ovl:[{k:'sway',img:'rovaniemi-giftshop-gnome-sprite.png',w:132,h:288,dw:66,x:700,bot:640,amp:6,per:2.4,over:0}]};
ART.rahk={bg:'rovaniemi-ahkio-v2.png',mode:'wide',cast:'room',walkH:264,base:875,dir:-1,lulu:1040,king:1180,nosuit:1,npc:{x:400,px:24},fx:'',
 npcS:{r_waiter1:'n139h114-duty_staff',r_diner:'n153h114-guide',waiter:'n139h114-duty_staff'},npcZ:{r_waiter1:1.25,r_diner:1.25,waiter:1.25},
 ovl:[{k:'soup',img:'rovaniemi-ahkio-salmon-soup-v2.png',w:256,h:280,dw:144,cx:768,bot:662,steamH:80,over:0}]};
ART.rgate={bg:'rovaniemi-gate-v2.png',mode:'wide',cast:'room',walkH:264,base:875,dir:-1,lulu:900,king:1040,nosuit:1,npc:{x:580,px:24},fx:'',
 npcS:{r_gate1:'n139h114-gate_agent',r_gate2:'n139h114-gate_agent2'},npcZ:{r_gate1:1.25,r_gate2:1.25},
 ovl:[{k:'flow',img:'rovaniemi-gate-snow-overlay-v2.png',mask:'rovaniemi-gate-snow-glassmask-v2.png',y0:228,y1:604,v:24,over:0}]};
ART.rsanta={bg:'rovaniemi-santa-office-v4.png',mode:'wide',cast:'room',walkH:264,base:830,dir:-1,lulu:1210,king:1360,nosuit:1,npc:{x:950,px:24},fx:'',
 npcS:{r_santa:'n250h145-r_santa'},npcZ:{r_santa:1.2},
 ovl:[{k:'flame',img:'rovaniemi-santa-fireplace-flame.png',w:128,h:144,cx:545,bot:775,dw:200,dh:225,over:0}]};
/* ドーハ・スークの実画(タスク071): 人なしの背景(1536×960。文字は一切なし)。人物は mode:'wide' の前向きのキング・ルル(足もとの位置は同梱プレビューが正本)。相手(c_tea・c_man など)は今までのドット絵のまま、場面の既存の仕組みで出す。
   ルルがいない場面(doh_city_t3)は、人物の出し分け(OUT.lvis)が今までどおり働く。絵の側でルルを常時描くことはしない。スーツケースは、プレビューに無いので出さない(nosuit)。
   dalley=スークの路地(夜): doh_city_t1/t2/t3 と割りこみ doh_ev_h_prayer。ランタンの明滅(1秒)と吊り布の揺れ(0.8秒)は全面ストリップ(1536×960・(0,0))。ルル x=700・キング x=806・足もと y=856
   dsouq=スークの広場(昼): doh_city_s1/s2/s3 は店の会話だが「店先の広場」として広場の絵で統一(PM判断)。屋台の日よけ布(0.8秒・(0,452)・1536×176)と空の小鳥(0.4秒・(0,36)・1536×120。その場の羽ばたきだけ)。ルル x=660・キング x=770・足もと y=836 */
ART.dalley={bg:'doha-souq-alley-v1.png',mode:'wide',base:856,lulu:700,king:806,suit:0,nosuit:1,npc:{x:228,px:12},fx:'',npcS:{c_tea:'n131-doh-karak',c_man:'n131-doh-student-book',c_cloth:'n131-doh-cloth',c_young:'t2-man-thobe-front'},npcZ:{c_young:1.3,c_man:1.8},npcP:{c_man:{sit:1,by:856},c_cloth:{x:1010}},
 pairV:{doh_city_t2:{lulu:480,king:640},doh_city_t3:{king:680}},
 strips:[{img:'doha-souq-alley-lanterns-strip.png',x:0,y:0,n:2,fw:1536,fh:960,step:1},{img:'doha-souq-alley-cloth-strip.png',x:0,y:0,n:2,fw:1536,fh:960,step:.8}]};
ART.dsouq={bg:'doha-souq-square-v1.png',mode:'wide',base:836,lulu:660,king:770,suit:0,nosuit:1,npc:{x:980,px:12},fx:'',npcS:{c_spice:'n131-doh-spice',c_souv:'t2-man-thobe-front'},npcZ:{c_souv:1.3},npcP:{c_souv:{x:1005}},
 strips:[{img:'doha-souq-square-cloth-strip.png',x:0,y:452,n:2,fw:1536,fh:176,step:.8},{img:'doha-souq-square-birds-strip.png',x:0,y:36,n:2,fw:1536,fh:120,step:.4}]};
/* 2026-12-25(キング実機「ベンチの人と会話しているようにみえにくい」): pairV={場面: ふたりの立ち位置}。この路地のほかの場面の置き場は変えない。
   t2: ベンチと人は動かさず、ふたりを相手の近くへ。足もとの線はほかの場面と同じ856(同じ背景の床の線は1本。test_size252)。人の大きさは 2.6倍→2.34倍(頭はキングの0.9倍。座る人が立つキングより高くならない)。
   t3: ルルがいないので、キングを相手の近くへ */
/* ドーハの残り23場面+ハブ2つの実画(タスク133): PM素材ライブラリの描き直し絵(1536×960・人なし・文字は看板だけ)。結びは doha 側 artIdFor だけ(ナイロビ側には入れない)。
   人物は dalley/dsouq と同じ mode:'wide'(前向きのキング124px・頭70px。相手の頭pxはキング×1.0〜1.1: 絵の相手は74px、ドット絵の相手は頭6行×px:12=72px)。右から歩いて入り(dir:-1)、ルル(左)・キング(右)の順で止まる。
   base=足もとの高さは、背景ごとに床の範囲(奥の壁・カウンター・ベルトの下端)を測り、足もとの列に床のタイル目しかないことを画素で確かめて決めた。カウンターの向こうの係員は clip=カウンター天板の高さで切り、頭と肩だけ見せる。
   座り(h2 の肘かけ椅子・庭のベンチ)は、絵に椅子・ベンチがついているので、足裏=絵の下端=その椅子の足の底を床に置く(影なし。背景の家具には重ねない)。
   dbag=手荷物(床 y≥600。ベルト2つ。ふたりはベルトの手前 y=930)・dsim=Ooredoo(カウンター天板 y=484。dsim2=列のとなりの人は店員ではないので床に立つ)・dtaxi=乗り場(歩道 y≥840)・dmetro=改札(床 y≥670)
   dlobby=ホテルのロビー(h2。ソファの足の底 y=660。肘かけ椅子の客は右はし)・drest=スークのレストラン(床 y≥660。テーブルは y616〜760)・dbreak=朝食の部屋(h3。床 y≥660)・hotel2=h4 チェックアウトは h1 と同じフロント(hotel-front.png)
   dcheck=出発カウンター(カウンター上端 y=508・床 y≥604)・dsouth=クマの広場(床 y≥600)・dtrain=列車の乗り場(床 y≥600)・dorch=果樹園の広場(石の広場は x504〜1034・y≥800だけ歩ける)・dlng=ラウンジの前(床 y≥640)・dgate=ゲート(床 y≥660)・dcabin=機内(通路 x566〜970・y=940) */
/* タスク138: 手荷物(dbag)と SIM の列のとなりの人(dsim2)は、ふたりを室内の大きさ(キング248px・頭140px)にし、相手も同じ割合で大きくする(相手の頭=キングの頭の1.0〜1.1倍のまま。絵は同じ元絵・NEAREST)。
   walkH=歩いて入るコマは頭が小さい(132×205で頭102px)ので、高さ264px(頭約131px)で出して、歩いているあいだも比を保つ */
/* 2026-12-22夜(キング実機・ドーハ到着): 荷物受取の床は y890〜960 だけ(その上は回転台)。ふたりの足もとを 944 に下げ、相手を立たせ直す奥行きを 44px にして(gap254)、相手が回転台のふちに乗らないようにした */
ART.dbag={bg:'doha-baggage-v1.png',mode:'wide',cast:'room',walkH:264,base:944,gap254:44,dir:-1,lulu:560,king:720,suit:830,npc:{x:1000,px:24},fx:'',npcS:{d_bag:'n139h142-d_bag',d_officer2:'n139h142-d_officer2',d_traveler:'t2-backpacker-front'},npcZ:{d_traveler:1.3}};   /* タスク243: 昔の点の人形(コード描画)だった相手を正式な絵に(となりの旅行者) */
ART.dsim={bg:'doha-sim-v1.png',mode:'wide',base:900,dir:-1,lulu:600,king:710,suit:830,npc:{x:770,px:12,top:322,clip:484},fx:'',npcS:{d_sim:'n139h74-d_sim'},npcZ:{d_sim:1.88},npcP:{d_sim:{top:296}}};
/* タスク142: 列のとなりの人は、ドット人形をやめて正式な絵 t2-woman-hijab-front(132×252・頭110px。既存の絵・女性)にした。×1.3(NEAREST)で頭143px=キングの頭140pxの1.02倍。床に立つ(足もと y=900・影あり) */
ART.dsim2={bg:'doha-sim-v1.png',mode:'wide',cast:'room',walkH:264,base:900,dir:-1,lulu:560,king:720,suit:830,npc:{x:1010,px:24},fx:'',npcS:{d_sim2:'t2-woman-hijab-front'},npcP:{d_sim2:{x:1010,by:900}},npcZ:{d_sim2:1.3}};
ART.dsim3={bg:'doha-sim-v1.png',mode:'wide',cast:'room',walkH:264,base:900,dir:-1,lulu:560,king:720,suit:830,npc:{x:1010,px:24},fx:'',npcS:{d_officer2:'n139h142-d_officer2'},npcP:{d_officer2:{x:1010,by:900}}};   /* 2026-12-22夜(キング「場面と背景が合っていない」): 空港の寄り道「SIMカードのブース」は、荷物受取の絵ではなく SIM の売り場の絵。係員は売り場の前に立つ */
ART.dtaxi={bg:'doha-taxi-v1.png',mode:'wide',base:935,dir:-1,lulu:520,king:630,suit:740,npc:{x:1000,px:12},fx:'',npcS:{d_taxi:'n139h74-d_taxi'}};
ART.dmetro={bg:'doha-metro-v1.png',mode:'wide',base:920,dir:-1,lulu:560,king:670,suit:780,npc:{x:1010,px:12},fx:'',npcS:{d_metro:'n243h74-d_metro',d_metrop:'t2-backpacker-front'},npcZ:{d_metrop:1.3}};   /* タスク243: 昔の点の人形(コード描画)だった相手を正式な絵に。メトロの係員=ドーハの係員の絵(n139h74-d_sim)の色ちがい(prep_npc243.py)・となりの乗客=背の高い旅行者 */
ART.dlobby={bg:'doha-hotel-lobby-v1.png',mode:'wide',base:900,dir:-1,lulu:560,king:670,suit:780,npc:{x:1380,px:12},fx:'',npcS:{c_guest:'n131-doh-guest-map'},npcP:{c_guest:{x:1340,by:760,sit:1}}};
ART.drest={bg:'doha-restaurant-v1.png',mode:'wide',base:900,dir:-1,lulu:460,king:570,nosuit:1,suit:0,npc:{x:860,px:12},fx:'',npcS:{c_waiter:'n131-doh-waiter',c_waiter2:'n131-doh-waiter',c_family:'t2-woman-hijab-front'},npcZ:{c_family:1.3}};   /* タスク243: 昔の点の人形(コード描画)だった相手を正式な絵に(家族連れの女性) */
ART.dbreak={bg:'doha-hotel-breakfast-v1.png',mode:'wide',base:900,dir:-1,lulu:430,king:540,nosuit:1,suit:0,npc:{x:860,px:12},fx:'',npcS:{c_break:'t2-woman-hijab-front'},npcZ:{c_break:1.3}};   /* タスク243: 昔の点の人形(コード描画)だった相手を正式な絵に */
ART.hotel2=Object.assign({},ART.hotel,{npcS:{c_front2:'o-front-woman-blonde-suit'},npcZ:{c_front2:1.07},npcP:{c_front2:{top:249}}});   /* h4 のフロント係は h1 と同じ机・同じ大きさの絵(室内の基準273px) */
ART.dcheck={bg:'doha-checkin-v1.png',mode:'wide',base:880,dir:-1,lulu:600,king:710,suit:830,npc:{x:660,px:12,top:336,clip:512},fx:'',npcS:{d_ck:'n139h114-qr_checkin'},npcZ:{d_ck:1.05}};   /* タスク243: 昔の点の人形(コード描画)だった相手を正式な絵に。ナイロビのチェックインと同じ航空会社の係員。カウンター越しなので頭は120px以内(タスク237の基準) */
ART.dsouth={bg:'doha-lampbear-v1.png',mode:'wide',base:900,dir:-1,lulu:560,king:670,nosuit:1,suit:0,npc:{x:960,px:12},fx:''};
ART.dtrain={bg:'doha-train-v1.png',mode:'wide',base:900,dir:-1,lulu:620,king:730,nosuit:1,suit:0,npc:{x:1000,px:12},fx:'',npcS:{d_trainp:'t2-man-thobe-front'},npcZ:{d_trainp:1.3}};   /* タスク243: 昔の点の人形(コード描画)だった相手を正式な絵に */
ART.dorch={bg:'doha-orchard-v1.png',mode:'wide',base:945,dir:-1,lulu:590,king:700,nosuit:1,suit:0,npc:{x:900,px:12},fx:'',npcS:{d_bench:'n131-doh-traveler-suitcase'},npcP:{d_bench:{x:930,by:945,sit:1}}};   /* タスク159: ベンチの人(x900→930)。キングの右ひじとベンチが31px重なっていた */
/* タスク159: dsouq の npcP.c_souv = s3 のみやげ物の店の人(ドット人形)だけ x980→1005(大きくしたあとキングと13px重なっていた。s1 のスパイス屋は980のまま) */
ART.dlng={bg:'doha-lounge-v1.png',mode:'wide',base:900,dir:-1,lulu:600,king:710,nosuit:1,suit:0,npc:{x:1150,px:12},fx:'',npcS:{lounge_guest:'t2-man-dashiki-front'},npcZ:{lounge_guest:1.3}};   /* タスク243: 昔の点の人形(コード描画)だった相手を正式な絵に */
ART.dgate={bg:'doha-gate-v1.png',mode:'wide',base:890,dir:-1,lulu:600,king:710,suit:820,npc:{x:1000,px:12},fx:'',npcS:{d_gate:'n139h114-qr_checkin',d_traveler:'t2-backpacker-front'},npcZ:{d_gate:1.3,d_traveler:1.3}};   /* タスク243: 昔の点の人形(コード描画)だった相手を正式な絵に。ゲートの係員=チェックインと同じ航空会社の係員 */
ART.dcabin={bg:'doha-cabin-v1.png',mode:'wide',base:940,dir:-1,lulu:640,king:760,nosuit:1,suit:0,npc:{x:1000,px:12},fx:''};   /* タスク159: 相手(x880→1000)。142で大きくしたあと、キングと103px重なっていた */
/* タスク142: ドーハの歩いて入る場面(キングの頭70px)を、138のドーハ2場面と同じ約140pxの見え方にそろえる。big2=ふたりを室内の大きさの絵(room-*)で出し、相手(ドット人形・係員・立つ人の絵)も2倍(NEAREST)。
   ふたりの並びは138と同じ式(キング+10、ルル=キング−160、スーツケース=キング+110) */
['dsim','dtaxi','dmetro','dalley','dsouq','dcorn','dlobby','drest','dbreak','dcheck','dsouth','dtrain','dorch','dlng','dgate','dcabin','dimmig','dimmig2','nairobi','simshop'].forEach(function(id){var c=ART[id];if(!c)return;c.big2=1;c.king+=10;c.lulu=c.king-160;if(c.suit)c.suit=c.king+110});
/* タスク159: ロンドンのホテル(lonhotel)も他都市のフロントと同じ大きい見え方にする(142では右端につまるので外していた。立ち位置をベッドの足もとの手前へ移して入れた) */
var ART_NOBIG142={};
/* タスク159: ドーハのドット人形の相手を3ゾーンで1.9頭身に(頭は無加工=キングの頭140pxの1.03倍のまま) */
['dbag','dsim','dsim2','dtaxi','dmetro','dalley','dsouq','dcorn','dlobby','drest','dbreak','dcheck','dsouth','dtrain','dorch','dlng','dgate','dcabin'].forEach(function(id){if(ART[id])ART[id].z3=1});
/* タスク172: 大きさの決定値(説明は artFitZ の上)。artBigLay がページ読み込み時に使うので、ここで先に決める */
var ARTFIT={r:1.098,dy:60};
/* 2026-12-22: 横から歩いて登場する人の歩き4コマ(walkin1222.js が描く。素材の加工は art/prep_walk1222.py・人の表は walk1222_data.py)。ここは置いた絵の名前の一覧(test_walkin1222 が人の表と照らす)。絵は、その人が出る場面を始めるときに読む(ページを開いたときや、ほかの場面の途中では読まない) */
var ARTWK1222=['n1222h140-wk_yjacket-1','n1222h140-wk_yjacket-2','n1222h140-wk_yjacket-3','n1222h140-wk_yjacket-4','n1222h140-wk_gshirt-1','n1222h140-wk_gshirt-2','n1222h140-wk_gshirt-3','n1222h140-wk_gshirt-4','n1222h140-wk_pshirt-1','n1222h140-wk_pshirt-2','n1222h140-wk_pshirt-3','n1222h140-wk_pshirt-4'];
/* 2026-12-22夜: 到着場面の「その国の人の層」(arr1222.js)で奥を横切る人の小さい歩き4コマ(頭56px。art/prep_arr1222.py が上の歩き4コマを縮めただけ)。置いた絵の名前の一覧(test_arr1222 がデータと照らす) */
var ARTARR1222=['n1222h56-wk_yjacket-1','n1222h56-wk_yjacket-2','n1222h56-wk_yjacket-3','n1222h56-wk_yjacket-4','n1222h56-wk_gshirt-1','n1222h56-wk_gshirt-2','n1222h56-wk_gshirt-3','n1222h56-wk_gshirt-4','n1222h56-wk_pshirt-1','n1222h56-wk_pshirt-2','n1222h56-wk_pshirt-3','n1222h56-wk_pshirt-4'];
var ARTKHEAD={'@honolulu-king-shower':141,'tk-king-back':108,'hall-king-back':54,'room-king-idle':140,'room-king-walk-a':102,'room-king-walk-b':102,'wide-king-idle':70,'wide-king-walk-a':51,'wide-king-walk-b':51};
/* 2026-12-25(キング実機「一瞬小さくなってから後ろ姿で大きくなる」): ルルの頭の素材px(上端〜えり巻きの上。実測)。歩きの4コマは1つの値(コマごとに大きさが脈打たないように) */
var ARTLHEAD={'tk-lulu-back':100,'room-lulu-idle':101,'room-lulu-walk':96,'wide-lulu-idle':51,'wide-lulu-walk':48};
var ARTNHEAD={'o-front-officer-blue':54,'o-front-officer-green-1':58,'o-front-officer-green-2':58,'o2-front-officer-blue':118,'o-front-woman-blonde-suit':112,'o-front-woman-blonde-coat':112,'hnl-snorkeler-front':150,'hnl-malasada-clerk-front':153,'hnl-sunset-traveler-front':153,'hexit-officer':117,'ca-front-274':114,'t2-woman-hijab-front':110,'t-safari-back':56,'t-backpacker-back':56,'t-woman-hijab-back':56,'t-man-dashiki-back':56,'ca-back':109};   /* 2026-12-19 シンガポール増量の話し相手19人に借りる後ろ姿の絵(キング「話し相手は斜め後ろ姿が基本」)。頭は同じ人の前向きの絵と同じ(t- は56・ca-back は ca-front-274 の114×高さ261/274)。背景の人ごみに使う w-back-* は頭の測り方がちがう(えりまで)ので借りない */
/* タスク142: 素材の幅(w-・t-・o-・o2- の正面絵)。ふたりと話し相手が重ならないよう並びを決めるのに使う */
var ARTW={"o-front-officer-blue":55,"o-front-officer-green-1":59,"o-front-officer-green-2":64,"o-front-officer-green-passport":64,"o-front-woman-blonde-suit":105,"o-front-woman-blonde-coat":105,"o2-front-officer-blue":110,"o2-front-officer-green-1":118,"o2-front-officer-green-2":128,"t-backpacker-front":66,"t-backpacker-sit-front":104,"t-maasai-front":68,"t-maasai-sit-front":108,"t-man-dashiki-front":66,"t-man-dashiki-sit-front":104,"t-man-thobe-front":66,"t-man-thobe-sit-front":104,"t-merchant-front":101,"t-safari-front":71,"t-safari-sit-front":112,"t-woman-hijab-front":66,"t-woman-hijab-sit-front":104,"w-front-man-dashiki":83,"w-front-man-suit-1":55,"w-front-pilot-fa":92,"w-front-safari":92,"n254h116-a_waiter2":117,"n254h123-a_family":234,"n254h123-a_acro":149,"n254h123-a_guard":153,"n254h118-a_mdesk":143,"n254h118-a_mcafe":174,"n254h123-a_plaka":143,"n254h116-a_cat":127,"n254h131-a_lyca":131,"n254h118-a_olive":189,"n254h118-a_fish":174,"n254h154-a_flea":198,"n254h154-a_freddo":183,"n254h154-a_hotel":144,"n254h118-a_hotelc":133,"hnl-snorkeler-front":191,"hnl-malasada-clerk-front":294,"hnl-sunset-traveler-front":212};
function artBigLay(D){var K=D.king,Lu=D.lulu,sp=[],k,v;
 for(k in (D.npcS||{})){v=D.npcS[k];if(v&&typeof v==='object'){if(v.p)(D.people||[]).forEach(function(q){if(q.id===v.p&&sp.indexOf(q)<0)sp.push(q)});else if(v.n&&v.x!=null)sp.push(v)}}   /* タスク172: p(人の id)を先に見る。p と n の両方を持つ相手は、以前は位置(x)の無い方を見ていて並びの計算から漏れていた */
 /* タスク172: 話し相手の幅は、頭でキングの ARTFIT.r 倍にした大きさ(artFitZ と同じ倍率。ふたりの頭は 108×298/229px)で見込む。頭px が分からない絵は今までどおり artHeadZ */
 function hw(q){var hp=artNHead(q.n),z=(hp&&Math.abs((q.by||0)-(K.by||0))<=ARTFIT.dy)?108*298/229*ARTFIT.r/hp:artHeadZ(q.n)*(/^n1(?:45|46|47|50|51|52|53)h/.test(q.n)?1.17:1);return Math.round((ARTW[q.n]||70)*z/2)+6}
 var shL=0,shR=0;
 sp.forEach(function(q){var h=hw(q);
  if(q.x>=K.x){shL=Math.max(shL,(K.x+89)-(q.x-h))}else if(q.x<=Lu.x){shR=Math.max(shR,(q.x+h)-(Lu.x-85))}});
 var d=0;if(shL>0&&shR<=0)d=-shL;else if(shR>0&&shL<=0)d=shR;
 if(Lu.x-85+d<6)d=6-(Lu.x-85);if(K.x+89+d>1530)d=1530-(K.x+89);
 K.x+=d;Lu.x+=d;
 /* タスク172: キングの右で同じ足もとの線に、いっしょに立つ話し相手(people)が2人以上いるとき、となりどうし・キングと重ならないよう右へ詰めて並べる。右の端からはみ出すぶんは全員(ふたりも)左へ */
 var R=sp.filter(function(q){return (D.people||[]).indexOf(q)>=0&&q.x>=K.x&&Math.abs((q.by||0)-(K.by||0))<=ARTFIT.dy}).sort(function(a,b){return a.x-b.x});   /* いっしょに描かれる人(people)だけ。npcS に直接書いた人は話す番の1人だけ描かれる(同じ場所の入れ替わり)ので並べない */
 if(R.length>1){var cur=K.x+89;R.forEach(function(q){var h=hw(q);if(q.x-h<cur)q.x=cur+h;cur=q.x+h});
  var ov=cur-1530;if(ov>0){var m=Math.min(ov,Lu.x-85-6);K.x-=m;Lu.x-=m;R.forEach(function(q){q.x-=ov})}}}
/* フランクフルト(タスク097): 背景は PM 制作の v1(実写真を下絵に描き直した版。1536×960・人なし・2px粒)。ふたりは後ろ姿で足もと y=884(ルル x=700・キング x=836。アテネと同じ)。相手は、ふたりの近くの床に立つ。
   到着=frankfurt-arrival-v1(Hbf大ホール。大発車標 x96〜1442・y224〜410、案内板 y436〜480、ベーカリー x352〜714・y600〜720、KIOSK x840〜1042、床 y≥720)。
   frafbakery の店員はベーカリーの前(x560・足もと y800)、frafinfo は「ReiseZentrum」の案内板の下(x1000)、fraftram・frafarr・frafboard はふたりの右。
   frafboard=大発車標の行の中身は背景に描いていないので、別素材 frankfurt-board-rows-strip.png(2コマ・1346×118・(96,224)・1秒ごと。ブリュッセル行きの2行目が光る。時刻とホームは「--:--」「-」=未確認の数字は出さない。作り方 tour-src/art/prep_frankfurt097.py)を重ねる。
   街=frankfurt-street-v1(カフェ=左の黄色いパラソル x130〜300・おみやげ屋=「Souvenirs」の戸口 x585〜625)・frankfurt-hotel-v1(窓・ベッド y736〜・右のテーブル)。出発=frankfurt-departure-v1(トレインシェッド。ICE=左 x344〜630・赤い近郊列車=右 x1128〜1350)。 */
ART.frafarr={bg:'frankfurt-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{f_guide:{n:'n145h56-f_guide',x:1100,by:890,sw:70}}}};
ART.frafbakery={bg:'frankfurt-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{f_baker:{n:'n145h56-f_baker',x:560,by:800,sw:79,fl1223:.93},f_baker2:{n:'n1217h119-f_baker2',x:560,by:800,sw:111}}}};
ART.fraftram={bg:'frankfurt-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{}}};
ART.frafinfo={bg:'frankfurt-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{f_info:{n:'n145h56-f_info',x:1000,by:890,sw:70}}}};
ART.frafboard={bg:'frankfurt-arrival-v1.png',mode:'wide',strips:[{img:'frankfurt-board-rows-strip.png',x:96,y:224,n:2,fw:1346,fh:118,step:1}],dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{f_board:{n:'n145h56-f_board',x:1100,by:890,sw:70}}}};
ART.frafcafe={bg:'frankfurt-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{f_waiter:{n:'n145h56-f_waiter',x:230,by:790,sw:70}}}};
ART.frafshop={bg:'frankfurt-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{f_shop:{n:'n145h56-f_shop',x:560,by:790,sw:79}}}};
ART.frafhotel={bg:'frankfurt-hotel-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:520,by:884},king:{n:'hall-king-back',x:656,by:884},npcS:{f_front:{n:'n145h56-f_front',x:860,by:884,sw:70}}}};
ART.frafticket={bg:'frankfurt-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{f_ticket:{n:'n145h56-f_ticket',x:1000,by:890,sw:70}}}};
ART.fraftrain={bg:'frankfurt-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{f_pax:{n:'n145h56-f_pax',x:1010,by:890,sw:79},f_conductor:{n:'n145h56-f_conductor',x:1010,by:890,sw:80}}}};
/* リスボン(タスク099): 背景は PM 制作の v1(実写真を下絵に描き直した版。1536×960・人なし・2px粒)。ふたりは後ろ姿で足もと y=884(ルル x=700・キング x=836。アテネ・フランクフルトと同じ)。相手は、ふたりの近くの床に立つ。
   到着=lisbon-arrival-v1(左の水色の柱 x112〜418=電子パスポート・中央の紺の柱 x660〜906=EU・右の黒紺の柱 x1132〜1454=EES登録の看板。EES登録キオスク2台 x476〜640・床 y≥712)。
   入国審査の場面(limm)は、案内係(l_guide)とのやりとり=EES柱の左(x1040)、審査官(l_officer)=EES柱の前(x1290)。荷物・地下鉄の係員もふたりの右の床に立つ。
   街=lisbon-street-v1(坂道・トラム28番が中央 x672〜866・右の手前に白い丸テーブル x1150〜1400 y720〜810・左の建物は y〜660 まで)。カフェの店員は右のテーブルのそば、おみやげ屋の店員は左の石畳。
   ホテル=lisbon-hotel-v1(窓 x452〜1086・ベッド x88〜662 y712〜904・右のキャビネット x1200〜1400 y660〜904。床は y904〜960 の細い帯なので、3人は y=936 に立つ)。出発=lisbon-departure-v1(赤いチェックインのひさし 左 x0〜500・右 x1036〜1536・円柱・床 y≥660)。 */
ART.lisimm1={bg:'lisbon-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{l_guide:{n:'n146h56-lis_guide',x:1060,by:890,sw:84}}}};
ART.lisimm2={bg:'lisbon-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{l_officer:{n:'n146h56-lis_officer',x:1060,by:890,sw:71}}}};
ART.lisbag={bg:'lisbon-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{l_bag:{n:'n146h56-lis_bag',x:1060,by:890,sw:79}}}};
ART.lismetro={bg:'lis-metro.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:520,by:930},king:{n:'hall-king-back',x:660,by:930},npcS:{l_metro:{n:'n146h56-lis_metro',x:1020,by:870,sw:76}}}};   /* 2026-12-22夜(キング「場面と背景が合っていない」): 空港の地下鉄の駅(lis_metro1 と、空港の寄り道の「空港の駅の入口」)は、入国審査の絵ではなく地下鉄の改札の絵(lis-metro。lsmetro と同じ立ち位置) */
ART.liscafe={bg:'lisbon-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{l_waiter:{n:'n146h56-lis_waiter',x:1060,by:850,sw:72}}}};
ART.lisshop={bg:'lisbon-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{l_shop:{n:'n146h56-lis_shop',x:400,by:850,sw:89}}}};
ART.lishotel={bg:'lisbon-hotel-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:760,by:936},king:{n:'hall-king-back',x:896,by:936},npcS:{l_front:{n:'n146h56-lis_front',x:1060,by:936,sw:79}}}};
ART.lisck={bg:'lisbon-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{l_ck:{n:'n146h56-lis_ck',x:1060,by:890,sw:92}}}};
ART.lisexit={bg:'lisbon-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{l_exit:{n:'n146h56-lis_exit',x:1060,by:890,sw:74}}}};
ART.lisgate={bg:'lisbon-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{l_gate:{n:'n146h56-lis_gate',x:1060,by:890,sw:73}}}};
/* ホノルル(タスク101): 背景は PM 制作の v1(1536×960・人なし)。ふたりは後ろ姿(ルル左・キング右)。到着=honolulu-arrival-v1(レイスタンド x1130〜1290・Aloha 看板 x980〜1095・床 y≥660)・街=honolulu-street-v1(歩道 y≥855)・honolulu-hotel-v1(床 y≥776)・出発=honolulu-departure-v1(青い「WAIT TIMES」板 x72〜538・y112〜374・SECURITY x552〜786・Check-In 案内 x826〜1048・カウンター x1040〜1536・床 y≥660)。
   honboard=青い板は保安検査の待ち時間板で行き先の欄がないので、板の中を「DEPARTURES」の表に描き直した別素材 honolulu-board-rows-strip.png(2コマ・1秒ごと。時刻とゲートは「--:--」「-」=未確認の数字は出さない。作り方 tour-src/art/prep_honolulu101.py)を重ねる。 */
ART.honform={bg:'honolulu-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{h_agri:{n:'n150h56-h_agri',x:1100,by:890,sw:70}}}};
ART.honbag={bg:'honolulu-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{h_bagst:{n:'n150h56-h_bagst',x:1100,by:890,sw:70}}}};
ART.honlei={bg:'honolulu-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{h_lei:{n:'n150h56-h_lei',x:1210,by:800,sw:79,fl1223:.93}}}};
ART.hontrolley={bg:'honolulu-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{h_bus:{n:'n150h56-h_bus',x:1000,by:890,sw:79},h_rent:{n:'o-front-officer-blue',x:1000,by:890,sw:70}}}};
ART.honcafe={bg:'honolulu-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{h_ice:{n:'n150h56-h_ice',x:1030,by:900,sw:79},h_mala:{n:'o-front-woman-blonde-coat',x:1030,by:900,sw:70},h_poke:{n:'w-front-man-suit-1',x:1030,by:900,sw:70},h_guard:{n:'t-safari-front',x:1030,by:900,sw:79},h_snork:{n:'o-front-woman-blonde-coat',x:1030,by:900,sw:70},h_uncle:{n:'t-backpacker-front',x:1030,by:900,sw:79},h_ranger:{n:'w-front-safari',x:1030,by:900,sw:79},h_reef:{n:'o-front-officer-blue',x:1030,by:900,sw:70}}}};
ART.honshop={bg:'honolulu-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{h_shop:{n:'n150h56-h_shop',x:300,by:900,sw:79},h_mart:{n:'o-front-woman-blonde-suit',x:300,by:900,sw:70},h_cashier:{n:'w-front-man-dashiki',x:300,by:900,sw:90},h_walker:{n:'t-woman-hijab-front',x:300,by:900,sw:79},h_duke:{n:'t-backpacker-front',x:300,by:900,sw:79},h_hula:{n:'o-front-woman-blonde-suit',x:300,by:900,sw:70},h_pearl:{n:'w-front-man-suit-1',x:300,by:900,sw:70}}}};
/* 2026-12-18 ホテルの部屋をキング承認の v3 に差し替え(ワイキキのラグーン側の部屋。元絵 tour-src/art/hnl1218-src/honolulu-hotel-v3.webp を無加工・webp→png の可逆変換)。床は y≥700 のタイル、ベッドは x1060〜1520・足もとy805、ソファは x820〜1060・足もとy720、机は x0〜220。ふたり(ルル x470・キング x606・足もとy884)は窓の前の床で家具に重ならない→位置はそのまま。旧 v2 のファイルは残す */
ART.honhotel={bg:'honolulu-hotel-v3.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:470,by:884},king:{n:'hall-king-back',x:606,by:884},npcS:{h_front:{n:'n150h114-h_front',x:1010,by:925,sw:70},h_valet:{n:'w-front-man-suit-1',x:1010,by:925,sw:70},h_out:{n:'o-front-woman-blonde-suit',x:1010,by:925,sw:70},h_dinner:{n:'o-front-woman-blonde-coat',x:1010,by:925,sw:70}}}};
ART.honboard={bg:'honolulu-departure-v1.png',mode:'wide',strips:[{img:'honolulu-board-rows-strip.png',x:76,y:116,n:2,fw:458,fh:254,step:1}],dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{h_board:{n:'n150h56-h_board',x:1100,by:890,sw:70}}}};
ART.honticket={bg:'honolulu-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{h_ticket:{n:'n150h56-h_ticket',x:1300,by:800,sw:70},h_return:{n:'w-front-man-dashiki',x:1300,by:800,sw:90}}}};
ART.hongate={bg:'honolulu-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{h_tsa:{n:'n150h56-h_tsa',x:670,by:780,sw:70}}}};
/* 2026-12-23 ホノルルの平面の背景20枚(おちゃ制作・無加工・1536×960・人なし。素材の説明 docs/pm/deliverables/hnl-bg1223-src/)。
   ふたり: キングの高さ298px・足もと y=905(どの場面も同じ)。看板・商品・銅像に重ならない所に立つ。
   店員はカウンターの向こう(話していない番も居る=idle。頭=キングの頭と同じ140px・肩まで見せる)。fore=カウンターの上の商品を店員の手前に描く切り抜き(背景の画素のまま。prep_hnl_fore1223.py)。
   外の話し相手は足もと y=845(ふたりの60px奥=タスク254の決まり)。
   mot=風の動き(artMot1223。場面ごとに1つ)。k: sine=ゆっくり往復 / fall=舞う葉 / car=横切る車(2026-12-24 からホノルルでは使わない) / idle=止まった車のエンジンの小さい上下 / frames=シャワーの水(over:1=人の手前)。 */
ART.hbice={bg:'honolulu-shaveice-bit.png',mode:'wide',dep:{clerk:{idle:'h_ice',x:1340,top:450,clip:640,zs:{h_ice:2.5}},lulu:{n:'hall-lulu-back',x:728,by:905},king:{n:'hall-king-back',x:888,by:905},npcS:{h_ice:'n150h56-h_ice'},bubble:{x:1340,y:368}}};
ART.hbmala={bg:'honolulu-malasada-bit.png',mode:'wide',dep:{clerk:{idle:'h_mala',x:1016,top:465,clip:655,zs:{h_mala:.92}},lulu:{n:'hall-lulu-back',x:588,by:905},king:{n:'hall-king-back',x:748,by:905},npcS:{h_mala:'hnl-malasada-clerk-front'},bubble:{x:1016,y:383}}};
ART.hbpoke={bg:'honolulu-poke-bit.png',mode:'wide',dep:{clerk:{idle:'h_poke',x:560,top:340,clip:530,zs:{h_poke:2.5}},lulu:{n:'hall-lulu-back',x:838,by:905},king:{n:'hall-king-back',x:998,by:905},npcS:{h_poke:'w-front-man-suit-1'},bubble:{x:560,y:258}}};
ART.hbsouv={bg:'honolulu-souvenir-bit.png',mode:'wide',dep:{fore:'honolulu-souvenir-fore1223.png',clerk:{idle:'h_shop',x:1355,top:425,clip:650,zs:{h_shop:2.5}},lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{h_shop:'n150h56-h_shop'},bubble:{x:1355,y:343}}};
ART.hbmart={bg:'honolulu-supermarket-bit.png',mode:'wide',dep:{fore:'honolulu-supermarket-fore1223.png',clerk:{idle:'h_mart',x:1284,top:500,clip:725,zs:{h_mart:1.25}},lulu:{n:'hall-lulu-back',x:628,by:905},king:{n:'hall-king-back',x:788,by:905},npcS:{h_mart:'o-front-woman-blonde-suit'},bubble:{x:1284,y:418}}};
ART.hbcash={bg:'honolulu-supermarket-bit.png',mode:'wide',dep:{fore:'honolulu-supermarket-fore1223.png',clerk:{idle:'h_cashier',x:1284,top:500,clip:725,zs:{h_cashier:2.5}},lulu:{n:'hall-lulu-back',x:628,by:905},king:{n:'hall-king-back',x:788,by:905},npcS:{h_cashier:'w-front-man-dashiki'},bubble:{x:1284,y:418}}};
ART.hbaptm={bg:'honolulu-apt-market-bit.png',mode:'wide',dep:{clerk:{idle:'h_lei',x:750,top:490,clip:680,zs:{h_lei:2.5}},lulu:{n:'hall-lulu-back',x:248,by:905},king:{n:'hall-king-back',x:408,by:905},npcS:{h_lei:'n150h56-h_lei'},bubble:{x:750,y:408}}};
ART.hbaptp={bg:'honolulu-apt-plate-bit.png',mode:'wide',dep:{fore:'honolulu-apt-plate-fore1223.png',clerk:{idle:'h_bagst',x:1400,top:450,clip:640,zs:{h_bagst:2.5}},lulu:{n:'hall-lulu-back',x:728,by:905},king:{n:'hall-king-back',x:888,by:905},npcS:{h_bagst:'n150h56-h_bagst'},bubble:{x:1400,y:368}}};
ART.hbfront={bg:'honolulu-hotel-front-bit.png',mode:'wide',dep:{clerk:{idle:'h_out',x:900,top:455,clip:645,zs:{h_out:1.25}},lulu:{n:'hall-lulu-back',x:388,by:905},king:{n:'hall-king-back',x:548,by:905},npcS:{h_out:'o-front-woman-blonde-suit'},bubble:{x:900,y:373}}};
/* 2026-12-24 キング実機「部屋に突然スタッフ」: チェックイン(hnl_hotel1)と、フロントの再訪・手紙の受け取りは、部屋の絵(ART.honhotel)ではなくチェックアウトと同じロビー。
   フロントの人 h_front は h_out と同じカウンターの位置(中心 x=900・頭140px・肩まで)。場面ごとに1人だけ出るよう、チェックアウトの hbfront とは別の表にする。部屋の絵は、部屋の場面(hnl_ev_sea)用に残す */
ART.hblobby={bg:'honolulu-hotel-front-bit.png',mode:'wide',dep:{clerk:{idle:'h_front',x:900,top:455,clip:645,zs:{h_front:1.23}},lulu:{n:'hall-lulu-back',x:388,by:905},king:{n:'hall-king-back',x:548,by:905},npcS:{h_front:'n150h114-h_front'},bubble:{x:900,y:373}}};
ART.hbsnork={bg:'honolulu-beach-snorkel-bit.png',mode:'wide',mot:[{k:'sine',img:'honolulu-motion-wave.png',x:300,y:428,ax:18,ay:3,per:9}],dep:{lulu:{n:'hall-lulu-back',x:628,by:905},king:{n:'hall-king-back',x:788,by:905},npcS:{h_snork:{n:'hnl-snorkeler-front',x:1330,by:845,sw:130}}}};
ART.hbbfast={bg:'honolulu-beach-breakfast-bit.png',mode:'wide',mot:[{k:'sine',img:'honolulu-motion-cloud-pink.png',x:170,y:64,ax:28,ay:0,per:14}],dep:{lulu:{n:'hall-lulu-back',x:113,by:905},king:{n:'hall-king-back',x:273,by:905},npcS:{h_walker:{n:'n1224h154-hnl-dog-walker-front',x:1403,by:845,sw:200,z1:1}}}};   /* 2026-12-24 犬の散歩の女性(犬込みの1枚・幅254px)。ふたりとテーブル(x520〜1305)の間は約155pxしかないので、テーブルの右の砂浜に立つ。z1=絵のまま320px */
ART.hbbany={bg:'honolulu-banyan-bit.png',mode:'wide',mot:[{k:'fall',img:'honolulu-motion-leaves.png',x:1090,y:300,ax:10,dy:46,per:10}],dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{h_hula:{n:'o-front-woman-blonde-suit',x:1130,by:845,sw:70}}}};
ART.hbduke={bg:'honolulu-duke-bit.png',mode:'wide',mot:[{k:'sine',img:'honolulu-motion-cloud.png',x:1010,y:64,ax:24,ay:0,per:14}],dep:{lulu:{n:'hall-lulu-back',x:1068,by:905},king:{n:'hall-king-back',x:1228,by:905},npcS:{h_duke:{n:'t-backpacker-front',x:1420,by:845,sw:79}}}};
ART.hbrelax={bg:'honolulu-beach-relax-bit.png',mode:'wide',mot:[{k:'sine',img:'honolulu-motion-cloud.png',x:600,y:52,ax:28,ay:0,per:14}],dep:{lulu:{n:'hall-lulu-back',x:268,by:905},king:{n:'hall-king-back',x:428,by:905},npcS:{h_guard:{n:'t-safari-front',x:630,by:845,sw:79}}}};
ART.hbdiam={bg:'honolulu-diamondhead-bit.png',mode:'wide',mot:[{k:'sine',img:'honolulu-motion-cloud.png',x:720,y:64,ax:28,ay:0,per:14}],dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{h_ranger:{n:'w-front-safari',x:1130,by:845,sw:79}}}};
ART.hbhana={bg:'honolulu-hanauma-bit.png',mode:'wide',mot:[{k:'sine',img:'honolulu-motion-cloud.png',x:760,y:52,ax:24,ay:0,per:14}],dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{h_reef:{n:'o-front-officer-blue',x:1130,by:845,sw:70}}}};
ART.hbpearl={bg:'honolulu-pearl-bit.png',mode:'wide',mot:[{k:'sine',img:'honolulu-motion-cloud.png',x:600,y:60,ax:24,ay:0,per:14}],dep:{lulu:{n:'hall-lulu-back',x:78,by:905},king:{n:'hall-king-back',x:238,by:905},npcS:{h_pearl:{n:'w-front-man-suit-1',x:1420,by:845,sw:70}}}};
/* 2026-12-24 キング実機「スタッフが車に轢かれているみたい」: レンタカーの2場面(hbrent)と車寄せ(hbpark)の車は、横切らせず左に止める(中心 x=330・幅560・タイヤの下 y=905。ルル688・キング848・係1130 に重ならない)。動きはエンジンの小さい上下だけ(idle) */
ART.hbpark={bg:'honolulu-hotel-parking-bit.png',mode:'wide',mot:[{k:'idle',img:'honolulu-rental-car.png',x:330,w:560,h:183,by:905,amp:2,per:1.4},{k:'sine',img:'honolulu-motion-cloud.png',x:150,y:52,ax:24,ay:0,per:14,x1:428}],dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{h_valet:{n:'w-front-man-suit-1',x:1130,by:845,sw:70}}}};
/* 2026-12-24 ドライブの小場面(hnl_rv_drive。入口は drive1224.js): 車に乗った二人の絵(1120×378 を幅700へ等比)だけ。立ったキング・ルルは出さない。lu=ルルが話す番の「…」の場所(後ろの席の窓の上) */
ART.hbdrive={bg:'honolulu-hotel-parking-bit.png',mode:'wide',mot:[{k:'idle',img:'honolulu-rental-car-kinglulu.png',x:430,w:700,h:236,by:905,amp:2,per:1.4,lu:[340,648]},{k:'sine',img:'honolulu-motion-cloud.png',x:150,y:52,ax:24,ay:0,per:14,x1:428}],dep:{}};
ART.hbsun={bg:'honolulu-sunset-terrace-bit.png',mode:'wide',mot:[{k:'sine',img:'honolulu-motion-wave-pink.png',x:330,y:652,ax:14,ay:2,per:10}],dep:{lulu:{n:'hall-lulu-back',x:678,by:905},king:{n:'hall-king-back',x:838,by:905},npcS:{h_dinner:{n:'hnl-sunset-traveler-front',x:1330,by:845,sw:115}}}};
ART.hbrent={bg:'honolulu-rental-bit.png',mode:'wide',mot:[{k:'idle',img:'honolulu-rental-car.png',x:330,w:560,h:183,by:905,amp:2,per:1.4},{k:'fall',img:'honolulu-motion-leaves.png',x:170,y:170,ax:12,dy:40,per:10}],dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{h_rent:{n:'o-front-officer-blue',x:1130,by:845,sw:70},h_return:{n:'w-front-man-dashiki',x:1130,by:845,sw:90}}}};
/* 2026-12-24 受け取り場面だけ看板を「RENTAL CAR」に(返却の hbrent は「RENTAL CAR RETURN」のまま)。車・立ち位置は hbrent と同じ */
ART.hbrentpick={bg:'honolulu-rental-pickup-bit.png',mode:'wide',mot:[{k:'idle',img:'honolulu-rental-car.png',x:330,w:560,h:183,by:905,amp:2,per:1.4},{k:'fall',img:'honolulu-motion-leaves.png',x:170,y:170,ax:12,dy:40,per:10}],dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{h_rent:{n:'o-front-officer-blue',x:1130,by:845,sw:70}}}};
/* 2026-12-24 借り絵(赤いコートの o-front-woman-blonde-coat)だった3人を専用の絵に: シュノーケルの人 hnl-snorkeler-front・マラサダの店員 hnl-malasada-clerk-front(頭153px なので zs=.92 で 140px)・夕日のとなりの席 hnl-sunset-traveler-front。
   声・台詞・立ち位置はそのまま。前の背景の表(ART.honcafe の h_mala・h_snork、ART.honhotel の h_dinner)は、いまどの場面からも引かれないので残してある(test_seafix1224 が見張る) */
/* 浜辺のシャワー: キングは専用の絵(前のキングの後ろ姿のまま両腕上げ・青のつなぎ風。246×298・中心 x=360・足もと905)。水3コマはキングの手前。会話・マイクのあいだは水を1コマに止める */
ART.hbshow={bg:'honolulu-beach-shower-bit.png',mode:'wide',mot:[{k:'frames',imgs:['honolulu-shower-water-1.png','honolulu-shower-water-2.png','honolulu-shower-water-3.png'],x:270,y:262,step:.4,over:1}],dep:{big2:1,lulu:{n:'tk-lulu-back',x:140,by:905,w:170,h:267,sh:84},king:{n:'@honolulu-king-shower',x:360,by:905,w:246,h:298,sh:100},npcS:{h_uncle:{n:'n1224h158-hnl-uncle-front',x:640,by:845,sw:180}}}};   /* 2026-12-24 専用の絵(アロハシャツのおじさん) */
/* CITYBG1223 ここから: 2026-12-23 9都市の平面の背景50枚(おちゃ制作・無加工・1536×960・人なし)と73場面の結び。手で直さず tour-src/art/gen_citybg1223.py から作る(素材の説明 docs/pm/deliverables/city-bg1223-src/)。 */
ART.cbrvhot1={bg:'rovaniemi-hotel-lobby-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:540,by:905},king:{n:'hall-king-back',x:700,by:905},clerk:{idle:'r_hfront',x:1080,top:395,clip:576,zs:{r_hfront:1.25}},bubble:{x:1080,y:313},npcS:{r_hfront:'n153h114-guide'}}};
ART.cbrvhot2={bg:'rovaniemi-hotel-lobby-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:400,by:905},king:{n:'hall-king-back',x:560,by:905},npcS:{r_nguest:{n:'n131s-rvn-blanket',x:800,by:845,sw:16,z:5.6}}}};
ART.cbrvimm={bg:'rovaniemi-immigration-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:500,by:905},king:{n:'hall-king-back',x:660,by:905},clerk:{idle:'r_officer',x:620,top:322,clip:500,zs:{r_officer:5.5,r_officer2:5.5}},bubble:{x:620,y:240},npcS:{r_officer:'n144-r_officer',r_officer2:'n144-r_officer2'}}};
ART.cbrvbag={bg:'rovaniemi-baggage-bit.png',mode:'wide',mot:[{k:'belt',img:'rovaniemi-suitcases-1223.png',w:188,h:200,by:772,x0:190,x1:1536,v:46,ph:520,gap:300}],dep:{lulu:{n:'hall-lulu-back',x:688,by:923},king:{n:'hall-king-back',x:848,by:923},gap254:42,npcS:{r_bag:{n:'n144-r_bag',x:1130,by:881,sw:14,z:6},r_skier:{n:'n144-r_skier',x:1130,by:881,sw:14,z:6}}}};
ART.cbrvinfo={bg:'rovaniemi-arrival-info-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:850,by:905},king:{n:'hall-king-back',x:1010,by:905},clerk:{idle:'r_info',x:610,top:458,clip:640,zs:{r_info:5.5}},bubble:{x:610,y:376},npcS:{r_info:'n144-r_info'}}};
ART.cbrvwifi={bg:'rovaniemi-arrival-info-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{r_wifi:{n:'n144-r_wifi',x:1130,by:845,sw:14,z:6}}}};
ART.cbrvbus={bg:'rovaniemi-bus-stop-snow-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{r_stop:{n:'n144-r_stop',x:1130,by:845,sw:14,z:6},r_driver:{n:'n144-r_driver',x:1130,by:845,sw:14,z:6}}}};
ART.cbrvrein={bg:'rovaniemi-reindeer-path-bit.png',mode:'wide',mot:[{k:'park',img:'rovaniemi-reindeer-1223.png',w:307,h:280,x:1340,by:800,off:120,sec:7,bob:2}],dep:{lulu:{n:'hall-lulu-back',x:480,by:905},king:{n:'hall-king-back',x:640,by:905},npcS:{r_herder:{n:'n144-r_herder',x:900,by:845,sw:14,z:6},r_family:{n:'n131s-rvn-family',x:920,by:845,sw:58,z:5.6}}}};
ART.cbrvexp={bg:'rovaniemi-airport-bus-bit.png',mode:'wide',mot:[{k:'park',img:'rovaniemi-airport-bus-1223.png',w:1100,h:339,x:1360,by:850,off:200,sec:4}],dep:{lulu:{n:'hall-lulu-back',x:260,by:905},king:{n:'hall-king-back',x:420,by:905},npcS:{r_driver:{n:'n144-r_driver',x:680,by:845,sw:14,z:6}}}};
ART.cbathtaxi={bg:'athens-airport-taxi-bit.png',mode:'wide',mot:[{k:'park',img:'athens-taxi-1223.png',w:685,h:250,x:1190,by:892,off:160,sec:4}],dep:{lulu:{n:'hall-lulu-back',x:260,by:750},king:{n:'hall-king-back',x:420,by:750},gap254:42,people:[{id:'tout',n:'n144h56-a_tout',x:640,by:708,sw:90,z:2.64},{id:'drv',n:'n144h56-a_driver',x:1010,by:708,sw:70,z:2.64}],npcS:{a_tout:{p:'tout'},a_driver:{p:'drv'}}}};
ART.cbathexit={bg:'athens-airport-taxi-bit.png',mode:'wide',mot:[{k:'park',img:'athens-taxi-1223.png',w:685,h:250,x:1190,by:892,off:160,sec:4}],dep:{lulu:{n:'hall-lulu-back',x:260,by:750},king:{n:'hall-king-back',x:420,by:750},gap254:42,npcS:{a_officer:{n:'o-front-officer-blue',x:660,by:708,sw:70}}}};
ART.cbathmet={bg:'athens-metro-ticket-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{a_metro:{n:'o-front-officer-blue',x:1120,by:845,sw:70},a_metro2:{n:'t-backpacker-front',x:1120,by:845,sw:79}}}};
ART.cbathrail={bg:'athens-airport-rail-stairs-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:850,by:820},king:{n:'hall-king-back',x:1010,by:820},gap254:42,npcS:{a_metro:{n:'o-front-officer-blue',x:1300,by:778,sw:70}}}};
ART.cbathsec={bg:'athens-security-queue-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{a_dep:{n:'o-front-officer-blue',x:1120,by:845,sw:70}}}};
ART.cbathgate={bg:'athens-gate-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:440,by:905},king:{n:'hall-king-back',x:600,by:905},clerk:{idle:'a_gate',x:200,top:396,clip:576,zs:{a_gate:2.5}},bubble:{x:200,y:314},npcS:{a_gate:'w-front-pilot-fa'}}};
ART.cbathmas={bg:'athens-mastiha-shop-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:480,by:905},king:{n:'hall-king-back',x:640,by:905},clerk:{idle:'a_shop',x:960,top:466,clip:648,zs:{a_shop:2.5}},bubble:{x:960,y:384},npcS:{a_shop:'t-woman-hijab-front'}}};
ART.cbathacro={bg:'athens-acropolis-hill-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{a_guard:{n:'n254h123-a_guard',x:1140,by:845,sw:109,fl1223:0.95}}}};
ART.cbromexit={bg:'rome-arrival-exit-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:540,by:905},king:{n:'hall-king-back',x:700,by:905},people:[{id:'tout',n:'n144h56-m_tout',x:960,by:845,sw:90,z:2.64},{id:'info',n:'n144h56-m_info',x:1250,by:845,sw:70,z:2.64}],npcS:{m_tout:{p:'tout'},m_info:{p:'info'}}}};
ART.cbromtaxi={bg:'rome-taxi-stand-bit.png',mode:'wide',mot:[{k:'park',img:'rome-taxi-1223.png',w:644,h:269,x:1190,by:890,off:-160,sec:4,over:1}],dep:{lulu:{n:'hall-lulu-back',x:260,by:734},king:{n:'hall-king-back',x:420,by:734},gap254:42,people:[{id:'rank',n:'n144h56-m_rank',x:640,by:692,sw:70,z:2.64},{id:'drv',n:'n144h56-m_driver',x:1010,by:692,sw:70,z:2.64}],npcS:{m_rank:{p:'rank'},m_driver:{p:'drv'}}}};
ART.cbromsta={bg:'rome-airport-station-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:800,by:905},king:{n:'hall-king-back',x:960,by:905},npcS:{m_rail:{n:'o-front-officer-green-1',x:1230,by:845,sw:70}}}};
ART.cbrompan={bg:'rome-airport-bakery-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:280,by:905},king:{n:'hall-king-back',x:440,by:905},clerk:{idle:'m_shop',x:660,top:410,clip:590,zs:{m_shop:2.5}},bubble:{x:660,y:328},npcS:{m_shop:'t-woman-hijab-front'}}};
ART.cbromtrn={bg:'rome-train-interior-bit.png',mode:'wide',mot:[{k:'win',far:'rome-train-window-far-strip.png',near:'rome-train-window-near-strip.png',y:312,h:220,r:[[100,370],[582,371],[1065,371]],vf:154,vn:416}],dep:{lulu:{n:'hall-lulu-back',x:540,by:905},king:{n:'hall-king-back',x:700,by:905},people:[{id:'pax',n:'n144h52-m_pax',x:960,by:845,sw:79,z:2.74},{id:'cond',n:'n144h54-m_cond',x:1290,by:845,sw:80,z:2.74}],npcS:{m_pax:{p:'pax'},m_cond:{p:'cond'}}}};
ART.cbromhot={bg:'rome-hotel-front-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:480,by:905},king:{n:'hall-king-back',x:640,by:905},clerk:{idle:'m_checkout',x:960,top:392,clip:573,zs:{m_checkout:2.5}},bubble:{x:960,y:310},npcS:{m_checkout:'w-front-man-suit-1'}}};
ART.cbrombar={bg:'rome-bar-outdoor-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1060,by:905},king:{n:'hall-king-back',x:1220,by:905},npcS:{m_bar2:{n:'o-front-woman-blonde-coat',x:1440,by:845,sw:70}}}};
ART.cbromcof={bg:'rome-airport-coffee-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:840,by:905},king:{n:'hall-king-back',x:1000,by:905},clerk:{idle:'m_barista',x:1290,top:468,clip:648,zs:{m_barista:1.21}},bubble:{x:1290,y:386},npcS:{m_barista:'n1217h116-m_barista'}}};
ART.cbzurair={bg:'zurich-airport-corridor-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:920,by:905},king:{n:'hall-king-back',x:1080,by:905},npcS:{z_shop:{n:'n145h114-z_shop',x:1340,by:845,sw:70},z_locker:{n:'n145h56-z_locker',x:1340,by:845,sw:70},z_info2:{n:'n145h114-z_info2',x:1340,by:845,sw:70},z_pass:{n:'n145h56-z_pass',x:1340,by:845,sw:80}}}};
ART.cbzurtram={bg:'zurich-tram-interior-bit.png',mode:'wide',mot:[{k:'win',far:'zurich-tram-window-far-strip.png',near:'zurich-tram-window-near-strip.png',y:327,h:269,r:[[215,335],[664,334],[1111,335]],vf:100,vn:270}],dep:{lulu:{n:'hall-lulu-back',x:600,by:905},king:{n:'hall-king-back',x:760,by:905},npcS:{z_lost:{n:'n1217h131-z_lost',x:1060,by:845,sw:126}}}};
ART.cbzurtrn={bg:'zurich-train-interior-bit.png',mode:'wide',mot:[{k:'win',far:'zurich-train-window-far-strip.png',near:'zurich-train-window-near-strip.png',y:312,h:240,r:[[13,479],[528,479],[1044,480]],vf:140,vn:378}],dep:{lulu:{n:'hall-lulu-back',x:600,by:905},king:{n:'hall-king-back',x:760,by:905},npcS:{z_pass:{n:'n145h56-z_pass',x:1040,by:845,sw:80},z_conductor:{n:'n145h56-z_conductor',x:1040,by:845,sw:70}}}};
ART.cbzurchoc={bg:'zurich-chocolate-shop-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:740,by:905},king:{n:'hall-king-back',x:900,by:905},clerk:{idle:'z_choc',x:1262,top:440,clip:620,zs:{z_choc:1.31}},bubble:{x:1262,y:358},npcS:{z_choc:'n1217h107-z_choc'}}};
ART.cbzurlock={bg:'zurich-locker-info-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:640,by:905},king:{n:'hall-king-back',x:800,by:905},npcS:{z_locker:{n:'n145h56-z_locker',x:1080,by:845,sw:70},z_info2:{n:'n145h114-z_info2',x:1080,by:845,sw:70}}}};
ART.cbfrainfo={bg:'frankfurt-airport-info-hall-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:370,by:905},king:{n:'hall-king-back',x:530,by:905},clerk:{idle:'f_info',x:790,top:418,clip:598,zs:{f_info:2.5,f_tram:2.5,f_guide:2.5}},bubble:{x:790,y:336},npcS:{f_info:'n145h56-f_info',f_tram:'n145h56-f_tram',f_guide:'n145h56-f_guide'}}};
ART.cbfrarz={bg:'frankfurt-reisezentrum-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:400,by:905},king:{n:'hall-king-back',x:560,by:905},clerk:{idle:'f_ticket',x:232,top:400,clip:562,zs:{f_ticket:2.5}},bubble:{x:232,y:318},npcS:{f_ticket:'n145h56-f_ticket'}}};
ART.cbfracafe={bg:'frankfurt-romer-cafe-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:990,by:905},king:{n:'hall-king-back',x:1150,by:905},npcS:{f_waiter:{n:'n145h56-f_waiter',x:1400,by:845,sw:70}}}};
ART.cblontube={bg:'london-tube-entrance-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{l_tube:{n:'n146h56-lon_tube',x:1130,by:845,sw:70}}}};
ART.cbloninfo={bg:'london-station-info-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:820,by:905},king:{n:'hall-king-back',x:980,by:905},clerk:{idle:'l_info',x:470,top:452,clip:622,zs:{l_info:2.5,l_rain:0.91}},bubble:{x:470,y:370},npcS:{l_info:'n146h56-lon_info',l_rain:'n1218h154-l_rain'}}};
ART.cblonlug={bg:'london-left-luggage-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:970,by:905},king:{n:'hall-king-back',x:1130,by:905},clerk:{idle:'l_lug',x:600,top:478,clip:660,zs:{l_lug:2.5}},bubble:{x:600,y:396},npcS:{l_lug:'n146h56-lon_lug'}}};
ART.cblonapt={bg:'london-airport-info-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:740,by:905},king:{n:'hall-king-back',x:900,by:905},clerk:{idle:'l_info',x:440,top:410,clip:591,zs:{l_info:2.5,l_tube:2.5,l_lug:2.5}},bubble:{x:440,y:328},npcS:{l_info:'n146h56-lon_info',l_tube:'n146h56-lon_tube',l_lug:'n146h56-lon_lug'}}};
ART.cblonsec={bg:'london-security-bit.png',mode:'wide',mot:[{k:'belt',img:'london-tray-1223.png',w:170,h:68,by:640,x0:70,x1:770,v:40,ph:230,gap:260},{k:'belt',img:'london-bag-1223.png',w:111,h:190,by:636,x0:70,x1:770,v:40,ph:520,gap:319}],dep:{lulu:{n:'hall-lulu-back',x:850,by:905},king:{n:'hall-king-back',x:1010,by:905},npcS:{l_sec:{n:'n146h56-lon_sec',x:1290,by:845,sw:70}}}};
ART.cblongate={bg:'london-gate-bit.png',mode:'wide',mot:[{k:'sine',img:'london-gate-plane.png',x:345,y:374,ax:6,ay:1,per:8,st:1},{k:'sine',img:'london-gate-tug.png',x:643,y:608,ax:16,ay:0,per:8,st:1},{k:'still',img:'london-gate-foreground.png',x:0,y:0}],dep:{lulu:{n:'hall-lulu-back',x:1030,by:905},king:{n:'hall-king-back',x:1190,by:905},npcS:{l_sec:{n:'n146h56-lon_sec',x:1410,by:845,sw:70}}}};
ART.cblonck={bg:'london-checkin-bit.png',mode:'wide',mot:[{k:'sine',img:'london-bag-ck-1223.png',x:496,y:420,ax:14,ay:0,per:10,st:1}],dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{l_ck:{n:'n146h56-lon_ck',x:1130,by:845,sw:70}}}};
ART.cblisbag={bg:'lisbon-baggage-bit.png',mode:'wide',mot:[{k:'belt',img:'lisbon-bag-1223.png',w:89,h:150,by:600,x0:0,x1:1536,v:46,ph:420,gap:300}],dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{l_bag:{n:'n146h56-lis_bag',x:1130,by:845,sw:70}}}};
ART.cbliscraft={bg:'lisbon-craft-shop-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{l_shop:{n:'n146h56-lis_shop',x:1130,by:845,sw:89}}}};
ART.cblispast={bg:'lisbon-pastry-shop-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:780,by:905},king:{n:'hall-king-back',x:940,by:905},clerk:{idle:'l_bag',x:610,top:340,clip:522,zs:{l_bag:2.5}},bubble:{x:610,y:258},npcS:{l_bag:'n146h56-lis_bag'}}};
ART.cblisexit={bg:'lisbon-exit-immigration-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{l_exit:{n:'n146h56-lis_exit',x:1130,by:845,sw:70}}}};
ART.cblisgate={bg:'lisbon-gate-bit.png',mode:'wide',mot:[{k:'sine',img:'lisbon-gate-plane.png',x:298,y:318,ax:6,ay:1,per:8,st:1},{k:'still',img:'lisbon-gate-foreground.png',x:0,y:0}],dep:{lulu:{n:'hall-lulu-back',x:740,by:800},king:{n:'hall-king-back',x:900,by:800},clerk:{idle:'l_gate',x:1235,top:395,clip:576,zs:{l_gate:2.5}},bubble:{x:1235,y:313},npcS:{l_gate:'n146h56-lis_gate'}}};
ART.cbnycbag={bg:'newyork-baggage-bit.png',mode:'wide',mot:[{k:'belt',img:'newyork-belt-bag.png',w:137,h:240,by:660,x0:24,x1:1536,v:46,ph:520,gap:300}],dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{n_bagst:{n:'n147h56-bagst',x:1130,by:845,sw:70}}}};
ART.cbnyccus={bg:'newyork-customs-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:620,by:905},king:{n:'hall-king-back',x:780,by:905},clerk:{idle:'n_cust',x:360,top:404,clip:585,zs:{n_cust:1.25}},bubble:{x:360,y:322},npcS:{n_cust:'n147h114-cust'}}};
ART.cbnycair={bg:'newyork-airtrain-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:540,by:905},king:{n:'hall-king-back',x:700,by:905},npcS:{n_bagst:{n:'n147h56-bagst',x:980,by:845,sw:70},n_taxi:{n:'n147h56-taxi',x:980,by:845,sw:79}}}};
ART.cbsydsta={bg:'sydney-airport-station-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:688,by:905},king:{n:'hall-king-back',x:848,by:905},npcS:{s_train:{n:'n151h56-train',x:1130,by:845,sw:79}}}};
ART.cbsydsec={bg:'sydney-security-bit.png',mode:'wide',mot:[{k:'belt',img:'sydney-belt-bag.png',w:180,h:197,by:688,x0:0,x1:1536,v:286,ph:700,gap:0}],dep:{lulu:{n:'hall-lulu-back',x:540,by:923},king:{n:'hall-king-back',x:700,by:923},gap254:42,npcS:{s_sec:{n:'n151h56-sec',x:980,by:881,sw:70},s_pcheck:{n:'n151h56-pcheck',x:980,by:881,sw:70}}}};
ART.cbsydgate={bg:'sydney-gate-bit.png',mode:'wide',mot:[{k:'sine',img:'sydney-gate-plane.png',x:380,y:375,ax:6,ay:1,per:8,st:1},{k:'still',img:'sydney-gate-foreground.png',x:0,y:0}],dep:{lulu:{n:'hall-lulu-back',x:660,by:905},king:{n:'hall-king-back',x:820,by:905},clerk:{idle:'s_board',x:570,top:460,clip:641,zs:{s_board:1.25}},bubble:{x:570,y:378},npcS:{s_board:'n151h114-board'}}};
ART.cbsydcof={bg:'sydney-coffee-stand-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:640,by:905},king:{n:'hall-king-back',x:800,by:905},clerk:{idle:'s_shop',x:1085,top:472,clip:653,zs:{s_shop:2.5}},bubble:{x:1085,y:390},npcS:{s_shop:'n151h56-shop'}}};
ART.cbsyddf={bg:'sydney-dutyfree-bit.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:540,by:905},king:{n:'hall-king-back',x:700,by:905},clerk:{idle:'s_shop',x:1000,top:540,clip:754,zs:{s_shop:2.5}},bubble:{x:1000,y:458},npcS:{s_shop:'n151h56-shop'}}};
var CITYBG1223={rvn_hotel1:'cbrvhot1',rvn_hotel2:'cbrvhot2',rvn_immig1:'cbrvimm',rvn_immig2:'cbrvimm',rvn_bag1:'cbrvbag',rvn_bag2:'cbrvbag',rvn_wifi1:'cbrvinfo',rvn_wifi2:'cbrvwifi',rvn_bus1:'cbrvbus',rvn_bus2:'cbrvbus',rvn_reindeer1:'cbrvrein',rvn_reindeer2:'cbrvrein',ath_taxi1:'cbathtaxi',ath_transit1:'cbathmet',ath_transit2:'cbathmet',ath_depimmig1:'cbathsec',ath_gate1:'cbathgate',ath_x_acro_guard:'cbathacro',rom_info1:'cbromexit',rom_taxi1:'cbromtaxi',rom_train1:'cbromsta',rom_dep_train1:'cbromtrn',rom_hotel_checkout:'cbromhot',rom_bar_coperto:'cbrombar',zur_tram_lost:'cbzurtram',zur_dep_train1:'cbzurtrn',zur_bahnhofstrasse_choc:'cbzurchoc',zur_locker1:'cbzurlock',zur_info1:'cbzurlock',fra_dep_ticket1:'cbfrarz',fra_cafe1:'cbfracafe',lon_tube1:'cblontube',lon_info1:'cbloninfo',lon_info_rain:'cbloninfo',lon_luggage1:'cblonlug',lon_dep_gate1:'cblonsec',lon_dep_ticket1:'cblonck',lis_bag1:'cblisbag',lis_dep_exit1:'cblisexit',lis_dep_gate1:'cblisgate',nyc_bag1:'cbnycbag',nyc_customs1:'cbnyccus',syd_train1:'cbsydsta',syd_dep_exit1:'cbsydsec',syd_dep_gate1:'cbsydgate'};   /* 空港の寄り道の場面は build.py の apt_patch に渡す(寄り道の無いページに名前を入れない) */
/* CITYBG1223 ここまで */
/*BGUNIQ0102A 場所ごとの背景(使い回しをなくす)。絵のファイルが tour/assets/art/ にある場面だけ、build.py が art/gen_bguniq0102.py の結びに置きかえる。絵が無ければこの行は消えて、今の絵のまま*/
/* シドニー(タスク102): 背景は PM 制作の v1(1536×960・人なし)。ふたりは後ろ姿(ルル左・キング右)。到着=sydney-arrival-v1(左=SmartGateのキオスク x140〜890・y250〜600、中央に青い列の仕切り、右=Assistance Desk x950〜1180・BIOSECURITY の机と申告箱 x1130〜1400・y640〜860。床 y≥600)。
   街=sydney-street-v1(左の遊歩道だけが地面。右は海なので、ふたりは x520/656 に寄せる。カフェ=左下の赤白の日よけ x20〜260)・sydney-hotel-v1(窓・テーブル・右の木の壁。床の足もとは y925)。出発=sydney-departure-v1(左=出発案内板 x192〜528・y336〜516、右=チェックインの列 x620〜1500・y520〜640。床 y≥650)。
   syddgate=出発案内板の行の中身は背景に描いていないので、別素材 sydney-board-sin-strip.png(2コマ・620×114・(206,396)・1秒ごと。メルボルン/シンガポール/オークランド/ロサンゼルスの4行。シンガポール行きの行が2コマ目で光る。時刻と搭乗口は「--:--」「-」=未確認の数字は出さない。作り方 tour-src/art/prep_sydney102.py)を重ねる。
   探知犬(別素材・タスク129で組み込み済み): 検疫の場面 sydquar の strips に sydney-dog-strip.png(8コマ・1コマ178×140・背の高さ84px=中サイズで確定、変更しない。嗅ぐ×6→座る合図×2・step 0.6秒のループ)を (862,758) に置く。足裏オフセット132px=影の下端が係員の足もと y=890。strips は絵が読めなくても場面を落とさない(ARTFAIL にならない)。台詞は犬の絵に頼らない。 */
ART.sydimm1={bg:'sydney-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{s_smart:{n:'n151h56-smart',x:1100,by:890,sw:70}}}};
ART.sydimm2={bg:'sydney-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{s_abf:{n:'n151h56-abf',x:1000,by:890,sw:70}}}};
ART.sydquar={bg:'sydney-arrival-v1.png',mode:'wide',strips:[{img:'sydney-dog-strip.png',x:862,y:758,n:8,fw:178,fh:140,step:0.6}],dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{s_quar:{n:'n151h114-quar',x:1040,by:890,sw:70}}}};
ART.sydtrain={bg:'sydney-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{s_train:{n:'n151h56-train',x:1100,by:890,sw:79}}}};
ART.sydcafe={bg:'sydney-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:520,by:884},king:{n:'hall-king-back',x:656,by:884},npcS:{s_barista:{n:'n151h56-barista',x:230,by:790,sw:79}}}};
ART.sydshop={bg:'sydney-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:520,by:884},king:{n:'hall-king-back',x:656,by:884},npcS:{s_shop:{n:'n151h56-shop',x:380,by:790,sw:79}}}};
ART.sydhotel={bg:'sydney-hotel-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:470,by:925},king:{n:'hall-king-back',x:606,by:925},npcS:{s_front:{n:'n151h56-front',x:1010,by:925,sw:70}}}};
ART.sydcheck={bg:'sydney-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{s_check:{n:'n151h114-check',x:1000,by:890,sw:70}}}};
ART.sydexit={bg:'sydney-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{s_sec:{n:'n151h56-sec',x:1000,by:890,sw:70},s_pcheck:{n:'n151h56-pcheck',x:1000,by:890,sw:70}}}};
ART.syddgate={bg:'sydney-departure-v1.png',mode:'wide',strips:[{img:'sydney-board-sin-strip.png',x:206,y:396,n:2,fw:310,fh:114,step:1}],dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{s_board:{n:'n151h114-board',x:1000,by:890,sw:70}}}};
/* シンガポール(タスク103): 背景は PM 制作(到着・街・出発=v1・ホテル=v2。1536×960・人なし・2px粒)。ふたりは後ろ姿(ルル左・キング右)。
   到着=singapore-arrival-v1(入国審査場。大看板 y100〜170・レーン札 y236〜318・自動ゲート x28〜422・y392〜500・カウンター x600〜1490・y366〜494。床 y≥500)。ふたりは足もと y=884(ルル x=700・キング x=836。シドニーと同じ)、相手は右の床(x1000前後)。
   街=singapore-street-v1(マリーナベイの夕景。遊歩道 y≥808。右の台座とマーライオン x1120〜1520・y260〜808、左の桟橋 x0〜340・y574〜690)。ふたりは遊歩道に足もと y=884(ルル x=520・キング x=656)、相手は右(x900前後)。ホーカー(sinhawk)も同じ背景。
   ホテル=singapore-hotel-v2(Mandarin Oriental, Singapore の Marina Bay View ルーム。ベッドが左 x56〜662、床は右の灰色のカーペット x840〜・y≥660)。ふたりと係員はカーペットに立つ(ルル x=900・キング x=1036・係員 x=1260・足もと y=925)。
   出発=singapore-departure-v1(T3出発ホール。ティールの壁 y500〜672・タイルの床 y≥672)。足もと y=884(ルル x=700・キング x=836)、相手は右(x1000)。
   singboard=出発案内板は背景に描かれていない(壁に薄い黄色の四角があるだけ)ので、板ごと別素材 singapore-board-bkk-strip.png(2コマ・372×128・(56,540)・1秒ごと。クアラルンプール/バンコク/ジャカルタ/香港の4行。バンコク行きの行が2コマ目で光る。時刻と搭乗口は「--:--」「-」=未確認の数字は出さない。作り方 tour-src/art/prep_singapore103.py)を重ねる。 */
ART.sinimm1={bg:'singapore-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{sg_guide:{n:'n153h114-guide',x:1000,by:890,sw:70}}}};
ART.sinimm2={bg:'singapore-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{sg_lane:{n:'n153h56-lane',x:1000,by:890,sw:70}}}};
ART.sincust={bg:'singapore-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{sg_cust:{n:'n153h56-cust',x:1000,by:890,sw:70}}}};
ART.sinmrt={bg:'singapore-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{sg_mrt:{n:'n153h56-mrt',x:1000,by:890,sw:70}}}};
ART.sinhawk={bg:'singapore-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:520,by:884},king:{n:'hall-king-back',x:656,by:884},npcS:{sg_hawk:{n:'n153h56-hawk',x:900,by:890,sw:79}}}};
ART.sinstreet={bg:'singapore-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:520,by:884},king:{n:'hall-king-back',x:656,by:884},npcS:{sg_pass:{n:'n153h56-pass',x:900,by:890,sw:79},sg_poser:{n:'n1220h154-sg_poser',x:900,by:890,sw:99,fl1223:1},sg_night:{n:'n1220h116-sg_night',x:900,by:890,sw:105}}}};
ART.sinhotel={bg:'singapore-hotel-v2.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:900,by:925},king:{n:'hall-king-back',x:1036,by:925},npcS:{sg_front:{n:'n153h114-front',x:1260,by:925,sw:70}}}};
ART.sinktv={bg:'singapore-ktv-v1.png',mode:'wide',strips:[{img:'singapore-ktv-lights-strip.png',x:0,y:0,n:4,fw:1536,fh:560,step:.5}],dep:{lulu:{n:'hall-lulu-back',x:560,by:925},king:{n:'hall-king-back',x:696,by:925},npcS:{sg_ktv:{n:'n153h56-ktv',x:1250,by:925,sw:70}}}};
/* タスク176: カラオケボックスの部屋(PM納品 singapore-karaoke-room-v1.png・1536x960)。テレビの画面の位置(459,379,431x230)は box.js の TV にもある=背景を替えるときは両方合わせる。受付の係(npcS)は出さない */
ART.sinbox={bg:'singapore-karaoke-room-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:380,by:905},king:{n:'hall-king-back',x:520,by:905}}};
ART.sincheck={bg:'singapore-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{sg_check:{n:'n153h114-check',x:1000,by:890,sw:70}}}};
ART.sinboard={bg:'singapore-departure-v1.png',mode:'wide',strips:[{img:'singapore-board-bkk-strip.png',x:56,y:540,n:2,fw:372,fh:128,step:1}],dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{sg_board:{n:'n153h56-board',x:1000,by:890,sw:70}}}};
ART.singate={bg:'singapore-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{sg_gate:{n:'n153h56-gate',x:1000,by:890,sw:70}}}};
/* ニューヨーク(タスク100): 背景は PM 制作の v1(1536×960・人なし)。ふたりは後ろ姿(ルル左・キング右)。到着=newyork-arrival-v1(JFKの入国審査ホール。ブース列 x336〜1442・y392〜660、床は y≥660。ブースの前の床に立つ)・
   街=newyork-street-v1(タイムズスクエア。中央は車道で黄色いタクシー。歩道は左 x<430 と右 x>1150(y≥700)なので、デリ=左の歩道・おみやげ屋と タクシー乗り場=右の歩道に立つ)・newyork-hotel-v1(窓が左・床は右の x>1090・y≥760。ふたりと係は右の床に並ぶ)・
   出発=newyork-departure-v1(中央に出発案内板 x632〜906・y412〜586。床は y≥680)。
   nycboard=出発案内板の行の中身は背景に描いていないので、別素材 newyork-board-hnl-strip.png(2コマ・246×108・(646,472)・1秒ごと。Los Angeles / Honolulu / San Francisco / Miami の4行、Honolulu の行が2コマ目で光る。時刻は「--:--」・ゲートは「-」)を重ねる(作り方 tour-src/art/prep_newyork100.py)。 */
ART.nycimm={bg:'newyork-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{n_cbp:{n:'n147h56-cbp',x:1100,by:890,sw:70}}}};
ART.nycbag={bg:'newyork-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{n_bagst:{n:'n147h56-bagst',x:1100,by:890,sw:70}}}};
ART.nyccust={bg:'newyork-arrival-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{n_cust:{n:'n147h114-cust',x:1040,by:890,sw:70}}}};
ART.nyccust2={bg:'nyc-airport-info.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:640,by:925},king:{n:'hall-king-back',x:780,by:925},npcS:{n_cust:{n:'n147h114-cust',x:1040,by:925,sw:70}}}};   /* 2026-12-22夜: 空港の寄り道「到着ホールの案内の場所」は、入国審査の絵ではなく案内所の絵 */
ART.nyctaxi={bg:'newyork-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1160,by:900},king:{n:'hall-king-back',x:1296,by:900},npcS:{n_taxi:{n:'n147h56-taxi',x:1440,by:900,sw:79}}}};
ART.nyccafe={bg:'newyork-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:70,by:900},king:{n:'hall-king-back',x:206,by:900},npcS:{n_deli:{n:'n147h56-deli',x:350,by:880,sw:79}}}};
ART.nycshop={bg:'newyork-street-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1160,by:900},king:{n:'hall-king-back',x:1296,by:900},npcS:{n_shop:{n:'n147h56-shop',x:1440,by:900,sw:79}}}};
ART.nychotel={bg:'newyork-hotel-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:1130,by:930},king:{n:'hall-king-back',x:1266,by:930},npcS:{n_front:{n:'n147h56-front',x:1420,by:930,sw:70}}}};
ART.nycboard={bg:'newyork-departure-v1.png',mode:'wide',strips:[{img:'newyork-board-hnl-strip.png',x:646,y:472,n:2,fw:246,fh:108,step:1}],dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{n_board:{n:'n147h114-board',x:1100,by:890,sw:70}}}};
ART.nycticket={bg:'newyork-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{n_ticket:{n:'n147h114-ticket',x:1300,by:800,sw:70}}}};
ART.nycgate={bg:'newyork-departure-v1.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:700,by:884},king:{n:'hall-king-back',x:836,by:884},npcS:{n_tsa:{n:'n147h56-tsa',x:1000,by:890,sw:70}}}};
/* タスク142: 歩いて入らない立ち絵の場面(dep)で、ふたりの頭が54pxのまま(hall-*)の場面は、ふたりを大きい後ろ姿(tk-、既存の絵)×1.3(頭140px)にし、話し相手も頭140pxの倍率にする。並びはキング+12・ルル=キング−160 */
Object.keys(ART).forEach(function(id){var c=ART[id],D=c&&c.dep;if(!D||!D.king||D.king.n!=='hall-king-back'||D.king.h||D.clerk||ART_NOBIG142[id])return;
 D.big2=1;var kx=D.king.x+12,by=D.king.by;D.king={n:TKG,x:kx,by:by,w:177,h:298,sh:100};D.lulu={n:TLU,x:kx-160,by:by,w:170,h:267,sh:84};artBigLay(D)});
/* タスク252(キング指摘 2026-12-16): 人物の大きさと背景の合わせ方を全場面で見直す。
   基準(1か所): ふたり(キング)の頭は ARTSZ252.std=140.5px(tk- の後ろ姿 177×298。頭の高さ=帽子の上端〜あご)。足もとは、その背景の床のライン(テスト test_size252 が測る、背景ごとに1本の値(同じ背景なら ±6px))。
   話し相手・背景の人・窓口の向こうの人は、キングの頭に対する比(タスク237の表)で決まるので、キングの頭を標準にそろえればそろう。
   原因: 窓口の係官つきの場面(clerk)と、tk- の大きさ指定なしの dep 場面は、タスク142・159の「頭140pxにそろえる」から漏れ、古い小さい大きさ(頭54・108・113・117px)のまま残っていた
        (同じ背景 athens-arrival で 54/113/140px の3種類・nairobi-baggage は 54px だが doha-baggage は 140px、など)。
   直し方: 下の ARTSZ252.exempt に理由つきで書いた場面以外は、すべて標準の大きさ・並び(キング+0・ルル=キング−160)にする。恒常テスト tests/test_size252.py が、全場面のキングの頭(標準±10%)と足もと(背景の床の線)を測る。 */
var ARTSZ252={std:140.5,band:.1,
 king:{n:TKG,w:177,h:298,sh:100},lulu:{n:TLU,w:170,h:267,sh:84},
 /* 標準にしない場面(理由つき。値は測った頭px。テストが値を固定して、黙って変わらないようにする) */
 exempt:{sage:[54,'賢者の広間: 広い広間を玉座の奥まで見渡す場面で、ふたりは遠くを歩いて入る小さい姿(タスク222のキング決定の賢者の広間)'],
  ticket:[108,'冒頭の窓口(チケット売り場): すでに作った冒頭3場面は作り直さない(キング 2026-11-11)'],
  immig:[70,'ナイロビの入国審査: 窓口の列を奥まで見渡す前向きの場面。奥の列と同じ遠近(要判断・報告書)'],
  cabinseat:[254.6,'機内の座席の近景(座った上半身。タスク063)'],
  eikai:[117.5,'ナイロビの英会話カフェ: 丸テーブルの手前の席に座る後ろ姿(座る場面)'],
  school:[164.4,'英語スクールの教室: 机が大きく見えないよう人物を大きく(タスク213 キング決定)'],
  nvpizza:[71,'トランプタワー1階の豆キング: キング指定(2026-12-18)。ふたりを小さく出して、カフェ席に座ってピザを食べる(席の高さで下を切る=座って見せる)']}};
(function(){var X=ARTSZ252;
 function isStd(K){return K&&K.w===X.king.w&&K.h===X.king.h}
 function conv(K0,L0,id){var kx=K0.x,lx=L0?L0.x:kx-160;if(K0.n==='hall-king-back'&&!K0.h)kx+=12;   /* 従来の big 変換(タスク142)と同じ: 小さい hall- の絵はキング+12 */
  if(!L0||kx-lx<160)lx=kx-160;else if(L0.n==='hall-lulu-back'&&!L0.h)lx=kx-160;
  var K={n:X.king.n,x:kx,by:K0.by,w:X.king.w,h:X.king.h,sh:X.king.sh},L={n:X.lulu.n,x:lx,by:L0?L0.by:K0.by,w:X.lulu.w,h:X.lulu.h,sh:X.lulu.sh};
  ['rx','bx','shF'].forEach(function(k){if(K0[k]!=null)K[k]=K0[k];if(L0&&L0[k]!=null)L[k]=L0[k]});
  var tk=K0.n===TKG,oldH=(tk?108:54)*(K0.h?K0.h/(tk?229:114):1);K.f252=Math.round(X.std/oldH*1000)/1000;return [K,L]}
 /* キングが標準になったぶん、同じ場面の人(背景の人・立つ人・座る人・手荷物の旅行者・係員)も同じ倍率で大きくする(キングとの比を変えない)。窓口の向こうの人(clerk)は窓口の高さで決まるので別(zs) */
 function scaleCast(c,f){if(!f||Math.abs(f-1)<.005)return;
  var D=c.dep,H=c.hall;
  var kby=(D&&D.king&&D.king.by)||(H&&H.king&&H.king.by)||884;
  function sz(q){if(q&&typeof q==='object'&&q.n&&!q.p&&q.by!=null&&!q.s252){q.s252=1;var z0=q.z||1,hp=artNHead(q.n),z1=z0*f;   /* s252: 場面どうしで共有している人(LOUNGEPPL など)を二重に拡大しない */
    if(hp&&q.by<kby-150&&hp*z1>118)z1=118/hp;   /* 窓口・カウンターの向こう(キングより150px超奥)の人は、頭を 118px までにする(タスク237の基準: 奥なのに大きい頭にしない) */
    q.z=Math.round(z1*1000)/1000;if(q.sw)q.sw=Math.round(q.sw)}}
  if(D){(D.people||[]).forEach(sz);for(var k in (D.npcS||{}))sz(D.npcS[k])}
  if(H){if(H.trav)sz(H.trav);if(H.staff&&H.staff.n)sz(H.staff);else if(H.staff&&H.staff.z)H.staff.z=Math.round(H.staff.z*f*1000)/1000}
  [c.trav,c.staff,c.wet].forEach(function(q){if(q&&q.n)sz(q)})}
 Object.keys(ART).forEach(function(id){var c=ART[id];if(!c||X.exempt[id]||/^sch_/.test(id))return;
  var D=c.dep;if(D&&D.king&&!isStd(D.king)&&(D.king.n===TKG||D.king.n==='hall-king-back')){var r=conv(D.king,D.lulu,id);D.king=r[0];D.lulu=r[1];D.big2=D.big2||1;D.std252=1;scaleCast(c,r[0].f252);if(!D.noLay252)artBigLay(D)}
  var H=c.hall;if(H&&H.king&&!H.sage&&!isStd(H.king)&&(H.king.n===TKG||H.king.n==='hall-king-back')&&id!=='nroom'){var r2=conv(H.king,H.lulu,id);H.king=r2[0];H.lulu=r2[1];H.std252=1;scaleCast(c,r2[0].f252)}})})();
/* 商人(タスク124): 6都市の街の背景(各都市のカフェ・屋台と同じ背景と、ルル・キングの位置)に、商人(t-merchant-front)を足した場面。ルルが右寄り(x>900)なら商人は左、そうでなければ右 */
var MRCH={nyc_ev_merchant:'nyccafe',bkk_ev_merchant:'bkkcafe',rom_ev_merchant:'romcafe',lon_ev_merchant:'loncafe',ath_ev_merchant:'athcafe',zur_ev_merchant:'zurcafe'};
(function(){Object.keys(MRCH).forEach(function(v){var bn=MRCH[v],b=ART[bn];if(!b||!b.dep)return;var d=b.dep,o={},od={};for(var k in b)o[k]=b[k];for(var k2 in d)od[k2]=d[k2];
 delete od.people;delete od.clerk;delete od.bubble;var lx=od.lulu?od.lulu.x:700,by=od.lulu?od.lulu.by:884;
 var kx=od.king?od.king.x:lx+136;od.npcS={merchant:{n:'t-merchant-front',x:v==='zur_ev_merchant'?200:(lx>900?420:(kx<500?Math.min(1420,kx+200):1120)),by:by,sw:90}};   /* タスク253: ふたりが左端(ニューヨーク)のとき商人が約700px先の右端にいた→キングの右どなり(歩道の上。車道とタクシーの手前)。チューリッヒは右が路面電車の線路の向こう(約560px)だった→ルルの左どなり(キオスクの前の歩道) */o.dep=od;ART['mr_'+v]=o;MRCH[v]='mr_'+v})})();
/* タスク253(キング指摘 2026-12-16「背景に対して人物の大きさで測れば？」): 人物の大きさの基準を「背景の物に対して」にする。
   測り方: 背景117枚それぞれで、キングと同じ奥行きにある基準物(ドア・カウンター・机・椅子・窓・看板・車など)を1〜2個決め、キングの身長に対する比を測る(表は docs/pm/deliverables/253-size-report-v1.md)。
   自然な比(頭が体の半分ほどの絵の人物。キングの身長に対して): ドア1.2〜1.9倍・サービスカウンター0.45〜0.80倍・テーブル/机0.30〜0.55倍・椅子の座面0.15〜0.35倍。奥にある物は (足もとy−地平線)/(キングの足もとy−地平線) で手前に直して比べる。
   ARTBG253[背景]={f:キングの頭(140.5px)に掛ける倍率, hz:地平線のy(奥行きのある背景だけ。無い背景は0=ほぼ平ら)}。f が無い背景は 140.5px のまま(絶対基準と背景の比が両立)。
   一度に変えるのは0.75〜1.3倍まで(測った比のばらつき±15%を見込み、場面どうしの大きさの差を広げすぎない)。ARTSZ252.exempt の場面(賢者の広間・冒頭の窓口・ナイロビの入国審査・機内の座席・英会話カフェ・スクール)は今までどおり。
   話し相手・背景の人はキングの頭に対する比(artFitZ)で決まるので、いっしょに大きさが変わる。キングより奥に立つ人は hz からの距離の比で小さくする(artFitZ)。 */
var ART253SC=null;
var ARTBG253={
 'athens-arrival-v2.png':{f:.85,w:'列の仕切りポールと入国審査ブースに対して大きい(ポール0.37倍・ブース台0.36倍)'},
 'athens-departure-v2.png':{f:.8,hz:470,w:'仕切りポールとチェックインカウンターに対して大きい(カウンター0.36倍)'},
 'athens-street-v2.png':{f:.8,hz:540,w:'カフェのテーブルとメニュー看板に対して大きい(テーブル0.21〜0.25倍)'},
 'bangkok-hotel-v2.png':{f:1.3,w:'サイドテーブル・たんす・ベッドに対して小さい'},
 'doha-cabin-v1.png':{f:1.3,hz:352,w:'座席の背もたれと通路に対して小さい(歩いて入る前向きの場面)'},
 'doha-taxi-v1.png':{f:.8,w:'2026-12-22夜 キング実機: 車道のタクシー(高さ約150px)と歩道のベンチに対して人が大きい(タクシー÷キング=0.50→0.63・ベンチ0.19→0.24)'},
 'haneda-checkin-qatar-v1.png':{f:.8,w:'2026-12-22夜 全都市の点検: チェックインカウンター(高さ約170px)に対して人が大きい(カウンター÷キング=0.57→0.71。同じ日の朝に直したナイロビのチェックインと同じ形)'},
 'haneda-turkish-checkin-v1.png':{f:.8,w:'2026-12-22夜 全都市の点検: チェックインカウンターに対して人が大きい(0.57→0.71)'},
 'rome-arrival-v2.png':{f:.8,w:'2026-12-22夜 全都市の点検: 手荷物のカート(高さ約130px)とベルトに対して人が大きい(カート÷キング=0.44→0.55)'},
 'doha-checkin-v1.png':{f:.8,hz:450,w:'仕切りポールとチェックインカウンターに対して大きい'},
 'doha-immigration-v1.png':{f:1,hz:635,w:'2026-12-22夜 キング実機(ドーハ到着の見直し): 手前のふたりと並ぶ人が、審査ブースと係官に対して大きい(同じ日の朝の点検でも「いちばん目立つ」)。1.15倍をやめて 1.0 に'},
 'doha-sim-v1.png':{f:1,w:'2026-12-22夜 キング実機: 売り場のカウンター(高さ約197px)に対してふたりが大きい。1.15倍をやめて 1.0 に(カウンター÷キング=0.57→0.66)'},
 'doha-souq-alley-v1.png':{f:1.3,hz:510,w:'わきの木の戸口とアーチに対して小さい'},
 'doha-train-v1.png':{f:1.15,hz:535,w:'待合のベンチの座面に対して少し小さい'},
 'frankfurt-hotel-v2.png':{f:1.2,w:'机と椅子に対して小さい'},
 'honolulu-hotel-v2.png':{f:1.2,w:'書き物机とサイドテーブルに対して小さい'},
 'honolulu-hotel-v3.png':{f:1.2,w:'2026-12-18 v3(ラグーン側の部屋)。ベランダの引き戸(高さ約550px)÷キング=1.54でドアの範囲1.2〜1.9に入る。v2と同じ倍率'},
 'honolulu-street-v1.png':{f:.75,hz:400,w:'手前の車とヤシの木に対して大きい'},
 'hotel-front.png':{f:1.15,w:'フロントのカウンターに対して少し小さい'},
 'london-street-v1.png':{f:.75,w:'パラソルのテーブルと3階建ての建物に対して大きい'},
 'nairobi-cafe-art-v1.png':{f:.85,w:'注文カウンターと手前の小さいテーブルに対して大きい'},
 'nairobi-cafe-java-v1.png':{f:.85,w:'注文カウンターと手前の小さいテーブルに対して大きい'},
 'nairobi-dutyfree-v1.png':{f:.85,w:'レジのカウンターと陳列棚に対して大きい'},
 'nairobi-checkin-v1.png':{f:.77,w:'2026-12-22 キング実機: 手前のお客・キング・ルルが、カウンターの係の人に対して大きすぎる。素材そのままの大きさ(tk- 136×229・t2- 252px)にもどす(タスク252で1.3倍にした分を打ち消す=1/1.3)'},
 'nairobi-security-v1.png':{f:.77,w:'2026-12-22 キング実機: 検査の機械とゲートに対して全員が大きい(ゲートの内のり約110pxにキングの幅177pxが入らない)。素材そのままの大きさにもどす(1/1.3)'},
 'nairobi-lounge-v2.png':{f:.77,w:'2026-12-22 キング実機: ソファ・椅子に対して立つ人も座る人も大きい。座る人が座面より上にずれて見える。素材そのままの大きさ(座る絵は椅子の足の底に足裏が合う作り)にもどす(1/1.3)'},
 'nairobi-pool-v2.png':{f:.85,w:'バーのカウンターとスツールに対して大きい'},
 'nairobi-safari-v1.png':{f:.75,hz:370,w:'シマウマ・サイに対して大きい'},
 'nairobi-taxi-v1.png':{f:.8,w:'手前のタクシーとガラス戸に対して大きい(歩いて入る前向きの場面)'},
 'newyork-departure-v1.png':{f:.75,w:'自動チェックイン機と仕切りポールに対して大きい'},
 'newyork-street-v1.png':{f:.75,w:'手前のタクシーに対して大きい'},
 'rome-departure-v2.png':{f:.75,w:'新聞スタンドとガラス戸に対して大きい'},
 'rome-street.png':{f:.75,hz:200,w:'2026-12-17 完成背景に差し替え。左右の店の戸口(高さ約245px)とトラットリアのテーブルに対して、頭140.5pxは大きい(戸口÷キング=1.1)'},
 'rome-mouth.png':{f:1.1,w:'2026-12-17 完成背景。青い木の扉(高さ約620px)に対して大きい(扉÷キング=2.1→1.9)'},
 'rome-underground.png':{f:.75,w:'2026-12-17 完成背景。奥のアーチの通路(高さ約240px)に対して大きい(通路÷キング=0.8→1.07。倍率の下限 0.75 まで)'},
 'rome-keyhole.png':{f:1.3,w:'2026-12-17 完成背景。鍵穴のある大扉(高さ800px超・鍵穴の円の直径約490px)に対して小さい(扉÷キング=2.7→2.07。倍率の上限 1.3 まで。巨大な門のため)'},
 'rome-market.png':{f:1.1,w:'2026-12-17 完成背景。屋台の売り台(高さ約205px・幅広)に対して少し小さい(売り台÷キング=0.69→0.63)'},
 'rome-trevi.png':{f:.75,w:'2026-12-17 完成背景。泉の縁(高さ約50px)に対して大きい(縁÷キング=0.17→0.22。倍率の下限 0.75 まで。壁龕の像は約150px)'},
 'rome-terrace.png':{f:.8,w:'2026-12-17 完成背景。テラスのテーブル(高さ約85px)と手すり(約120px)に対して大きい(テーブル÷キング=0.29→0.36)'},
 'rome-bar.png':{f:1.1,w:'2026-12-17 完成背景。バーのカウンター(高さ約240px)に対して小さい(カウンター÷キング=0.81→0.73)。倍率はカウンター越しの係員の頭(120px以下)がキングの0.75倍以上に収まる上限(1.12)に合わせた(タスク237)。スツール(約185px)は0.56で、基準の上限0.55をわずかに超える例外'},
 'zur-shop.png':{f:1.1,w:'2026-12-17 完成背景。時計の店のガラスのカウンター(高さ約255px)に対して小さい(カウンター÷キング=0.78。倍率はカウンター越しの係員の頭(118px)がキングの0.75倍以上に収まる上限 1.1)'},
 'zur-fondue.png':{f:1.25,w:'2026-12-17 完成背景。フォンデュのテーブル(高さ約196px)に対して小さい(テーブル÷キング=0.53。範囲 0.30〜0.55)'},
 'zur-breakfast.png':{f:1.25,w:'2026-12-17 完成背景。朝食の丸テーブル(高さ約190px)に対して小さい(テーブル÷キング=0.51)'},
/*LONLIS1218-BG*/
 'lon-tube.png':{f:1,w:'2026-12-18 完成背景。ホームのベンチ(座面〜背もたれ約130px)に対して 0.44倍(f=1.0。ホームは床のタイル y770〜960)'},
 'lon-fish-chips.png':{f:1.1,w:'2026-12-18 完成背景。店のカウンター(高さ約240px)に対して 0.75倍(範囲 0.45〜0.80。カウンター越しの係員の頭118pxがキングの0.75倍以上に収まる上限 1.1)'},
 'lon-pub.png':{f:1.1,w:'2026-12-18 完成背景。バーのカウンター(高さ約240px)に対して 0.75倍。スツール(約140px)は0.43倍。f の上限 1.1(係員の頭118px)'},
 'lon-kebab.png':{f:1.1,w:'2026-12-18 完成背景。ケバブ店のカウンター(高さ約240px)に対して 0.75倍。f の上限 1.1(係員の頭118px)'},
 'lon-borough-cheese.png':{f:1.1,w:'2026-12-18 完成背景。チーズ屋の売り台(高さ約250px)に対して 0.78倍(範囲 0.45〜0.80。f の上限 1.1)'},
 'lon-leadenhall.png':{f:1.2,w:'2026-12-18 完成背景。屋根つき市場の中央アーチ(高さ約620px)に対して 1.76倍(範囲 1.2〜1.9)'},
 'lon-hotel-breakfast.png':{f:1.25,w:'2026-12-18 完成背景。朝食の丸テーブル(高さ約180px)に対して 0.49倍(範囲 0.30〜0.55)'},
 'lon-hotel-lobby.png':{f:1.1,w:'2026-12-18 完成背景。フロントのカウンター(高さ約220px)に対して 0.68倍。f の上限 1.1(係員の頭118px)'},
 'lon-museum-entrance.png':{f:1.3,w:'2026-12-18 完成背景。博物館の柱(高さ約540px)に対して 1.42倍(範囲 1.2〜1.9。倍率の上限 1.3 まで)'},
 'lon-museum-gallery.png':{f:1.3,w:'2026-12-18 完成背景。展示ケース(高さ約360px)と台座つきの像(約450px)に対して小さい(ケース÷キング=0.95。倍率の上限 1.3 まで。巨大な展示物のため)'},
 'lon-big-ben.png':{f:0.8,w:'2026-12-18 完成背景。川ぞいの街灯(高さ約260px)に対して 1.1倍(f=0.8。街灯は人の約1.1〜1.5倍)'},
 'lon-park.png':{f:1.2,w:'2026-12-18 完成背景。公園のベンチ(高さ約120px)に対して 0.34倍(範囲 0.15〜0.35。リスは別素材=背景に描き込まれていない)'},
 'lon-tower.png':{f:0.85,w:'2026-12-18 完成背景。城門のアーチ(高さ約240px・奥)と街灯に対して大きい(0.96倍。ほかの通りと同じ 0.85。カラスは別素材=背景に描き込まれていない)'},
 'lon-tower-bridge.png':{f:0.85,w:'2026-12-18 完成背景。橋の欄干と塔(奥)に対して大きい(ほかの通りと同じ 0.85)'},
 'lon-taxi.png':{f:1.3,w:'2026-12-18 完成背景。タクシーの座席(高さ約390px)に対して小さい(座席÷キング=1.0。倍率の上限 1.3 まで。車内の絵)'},
 'lon-afternoon-tea.png':{f:1.3,w:'2026-12-18 完成背景。ティールームの丸テーブル(高さ約300px)と椅子(約340px)に対して小さい(テーブル÷キング=0.79。倍率の上限 1.3 まで)'},
 'lon-bus.png':{f:1.3,w:'2026-12-18 完成背景。バスの座席(高さ約310px)に対して小さい(座席÷キング=0.82。倍率の上限 1.3 まで。バスの車内の絵)'},
 'lis-metro.png':{f:1,w:'2026-12-18 完成背景。改札機(高さ約170px)に対して 0.58倍(範囲 0.45〜0.80)'},
 'lis-nata.png':{f:1,w:'2026-12-18 完成背景。菓子店のカウンター(高さ約216px)に対して 0.74倍。カウンター越しの係員の頭118pxがキングの頭の0.77倍'},
 'lis-sardines.png':{f:1.1,w:'2026-12-18 完成背景。魚料理の店のカウンター(高さ約265px)に対して 0.82倍(範囲 0.45〜0.80 をわずかに超える例外。f の上限 1.1)'},
 'lis-market.png':{f:1,w:'2026-12-18 完成背景。市場の売り台(高さ約140px)に対して 0.48倍'},
 'lis-tinned-fish.png':{f:1.1,w:'2026-12-18 完成背景。缶詰の店の売り台(高さ約170px)に対して 0.53倍'},
 'lis-hotel-breakfast.png':{f:1.1,w:'2026-12-18 完成背景。朝食の長いテーブル(高さ約220px)に対して 0.68倍。f の上限 1.1(係員の頭118px)'},
 'lis-hotel-lobby.png':{f:1.1,w:'2026-12-18 完成背景。フロントのカウンター(高さ約210px)に対して 0.65倍'},
 'lis-tram-stop.png':{f:0.75,w:'2026-12-18 完成背景。路面電車(高さ約290px)に対して 1.3倍(範囲 1.2〜1.9。倍率の下限 0.75 まで)'},
 'lis-tram-inside.png':{f:1.3,w:'2026-12-18 完成背景。車内の長椅子(高さ約180px)に対して 0.47倍(範囲 0.15〜0.35 を超える例外。倍率の上限 1.3 まで)'},
 'lis-view.png':{f:1,w:'2026-12-18 完成背景。展望台の手すり壁(高さ約160px)に対して 0.55倍'},
 'lis-castle.png':{f:0.75,w:'2026-12-18 完成背景。城の木の扉(高さ約240px)に対して 1.09倍(倍率の下限 0.75 まで。クジャクは別素材=背景に描き込まれていない)'},
 'lis-fado-museum.png':{f:1,w:'2026-12-18 完成背景。展示ケース(高さ約196px)に対して 0.67倍'},
 'lis-fado-house.png':{f:1,w:'2026-12-18 完成背景。ファドの店のテーブル(高さ約120px)に対して 0.41倍'},
 'lis-belem-nata.png':{f:1.1,w:'2026-12-18 完成背景。菓子店のカウンター(高さ約225px)に対して 0.70倍。f の上限 1.1(係員の頭118px)'},
 'lis-belem-tower.png':{f:0.75,w:'2026-12-18 完成背景。塔の入口(高さ約150px・奥)に対して大きい(倍率の下限 0.75 まで。岸の石畳の幅が狭い=足もと y840)'},
 'lis-river-bridge.png':{f:0.75,w:'2026-12-18 完成背景。「LISBOA」の看板(高さ約140px)に対して 0.64倍(倍率の下限 0.75 まで。床は絵の下のふち y900〜960 だけ)'},
 'lis-ferry.png':{f:0.75,w:'2026-12-18 完成背景。船着き場の建物の入口(高さ約190px)と船に対して大きい(倍率の下限 0.75 まで)'},
 'lis-hill.png':{f:0.75,w:'2026-12-18 完成背景。坂道の街灯(高さ約400px)に対して 1.8倍(倍率の下限 0.75 まで)'},
 'lis-airport-info.png':{f:1.1,w:'2026-12-18 完成背景。観光案内所のカウンター(高さ約230px)に対して 0.71倍。f の上限 1.1(係員の頭118px)'},
 'lis-airport-taxfree.png':{f:1.2,w:'2026-12-18 完成背景。免税の棚の壁(高さ約660px)に対して 1.88倍(範囲 1.2〜1.9)'},
/*LONLIS1218-BG-END*/
/*NYC1218-BG*/
 'nyc-taxi.png':{f:0.95,w:'2026-12-18 完成背景。前席の背もたれ(高さ約300px)に対して 1.0倍(車内の絵。運転手は座席の向こうに頭と肩だけ=係員と同じ。係員の頭118pxがキングの0.85倍以上に収まる上限 0.98 の内側の 0.95)'},
 'nyc-bagel.png':{f:1,w:'2026-12-18 完成背景。ベーグル店のカウンター(高さ約155px)に対して 0.53倍(床は下の約60pxだけ)'},
 'nyc-hotel-front.png':{f:1.1,w:'2026-12-18 完成背景。フロントのカウンター(高さ約220px)に対して 0.68倍。ベルスタッフはカウンターの前の床に立つ'},
 'nyc-hotel-breakfast.png':{f:1,w:'2026-12-18 完成背景。朝食の丸テーブル(高さ約130px)に対して 0.44倍(範囲 0.30〜0.55)'},
 'nyc-hotel-lobby.png':{f:1.1,w:'2026-12-18 完成背景。ロビーのフロント(高さ約200px)に対して 0.62倍。f の上限 1.1(係員の頭118px)'},
 'nyc-theatre.png':{f:0.85,w:'2026-12-18 完成背景。劇場の入口の扉(高さ約310px)に対して 1.24倍(範囲 1.2〜1.9。倍率の下限 0.75 まで)'},
 'nyc-boxoffice.png':{f:1,w:'2026-12-18 完成背景。チケット窓口の台(高さ約130px)に対して 0.44倍(床は下の約50pxだけ)'},
 'nyc-gospel.png':{f:1,w:'2026-12-18 完成背景。長椅子(高さ約130px)に対して 0.44倍・説教台(約170px)に対して 0.58倍(床は下の約60pxだけ)'},
 'nyc-library-lions.png':{f:1,w:'2026-12-18 完成背景。ライオン像の台座(高さ約200px)に対して 0.68倍(階段の下の床に立つ)'},
 'nyc-library-pooh.png':{f:1.1,w:'2026-12-18 完成背景。展示ケース(高さ約560px)に対して 1.7倍(範囲 1.2〜1.9。床は下の約80pxだけ)'},
 'nyc-ferry.png':{f:1,w:'2026-12-18 完成背景。甲板の手すり(高さ約150px)に対して 0.51倍(床は下の約70pxだけ)'},
 'nyc-liberty-island.png':{f:1,w:'2026-12-18 完成背景。島の柵(高さ約80px)に対して 0.27倍(ひくい柵・女神の台座は巨大)'},
 'nyc-brooklyn-bridge.png':{f:1,w:'2026-12-18 完成背景。橋の欄干(高さ約155px)に対して 0.53倍'},
 'nyc-night-skyline.png':{f:1,w:'2026-12-18 完成背景。街灯(高さ約340px)に対して 1.16倍(範囲 1.1〜1.5)'},
 'nyc-central-park.png':{f:1,w:'2026-12-18 完成背景。手前の道と芝生に基準になる物が無い。木・池は遠景。ほかの屋外の通りと同じ 1.0'},
 'nyc-whisper.png':{f:1,w:'2026-12-18 完成背景。回廊の側の入口アーチ(高さ約350px)に対して 1.2倍(範囲 1.2〜1.9)'},
 'nyc-airport-info.png':{f:1,w:'2026-12-18 完成背景。案内所のカウンター(高さ約180px)に対して 0.61倍'},
 'nyc-airport-gate.png':{f:1,w:'2026-12-18 完成背景。待合の椅子の座面(高さ約100px)に対して 0.34倍(範囲 0.15〜0.35)'},
 'nyc-skate-rink.png':{f:1,w:'2026-12-18 完成背景。氷の上は基準になる物が無い。リンクの壁(高さ約50px)。スケートの寄り道は skate.js(豆キング)で遊ぶ。この ART は絵と人物の登録のため(場面の入口ではない)'},
 'nyc-liberty-pier.png':{f:1,w:'2026-12-18 完成背景。船着き場の手すり(高さ約150px)に対して 0.51倍。自由の女神の▶選択画面(ハブ nyliberty。2026-12-21 キング「差しかえる」)の背景。人物は無し'},
 'nyc-pizza.png':{w:'2026-12-18 完成背景。トランプタワー1階の豆キングの場面(ARTSZ252.exempt)。テーブル(高さ約80px)に対して、立つと約1.9倍の小さい姿'},
/*NYC1218-BG-END*/
/*SYD1219-BG*/
 'syd-coffee-shop.png':{f:1,w:'2026-12-19 完成背景。コーヒーのカウンター(高さ約180px)に対して 0.61倍。床の帯は y800〜960'},
 'syd-pie-shop.png':{f:1,w:'2026-12-19 完成背景。ミートパイの大きなショーケースは近景で基準にならない。床の帯 y800〜960 に立つ(ほかの屋内の店と同じ 1.0倍)'},
 'syd-hat-shop.png':{f:1,w:'2026-12-19 完成背景。帽子の壁は近景で基準にならない。床の板の帯 y760〜960 に立つ(ほかの屋内の店と同じ 1.0倍)'},
 'syd-post-office.png':{f:1.1,w:'2026-12-19 完成背景。郵便局のカウンター(高さ約220px)に対して 0.68倍。f の上限 1.1(係員の頭118px)'},
 'syd-hotel-breakfast.png':{f:1,w:'2026-12-19 完成背景。朝食の丸テーブル(天板から床まで約130px)に対して 0.44倍(範囲 0.30〜0.55)。出窓のベンチに背を向けて立つ'},
 'syd-hotel-lobby.png':{f:1,w:'2026-12-19 完成背景。ロビーのフロント(高さ約175px)に対して 0.60倍'},
 'syd-arrival-lounge.png':{f:0.75,w:'2026-12-19 完成背景。シャワー室の入口(高さ約265px)に対して 1.2倍(範囲 1.2〜1.9)・ソファ(約100px)に対して 0.45倍'},
 'syd-circular-quay-wharf.png':{f:1.1,w:'2026-12-19 完成背景。改札(Opal)の機械(高さ約230px)に対して 0.71倍(範囲 0.45〜0.80)。床の木の帯は y810〜960'},
 'syd-opera-steps.png':{f:1,w:'2026-12-19 完成背景。階段の全体(高さ約230px)に対して 0.78倍。階段の前の広場の床(y800〜960)に立つ'},
 'syd-mrs-macquarie-chair.png':{f:1,w:'2026-12-19 完成背景。岩の椅子(高さ約265px)に対して 0.90倍。椅子の左の岩の平らな面に立ち、椅子には重ならない'},
 'syd-manly-ferry-deck.png':{f:0.9,w:'2026-12-19 完成背景。甲板のベンチの背(高さ約120px)に対して 0.45倍。ベンチの手前左の甲板の床に立つ'},
 'syd-opera-night.png':{f:1,w:'2026-12-19 完成背景。手前は石だたみの遊歩道(2026-12-29 に作り直し)。ほかの屋外の通りと同じ 1.0倍で、足裏は石だたみの上'},
 'syd-harbour-bridge-walkway.png':{f:0.8,w:'2026-12-19 完成背景。歩道の手すり(高さ約105px)に対して 0.45倍。歩道の灰色の帯は y810〜960'},
 'syd-rocks-market.png':{f:1,w:'2026-12-19 完成背景。手前の屋台のテーブル(高さ約90px)に対して 0.31倍(範囲 0.30〜0.55)。石畳の通りに立つ'},
 'syd-observatory-hill-night.png':{f:1,w:'2026-12-19 完成背景。天文台の入口の窓(高さ約100px)に対して 0.34倍。芝生の広場に立つ(丘の小道は y820〜845)'},
 'syd-coastwalk-cliff.png':{f:1,w:'2026-12-19 完成背景。遊歩道の床の帯(y800〜960)に基準になる物が無い。崖は遠景。ほかの屋外の道と同じ 1.0倍'},
 'syd-bondi-flags-close.png':{f:1,w:'2026-12-19 完成背景。アップ版(通常サイズ)。見張り台(高さ約230px)に対して 0.78倍。砂浜の平らな面(y700〜960)に立つ'},
 'syd-bondi-evening-close.png':{f:1,w:'2026-12-19 完成背景。アップ版(通常サイズ)。テント(高さ約350px)に対して 1.19倍(範囲 1.2〜1.9)。芝生(y640〜960)に立ち、ベンチ・テントには重ならない'},
 'syd-trs-counter.png':{f:0.85,w:'2026-12-19 完成背景。払い戻しの機械(高さ約300px)に対して 1.2倍(範囲 1.2〜1.9)・カウンター(約105px)に対して 0.42倍。床はカーペット(y760〜960)'},
 'syd-bondi-flags.png':{w:'2026-12-19 完成背景。ボンダイの広い版=豆ちび(豆キング・豆ルルが横から歩いて登場。基準になる家具が無い風景)'},
 'syd-bondi-evening.png':{w:'2026-12-19 完成背景。ボンダイの広い版=豆ちび(豆キング・豆ルルが横から歩いて登場。基準になる家具が無い風景)'},
/*SYD1219-BG-END*/
/*SIN1220-BG*/
 'sin-scarlet-atrium.png':{f:1,w:'2026-12-20 完成背景。黒い大理石のフロント(高さ約136px)に対して 0.46倍。赤いじゅうたん(y668〜795)の手前の木の床に立つ'},
 'sin-scarlet-room-balcony.png':{f:1.3,w:'2026-12-20 完成背景。バルコニーのドア(高さ約734px)に対して 1.93倍(範囲 1.2〜1.9 の上限)・ベッド脇の台(約177px)に対して 0.46倍。部屋に係の人はいない'},
 'sin-scarlet-room-bath.png':{f:1.2,w:'2026-12-20 完成背景。洗面台(高さ約225px)に対して 0.64倍・浴そう(約247px)の手前の床に立つ。部屋に係の人はいない'},
 'sin-scarlet-room-quiet.png':{f:1.2,w:'2026-12-20 完成背景。ベッド(マットレスの上まで約195px)に対して 0.55倍。ベッドの右のカーペットに立ち、ベッドには重ならない。部屋に係の人はいない(冷蔵庫の場面もGOのあとはこの部屋)'},
 'sin-hawker-laksa.png':{f:1,w:'2026-12-20 完成背景。屋台のカウンター(高さ約210px)に対して 0.72倍。床のタイルの帯は y895〜960'},
 'sin-hawker-kopi.png':{f:1,w:'2026-12-20 完成背景。コーヒーの店のカウンター(高さ約157px)に対して 0.54倍。床は y840〜960'},
 'sin-hawker-tables.png':{f:1,w:'2026-12-20 完成背景。屋台の前の通路(床 y795〜)。丸テーブルの天板(高さ約100px)に対して 0.34倍。ふたりはいちばん手前の床に立つ'},
 'sin-merlion-day.png':{f:1,w:'2026-12-20 完成背景。昼のマーライオン公園。手前の遊歩道(y780〜900)に基準になる家具が無い。ほかの屋外の通りと同じ 1.0倍'},
 'sin-supertree-day.png':{f:1,w:'2026-12-20 完成背景。昼のスーパーツリー。手前の砂の小道(y825〜920)に立つ。木は遠景。ほかの屋外の道と同じ 1.0倍'},
 'sin-supertree-night.png':{f:1,w:'2026-12-20 完成背景。夜のスーパーツリー。手前の芝生(y862〜)に立つ。ほかの屋外と同じ 1.0倍'},
 'sin-mist-dome.png':{f:1,w:'2026-12-20 完成背景。霧のドーム。床の帯が狭い(y900〜960)。滝は遠景。ほかの屋内の広場と同じ 1.0倍'},
 'sin-ropeway-station.png':{f:1,w:'2026-12-20 完成背景。乗り場の柵(高さ約120px)に対して 0.41倍・ゴンドラ(約330px)に対して 1.13倍。床は y870〜960'},
 'sin-gondola-interior.png':{f:0.9,w:'2026-12-20 完成背景。ゴンドラの中。窓の下のいす(色つきの段)の手前の床(y900〜960)。いす(段の高さ約165px)に対して 0.63倍'},
 'sin-sentosa-beach.png':{f:1,w:'2026-12-20 完成背景。セントーサの浜。砂浜(y840〜)に立つ。岩・やしは遠景。ほかの屋外と同じ 1.0倍'},
 'sin-mrt-interior.png':{f:1.1,w:'2026-12-20 完成背景。MRTの車内。いすの座面(床から約112px)に対して 0.35倍(範囲 0.15〜0.35 の上限)。床は y795〜'},
 'sin-katong.png':{f:1,w:'2026-12-20 完成背景。カトンの家の通り。歩道(y855〜900)に立つ。ごみ箱(高さ約105px)・門(約180px)に対して 0.36倍・0.61倍'},
 'sin-butterfly-garden.png':{f:1,w:'2026-12-20 完成背景。空港の蝶の庭。木の床(y795〜)に立つ。草花は奥。ほかの屋内と同じ 1.0倍'},
 'sin-jewel-bg-dark.png':{f:1,w:'2026-12-20 完成背景。ジュエルの滝。床(y805〜)に立つ。滝の池のふち(x415〜1120・y700〜830)には重ならない。滝は別素材で色が変わる(ovl vortex)'},
 'sin-airport-counter.png':{f:1.1,w:'2026-12-20 完成背景。旅行カウンター(高さ約225px)に対して 0.70倍。床は y810〜960'},
/*SIN1220-BG-END*/
/*BKKPTY1221-BG*/
 'bkk-airport-ocean.png':{f:1,w:'2026-12-21 完成背景。出発ロビーの乳海攪拌の像。床(y830〜960)に立つ。像は台ごと大きい(高さ約760px)。ほかの屋内の広場と同じ 1.0倍'},
 'bkk-airport-yaksha.png':{f:1,w:'2026-12-21 完成背景。出発ロビーの鬼の像(台まで約770px=キングの約2.6倍の巨像)。床(y800〜960)に立つ。像(x235〜685)には重ならない'},
 'bkk-bus-change.png':{f:1.15,w:'2026-12-21 完成背景。荷台にベンチの小さなトラック(高さ約590px)に対して 1.75倍(車の高さ÷キング)。道(y780〜960)に立つ'},
 'bkk-bus-counter.png':{f:1,w:'2026-12-21 完成背景。窓口の台(床 y760 から台の上 y612=約150px)に対して 0.51倍。日本語の札の窓口(右はし)に係'},
 'bkk-car-traffic.png':{f:0.8,w:'2026-12-21 完成背景。渋滞の道。車(高さ約130px)は道の向こう側で、歩道(y790〜960)の手前に立つ。車÷キング=0.55(奥の車なので小さめ)'},
 'bkk-chom-arun.png':{f:1,w:'2026-12-21 完成背景。川ぞいのテラス(床 y800〜960)。テーブル(高さ約90px)に対して 0.31倍。ワット・アルン(x784〜1104・y200〜560)には重ならない'},
 'bkk-ganesha.png':{f:1,w:'2026-12-21 完成背景。ピンクのガネーシャ。床(y810〜960)の中央の空き(x520〜1020)に立つ。手前のネズミ像(赤 x220〜450・ピンク x1040〜1300・クリーム x1400〜)は隠さない'},
 'bkk-marble-temple.png':{f:0.8,w:'2026-12-21 完成背景。大理石寺院。とびら(高さ約280px)に対して 1.2倍(範囲 1.2〜1.9 の下限)。石だたみ(y830〜960)に立つ'},
 'bkk-massage-night.png':{f:1.1,w:'2026-12-21 完成背景。夜のマッサージ店。マット(長さ約500px)に対して 0.64倍(キングの身長÷マット)。床の手前に立つ'},
 'bkk-massage-school.png':{f:1,w:'2026-12-21 完成背景。ワット・ポーのマッサージ学校。柱のあいだの床(y760〜960)に立つ。マットの列は奥'},
 'bkk-palace-gate.png':{f:1,w:'2026-12-21 完成背景。王宮の門(門の口 高さ約440px)に対して 1.5倍。石だたみ(y800〜960)に立つ。門の鬼の像(x940〜)には重ならない'},
 'bkk-river-night.png':{f:0.85,w:'2026-12-21 完成背景。夜の川べり。手すり(高さ約80px)に対して 0.32倍。向こう岸のワット・アルン(x700〜1120)には重ならない'},
 'bkk-stall.png':{f:1,w:'2026-12-21 完成背景。屋台(トムヤム)。売り台の向こうに店員。ふたりは左はし(なべ x330〜1300 には重ならない)'},
 'bkk-wat-arun-base.png':{f:1,w:'2026-12-21 完成背景。ワット・アルンの塔の下。石だたみ(y830〜960)に立つ。階段(1段 約30px)は奥へ続く'},
 'bkk-wat-pho.png':{f:1,w:'2026-12-21 完成背景。ワット・ポーの寝そべる仏像。床(y820〜960)に立つ。仏像の顔(x280〜600)には重ならない'},
 'pty-beach-sunset.png':{f:0.9,w:'2026-12-21 完成背景。パタヤの浜ぞいの道(夕方)。車道の手前側(y800〜)に立つ。ヤシ(高さ約300px)に対して 1.1倍(ヤシ÷キング)'},
 'pty-elephant-river.png':{f:1,w:'2026-12-21 完成背景。象の背の座席(柱 x741〜931・座面の上 y228)に通常の大きさ 1.0倍で座る。象は重ね絵(幅877px=キングの約3倍の体長)'},
 'pty-exchange.png':{f:1,w:'2026-12-21 完成背景。両替所。台(高さ約200px)に対して 0.68倍。レートの板(x514〜1024)には重ならない'},
 'pty-grab-car.png':{f:1,w:'2026-12-21 完成背景。後部ベンチ座面(y約800〜960)の右中央の空きに座る。通常の大きさ 1.0倍。取っ手(x1070〜1170)とベルトのバックル(x1090〜1180)には重ならない'},
 'pty-hotel-lobby.png':{f:1.1,w:'2026-12-21 完成背景。パタヤのホテルのフロント。カウンター(高さ約250px)に対して 0.78倍(範囲 0.45〜0.80)'},
 'pty-hotel-pool.png':{f:0.8,w:'2026-12-21 完成背景。ホテルのプール。プールサイド(y590〜665)に立つ。パラソル(高さ約340px)に対して 1.45倍(パラソル÷キング)'},
 'pty-hotel-room.png':{f:1.15,w:'2026-12-21 完成背景。キッチン付きの客室。冷蔵庫(高さ約430px)に対して 1.28倍・とびら(約570px)に対して 1.69倍・調理台(約220px)に対して 0.65倍。客室に係の人はいない(声と字幕だけ)'},
 'pty-kolan-beach.png':{f:1,w:'2026-12-21 完成背景。ラン島の浜。砂浜(y690〜960)に立つ。ほかの屋外と同じ 1.0倍'},
 'pty-riverside-cafe.png':{f:1.2,w:'2026-12-21 完成背景。川べりのカフェ。ビーズクッション(高さ約300px)に対して 0.85倍。クッション(x404〜744・x954〜1264)には重ならない'},
 'pty-sanctuary.png':{f:0.9,w:'2026-12-21 完成背景。木の寺院(サンクチュアリー・オブ・トゥルース)。砂(y720〜960)に立つ。寺院は遠景'},
 'pty-tiger-park.png':{f:1,w:'2026-12-21 完成背景。トラの公園。木の台(高さ約340px)の手前の石の道に立つ。トラの顔と前足(y200〜660)には重ならない'},
/*BKKPTY1221-BG-END*/
 'zur-lobby.png':{f:1.1,w:'2026-12-17 完成背景。フロントのカウンター(高さ約275px)に対して小さい(カウンター÷キング=0.84。範囲 0.45〜0.80 をわずかに超える例外。倍率は係員の頭の上限 1.1)'},
 'zur-lindenhof.png':{f:0.8,w:'2026-12-17 完成背景。丘の石の手すり壁(高さ約110px)に対して大きい(壁÷キング=0.47)'},
 'zur-grossmunster.png':{f:0.85,w:'2026-12-17 完成背景。広場の街灯・木に対して大きい(ほかの通りと同じ 0.85。チューリッヒの通りの倍率)'},
 'zur-fraumunster.png':{f:0.8,w:'2026-12-17 完成背景。礼拝堂の長椅子(高さ約110px)に対して大きい(長椅子÷キング=0.46)'},
 'zur-alley.png':{f:0.75,w:'2026-12-17 完成背景。路地の家の戸口(高さ約130px)と噴水に対して大きい(戸口÷キング=0.58。倍率の下限 0.75 まで。戸口は奥にあって小さい)'},
 'zur-pier.png':{f:0.8,w:'2026-12-17 完成背景。船着き場のベンチ(高さ約110px)に対して大きい(ベンチ÷キング=0.47)'},
 'zur-lake-cafe.png':{f:0.75,w:'2026-12-17 完成背景。湖畔のテラスのテーブル(高さ約90px)に対して大きい(テーブル÷キング=0.40。倍率の下限 0.75 まで)'},
 'zur-market.png':{f:0.75,w:'2026-12-17 完成背景。チーズの屋台の売り台(高さ約107px)に対して大きい(売り台÷キング=0.48。倍率の下限 0.75 まで)'},
 'zur-corridor.png':{f:1.1,w:'2026-12-17 完成背景。ホテルの廊下のドア(高さ約585px)に対して小さい(ドア÷キング=1.78。範囲 1.2〜1.9)'},
 'fra-tavern.png':{f:1.2,w:'2026-12-17 完成背景。酒場の長いテーブルとベンチ(高さ約160px)に対して小さい(テーブル÷キング=0.45)'},
 'fra-romer.png':{f:0.8,w:'2026-12-17 完成背景。広場の屋台の売り台(高さ約140px)と家の戸口に対して大きい(売り台÷キング=0.59)'},
 'fra-tram-stop.png':{f:0.75,w:'2026-12-17 完成背景。停留所のベンチ(高さ約80px)に対して大きい(ベンチ÷キング=0.36。倍率の下限 0.75 まで。ホームのせまい床(y約725〜790)に足もとを置く)'},
 'fra-tram.png':{f:1.2,w:'2026-12-17 完成背景。トラムの座席(高さ約190px)に対して小さい(座席÷キング=0.53)'},
 'fra-market.png':{f:0.85,w:'2026-12-17 完成背景。市場の売り台(高さ約160px)に対して大きい(売り台÷キング=0.63)'},
 'fra-iron-bridge.png':{f:1.2,w:'2026-12-17 完成背景。橋の手すり(高さ約200px)に対して小さい(手すり÷キング=0.56)'},
 'fra-observation-ticket.png':{f:0.85,w:'2026-12-17 完成背景。切符売り場のカウンター(高さ約160px)とエレベーター(高さ約470px)に対して大きい(カウンター÷キング=0.64・エレベーター÷キング=1.85)'},
 'fra-observation-deck.png':{f:0.85,w:'2026-12-17 完成背景。展望デッキの手すり(高さ約140px)に対して大きい(手すり÷キング=0.56)'},
 'fra-night-window.png':{f:1.2,w:'2026-12-17 完成背景。ベッドとサイドテーブル(高さ約110px)に対して小さい(frankfurt-hotel-v2 と同じ 1.2)'},
 'fra-breakfast.png':{f:1.25,w:'2026-12-17 完成背景。朝食の丸テーブル(高さ約200px)に対して小さい(テーブル÷キング=0.54)'},
 'athens-acropolis-entrance.png':{f:.8,w:'入口の大扉の開口(高さ約315px)に対して大きい(扉÷キング=1.06→1.3)'},
 'athens-anafiotika.png':{f:.75,w:'白い家の青い戸口(高さ約165px)と鉢植えに対して大きい(戸口÷キング=0.55。倍率の下限 0.75 まで)'},
 'athens-lycabettus-sunset.png':{f:.85,w:'丘の見晴らしの手すり壁(高さ約110px)に対して大きい(壁÷キング=0.37→0.43)'},
 'athens-market.png':{f:1.1,w:'市場の売り台(高さ約240px・幅広)に対して少し小さい(売り台÷キング=0.80→0.73)'},
 'athens-hotel-roof.png':{f:.75,w:'屋上のテーブルと椅子(高さ約95px)に対して大きい(椅子の背÷キング=0.32→0.43。倍率の下限 0.75 まで)'},
 'rovaniemi-ahkio-v2.png':{f:1.3,w:'バーのカウンターとスツールに対して小さい'},
 'rovaniemi-airport-counter-bit.png':{f:1.3,w:'チェックインカウンターと記入台に対して小さい'},
 'rovaniemi-santa-office-v4.png':{f:1.3,w:'暖炉の棚とサンタの椅子に対して小さい'},
 'rovaniemi-village-square-v1.png':{f:.75,hz:395,w:'大きい家の戸口と郵便箱に対して大きい'},
 'singapore-arrival-v1.png':{f:.75,w:'仕切りポールと入国カウンターに対して大きい'},
 'singapore-hotel-v2.png':{f:1.25,w:'サイドテーブルとベッドに対して小さい'},
 'singapore-street-v1.png':{f:.75,hz:500,w:'桟橋の手すりと係船柱に対して大きい'},
 'sydney-hotel-v2.png':{f:1.25,w:'ベッドとひじかけ椅子に対して小さい'},
 'sydney-street-v1.png':{f:.75,hz:420,w:'カフェのテーブルに対して大きい'},
 'zurich-departure-v1.png':{f:.8,w:'列車の前面と後ろの窓に対して大きい'},
 'zurich-hotel-v2.png':{f:1.2,w:'サイドテーブルとベッドに対して小さい'},
 'zurich-street-v1.png':{f:.85,hz:396,w:'カフェのテーブルと売店に対して大きい'},
 /* 大きさはそのまま(140.5px)・奥行きだけ(地平線) */
 'doha-baggage-v1.png':{f:.8,hz:460,w:'2026-12-22夜 キング実機: 手荷物のカート(高さ約140px)と回転台に対して人が大きい(カート÷キング=0.47→0.59)'},'doha-corniche-v1.png':{hz:370},'doha-lampbear-v1.png':{hz:600},'doha-lounge-v1.png':{hz:570},'doha-restaurant-v1.png':{hz:600},
 'frankfurt-arrival-v1.png':{hz:610},'frankfurt-street-v1.png':{hz:660},'haneda-departure-gate-v2-ow.png':{hz:300},'haneda-departure-gate-v2-star.png':{hz:300},'haneda-exit-immigration-v2.png':{hz:615},
 'lisbon-arrival-v1.png':{hz:490},'lisbon-departure-v1.png':{hz:490},'lisbon-street-v1.png':{hz:580},'nairobi-market-v1.png':{hz:240},'newyork-arrival-v1.png':{hz:400},
 'singapore-departure-v1.png':{hz:500},'singapore-karaoke-room-v1.png':{hz:440},'zurich-arrival-v1.png':{hz:600},'sage-hall-bg-v2.png':{hz:300}};
/* 立ち位置の直し(タスク253。家具・看板の上に立つ・床から浮く・画面の端で切れる・ふたりに重なる配置)。見た場面と理由は報告書の一覧 */
var ARTPOS253={
 athcafe:function(c){var D=c.dep;D.npcS.a_waiter.x=470;D.npcS.a_waiter.by=884;if(D.npcS.a_bill){D.npcS.a_bill.x=470;D.npcS.a_bill.by=884}   /* 2026-12-22夜: 会計の店員(a_bill)も、看板の上(足もと775・パラソルのかげ)ではなく店員(a_waiter)と同じタベルナの前の道へ */D.lulu.x=760;D.king.x=890},   /* 店員がメニュー看板の上(足もと775)に立って見えた→タベルナの前の道(足もと884)。ふたりは右へ寄せて店員の方を向く */
 lonhotel:function(c){var D=c.dep;D.lulu.x=1090;D.king.x=1230;D.npcS.l_front.x=1440},   /* ルルがベッドの端に乗って見えた→ベッドの右の床。2026-12-18 フロントの人の絵が新しく大きくなったので、ふたりを少し左(1160/1290→1090/1230。ベッドは画面の左はし(x〜400)で、まだ十分右)へ寄せて、フロントの人との間を210pxにした */
 sydcafe:function(c){var D=c.dep;D.npcS.s_barista.x=300;D.npcS.s_barista.by=884},   /* 店員が CAFE の帯の上(足もと790)に立って見えた→ふたりと同じ歩道 */
 rsouv:function(c){var v=c.dep.npcS.rvn_keeper;v.x=1010;v.by=890;delete v.z},   /* 店番が奥の家の前で手前のふたりと同じ大きさ・ふたりの頭の上に見えた→ふたりの右の広場 */
 zurshop:function(c){var v=c.dep.npcS.z_shop;v.by=884;v.x=360},   /* 奥(800)なのにキングと同じ頭→ふたりと同じ線 */
 rsec:function(c){c.base=770},   /* 足もと720は機械の台の線(770)より上で浮いて見えた→機械と同じ床の線 */
 nairobi:function(c){c.lulu=620;c.king=790;c.suit=895},   /* タクシー乗り場: ふたりが左端で、話し相手(x1060)から約600px離れていた→相手の近くへ */
 rchk:function(c){c.lulu=820;c.king=960;c.suit=1080},   /* 窓口(x1130)の係員の前にキングが立ち、係員が頭だけしか見えなかった→ふたりを左へ(係員がキングの右に見える) */
 rgate:function(c){c.lulu=780;c.king=920}   /* ゲートの係員(x580)から約460px離れて話していた→相手の近くへ(ふたりは係員の方を向く) */
};
(function(){
 Object.keys(ARTPOS253).forEach(function(id){var c=ART[id];if(c&&!c.p253){c.p253=1;try{ARTPOS253[id](c)}catch(e){}}});
 /* チューリッヒの街: ふたりが路面電車の線路の上・電車の前に立っていた→電車の左の歩道へ(キング x560) */
 Object.keys(ART).forEach(function(id){var c=ART[id];if(!c||c.bg!=='zurich-street-v1.png'||!c.dep||!c.dep.king)return;var D=c.dep;if(D.king.z253)return;D.king.z253=1;var dx=560-D.king.x;D.king.x+=dx;if(D.lulu&&!D.lulu.z253){D.lulu.z253=1;D.lulu.x+=dx}});
 function sc(q,f){if(q&&typeof q==='object'&&q.n&&!q.p&&!q.s253){q.s253=1;q.z=Math.round((q.z||1)*f*1000)/1000}}
 Object.keys(ART).forEach(function(id){art253(ART[id],id)});
 function art253(c,id){if(!c||ARTSZ252.exempt[id]||/^sch_/.test(id))return;var B=ARTBG253[c.bg]||{},f=B.f||1,D=c.dep;
  if(D){D.hz253=B.hz!=null?B.hz:0;
   var K=D.king,Lu=D.lulu;if(f===1||!K||K.w!==ARTSZ252.king.w||K.h!==ARTSZ252.king.h||K.s253)return;
   K.s253=1;K.w=Math.round(K.w*f);K.h=Math.round(K.h*f);K.sh=Math.round((K.sh||100)*f);
   if(Lu&&!Lu.s253){Lu.s253=1;Lu.x=K.x-Math.round((K.x-Lu.x)*f);Lu.w=Math.round(Lu.w*f);Lu.h=Math.round(Lu.h*f);Lu.sh=Math.round((Lu.sh||84)*f)}
   if(D.people)D.people=D.people.map(function(q){return Object.assign({},q)});(D.people||[]).forEach(function(q){sc(q,f)});for(var k in (D.npcS||{}))sc(D.npcS[k],f);
   if(D.clerk&&!D.clerk.keep1222){var C0=D.clerk,C=D.clerk=Object.assign({},C0);C.zf=f;if(C.top!=null&&C.clip!=null)C.top=Math.round(C.clip-(C.clip-C.top)*f);if(C0.tops){C.tops={};for(var k6 in C0.tops){var cp6=(C0.clips&&C0.clips[k6])||C0.clip;C.tops[k6]=Math.round(cp6-(cp6-C0.tops[k6])*f)}}}   /* カウンターの向こうの係員も同じ倍率 */
   return}
  if(f===1||c.s253||c.belt||c.seat||c.meal||c.stage||c.hall||c.tk)return;   /* 歩いて入る場面(前向き) */
  c.s253=1;var rm=c.mode==='room'||c.cast==='room'||c.big2,ki=rm?248:124,kw=rm?204:102,li=rm?184:92;
  var w0=c.walkH||(c.big2?280:(c.kh||kw));c.walkH=Math.round(w0*f);c.kh=Math.round((c.kh||ki)*f);c.lh=Math.round((c.lh||li)*f);
  if(c.npc){c.npcZ=Object.assign({},c.npcZ||{});for(var k2 in (c.npcS||{}))c.npcZ[k2]=Math.round((c.npcZ[k2]||(c.big2?2:1))*f*1000)/1000;if(c.npc.px&&!c.npc.clip)c.npc.px=Math.max(1,Math.round(c.npc.px*f));
   if(c.npc.clip){c.npc=Object.assign({},c.npc);var cl0=c.npc.clip;if(c.npc.top!=null)c.npc.top=Math.round(cl0-(cl0-c.npc.top)*f);if(c.npcP){var P0=c.npcP;c.npcP={};for(var k5 in P0){c.npcP[k5]=Object.assign({},P0[k5]);if(P0[k5]&&P0[k5].top!=null)c.npcP[k5].top=Math.round(cl0-(cl0-P0[k5].top)*f)}}}}   /* カウンター越しの係員も同じ倍率(見える高さもカウンターの線から同じ比) */
  if(c.people){c.people=c.people.map(function(q){return Object.assign({},q)});c.people.forEach(function(q){q.s253=0;sc(q,f)})}   /* 背景の人(z)も同じ倍率 */
  c.cz253=f}
 ART253SC=art253})();
/* 2026-12-25(キング「キングとルルを話し相手の近くへ寄せ、会話している組だと一目で分かる形に」): 話し相手が遠い・ふたりが画面の端で切れる背景だけ、立ち位置をここで決め直す(背景・家具・大きさは動かさない)。
   dx=ふたりを横へ何px動かすか pdx=話し相手を横へ何px動かすか(ルルとの間隔はそのまま) by=足もとの線(その背景は1本) ppl=話し相手も同じだけ動かす nby=話し相手の足もとの線 */
var ART1225AT={
 lntea:{dx:766,by:948,nby:888},   /* 丸テーブルの左の外→テーブルの手前・メイドのとなり(テーブルの脚の下端 y約940 より手前に立つ) */
 lnbus:{dx:539},lnkebab:{dx:280},lonhotel:{dx:-60,ppl:1},
 hotel:{dx:560},hotel2:{dx:560},dlobby:{dx:290},   /* ドーハのホテル(歩いて入る場面。止まる場所だけを動かす。歩く長さは同じ) */
 rombag:{dx:-380},
 zurfrau:{dx:0,pdx:-25},          /* 右はしの案内の人だけを少し内側へ(ふたりの左は長いす) */
 fraroemw:{dx:320},               /* 広場の屋台(ソーセージを買う2場面だけ。同じ背景のほかの場面は動かさない。下の ART1225VID) */
 lsnata:{dx:600},lsferry:{dx:240},lsfadom:{dx:460},lssard:{dx:480},
 nycticket:{dx:170},nvpizza:{dx:100},nvusher:{dx:200},nvwhisper:{dx:290},nvisland:{dx:400},
 hbpearl:{dx:980,by:955,nby:895}, /* 看板の文字をなるべく隠さないよう、石だたみの手前に立つ */
 svbfast:{dx:270},                /* 朝食のテーブルは隠さない所まで */
 svchair:{dx:790,pdx:210},gvjewel:{dx:600,pdx:220},   /* いすの岩・滝の右どなりに3人で立つ(場面の主役を隠さない) */
 gvkopi:{dx:440},
 bkstall1:{dx:880},bkstall2:{dx:880},bkarun:{dx:380},bkocean:{dx:760},ptcafe:{dx:620},ptxchg:{dx:500}};
var ART1225VID={fra_x_ev_lulu_wurst:'fraroemw',fra_rv_wurst_b:'fraroemw',hnl_ev_bag:'hblobby'};   /* hnl_ev_bag(2026-12-28): 絵の結びがなく、旧いドットの人が無地の床に立っていた→ホテルの受付の絵 */
if(ART.fraroem){ART.fraroemw=Object.assign({},ART.fraroem);var D25=ART.fraroemw.dep=Object.assign({},ART.fraroem.dep);D25.king=Object.assign({},D25.king);D25.lulu=Object.assign({},D25.lulu)}
Object.keys(ART1225AT).forEach(function(id){var q=ART1225AT[id],c=ART[id],D=c&&c.dep;if(!c)return;
 if(!D){c.king+=q.dx;c.lulu+=q.dx;if(c.suit)c.suit+=q.dx;return}
 if(!D.king||!D.lulu)return;D.king.x+=q.dx;D.lulu.x+=q.dx;if(q.by){D.king.by=q.by;D.lulu.by=q.by}
 var pd=q.ppl?q.dx:(q.pdx||0);if(pd||q.nby)for(var k in (D.npcS||{})){var v=D.npcS[k];if(v&&typeof v==='object'&&v.x!=null){v.x+=pd;if(q.nby)v.by=q.nby}}});   /* 友達の場面(chat.js frArt)で写した設定にも使う */
/* 2026-12-28(キング実機「Jenny先生が椅子に重なって浮いて見えます」・全都市・全場面): 足裏を、その背景の床(地面)の上に置く。背景・家具・大きさは動かさない。
   原因: 話し相手を「ふたりより 60px 奥」へ立たせ直す決まり(タスク254)が、床の奥行きがせまい背景でも同じ 60px だったので、足が壁・カウンター・噴水のふち・水面に乗っていた。
   ARTFLOOR1228[背景]=[足裏を置いてよい一番奥の y, ふたりの足もとの y(床がせまくて、ふたりを手前へ出す背景だけ)]。立って話す相手(artRS254)と、歩いてくる知らない人・友達(walkin1222.js)の両方がここを読む。
   ART1228AT[絵の設定ID]: k/l=キング・ルル[x,足もと] n=話し相手('*'=全員)[x,足もと](この人は artRS254 で動かさない) c=カウンターの向こうの人{x,clip,top}(clip=台の奥のふち。top は首から上だけにならず肩まで見える高さ) base=歩いて入る場面の足もと s=話し相手の絵の差しかえ
   ARTWK1228[背景]=知らない人・友達が止まる x(決まりどおりだと、机・ほかの人・水面・画面の端に重なる背景だけ)。教室は school208.js の AT1228。 */
var ARTFLOOR1228={'honolulu-bus-stop-bit.png':[690],'honolulu-skyline-bit.png':[795],'zurich-tram-cafe-bit.png':[780],   /* 2027-01-02 歩道の帯・店の前の石だたみに立つ背景 */
 'sin-hawker-laksa.png':[898],
 'athens-hotel-v4.png':[856,900],'rome-hotel-v2.png':[890,932],'rome-street.png':[864,906],'rome-trevi.png':[894,936],'rome-terrace.png':[868,910],'zur-lindenhof.png':[890,932],'zur-breakfast.png':[850],'zur-fondue.png':[895,938],
 'lon-hotel-breakfast.png':[876,917],'lis-river-bridge.png':[936],'nyc-airport-gate.png':[856],'honolulu-shaveice-bit.png':[868,910],'honolulu-souvenir-bit.png':[868],'honolulu-apt-market-bit.png':[894,930],
 'sydney-security-bit.png':[882],'sin-ropeway-station.png':[902,944],'sin-mist-dome.png':[897],'sin-supertree-night.png':[870],'bkk-massage-night.png':[938],'pty-exchange.png':[938],
 'frankfurt-airport-info-hall-bit.png':[894],'rovaniemi-baggage-bit.png':[893,935],'rovaniemi-ahkio-v2.png':[820],'rovaniemi-giftshop-v2.png':[805],'rovaniemi-security-v2.png':[800],'bangkok-street-v1.png':[858,920]};
var ARTWK1228={'haneda-exit-immigration-v2.png':1030,'doha-immigration-v1.png':1345,'rome-arrival-exit-bit.png':300,'rome-train-interior-bit.png':300,'sin-hawker-tables.png':1010,'sydney-street-v1.png':795,'honolulu-pearl-bit.png':1405,'rovaniemi-security-v2.png':1000};
var ARTNOWK1228={'honolulu-bus-stop-bit.png':1,'zurich-tram-cafe-bit.png':1,'london-arrival-v1.png':1,'sin-hawker-tables.png':1,'rome-terrace.png':1,'zur-breakfast.png':1,'rome-taxi-stand-bit.png':1,'athens-airport-taxi-bit.png':1};   /* ふたりのすぐ横に、3人目が立てる床がない背景(線路・丸テーブル・食卓・もう2人立っているタクシー乗り場)。知らない人・友達は、この絵を借りずに別の場所の絵で出す(enc1220.js の artOk)。シンガポールの雑談の人だけは、店の場面なので机の向こうの ARTWK1228 に立つ */
var ART1228AT={
 rahk:{n:{'*':[1405,833]}},rshop:{base:880,n:{'*':[760,818]}},rsec:{base:880,n:{'*':[1000,825]}},rsanta:{base:905,n:{'*':[950,862]}},   /* ロヴァニエミ: 椅子とテーブルのあいだ・棚の上・ベルトの上・いすの座面に立っていた */
 hbsun:{k:[245,905],l:[92,905]},                          /* 手前の机と椅子に重なっていた→左のあいた床 */
 gvhawk1:{k:[545,904],l:[395,904],n:{'*':[1035,860]}},gvtray:{k:[545,904],l:[395,904],n:{'*':[1035,862]}},   /* 手前の丸い椅子に重なっていた→椅子の奥・机と机のあいだ */
 zurpiert:{base:738},                                   /* 湖の桟橋: 水の上→板の上 */
 athhotel:{n:{'*':[1010,856]}},
 athck:{c:{top:470,zs:{a_ck:1.85}},s:{a_ck:'o-front-officer-blue'}},athimm1:{c:{top:430,zs:{a_officer:2.35}},s:{a_officer:'o-front-officer-blue'}},rombag:{c:{top:364,zs:{m_bag:2.5}},s:{m_bag:'o-front-officer-blue'}},romdtick:{c:{top:622,zs:{m_tk:1.96}},s:{m_tk:'o-front-officer-blue'}},   /* 係官の絵 hexit-officer は首から下がない顔だけの絵だった→同じ人の全身の絵(アテネの入国審査の2人目と同じ)で、肩まで見せる */
 athmarket:{c:{top:440,tops:{a_fish:451}}},athlobby:{c:{top:407}},athmcafe:{c:{top:470}},athmdesk:{c:{top:471}},rombar:{c:{clip:592,top:397}},   /* 顔だけが台に乗って見えていた */
 romterrace:{n:{'*':[1025,868]}},
 zurbf:{k:[735,935],l:[545,935],n:{'*':[1325,880]}},   /* 手前の机の上→机と机のあいだ・給仕は料理の台の前 */
 sydshop:{k:[668,884],l:[548,884]},
 zurfond:{k:[1090,938],l:[890,938],n:{'*':[1375,897],z_fneigh:[352,897]}},   /* 給仕は食器棚の前・となりのお客は左の椅子 */
 frafhotel:{k:[628,884],l:[436,884],n:{'*':[815,828]}},
 lonarr:{n:{'*':[1325,826]}},                           /* 線路の上→右のホーム */
 lshill:{k:[1152,934],l:[1032,934],n:{'*':[860,892]}},                            /* 線路のふち→石畳 */
 nvbagel:{c:{x:1100,clip:508,top:318}},nvbox:{c:{clip:650,top:460}},nvtaxi:{c:{x:1000,clip:532,top:352}},   /* 台・座席の手前に胸から上が浮いていた→向こう側 */
 bkkcafe:{k:[780,920],l:[620,920],n:{'*':[990,858]}},bkkpier:{k:[780,920],l:[620,920],n:{'*':[990,858]}},mr_bkk_ev_merchant:{k:[780,920],l:[620,920],n:{'*':[985,858]}}};
Object.keys(ART).forEach(function(id){var c=ART[id],F=c&&ARTFLOOR1228[c.bg],D=c&&c.dep;if(!F||!D||!D.king||!D.lulu)return;
 D.fl1228=F[0];if(F[1]&&D.king.by<F[1])D.king.by=D.lulu.by=F[1]});
Object.keys(ART1228AT).forEach(function(id){var q=ART1228AT[id],c=ART[id],D=c&&c.dep,k,v;if(!c)return;
 function at(n){return q.n&&(q.n[n]||q.n['*'])}
 if(!D){if(q.base)c.base=q.base;if(q.n){c.npcP=Object.assign({},c.npcP||{});for(k in (c.npcS||{})){v=at(k);if(v)c.npcP[k]=Object.assign({},c.npcP[k]||{},{x:v[0],by:v[1],at1228:1})}}return}
 if(q.k){D.king.x=q.k[0];D.king.by=q.k[1]}if(q.l){D.lulu.x=q.l[0];D.lulu.by=q.l[1]}
 if(q.s&&D.npcS)for(k in q.s)if(D.npcS[k])D.npcS[k]=q.s[k];
 for(k in (D.npcS||{})){v=at(k);if(v&&D.npcS[k]&&typeof D.npcS[k]==='object'&&!D.npcS[k].p)D.npcS[k]=Object.assign({},D.npcS[k],{x:v[0],by:v[1],at1228:1})}
 if(q.c&&D.clerk){var t0=D.clerk.top;D.clerk=Object.assign({},D.clerk,q.c);if(D.bubble)D.bubble={x:D.clerk.x,y:D.bubble.y+(D.clerk.top-t0)}}});
/*ARTSEL*/
if(typeof artIdFor==='function')(function(){var o=artIdFor;artIdFor=function(S){var d=S&&S.d;if(d&&(d.dream||d.bg==='dream')&&ART.dream)return 'dream';if(d&&d.bg==='sage'&&ART.sage)return 'sage';return o(S)}})();   /* 2026-12-21夜(キング決定「賢者のシーンは全部縦長」): 夢の背景(bg dream)・賢者の広間(bg sage)の場面は、作り方(DLG の場面・水晶の場面 sceneOn・宣言の写し)にかかわらず同じ絵=縦長の全画面(sage1221.js)。前は水晶の日本語の録音(sceneOn)と夢の中の宣言(win_decl_crys)が横長のままだった */   /* タスク229: 夢の場面(dream_1)は、どの都市のページでも夢の広間の絵 */
if(typeof artIdFor==='function')(function(){var o=artIdFor;artIdFor=function(S){var v=String(S&&S.vid||''),m=Object.prototype.hasOwnProperty.call(MRCH,v)?MRCH[v]:'';return m&&ART[m]?m:o(S)}})();   /* 商人の場面だけ、上の mr_ の背景を返す(タスク124)。ほかは各都市の artIdFor のまま */
if(typeof artIdFor==='function')(function(){var o=artIdFor;artIdFor=function(S){var v=String(S&&S.vid||'');return Object.prototype.hasOwnProperty.call(ART1225VID,v)&&ART[ART1225VID[v]]?ART1225VID[v]:o(S)}})();   /* 2026-12-25: 同じ背景でも、この場面だけ立ち位置がちがう(ART1225VID) */
if(typeof artIdFor==='function')(function(){var o=artIdFor;artIdFor=function(S){var v=String(S&&S.vid||'');return Object.prototype.hasOwnProperty.call(CITYBG1223,v)?CITYBG1223[v]:o(S)}})();   /* 2026-12-23: 9都市の平面の背景(73場面)。空港の寄り道は、あとから重なる build.py の apt_patch にも同じ表を渡す */
/*BGUNIQ0102B 上の表の続き(場面id→絵)。CITYBG1223 より先に見る*/
function artImg(n){var i=ARTI[n];if(!i){i=ARTI[n]=new Image();i.onerror=function(){i.bad=1};i.src=ARTBASE+n}return i}
function artShow(on){if(ARTSHOW===on)return;ARTSHOW=on;cv.hidden=!!on;cvA.hidden=!on}
function artR(col,x,y,w,h){ca.fillStyle=col;ca.fillRect(Math.round(x),Math.round(y),Math.round(w),Math.round(h))}
/* 話者ハイライト(タスク140): draw() が描く絵の形をうすい板に写し、その形の明るいふち＋ぼんやりした光を先に描いて、上に絵をそのまま描く(絵はぼかさない)。ゆっくり明滅(1.6秒)。
   (cx,by,w,h)=絵の足もとの中心と大きさ。光っていないときは draw() だけ。 */
var ARTLITCV=null,ARTLIT={n:0};
/* タスク172(キングの決定 2026-12-11): 光の色と広がりの決定値はここ1か所。色ははっきりした黄色(以前の #ffb300 は少しオレンジ)。広がり(ぼかしの半径)は以前の1.25倍。
   柔らかさ(ふちの太さ r・明滅・重ね回数)はタスク170のまま。色は tint(source-in)と shadowColor で直接塗るので、下地の色とは混ざらない */
var ARTLITC={col:'#ffe600',hi:'#fff6a8',spread:1.25};
try{document.documentElement.style.setProperty('--litc',ARTLITC.col);document.documentElement.style.setProperty('--lithi',ARTLITC.hi)}catch(e){}   /* 合宿のルル(camp.css の spkLulu)も同じ色 */
var ARTLITBACK=/(?:lulu-back|lulu-side|lulu-walk)/;   /* タスク170: 後ろ向き(hall-/tk- lulu-back)・横向き(walk)の絵の名前 */
function artLit(who,cx,by,w,h,draw){
 if(!(typeof SPK!=='undefined'&&SPK.lit(who))){draw();return}
 var P=48,x0=Math.round(cx-w/2)-P,y0=Math.round(by-h)-P,W=Math.ceil(w)+P*2,H=Math.ceil(h)+P*2;
 var o=ARTLITCV||(ARTLITCV=document.createElement('canvas'));o.width=W;o.height=H;
 var g=o.getContext('2d'),real=ca;g.imageSmoothingEnabled=false;g.translate(-x0,-y0);
 var di=g.drawImage,srcN='';g.drawImage=function(im){if(!srcN&&im&&im.src)srcN=im.src;return di.apply(g,arguments)};   /* タスク170: 描いた絵の名前を控える(後ろ向き・横向きかを見分ける) */
 ca=g;try{draw()}finally{ca=real;g.drawImage=di}
 g.setTransform(1,0,0,1,0,0);
 var bk=ARTLITBACK.test(srcN);   /* 後ろ向き・横向きのルル: 正面と同じ太さだと、黒い髪・ヘルメットの外側で光が太く平たい帯に見える。ふちを細く・弱くして、ぼんやりした光を足す */
 function tint(col){g.globalCompositeOperation='source-in';g.fillStyle=col;g.fillRect(0,0,W,H)}
 function ring(r){for(var i=0;i<8;i++){var a=i*Math.PI/4;ca.drawImage(o,x0+Math.round(Math.cos(a)*r),y0+Math.round(Math.sin(a)*r))}}
 var k=.5+.5*Math.sin(t*6.2832/1.6);ARTLIT.n++;
 ca.save();
 if(bk){   /* 後ろ向き・横向き(タスク170): 太いふち(r=9)をやめ、r=4 のうすいふち＋広くやわらかい光。正面(下の else)は変えない */
  ca.globalAlpha=.55+.45*k;tint(ARTLITC.col);ca.shadowColor=ARTLITC.col;ca.shadowBlur=(34+22*k)*ARTLITC.spread;ca.drawImage(o,x0,y0);ca.drawImage(o,x0,y0);ca.drawImage(o,x0,y0);ca.shadowBlur=0;ca.shadowColor='transparent';
  ca.globalAlpha=(.55+.45*k)*.5;ring(4);tint(ARTLITC.hi);ca.globalAlpha=(.55+.45*k)*.8;ring(2)}
 else{ca.globalAlpha=.55+.45*k;
 tint(ARTLITC.col);ca.shadowColor=ARTLITC.col;ca.shadowBlur=(24+20*k)*ARTLITC.spread;ca.drawImage(o,x0,y0);ca.drawImage(o,x0,y0);ca.shadowBlur=0;ca.shadowColor='transparent';ring(9);
 tint(ARTLITC.hi);ring(4)}
 ca.restore();
 draw()}
/* 機内食の絵(ルルは背景に描きこみ)用: ルルの形の外側だけに光を描く */
var ARTMEALLULU=[[456,520],[456,422],[478,420],[478,362],[455,360],[445,340],[445,298],[455,282],[478,282],[478,240],[498,222],[525,203],[662,203],[695,224],[710,242],[710,270],[730,282],[742,300],[742,340],[730,358],[710,362],[710,422],[730,445],[730,520]];
function artLitPoly(who,pts){
 if(!(typeof SPK!=='undefined'&&SPK.lit(who)))return;
 function path(){pts.forEach(function(p,i){if(i)ca.lineTo(p[0],p[1]);else ca.moveTo(p[0],p[1])});ca.closePath()}
 var k=.5+.5*Math.sin(t*6.2832/1.6);ARTLIT.n++;
 ca.save();ca.beginPath();ca.rect(0,0,AW,520);path();ca.clip('evenodd');
 ca.beginPath();path();ca.lineJoin='round';ca.globalAlpha=.55+.45*k;
 ca.shadowColor=ARTLITC.col;ca.shadowBlur=(24+20*k)*ARTLITC.spread;ca.strokeStyle=ARTLITC.col;ca.lineWidth=18;ca.stroke();ca.shadowBlur=0;ca.strokeStyle=ARTLITC.hi;ca.lineWidth=8;ca.stroke();ca.restore()}
function artSprH(img,cx,by,h,flip){var w=Math.round(img.naturalWidth*h/img.naturalHeight),x=Math.round(cx-w/2),y=Math.round(by-h);   /* 表示の高さ h にそろえる(縦横比は素材のまま・NEAREST) */
 if(flip){ca.save();ca.translate(x+w,y);ca.scale(-1,1);ca.drawImage(img,0,0,w,h);ca.restore()}else ca.drawImage(img,x,y,w,h)}
function artSpr(img,cx,by,flip){var w=img.naturalWidth,h=img.naturalHeight,x=Math.round(cx-w/2),y=Math.round(by-h);
 if(flip){ca.save();ca.translate(x+w,y);ca.scale(-1,1);ca.drawImage(img,0,0);ca.restore()}else ca.drawImage(img,x,y)}
function artShadow(cx,by,rx,al){var ry=rx*.12,ps=4;ca.fillStyle='rgba(0,0,0,'+(al||.62)+')';
 for(var yy=-Math.round(ry);yy<=ry;yy+=ps){var half=rx*Math.sqrt(Math.max(0,1-(yy/ry)*(yy/ry)));ca.fillRect(Math.round(cx-half),Math.round(by-ps/2+yy),Math.round(half*2),ps)}}
function artSuit(cx,by,room){var w=room?58:30,bh=room?96:52,yh=room?18:10,hw=room?6:3,hh=room?24:16,x=Math.round(cx-w/2);
 artR('#8c9098',cx-hw/2,by-bh-yh-hh,hw,hh+2);artR('#facd28',x,by-bh-yh,w,yh);artR('#265496',x,by-bh,w,bh)}
function artSpA(map,pal,x,y,px,clipY){for(var r=0;r<map.length;r++){var yy=y+r*px;if(clipY&&yy>=clipY)break;var row=map[r];
  for(var k=0;k<row.length;k++){var ch=row.charAt(k);if(ch!=='.'){ca.fillStyle=pal[ch]||'#f0f';var hh=clipY?Math.min(px,clipY-yy):px;ca.fillRect(Math.round(x+k*px),Math.round(yy),px,hh)}}}}
/* タスク159: ドット人形(頭6行・胴4行・足)の3ゾーン。行ごとの上端 y(相対)を返す。頭=6行×px(無加工)、胴(6〜9行)=px×0.9、足(10行〜)=全体が1.9頭身(頭px×1.9)になる高さを行数で割る */
function artZ3(n,px){var hd=6*px,tot=Math.round(hd*1.9),y=[0],i,tb=Math.round(4*px*.9),lg=tot-hd-tb,nl=n-10;for(i=1;i<=n;i++){y.push(i<=6?i*px:i<=10?hd+Math.round((i-6)*tb/4):hd+tb+Math.round((i-10)*lg/nl))}return {y:y,h:tot}}
function artSpZ(map,pal,x,y,px,ry){for(var r=0;r<map.length;r++){var y0=y+ry[r],h=ry[r+1]-ry[r],row=map[r];if(h<=0)continue;for(var k=0;k<row.length;k++){var ch=row.charAt(k);if(ch!=='.'){ca.fillStyle=pal[ch]||'#f0f';ca.fillRect(Math.round(x+k*px),y0,px,h)}}}}
function artBubble(cx,cy){artR('#05070f',cx-16,cy-3,36,24);artR('#f4f1e8',cx-14,cy-1,32,20);ca.fillStyle='#05070f';ca.font='800 18px sans-serif';ca.textAlign='center';ca.textBaseline='middle';ca.fillText('…',cx+2,cy+8)}
/* ---- 小さな動き(場面ごと) ---- */
var ARTR=(function(){var s=12345;return function(){s=(s*1103515245+12345)&0x7fffffff;return s/0x7fffffff}})();
var STARS=[],GLINTS=[];
(function(){var i,x,y;for(i=0;i<26;i++){x=20+ARTR()*1490;y=8+ARTR()*140;if(x>1330&&x<1430&&y<96){i--;continue}STARS.push([x,y,ARTR()*6.28,.8+ARTR()*1.2])}
 var NO=[[190,250,382,318],[476,240,1140,340],[1222,250,1420,316],[236,390,350,566],[1116,390,1230,566],[128,220,162,566],[598,220,630,566],[1036,220,1070,566],[1428,220,1462,566]];
 for(i=0;i<16;i++){x=12+ARTR()*1500;y=232+ARTR()*320;var bad=0;for(var k=0;k<NO.length;k++){if(x>NO[k][0]-14&&x<NO[k][2]&&y>NO[k][1]-8&&y<NO[k][3])bad=1}if(bad){i--;continue}GLINTS.push([x,y,ARTR()*6.28,.5+ARTR()*.9,ARTR()<.55?'#a5c8fa':'#fac078'])}})();
function artFxNight(){var i,a;
 for(i=0;i<STARS.length;i++){var s=STARS[i];a=.5+.5*Math.sin(t*s[3]+s[2]);if(a>.35){ca.globalAlpha=a*.9;artR('#eaf0ff',s[0],s[1],4,4)}}
 for(i=0;i<GLINTS.length;i++){var g=GLINTS[i];a=Math.max(0,Math.sin(t*g[3]+g[2]));ca.globalAlpha=a*.75;artR(g[4],g[0],g[1],10,6)}
 ca.globalAlpha=1}
var KEYGOLD=[[0,1],[0,2],[0,4],[1,0],[1,2],[1,3],[2,0],[2,1],[2,3],[2,4],[3,1],[3,2],[3,4]];
function artFxHotel(){
 /* ランプ: 電球の芯がゆっくり明るさを変える(光の輪は出さない) */
 [300,768,1236].forEach(function(x,i){ca.globalAlpha=.18+.14*Math.sin(t*1.1+i*2.1);artR('#fff4c0',x-10,68,20,6)});ca.globalAlpha=1;
 /* ベル: ときどき小さくきらっと光る */
 var bp=(t+1.3)%3.4;if(bp<.45){ca.globalAlpha=bp<.22?1:.5;artR('#fffbe8',918,386,4,12);artR('#fffbe8',912,392,16,4);ca.globalAlpha=1}
 /* 鍵の板: 金色の鍵がひとつずつ、順にちかっと光る */
 var q=Math.floor(t/1.1)%KEYGOLD.length,kp=(t/1.1)%1,kk=KEYGOLD[q];if(kp<.6){ca.globalAlpha=kp<.3?.95:.55;artR('#fffbe8',104+kk[1]*56+8,212+kk[0]*60+8,8,8);ca.globalAlpha=1}}
/* ---- 1フレーム描く。新しい絵の場面なら true ---- */
function ARTframe(S,A0,dt){
 var id=(!A0&&S&&OUT.hero==='blue'&&OUT.lulu==='plain'&&typeof artIdFor==='function')?artIdFor(S):null,cf=id&&ART[id];
 try{var b221=document.body;var on221=(id==='sage'||id==='dream');if(b221&&b221.classList.contains('sage221')!==on221)b221.classList.toggle('sage221',on221);if(b221&&b221.classList.contains('dream221')!==(id==='dream'))b221.classList.toggle('dream221',id==='dream')}catch(e){}   /* タスク221: 賢者の広間は背景を少し縮める(window.css) */
 if(!cf||ARTFAIL[id]){artShow(0);return false}
 var pv=cf.pairV&&S&&cf.pairV[S.vid];if(pv)cf=Object.assign({},cf,pv);   /* 場面ごとのふたりの立ち位置(pairV) */
 var room=cf.mode==='room',m=cf.mode,bg=artImg(cf.bg),im={};
 var cast=cf.cast||(cf.big2?'room':m),big=room||cast==='room';   /* タスク138: cast='room' = 背景はワイドのまま、ふたりだけ室内の大きさの絵(room-*) */
 var names=['king-idle','lulu-idle','king-walk-a','king-walk-b','lulu-walk-a','lulu-walk-b','lulu-walk-c'],ok=artOKimg(bg);
 for(var i=0;i<names.length;i++){im[names[i]]=artImg(cast+'-'+names[i]+'.png');if(!artOKimg(im[names[i]]))ok=false}
 if(bg.bad){ARTFAIL[id]=1;artShow(0);return false}
 for(var j=0;j<names.length;j++)if(im[names[j]].bad){ARTFAIL[id]=1;artShow(0);return false}
 var ex=artExtra(cf),exi={};for(var e=0;e<ex.length;e++){var xi=artImg(artNpcSrc(ex[e]));if(xi.bad){ARTFAIL[id]=1;artShow(0);return false}if(!artOKimg(xi))ok=false;exi[ex[e]]=xi}
 if(!cf.dep&&!cf.hall&&!cf.tk&&!cf.belt&&!cf.seat&&!cf.meal&&!cf.stage&&(cf.npc||cf.booths||cf.vbubble))[TKG,TLU].forEach(function(n){var pi=artImg('npc/'+n+'.png');if(!pi.bad&&!artOKimg(pi))ok=false});   /* 2026-12-25: 止まった後ろ姿も先に読む(読み込み前は、止まった直後に正面の絵が出ていた) */
 if(cf.dep){var dfi=artDepImgs(cf.dep);for(var dk=0;dk<dfi.length;dk++){var dim=artImg(dfi[dk]);if(!dim.bad&&!artOKimg(dim))ok=false}}   /* 出発まわり(054): 動く別素材が読めないときは、その動きだけ描かない(場面は出す)。読み込み中は暗い板 */
 if(cf.belt){var bt=[artImg(cf.belt.isl),artImg(cf.belt.bags)];for(var bi=0;bi<2;bi++){if(bt[bi].bad){ARTFAIL[id]=1;artShow(0);return false}if(!artOKimg(bt[bi]))ok=false}
  if(cf.trav){var ti=artImg('npc/'+cf.trav.n+'.png');if(!ti.bad&&!artOKimg(ti))ok=false}}   /* 旅行者の絵だけは、読めなくても場面は出す(フォールバックで描く) */
 (cf.mot||[]).forEach(function(q){if(q.k!=='idle')return;var mi=artImg(q.img);if(!mi.bad&&!artOKimg(mi))ok=false});   /* 2026-12-24 止まっている車(idle)は、読めるまで待つ(あとから急に現れない)。ほかの動き(car・sine など)は今までどおり待たない */
 if(cf.lay)layFiles0102(cf.lay).forEach(function(n){var li=artImg(n);if(!li.bad&&!artOKimg(li))ok=false});   /* 2027-01-02 窓・動くもの: 読めるまで待つ(読めないときは静止画のまま) */
 (cf.strips||[]).forEach(function(q){var si=artImg(artStripSrc(q));if(!si.bad&&!artOKimg(si))ok=false});
 (cf.ovl||[]).forEach(function(q){[q.img,q.mask].forEach(function(n){if(!n)return;var oi=artImg(n);if(!oi.bad&&!artOKimg(oi))ok=false})});   /* タスク250: 別素材(ovl)が読めないときは、その動きだけ描かない(場面は出す)。読み込み待ちのあいだは暗転 */   /* 動きの絵が読めないときは、動きだけ出さない(背景と人は出す) */
 artShow(1);
 if(!ok){artR('#10131f',0,0,AW,AH);return true}
 if(S.artT0==null)S.artT0=t;
 var te=t-S.artT0,B=cf.base,BOB=4;
 ca.globalAlpha=1;ca.drawImage(bg,0,0);artLay0102(cf,S,bg);artStrips(cf.strips);artOvl(cf,0,te);artMot1223(cf,0,S);
 if(cf.belt){artBelt(cf,exi,te,S);return true}
 if(cf.seat){artSeat(cf.seat,im,exi,S);return true}
 if(cf.meal){artMeal(cf.meal);return true}
 if(cf.dep){artDep(cf,exi,S,te);return true}
 if(cf.stage){artStage(cf.stage,exi);return true}
 if(cf.hall){artPeople(cf.people,exi);if(cf.bartender&&cf.bartender.n&&exi[cf.bartender.n])artClerk(cf.bartender,exi);artHall(cf.hall,exi,S);return true}   /* バーテンダー(077b)はカウンターの向こう。ルル・キングより先(奥)に描く */
 if(cf.tk){artTicket(cf.tk,exi,S);return true}
 if(cf.fx==='night')artFxNight();else if(cf.fx==='hotel')artFxHotel();
 /* 相手(いつもの顔のドット): 空港では右から入ってくる。カウンターの中は動かず、頭と肩だけ見せる(カウンターの高さで切る) */
 /* 窓口の係官(入国審査): 頭と肩だけ見せる(窓口の台の高さで切る)。話し相手の窓口は、話すとき小さくうなずいて「…」を出す。そのほかの窓口もゆっくり小さく動く */
 if(cf.booths){var lead=S.d&&S.d.sp==='officer2',pb=null;
  cf.booths.forEach(function(b,bi){var ov=b.by&&b.by[artSpKey()],im2=exi[ov||((lead&&b.sw)?b.sw:b.n)],bw=im2.naturalWidth,bob2=b.lead&&speaker&&SAYN240()?(Math.floor(t*6)%2?-3:0):(Math.floor(t*.9+bi*.37)%2?-2:0),by0=b.top+bob2,x0=Math.round(b.x-bw/2);
   var bsc=ov?(b.so||0):(b.s||0);   /* タスク142: so=話し相手専用の絵(by)の倍率 */
   if(bsc){var dw=Math.round(bw*bsc),dh=Math.round(im2.naturalHeight*bsc),vis=Math.min(b.clip-by0,dh);   /* 倍率つきの窓口(タスク064): 最近傍で拡大縮小し、頭と肩だけ(clip の高さで切る) */
    ca.drawImage(im2,0,0,bw,vis/bsc,Math.round(b.x-dw/2),by0,dw,vis);
    if(b.lead&&speaker&&SAYN240())pb=[b.x+Math.round(dw*.4),b.top-18];return}
   ca.drawImage(im2,0,0,bw,b.clip-by0,x0,by0,bw,b.clip-by0);
   if(b.lead&&speaker&&SAYN240())artBubble(b.x+Math.round(bw*.4),b.top-18)});
  if(cf.glass){ca.fillStyle=cf.glass.c;cf.glass.r.forEach(function(q){ca.fillRect(q[0],q[1],q[2],q[3])})}   /* ガラス越し(タスク064): 係官の上にガラスの薄い色を重ねる(正本プレビューと同じ)。「…」はガラスの手前 */
  if(pb)artBubble(pb[0],pb[1])}
 if(cf.vbubble&&!cf.booths&&SAYN240()&&speaker&&!speaker.ghost)artBubble(cf.vbubble.x,cf.vbubble.y);   /* タスク225: 相手を絵に出さない窓口(羽田の出国審査): 声のぬしの場所に「…」 */
 /* 相手が素材の絵(w-:縮めた絵)のとき: 足もとをそろえて立ち、右から入ってくる。いつもの小さな動きは今までと同じ */
 var st1225=S.d&&cf.npcP&&cf.npcP[S.d.sp]&&cf.npcP[S.d.sp].still?S.d.sp:null;   /* 2026-12-25(キング実機「ベンチごと右からスライドしてきた」): npcP の still=1 の相手は、場面の最初の1コマから決まった場所に立っている(せりふを待たない・横から入らない・立たせ直さない)。ふたりが歩いて近づく */
 var sk=st1225||artSpKey(),spr=(cf.npcS&&sk&&cf.npcS[sk])?exi[cf.npcS[sk]]:null;
 var sd254=0;if(cf.npc&&!cf.npc.clip&&sk&&(spr||(speaker&&!speaker.ghost&&speaker.m&&speaker.m[0]))){var P254=cf.npcP&&cf.npcP[sk],px254=P254&&P254.x!=null?P254.x:cf.npc.x,lo254=Math.min(cf.king,cf.lulu),hi254=Math.max(cf.king,cf.lulu);sd254=px254>hi254+ART254NEAR||px254<lo254-ART254NEAR?1:0;if(sd254&&!(ARTKHEAD[cast+'-king-idle']))sd254=0}   /* タスク254: 話し相手が(止まったふたりの)横に立つか */
 if(spr&&cf.npc&&cf.npc.clip){var TP=cf.npcP&&cf.npcP[sk],ctop=TP&&TP.top!=null?TP.top:cf.npc.top;   /* タスク139: 話し相手ごとの top(絵の高さがちがっても足もとの線を変えない) */   /* カウンター越しの係員: 頭と肩だけ(カウンターの高さで切る)。動かず、ゆっくり小さく揺れ、話すときうなずいて「…」 */
  var nz=(cf.npcZ&&cf.npcZ[sk])||(cf.big2?2:1),k25=im['king-idle'],h25=ARTKHEAD[cast+'-king-idle'],c25=artClerk1225(nz,ctop,cf.npc.clip,h25?(cf.kh||k25.naturalHeight)*h25/k25.naturalHeight:0,artNHead(cf.npcS[sk]));nz=c25[0];ctop=c25[1];
  var cw=spr.naturalWidth,cy=ctop+(SAYN240()&&Math.floor(t*6)%2?-3:0),cx3=(TP&&TP.x!=null?TP.x:cf.npc.x)+Math.round(Math.sin(t*1.3)*2)+(cf.npc.slide?spX*2:0),dw3=Math.round(cw*nz);   /* タスク142: npcZ=相手の絵の倍率(小さい側を大きくして頭の比をそろえる。NEAREST) */
  ca.drawImage(spr,0,0,cw,(cf.npc.clip-cy)/nz,Math.round(cx3-dw3/2),cy,dw3,cf.npc.clip-cy);if(SAYN240())artBubble(cx3+Math.round(dw3*.3),ctop-18)}
 else if(spr&&cf.npc){var NP=(cf.npcP&&sk&&cf.npcP[sk])||null,spw=spr.naturalWidth,B2=NP&&NP.by!=null?NP.by:B,spy=B2+(NP&&NP.sit?(Math.floor(t*1.6+.25)%2?-1:0):(Math.floor(t*1.6+.25)%2?-BOB/2:0))+(SAYN240()&&Math.floor(t*6)%2?-3:0),spx=(NP&&NP.x!=null?NP.x:cf.npc.x)+(NP&&(NP.sit||NP.still)?0:Math.round(Math.sin(t*1.3)*2))+(cf.npc.slide&&!(NP&&NP.still)?spX*2*(cf.npc.slide<0?-1:1):0);   /* 2026-12-23: slide=-1 は左から入ってくる(ふたりの左に立つ知らない人・友達) */
  if(sd254&&!(NP&&(NP.sit||NP.still||NP.at1228))){var rq254=artRS254({king:{x:cf.king,by:B},lulu:{x:cf.lulu,by:B},gap254:cf.gap254,fl1228:(ARTFLOOR1228[cf.bg]||[])[0]},{x:spx,by:B2});if(rq254.by!==B2||rq254.x!==spx){spy+=rq254.by-B2;B2=rq254.by;spx=rq254.x}}   /* タスク254 */
  /* タスク131: npcP[話者キー]={x,by,sit} で相手の足もとを場面ごとに決める。sit=座り(絵に椅子・ベンチがついている。足裏=絵の下端=椅子の足の底のライン。影なし・横には揺れない) */
  var nz2=(cf.npcZ&&cf.npcZ[sk])||(cf.big2?2:1);
  if(!(NP&&NP.sit)&&!(NP&&NP.keep1222)){var ki7=im['king-idle'],hp7=ARTKHEAD[cast+'-king-idle'],kh7=(cf.kh||ki7.naturalHeight),khd7=hp7?kh7*hp7/ki7.naturalHeight:0,kH7=khd7?Math.round(khd7*229/ARTKHEAD[TKG]):kh7;   /* 2026-12-22夜: 立って話す相手の全身の上限(ART1222)。キングの高さ=後ろ姿(tk-)に直した高さ */
   nz2=artZ1222(nz2,spr.naturalHeight,kH7,B2,B,khd7,artNHead(cf.npcS[sk]),cf.npcS[sk])}
  if(!(NP&&NP.sit))artShadow(spx,B2,spw*.6*nz2);if(nz2!==1)artSprH(spr,spx,spy,Math.round(spr.naturalHeight*nz2),false);else artSpr(spr,spx,spy,false);if(SAYN240())artBubble(spx+Math.round(spw*nz2*.3),spy-Math.round(spr.naturalHeight*nz2)-18)}
 else if(speaker&&!speaker.ghost&&speaker.m&&speaker.m[0]&&cf.npc){var nm=speaker.m[0][0],np=speaker.m[0][1],px=cf.npc.px*(cf.big2?2:1);
  if(!cf.npc.clip&&ARTKHEAD[cast+'-king-idle']){var kq7=im['king-idle'],kHq=Math.round((cf.kh||kq7.naturalHeight)*ARTKHEAD[cast+'-king-idle']/kq7.naturalHeight*229/ARTKHEAD[TKG]),z7=cf.z3&&nm.length>8;while(px>1&&(z7?Math.round(6*px*1.9):nm.length*px)>kHq)px--}   /* 2026-12-22夜: 正式な絵がまだ無い相手(コードで描く人形)も、全身はキングの高さまで(ART1222 の奥の上限と同じ) */
  var nw=nm[0].length*px,nh=nm.length*px;
  var sway=Math.round(Math.sin(t*1.3)*2),nx=cf.npc.x-nw/2+sway+(cf.npc.slide?spX*2:0);
  if(cf.npc.clip){var cyc=t%7.5,wr=cyc>4&&cyc<6,ny=cf.npc.top,hb=wr?10:0,bob=SAYN240()&&Math.floor(t*6)%2?-3:0;
   var head=nm.slice(0,6).map(function(r){return wr?r.replace(/e/g,'s'):r}),body=nm.slice(6);
   artSpA(body,np,nx,ny+6*px,px,cf.npc.clip);artSpA(head,np,nx,ny+hb+bob,px,0);
   if(wr){ca.fillStyle='#4a4a52';ca.fillRect(1140+Math.round((t*38)%36),399,14,3)}
   if(SAYN240())artBubble(nx+nw*.8,ny-18)}
  else if(cf.z3&&nm.length>8){var nb3=Math.floor(t*1.6+.25)%2?-BOB/2:0,zr=artZ3(nm.length,px),ny2=B-zr.h+nb3+(SAYN240()&&Math.floor(t*6)%2?-3:0);if(cf.npcP&&cf.npcP[artSpKey()]&&cf.npcP[artSpKey()].x!=null)nx=cf.npcP[artSpKey()].x-nw/2+sway+(cf.npc.slide?spX*2:0);artShadow(nx+nw/2,B,nw*.6);artSpZ(nm,np,nx,ny2,px,zr.y);   /* タスク159: ドット人形も3ゾーン(頭6行は無加工・胴×0.9・足で全体1.9頭身) */
   if(SAYN240())artBubble(nx+nw*.8,ny2-18)}
  else{var nb=Math.floor(t*1.6+.25)%2?-BOB/2:0,ny2=B-nh+nb+(SAYN240()&&Math.floor(t*6)%2?-3:0);artShadow(nx+nw/2,B,nw*.6);artSpA(nm,np,nx,ny2,px,0);
   if(SAYN240())artBubble(nx+nw*.8,ny2-18)}}
 /* 歩いて入ってくる(ゆっくり一定の速さ)。ルルが左・キングが右でそろって止まる。人物は足もとの高さの順に重ねて描く(奥から手前) */
 /* タスク159: 歩いて入る距離は最大 ARTWALK(180px)。画面の外から長く歩くと、最初の発話ターンでもまだ端で切れていた(156の要確認。PM判定=意図した配置ではない)。止まる位置は今までどおり */
 var dir=cf.dir||1,sp=room?260:150,dist=cf.dist||Math.min(dir>0?cf.king+150:AW+150-cf.king,ARTWALK),walked=Math.min(dist,sp*te),walking=walked<dist-.5,sh=dist-walked;
 var kx=cf.king-dir*sh,lx=cf.lulu-dir*sh,shw=big?70:36,L=[];
 /* タスク253: 止まったあと、話し相手(カウンター越しでない・いま描かれている相手)がふたりの横に立つなら、ふたりとも相手の方を向く(+1=右・−1=左) */
 var wf253=0;if(!walking&&cf.npc&&!cf.npc.clip&&sk&&(spr||(speaker&&!speaker.ghost&&speaker.m&&speaker.m[0]))){var P253=cf.npcP&&cf.npcP[sk],px253=P253&&P253.x!=null?P253.x:cf.npc.x,lo253=Math.min(kx,lx),hi253=Math.max(kx,lx);wf253=px253>hi253+60?1:px253<lo253-60?-1:0;if(wf253&&!(artOKimg(im['king-walk-b'])&&artOKimg(im['lulu-walk-b'])&&ARTKHEAD[cast+'-king-idle']))wf253=0}
 wf253=0;   /* タスク254: 横向きは歩く場面だけ(話し相手が横に立つ場面でも、ふたりは後ろ姿。相手を奥へ立たせ直すのは上の sd254) */
 /* タスク253: 話し相手がふたりの前(カウンター越し・奥)にいるなら、ふたりとも相手の方を向く後ろ姿(tk-…-back。頭は正面と同じ大きさ) */
 /* 2026-12-25: 後ろ姿になるかは歩いているあいだに分かるようにする(歩きの大きさを止まった姿に合わせる)。向きの決まりは変えていない */
 var wbE=null;if(!wf253&&ARTKHEAD[cast+'-king-idle']&&((cf.booths&&speaker&&!speaker.ghost)||(cf.vbubble&&speaker)||(cf.npc&&sk&&(spr||(speaker&&!speaker.ghost&&speaker.m&&speaker.m[0]))))){var P2=cf.npcP&&cf.npcP[sk];if(sd254||cf.booths||cf.vbubble||(cf.npc&&cf.npc.clip)||(P2&&P2.by!=null&&P2.by<B-60)){var bk=artImg('npc/'+TKG+'.png'),bl=artImg('npc/'+TLU+'.png');if(artOKimg(bk)&&artOKimg(bl)&&artOKimg(im['king-idle'])){var ki1=im['king-idle'],kb=Math.round((cf.kh||ki1.naturalHeight)*(ARTKHEAD[cast+'-king-idle']/ki1.naturalHeight)/(ARTKHEAD[TKG]/bk.naturalHeight));wbE={k:bk,l:bl,kh:kb,lh:Math.round(kb*bl.naturalHeight/bk.naturalHeight)}}}}
 var wb253=walking?null:wbE;
 /* 2026-12-25: 歩きのコマの表示の高さは、止まった姿と頭の大きさが同じになるように決める(素材の高さのまま出すと、キングの頭が約27%小さかった)。場面ごとの walkH と big2 の 280 はもう使わない。足もと・速さ・距離・向きは同じ。恒常テスト test_walkintro1225.py */
 var iK=im['king-idle'],iL=im['lulu-idle'],kHd=ARTKHEAD[cast+'-king-idle']*(cf.kh||iK.naturalHeight)/iK.naturalHeight,lHd=wbE?ARTLHEAD[TLU]*wbE.lh/wbE.l.naturalHeight:ARTLHEAD[cast+'-lulu-idle']*(cf.lh||iL.naturalHeight)/iL.naturalHeight;
 /* 並ぶ人・歩く人: 小さく上下にゆれる(ふたりより小さく、ゆっくり。人ごとに周期をずらす)。歩く人は少し速く */
 (cf.people||[]).forEach(function(q,qi){L.push({by:q.by,f:function(){artPeople([q],exi)}})});
 (cf.crowd||[]).forEach(function(c,ci){L.push({by:c[2],f:function(){var img=exi[artCrowdN(c[0])],cz=artCrowdZ(cf,c[0]),bw=img.naturalWidth*cz,
   o=c[3]==='walk'?(Math.floor(t*3.2+ci*.4)%2?-3:0):(Math.floor(t*1.1+ci*.53)%2?-2:0);
   artShadow(c[1],c[2],bw*.42,.3);if(cz!==1)artSprH(img,c[1],c[2]+o,Math.round(img.naturalHeight*cz),false);else artSpr(img,c[1],c[2]+o,false)}})});
 if(!cf.nosuit)L.push({by:B,f:function(){if(cf.suitImg){var si=exi[cf.suitImg.n];ca.drawImage(si,Math.round(cf.suitImg.x-si.naturalWidth/2),B-si.naturalHeight)}else artSuit(cf.suit-dir*sh,B,big)}});
 if(OUT.lvis)L.push({by:B,f:function(){var ly=0,limg;
  if(walking){var lf=Math.floor(te/.2)%4;limg=im[['lulu-walk-a','lulu-walk-b','lulu-walk-c','lulu-walk-b'][lf]];ly=lf%2?-BOB:0}
  else if(wb253){limg=wb253.l;var lhb=wb253.lh;artShadow(lx,B,shw*.8*(cf.lh?cf.lh/im['lulu-idle'].naturalHeight:1));artLit('lulu',lx,B,limg.naturalWidth*lhb/limg.naturalHeight,lhb,function(){artSwayZ(limg,lx,B,Math.floor(t*1.1+.5)%2?3:0,Math.round(limg.naturalWidth*lhb/limg.naturalHeight),lhb)});if(SAYL240())artBubble(lx+20,B-lhb-26);return}   /* タスク253: 前の相手の方を向く後ろ姿 */
  else if(wf253){limg=im['lulu-walk-b'];ly=(Math.floor(t*1.6+.5)%2?-BOB:0)+(SAYL240()&&Math.floor(t*6)%2?-3:0);var lhs=Math.round((cf.lh||im['lulu-idle'].naturalHeight)*limg.naturalHeight/im['lulu-idle'].naturalHeight);artShadow(lx,B,shw*.8*lhs/limg.naturalHeight);artLit('lulu',lx,B+ly,limg.naturalWidth*lhs/limg.naturalHeight,lhs,function(){artSprH(limg,lx,B+ly,lhs,wf253<0)});if(SAYL240())artBubble(lx+20,B-lhs-26);return}   /* タスク253: 横に立つ相手の方を向く(ルルの横向きの絵は右向き) */
  else{limg=im['lulu-idle'];ly=(Math.floor(t*1.6+.5)%2?-BOB:0)+(SAYL240()&&Math.floor(t*6)%2?-3:0)}   /* タスク240: 話すあいだ(声・文字だけ)ルルも小さくゆれる */
  if(luHelp&&!walking)ly-=Math.floor(t*7)%2?10:0;
  var lh=walking?Math.round(limg.naturalHeight*lHd/ARTLHEAD[cast+'-lulu-walk']):cf.lh,lk=cf.lh?cf.lh/iL.naturalHeight:1;artShadow(lx,B,shw*.8*lk);artLit('lulu',lx,B+ly,limg.naturalWidth*(lh?lh/limg.naturalHeight:1),lh||limg.naturalHeight,function(){if(lh)artSprH(limg,lx,B+ly,lh,walking&&dir<0);else artSpr(limg,lx,B+ly,walking&&dir<0)});   /* ルルの歩きのコマは右向き。左へ歩くときだけ反転。lh=表示の高さ(085-I) */
  if(SAYL240()&&!walking)artBubble(lx+20,B-(cf.lh||limg.naturalHeight)-26);
  if(luHelp&&!walking){ca.fillStyle='#e8452c';ca.font='800 26px sans-serif';ca.textAlign='center';ca.textBaseline='middle';ca.fillText('♪',lx+(cf.lh?cf.lh/limg.naturalHeight:1)*limg.naturalWidth*.5,B-(cf.lh||limg.naturalHeight)-12)}}});
 if(OUT.hvis)L.push({by:B,f:function(){var ky=0,kimg;
  if(walking){var kf=Math.floor(te/.32)%2;kimg=im[kf?'king-walk-b':'king-walk-a'];ky=kf?-BOB:0}
  else if(wb253){kimg=wb253.k;var khb=wb253.kh;artShadow(kx,B,shw*(cf.kh?cf.kh/im['king-idle'].naturalHeight:1));artSwayZ(kimg,kx,B,Math.floor(t*1.1)%2?3:0,Math.round(kimg.naturalWidth*khb/kimg.naturalHeight),khb);return}   /* タスク253: 前の相手の方を向く後ろ姿 */
  else if(wf253){kimg=im['king-walk-b'];ky=(Math.floor(t*1.6)%2?-BOB:0)+kbob240();var ki0=im['king-idle'],khs=Math.round((cf.kh||ki0.naturalHeight)*(ARTKHEAD[cast+'-king-idle']/ki0.naturalHeight)/(ARTKHEAD[cast+'-king-walk-b']/kimg.naturalHeight));artShadow(kx,B,shw*(cf.kh?cf.kh/ki0.naturalHeight:1));artSprH(kimg,kx,B+ky,khs,wf253>0);return}   /* タスク253: 横に立つ相手の方を向く(キングの横向きの絵は左向き。頭は正面と同じ大きさ) */
  else{kimg=im['king-idle'];ky=(Math.floor(t*1.6)%2?-BOB:0)+kbob240()}   /* タスク240: 文字だけの行を読むあいだ、キングも小さくゆれる */
  var kh=walking?Math.round(kimg.naturalHeight*kHd/ARTKHEAD[cast+'-king-walk-'+(kf?'b':'a')]):cf.kh;artShadow(kx,B,shw*(cf.kh?cf.kh/iK.naturalHeight:1));if(kh)artSprH(kimg,kx,B+ky,kh,walking&&dir>0);else artSpr(kimg,kx,B+ky,walking&&dir>0)}});   /* 右へ歩くときは、元の左向きのコマを左右反転(左へ歩くときは元のまま) */
 try{if(typeof ARR1222!=='undefined')ARR1222.push(id,cf,L,te,S)}catch(e){}   /* 2026-12-22: 到着場面の「その国の人の層」(arr1222.js。奥を横切る人・奥に立つ人。足もとの高さの順に重なる) */
 L.sort(function(a,b){return a.by-b.by});for(var li=0;li<L.length;li++)L[li].f();
 artOvl(cf,1,te);
 return true}
/* 荷物受け取りを描く(タスク045)。荷物6個が楕円の経路を1周 period 秒でまわる(時間だけで動く。会話の進み方にはかかわらない)。
   θ=i/n の等間隔 − 2π×経過/period(θは減る向き=手前の縁で左→右、奥の縁で右→左)。接地点 x=cx+rx cosθ, y=cy+ry sinθ(半分の大きさの座標。四捨五入して2画素単位)。
   描く順は 奥の半分→島→手前の半分→ふたり。同じ半分の中では sin の小さい(奥の)順。 */
/* 専用スーツケースの角度(タスク046)。台詞(3番目 line=2)の「緑の板のとなりの青いの」に合わせて、その台詞が始まったとき緑の板のとなり(右どなり)に来る。
   それまでは、ほかの荷物と同じ向き・同じ速さでベルトをまわる(始まりから tpre 秒後に板のとなりに着く並び)。台詞が始まったら ease 秒でなめらかに板のとなりへ寄せ、
   台詞のあいだは ほかの荷物の creep 倍の速さでゆっくり進む(読めるあいだ、板のとなりにとどまる)。会話の進み方(G.ti)にだけ合わせ、時計にはよらない */
function artWrapPi(a){var W=6.283185307179586;a=a%W;if(a>Math.PI)a-=W;if(a<-Math.PI)a+=W;return a}
function artHeroTh(S,te,L,H,om){
 if(L<H.line)return H.th+om*(H.tpre-te);
 if(S.hz0==null){S.hz0=te;S.hzD=artWrapPi(om*(H.tpre-te))}
 var u=Math.max(0,Math.min(1,(te-S.hz0)/H.ease)),e=u*u*(3-2*u);
 return H.th-om*H.creep*(te-S.hz0)+S.hzD*(1-e)}
function artBelt(cf,exi,te,S){var B=cf.belt,bi=artImg(B.bags),isl=artImg(B.isl),ths=[],i,stop=false;
 for(var q=0;q<B.stopFor.length;q++)if(S&&S.vid===B.stopFor[q])stop=true;
 var ph=stop?0:te/B.period;
 for(i=0;i<B.n;i++){var th=i*6.283185307179586/B.n-6.283185307179586*ph,sn;
  if(B.hero&&i===B.hero.i){var H=B.hero,hv=S&&S.vid,hL=(typeof G!=='undefined'&&G.ti)|0;   /* 専用スーツケース(046): 受け取り前の場面だけ見える。会話で取った(hide番目の台詞)あとと、荷物を受け取ったあとの場面(nbo_bag2)では、ベルトから消える */
   if(hv!==H.vid&&H.also.indexOf(hv)<0)continue;
   if(hv===H.vid){if(hL>=H.hide)continue;th=artHeroTh(S,te,hL,H,6.283185307179586/B.period)}}
  sn=Math.sin(th);
  ths.push({i:i,sn:sn,x:2*Math.round(B.cx+B.rx*Math.cos(th)),y:2*Math.round(B.cy+B.ry*sn)})}
 var drawG=function(back){var g=ths.filter(function(o){return (o.sn<0)===back}).sort(function(a,b){return a.sn-b.sn});
  for(var k=0;k<g.length;k++){var o=g[k],lv=Math.max(0,Math.min(B.lv-1,Math.round((o.sn+1)/2*(B.lv-1))));
   ca.drawImage(bi,lv*B.cw,o.i*B.ch,B.cw,B.ch,o.x-B.ax,o.y-B.ay,B.cw,B.ch)}};
 drawG(true);ca.drawImage(isl,B.ix,B.iy);drawG(false);
 var hh254=cf.hall,rsq=function(q){if(!q||!hh254||!hh254.king||!hh254.lulu||!S||S.vid!==q.vid)return q;var r=artRS254({king:hh254.king,lulu:hh254.lulu},q);if(r!==q&&q.bub)r=Object.assign({},r,{bub:{x:q.bub.x+(r.x-q.x),y:q.bub.y+(r.by-q.by)}});var i9=r.n?artImg('npc/'+r.n+'.png'):null;if(i9&&!i9.bad&&artOKimg(i9)&&hh254.king.h){var z9=artZ1222(r.z||1,i9.naturalHeight,hh254.king.h,r.by,hh254.king.by,ARTSZ252.std*hh254.king.h/ARTSZ252.king.h,artNHead(r.n),r.n);if(z9!==(r.z||1))r=Object.assign({},r,{z:z9})}   /* 2026-12-22夜: 全身の上限(ART1222) */
 return r};
 var tr254=rsq(cf.trav),we254=rsq(cf.wet),sf254=rsq(cf.staff);   /* タスク254: 横に立つ旅行者・係員はふたりの向こう側へ(ふたりは後ろ姿のまま。横向きは歩く場面だけ) */
 if(tr254&&S&&S.vid===tr254.vid)artTrav(tr254);
 if(we254&&S&&S.vid===we254.vid)artTrav(we254);   /* 雨もりの話し相手(2026-12-14) */
 if(sf254&&S&&S.vid===sf254.vid)artPeople([sf254],exi);   /* タスク139: 手荷物の係員 */
 var hb=cf.hall,sb=(tr254&&S&&S.vid===tr254.vid&&tr254.bub)||(we254&&S&&S.vid===we254.vid&&we254.bub)||(sf254&&S&&S.vid===sf254.vid&&sf254.bub);if(sb)hb=Object.assign({},cf.hall,{bubble:sb});   /* 「…」は声のぬしの場所に(絵に出ている旅行者・係員の頭の上) */
 artHall(hb,exi,S)}
/* 場面の人(タスク047)。人は「いる」だけ(会話・採点の対象にしない)。足と影は動かさず、腰から上だけ小さく揺れる(037)。縮小は素材づくりの段階(NEAREST)で済んでいて、ここでは拡大縮小しない。
   影: 正本プレビューの楕円(幅 sw の9行。縦の半径は約4画素)。色 rgba(68,70,82,.62)(床で(196,202,210)→(117,121,131)、ベルトの縁で(128,136,148)→(90,95,107)。正本と同じ) */
var ARTSHK=[.835,.899,.949,.975,1,.975,.949,.899,.835];
/* 058: 素材パックのプレビューと同じ影(12行の楕円。shF が色の文字列ならその色、1なら黒の29%)。dep に shF:1 を付けた場面のルル・キングだけ */
function artShadowF(cx,top,sw,col){ca.fillStyle=typeof col==='string'?col:'rgba(0,0,0,.29)';for(var fr=0;fr<12;fr++){var fv=sw*Math.sqrt(1-((fr-5.5)/6)*((fr-5.5)/6));ca.fillRect(Math.round(cx-fv/2),top+fr,Math.round(fv),1)}}
function artShadowP(cx,by,sw){ca.fillStyle='rgba(68,70,82,.62)';for(var r=0;r<9;r++){var w=Math.round(sw*ARTSHK[r]);ca.fillRect(Math.round(cx-w/2),by-1+r-4,w,1)}}
function artSwayD(ph,per){return Math.floor(t*(per||1.1)+(ph||0))%2?3:0}
/* 荷物受け取りの旅行者。ベルトの右端の横。絵が読めないときは SP.traveler(コードで描いたドット絵)で同じ高さに描く */
function artTrav(T){var im=artImg('npc/'+T.n+'.png');
 if(!im.bad&&artOKimg(im)){var z=T.z||1;   /* タスク252: z=キングの頭の標準にそろえる倍率 */
  if(z!==1){artShadowP(T.x,T.by,Math.round(T.sw*z));artSwayZ(im,T.x,T.by,artSwayD(.7,.9),Math.round(im.naturalWidth*z),Math.round(im.naturalHeight*z));return}
  artShadowP(T.x,T.by,T.sw);artSway(im,T.x,T.by,artSwayD(.7,.9));return}
 var sp=SP[T.sp||'traveler'],m=sp&&sp.m&&sp.m[0];if(!m)return;var nm=m[0],px=Math.max(1,Math.round(126/nm.length));
 artShadowP(T.x,T.by,T.sw);artSpA(nm,m[1],Math.round(T.x-nm[0].length*px/2),T.by-nm.length*px,px,0)}
/* 人なし背景の場面に置く旅行者。list=[{n:'t-safari-front',x:足もとの中心,by:足もとの高さ,sw:影の幅,sit:座り(影なし。座面に足が着く)}]。端の位置に置くのは場面を入れる側 */
function artPeople(list,exi){for(var i=0;i<(list||[]).length;i++){var P=list[i],im=exi[P.n];if(!im||im.bad||!artOKimg(im))continue;
 var z=P.z||1;   /* タスク237: z=背景の人の倍率(頭をキングの頭の基準にそろえる。NEAREST) */
 if(!P.sit)artShadowP(P.x,P.by,(P.sw||Math.round(im.naturalWidth*1.2))*z);
 if(z!==1)artSwayZ(im,P.x,P.by,artSwayD(i*.37+.2,1),Math.round(im.naturalWidth*z),Math.round(im.naturalHeight*z));else artSway(im,P.x,P.by,artSwayD(i*.37+.2,1))}}
/* 機内の対面アップ(タスク048)。ふたりは座った上半身(テーブルの上端で切る)。小さく上下にゆれる。CAは右の通路側に立ち、話しているとき小さく跳ねて「…」を出す */
function artSeat(H,im,exi,S){
 var ki=im['king-idle'],li=im['lulu-idle'],kd=Math.floor(t*1.1)%2?3:0,ld=Math.floor(t*1.1+.5)%2?3:0;
 ca.save();ca.beginPath();ca.rect(0,0,AW,H.clip);ca.clip();
 (function(){var x=Math.round(H.lulu.x),y=Math.round(H.lulu.y-ld),w=Math.round(li.naturalWidth*H.lulu.s),h=Math.round(li.naturalHeight*H.lulu.s);artLit('lulu',x+w/2,y+h,w,h,function(){ca.drawImage(li,x,y,w,h)})})();
 ca.drawImage(ki,Math.round(H.king.x),Math.round(H.king.y-kd),Math.round(ki.naturalWidth*H.king.s),Math.round(ki.naturalHeight*H.king.s));
 ca.restore();
 var ci=exi[H.ca.n];if(!ci)return;var cw=Math.round(ci.naturalWidth*H.ca.s),chh=Math.round(ci.naturalHeight*H.ca.s),hop=SAYN240()&&Math.floor(t*6)%2?-4:0,cx=Math.round(H.ca.x-cw/2),cy=H.ca.by-chh+hop+(Math.floor(t*1.3)%2?-2:0);
 if(H.ca.clip){ca.save();ca.beginPath();ca.rect(0,0,AW,H.ca.clip);ca.clip()}ca.drawImage(ci,cx,cy,cw,chh);if(H.ca.clip)ca.restore();   /* 2026-12-28: 通路に立つCAの足は、手前の座席の背もたれに隠れる(前は背もたれの上に立っていた) */
 if(SAYN240())artBubble(cx+Math.round(cw*.2),cy-20)}
/* 機内食の場面(タスク048): 背景の絵そのまま。ルルが話しているとき、ルルの頭の上に「…」 */
function artMeal(M){artLitPoly('lulu',ARTMEALLULU);if(SAYL240())artBubble(M.bubble.x,M.bubble.y)}
/* 賢者の広間を描く(タスク040)。歩かない。足と影は動かさず、上半身だけ小さく揺れる(タスク037)。話しているとき「…」を出す */
function artSway(img,cx,by,d){var w=img.naturalWidth,h=img.naturalHeight,x=Math.round(cx-w/2),y=by-h,cut=Math.round(h*.58);
 ca.drawImage(img,0,0,w,cut,x,y-d,w,cut+d);   /* 上半身: 上へd画素のばす(足側は動かない) */
 ca.drawImage(img,0,cut,w,h-cut,x,y+cut,w,h-cut)}   /* 腰から下: 固定 */
/* ホテルのロビー・通常版(タスク066): 受付カウンターの向こうのスタッフ。頭と肩〜カウンターの上(clip)まで描き、腰より上だけ小さく揺れる。話しているとき「…」を出す */
function artClerk(C,exi){var im=exi[C.n];if(!im||im.bad||!artOKimg(im))return;
 artCounterNpc(im,C.x,C.top-(SAYN240()&&Math.floor(t*6)%2?3:0),C.clip,Math.floor(t*.8)%2?3:0);
 if(SAYN240()&&speaker)artBubble(C.x+Math.round(im.naturalWidth*.3),C.top-18)}
/* プールサイドのステージ(タスク066)。歌手・観客・ルル・キングを足もとの浅い順(奥→手前)に重ねて描く。足と影は動かさず、上半身だけ小さく揺れる(037)。
   歌手: 歌っていない間は正面(f)、テーマ曲が鳴っているあいだは拍ごとに歌う絵(a/b)を切りかえる。♪は歌っているあいだだけ頭の上をのぼる */
function artStage(H,exi){var L=[],sg=H.singer,fi=exi[sg.f],ai=exi[sg.a],bi=exi[sg.b],i;
 var pl=(typeof songPlaying==='function')&&songPlaying(),bn=pl&&typeof songBeatN==='function'?songBeatN():-1,sim=fi;
 if(pl)sim=[ai,fi,bi,fi][(bn>=0?bn:Math.floor(t*2))%4];   /* タスク076: 歌っているあいだは拍ごとに [歌う絵1(左向き) → 正面 → 歌う絵2(右向き) → 正面]。足もと・影は固定(037) */
 (H.people||[]).forEach(function(q,qi){var im=exi[q.n];if(!im||im.bad||!artOKimg(im))return;
  L.push({by:q.by,f:function(){artShadowP(q.x,q.by,q.sw||Math.round(im.naturalWidth*1.2));artSway(im,q.x,q.by,artSwayD(qi*.37+.2,1))}})});
 if(sim&&!sim.bad&&artOKimg(sim))L.push({by:sg.by,f:function(){artShadow(sg.x,sg.by,sg.sw||sim.naturalWidth*.6,.45);artSway(sim,sg.x,sg.by,pl?0:(Math.floor(t*.8)%2?3:0));
  if(SAYN240()&&speaker)artBubble(sg.x+Math.round(sim.naturalWidth*.3),sg.by-sim.naturalHeight-18);
  if(sg.notes&&pl){for(var nq=0;nq<3;nq++){var np2=(t*.45+nq/3)%1;ca.globalAlpha=np2<.65?1:(1-np2)/.35;ca.font='800 44px sans-serif';ca.textAlign='center';ca.textBaseline='middle';ca.lineJoin='round';ca.lineWidth=7;ca.strokeStyle='#05070f';ca.fillStyle='#ffe9a8';
   var nx2=sg.x+28+nq*30+Math.round(Math.sin(t*2+nq*2)*8),ny2=sg.by-sim.naturalHeight-16-np2*70,nc=nq%2?'♫':'♪';ca.strokeText(nc,nx2,ny2);ca.fillText(nc,nx2,ny2)}ca.globalAlpha=1}}});
 var lu=exi[H.lulu.n],kg=exi[H.king.n],ld=Math.floor(t*1.1+.5)%2?3:0,kd=Math.floor(t*1.1)%2?3:0;
 if(OUT.lvis&&lu&&!lu.bad)L.push({by:H.lulu.by,f:function(){artShadow(H.lulu.x,H.lulu.by,H.lulu.rx||29);artLit('lulu',H.lulu.x,H.lulu.by,lu.naturalWidth,lu.naturalHeight+3,function(){artSway(lu,H.lulu.x,H.lulu.by,ld)});if(SAYL240())artBubble(H.lulu.x+(H.lulu.bx||20),H.lulu.by-lu.naturalHeight-26)}});
 if(OUT.hvis&&kg&&!kg.bad)L.push({by:H.king.by,f:function(){artShadow(H.king.x,H.king.by,H.king.rx||36);artSway(kg,H.king.x,H.king.by,kd)}});
 if(H.spot)artSpot(sg,1);   /* 光の円錐と足もとの光だまり: 人物より先(下)に描く → 観客・ルル・キング・歌手を隠さない */
 L.sort(function(a,b){return a.by-b.by});for(i=0;i<L.length;i++)L[i].f();
 if(H.spot)artSpot(sg,2)}   /* キラキラ: 人物の上の空の側にだけ小さく */
/* ステージ照明(タスク076)。コード描画・単純な半透明図形だけ(shadowBlur・グラデーションは使わない。ドットの粒を潰さない)。曲が鳴っている間だけ強く、鳴っていないときは消える。拍で脈打つ。
   artSpotK = 光の強さ(0〜1。曲が鳴ると上がり、止まるとなめらかに消える)。part 1 = 光の円錐+足もとの光だまり、part 2 = キラキラ */
var artSpotK=0,artSpotT0=0;
function artSpot(sg,part){
 if(part===1){var dt=Math.min(.1,Math.max(0,t-artSpotT0));artSpotT0=t;var on=(typeof songPlaying==='function')&&songPlaying();artSpotK+=((on?1:0)-artSpotK)*Math.min(1,dt*3);if(artSpotK<.01)artSpotK=0}
 if(artSpotK<=0)return;
 var k=artSpotK,pu=(typeof songBeatPulse==='function')?songBeatPulse():0,x=sg.x,by=sg.by;
 ca.save();
 if(part===1){
  /* 円錐: 歌手の上方(y=40・幅±22)から足もと(幅±190)へ。ふたつ重ねて中心を少し濃く。透明度は控えめ(拍で少しだけ強まる) */
  ca.fillStyle='#ffe3a0';
  ca.globalAlpha=(.07+.03*pu)*k;ca.beginPath();ca.moveTo(x-22,40);ca.lineTo(x+22,40);ca.lineTo(x+190,by);ca.lineTo(x-190,by);ca.closePath();ca.fill();
  ca.globalAlpha=(.07+.04*pu)*k;ca.beginPath();ca.moveTo(x-12,40);ca.lineTo(x+12,40);ca.lineTo(x+95,by);ca.lineTo(x-95,by);ca.closePath();ca.fill();
  /* 足もとの光だまり(楕円・外と内) */
  ca.globalAlpha=.14*k;ca.beginPath();ca.ellipse(x,by,170,30,0,0,6.2832);ca.fill();
  ca.globalAlpha=(.12+.06*pu)*k;ca.beginPath();ca.ellipse(x,by,96,17,0,0,6.2832);ca.fill()}
 else{
  /* キラキラ: 位置は固定(決め打ちの配列)・星(十字のドット)。瞬き=ゆっくりの位相、脈打ち=拍。観客の頭(y>600)より上の空の側に置く */
  var S0=[[-300,-210,0],[-210,-90,1.3],[-120,-330,2.1],[-150,-170,.7],[0,-290,3.2],[-250,-60,1.9],[130,-210,4.1],[200,-120,2.6],[290,-260,.4],[340,-80,3.7],[-340,-70,5.0],[250,-70,1.1],[-170,-50,4.4],[40,-340,5.6]];   /* 歌手の体(x±110・y 484〜734)と観客の頭(y>600)には重ならない位置 */
  ca.fillStyle='#fff3c4';
  for(var i=0;i<S0.length;i++){var q=S0[i],tw=.5+.5*Math.sin(t*2.4+q[2]*2),a=(.18+.5*tw)*(.4+.6*pu)*k;if(a<.03)continue;
   var sx=Math.round(x+q[0]),sy=Math.round(by+q[1]-60),r=(i%3===0)?10:6;ca.globalAlpha=Math.min(.7,a);
   ca.fillRect(sx-1,sy-1,3,3);if(tw>.45||pu>.5){ca.fillRect(sx-r,sy,r*2+1,2);ca.fillRect(sx,sy-r,2,r*2+1)}}}
 ca.restore()}
/* 大きさを指定して描く artSway(タスク068。同梱プレビューの大きさに合わせる。NEAREST)。dw×dh=描く大きさ(素材を一様に拡大)、clipY=これより下(画面の y)は描かない(テーブルの天板で下半身が隠れる)。
   揺れていないコマ(d=0)は1回で描く(同梱プレビューと同じ画素になる)。上半身は d 画素ふくらむ(artSway と同じ)。 */
function artCat254(img,cx,by){var w=img.naturalWidth,h=img.naturalHeight,x=Math.round(cx-w/2),y=by-h,cut=Math.round(h*.58),eb=Math.round(h*.16),tb=h-Math.round(h*.31),tw=Math.round(w*.53),
 d=Math.floor(t*.9)%2?2:0,e=(t%4)<.3?3:0,tl=[0,2,4,5,4,2][Math.floor(t*2.4)%6];
 ca.drawImage(img,0,eb,w,cut-eb,x,y+eb-d,w,cut-eb+d);   /* 頭〜胸 */
 ca.drawImage(img,0,0,w,eb,x,y-d-e,w,eb+e);   /* 耳の帯 */
 ca.drawImage(img,0,cut,w,tb-cut,x,y+cut,w,tb-cut);   /* 腰〜足の上 */
 ca.drawImage(img,tw,tb,w-tw,h-tb,x+tw,y+tb,w-tw,h-tb);   /* 足もと(しっぽ以外) */
 ca.drawImage(img,0,tb,tw,h-tb,x-tl,y+tb,tw+tl,h-tb)}   /* しっぽの帯 */
function artSwayZ(img,cx,by,d,dw,dh,clipY){var w=img.naturalWidth,h=img.naturalHeight,x=Math.round(cx-dw/2),y=by-dh;
 ca.save();if(clipY){ca.beginPath();ca.rect(0,0,AW,clipY);ca.clip()}
 if(!d)ca.drawImage(img,x,y,dw,dh);
 else{var sc=Math.round(h*.58),dc=Math.round(dh*sc/h);ca.drawImage(img,0,0,w,sc,x,y-d,dw,dc+d);ca.drawImage(img,0,sc,w,h-sc,x,y+dc,dw,dh-dc)}
 ca.restore()}
/* 夢で練習する言葉(タスク229): 水晶から浮かび、ゆっくり左上へ流れて消える(1語 DWP 秒で1回、語ごとに時間をずらす)。
   いま練習している語(その番の dw)は、水晶の上で大きく金色に浮かんで止まる。文字は小さく書いて4倍(NEAREST)にするので、ほかの絵と同じドットの粒になる。
   dreamWordPos は位置だけを返す(恒常テストが node で同じ計算を確かめる) */
var DWP=9,DWZ=4,DWC={};
function dreamWordPos(i,n,te,cx,cy){var p=((te/DWP)+i/Math.max(1,n))%1,x=cx-60-p*820,y=cy-30-p*330+Math.sin(te*1.3+i*2)*18,a=p<.12?p/.12:(p>.8?(1-p)/.2:1);return {x:Math.round(x/4)*4,y:Math.round(y/4)*4,a:Math.max(0,Math.min(1,a)),p:p}}
function dreamWordImg(w,hot){var k=(hot?'1':'0')+w,c2=DWC[k];if(c2)return c2;
 try{c2=document.createElement('canvas');var g2=c2.getContext('2d'),fs=hot?14:11;g2.font='800 '+fs+'px sans-serif';var tw=Math.ceil(g2.measureText(w).width)+6;c2.width=tw;c2.height=fs+8;
  g2.font='800 '+fs+'px sans-serif';g2.textBaseline='middle';g2.textAlign='center';g2.lineJoin='round';g2.lineWidth=3;g2.strokeStyle='#120c2e';g2.strokeText(w,tw/2,(fs+8)/2);g2.fillStyle=hot?'#ffe08a':'#e9e2ff';g2.fillText(w,tw/2,(fs+8)/2)}catch(e){c2=null}
 DWC[k]=c2;return c2}
function artDreamList(){try{var S=G.scene,d=S&&S.d;if(!(d&&d.dream))return {all:[],hot:''};var T=S.turns&&S.turns[G.ti];return {all:(d.words||[]).map(function(r){return String(r[0])}),hot:(T&&T.dw)?String(T.dw):''}}catch(e){return {all:[],hot:''}}}
function artDreamWords(C){var W=artDreamList(),L=W.all.filter(function(w){return w!==W.hot}),cy=C.by-150,i,q,im;
 if(!W.all.length)return;
 ca.save();ca.imageSmoothingEnabled=false;
 for(i=0;i<L.length;i++){q=dreamWordPos(i,L.length,t,C.x,cy);im=dreamWordImg(L[i],0);if(!im||q.a<=0)continue;ca.globalAlpha=q.a*.9;ca.drawImage(im,q.x-im.width*DWZ/2,q.y-im.height*DWZ/2,im.width*DWZ,im.height*DWZ)}
 if(W.hot){im=dreamWordImg(W.hot,1);if(im){var by2=Math.round((cy-70+Math.sin(t*2)*8)/4)*4;ca.globalAlpha=1;ca.drawImage(im,C.x-im.width*DWZ/2,by2-im.height*DWZ/2,im.width*DWZ,im.height*DWZ)}}
 ca.restore();ca.globalAlpha=1}
/* 賢者の水晶(タスク116): ドット絵ふうに段で描く(グラデーションなし・赤と緑は使わない)。光の強さは DREC.glow()(声が返るあいだ強く、ふだんはほんのり) */
function artCrystal(C){
 var k=(typeof DREC!=='undefined'&&DREC.glow)?DREC.glow():.25,x=C.x,by=C.by,cy=by-104,h=36,i,dy,w,tw=Math.floor(Date.now()/380);
 function dia(cx,cyy,hh,col,al){ca.globalAlpha=al;ca.fillStyle=col;for(var q=-hh;q<hh;q+=4){var ww=Math.max(4,hh-Math.abs(q+2));ca.fillRect(cx-ww,cyy+q,ww*2,4)}ca.globalAlpha=1}
 ca.fillStyle='#4a3f66';ca.fillRect(x-26,by-8,52,8);ca.fillStyle='#6a5a3a';ca.fillRect(x-18,by-52,36,44);ca.fillStyle='#c9a03a';ca.fillRect(x-24,by-60,48,8);ca.fillStyle='#8a6e2a';ca.fillRect(x-24,by-54,48,2);
 for(i=3;i>=1;i--)dia(x,cy,h+i*14,'#9fd8ff',Math.min(.5,k*.1*(4-i)));
 dia(x,cy,h,'#2a6aa0',1);dia(x,cy,h-4,'#7fd0ff',1);dia(x-8,cy-6,h-18,'#bff0ff',.9);
 ca.fillStyle='#ffffff';ca.globalAlpha=.55+.4*k;ca.fillRect(x-12,cy-14,4,12);ca.fillRect(x-8,cy-20,4,4);ca.globalAlpha=1;
 if(k>.5){for(i=0;i<5;i++){var a=((tw+i*3)%12)/12*Math.PI*2,rr=h+22+((tw+i)%3)*8;ca.fillStyle='#e8f8ff';ca.globalAlpha=.8;ca.fillRect(Math.round(x+Math.cos(a)*rr)-2,Math.round(cy+Math.sin(a)*rr)-2,4,4);ca.globalAlpha=1}}
}
/* 2026-12-22夜(キング実機「再訪すると誰もいない」): 絵を描く途中で例外が1つ出ると、描画のくり返し(frame)ごと止まり、そのあとの場面も全部「背景だけ」になっていた。
   例外が出ても描画のくり返しは止めない(その1コマだけあきらめる)。出た例外は window.__ARTERR に数えて、恒常テスト(test_people1222.py)が 0 を確かめる */
window.__ARTERR={n:0,last:''};
(function(){var f0=ARTframe;ARTframe=function(S,A0,dt){try{return f0(S,A0,dt)}catch(e){try{window.__ARTERR.n++;window.__ARTERR.last=String(e&&e.message||e).slice(0,160)+' @'+String(S&&S.vid||'');for(var i=0;i<8;i++)ca.restore();ca.globalAlpha=1}catch(e2){}return true}}})();
function artHall(H,exi,S){var g=H.globe,gi=g&&artImg(g.img);
 if(H.crystal)artCrystal(H.crystal);
 if(H.words&&H.crystal)artDreamWords(H.crystal);
 if(g&&artOKimg(gi)){var f=Math.floor(t/(g.period/g.n))%g.n;ca.drawImage(gi,f*g.fw,0,g.fw,g.fw,g.x,g.y,g.fw*g.z,g.fw*g.z)}   /* 球だけ回す(NEAREST。ぼかさない) */
 var sg=H.sage&&exi[H.sage.n],lu=exi[H.lulu.n],kg=exi[H.king.n],sd=Math.floor(t*.8)%2?3:0,ld=Math.floor(t*1.1+.5)%2?3:0,kd=Math.floor(t*1.1)%2?3:0;
 if(sg){artShadow(H.sage.x,H.sage.by,sg.naturalWidth*.6,.45);artSway(sg,H.sage.x,H.sage.by,sd);
  if(SAYN240()&&speaker)artBubble(H.sage.x+Math.round(sg.naturalWidth*.3),H.sage.by-sg.naturalHeight-18);
  /* 歌っているあいだ(テーマ曲が鳴っているあいだ)だけ、音符が歌手の頭の上をのぼって消える(タスク049) */
  if(H.notes&&typeof songPlaying==='function'&&songPlaying()){for(var nq=0;nq<3;nq++){var np2=(t*.45+nq/3)%1;ca.globalAlpha=np2<.65?1:(1-np2)/.35;ca.font='800 44px sans-serif';ca.textAlign='center';ca.textBaseline='middle';ca.lineJoin='round';ca.lineWidth=7;ca.strokeStyle='#05070f';ca.fillStyle='#ffe9a8';
   var nx2=H.sage.x+28+nq*30+Math.round(Math.sin(t*2+nq*2)*8),ny2=H.sage.by-sg.naturalHeight-16-np2*70,nc=nq%2?'♫':'♪';ca.strokeText(nc,nx2,ny2);ca.fillText(nc,nx2,ny2)}ca.globalAlpha=1}}
 else if(H.clerk)artClerk(H.clerk,exi);
 else if(H.staff&&artGateStaff(H.staff,exi,S)){}
 else if(H.bubble&&SAYN240()&&speaker)artBubble(H.bubble.x,H.bubble.y);   /* 相手を絵に出さない場面(羽田のゲート): 声のぬしの場所に「…」 */
 var fc=H.fc253,fk=fc&&artImg('room-king-walk-b.png'),fl=fc&&artImg('room-lulu-walk-b.png');if(fc&&!(artOKimg(fk)&&artOKimg(fl)))fc='';   /* タスク253: 横向き(頭は後ろ姿と同じ大きさ=高さ×ARTSIDE253) */
 if(fc){var lh5=Math.round((H.lulu.h||lu.naturalHeight)*ARTSIDE253),kh5=Math.round((H.king.h||kg.naturalHeight)*ARTSIDE253);
  if(OUT.lvis){artShadow(H.lulu.x,H.lulu.by,H.lulu.sh||H.lulu.rx||29);artLit('lulu',H.lulu.x,H.lulu.by,Math.round(fl.naturalWidth*lh5/fl.naturalHeight),lh5+3,function(){artSide253(fl,H.lulu.x,H.lulu.by,ld,lh5,fc==='L')});if(SAYL240())artBubble(H.lulu.x+(H.lulu.bx||20),H.lulu.by-lh5-26)}
  if(OUT.hvis){artShadow(H.king.x,H.king.by,H.king.sh||H.king.rx||36);artSide253(fk,H.king.x,H.king.by,kd,kh5,fc==='R')}return}
 if(OUT.lvis){if(H.lulu.h){if(H.lulu.sh)artShadow(H.lulu.x,H.lulu.by,H.lulu.sh);artLit('lulu',H.lulu.x,H.lulu.by,H.lulu.w,H.lulu.h+3,function(){artSwayZ(lu,H.lulu.x,H.lulu.by,ld,H.lulu.w,H.lulu.h)});   /* 大きさ指定の後ろ姿(077b): 影なし・素材を拡大して置く(dep の w/h と同じ作法) */
   if(SAYL240())artBubble(H.lulu.x+(H.lulu.bx||20),H.lulu.by-H.lulu.h-26)}
  else{artShadow(H.lulu.x,H.lulu.by,H.lulu.rx||29);artLit('lulu',H.lulu.x,H.lulu.by,lu.naturalWidth,lu.naturalHeight+3,function(){artSway(lu,H.lulu.x,H.lulu.by,ld)});
  if(SAYL240())artBubble(H.lulu.x+(H.lulu.bx||20),H.lulu.by-lu.naturalHeight-26)}}
 if(OUT.hvis){if(H.king.h){if(H.king.sh)artShadow(H.king.x,H.king.by,H.king.sh);artSwayZ(kg,H.king.x,H.king.by,kd,H.king.w,H.king.h)}
  else{artShadow(H.king.x,H.king.by,H.king.rx||36);artSway(kg,H.king.x,H.king.by,kd)}}}
/* チケット売り場を描く(タスク041)。歩かない。足と影は動かさず、上半身だけ小さく揺れる(037)。係員は話しているとき「…」を出す。
   航路の地図(route)は、窓口の「線を引く」会話(bg:'rtmap')のあいだだけ。描けなければ、航路入りの静止画に切りかえる。会話の進み方には一切かかわらない(時間だけで動く) */
/* タスク225: 出発ゲートの係員(全身・正面)。話し相手(SP のキー)ごとの絵を sp から選ぶ。skip の場面・絵の無い話者は描かない(false を返し、従来の「…」だけになる) */
function artGateStaff(St,exi,S){var k=artSpKey(),n=k&&St.sp[k],v=String(S&&S.vid||'');if(!n||(St.skip||[]).indexOf(v)>=0)return false;
 var im=exi[n];if(!im||im.bad||!artOKimg(im))return false;var z=St.z||1,w=Math.round(im.naturalWidth*z),h=Math.round(im.naturalHeight*z),sd=Math.floor(t*.8)%2?3:0;
 artShadowP(St.x,St.by,Math.round(w*1.1));artSwayZ(im,St.x,St.by,sd,w,h);
 if(SAYN240()&&speaker)artBubble(St.x+Math.round(w*.3),St.by-h-18);return true}
function artTicket(H,exi,S){
 var rt=!!(S.d&&S.d.bg==='rtmap');
 if(rt&&!S.rtFail){try{ca.save();artRoute(H.route,S);ca.restore()}catch(e){S.rtFail=1;try{ca.restore()}catch(e2){}ca.globalAlpha=1}}
 if(rt&&S.rtFail){var fb=artImg(H.bgFix);if(artOKimg(fb))ca.drawImage(fb,0,0)}
 var star=!!(S.d&&(artSpKey()==='desk_star'||/_star$/.test(String(S.vid||''))));   /* スター側の場面は女性の係員(タスク044) */
 var cl=exi[(H.by&&H.by[artSpKey()])||(star&&H.clerkS?H.clerkS.n:H.clerk.n)],   /* by=話し相手ごとの正式な絵(タスク139) */lu=exi[H.lulu.n],kg=exi[H.king.n],sd=Math.floor(t*.8)%2?3:0,ld=Math.floor(t*1.1+.5)%2?3:0,kd=Math.floor(t*1.1)%2?3:0;
 /* 係員: 足もとはカウンターの向こうに隠れる。頭と肩〜カウンターの高さまでを描き、腰より上だけ上へ伸び縮み */
 var cw=cl.naturalWidth,chh=cl.naturalHeight,cx=Math.round(H.clerk.x-cw/2),cut=Math.round(chh*.58),vis=H.clerk.clip-H.clerk.top;   /* vis=見える高さ(カウンターの高さまで) */
 ca.drawImage(cl,0,0,cw,Math.min(cut,vis),cx,H.clerk.top-sd,cw,Math.min(cut,vis)+sd);
 if(vis>cut)ca.drawImage(cl,0,cut,cw,vis-cut,cx,H.clerk.top+cut,cw,vis-cut);
 if(SAYN240()&&speaker)artBubble(H.clerk.x+Math.round(cw*.3),H.clerk.top-18);
 if(OUT.lvis){artShadow(H.lulu.x,H.lulu.by,56);artLit('lulu',H.lulu.x,H.lulu.by,lu.naturalWidth,lu.naturalHeight+3,function(){artSway(lu,H.lulu.x,H.lulu.by,ld)});
  if(SAYL240())artBubble(H.lulu.x+20,H.lulu.by-lu.naturalHeight-26);
  if(luHelp){ca.fillStyle='#e8452c';ca.font='800 26px sans-serif';ca.textAlign='center';ca.textBaseline='middle';ca.fillText('♪',H.lulu.x+Math.round(lu.naturalWidth*.5),H.lulu.by-lu.naturalHeight-12)}}
 if(OUT.hvis){artShadow(H.king.x,H.king.by,70);artSway(kg,H.king.x,H.king.by,kd)}}
/* ---- 壁の地図に航路を引く(タスク041): 場面の進み(S.rf=ここまで引いた本数 / S.rn=この会話で引く本数 / S.rt=その始まりの時刻)に合わせて、1区間ずつ ----
   小さい飛行機が今の区間を飛び、点線を引く。着いた都市の印が光る。もどる線(rn>=6)は、青い点線が少し進んで止まり、✕が点滅(赤は使わない) */
var RTP=null;
function rtPath(R,i){var sg=R.segs[i],A=R.cities[sg[0]],B=R.cities[sg[1]],ax=A[0],ay=A[1],bx=B[0]+sg[2],by=B[1],dx=bx-ax,dy=by-ay,L=Math.sqrt(dx*dx+dy*dy)||1,nx=-dy/L,ny=dx/L;
 if(ny>0){nx=-nx;ny=-ny}var h=L*.16,qx=(ax+bx)/2+nx*h,qy=(ay+by)/2+ny*h,pts=[],cum=[0],k,N=80,px=ax,py=ay;
 for(k=0;k<=N;k++){var u=k/N,w=1-u,x=w*w*ax+2*w*u*qx+u*u*bx,y=w*w*ay+2*w*u*qy+u*u*by;pts.push([x,y]);if(k){cum.push(cum[k-1]+Math.sqrt((x-px)*(x-px)+(y-py)*(y-py)))}px=x;py=y}
 return {pts:pts,cum:cum,len:cum[N]}}
function rtAt(P,s){var c=P.cum,n=c.length-1,k=0;while(k<n-1&&c[k+1]<s)k++;var u=c[k+1]>c[k]?(s-c[k])/(c[k+1]-c[k]):0;u=Math.max(0,Math.min(1,u));
 var a=P.pts[k],b=P.pts[k+1];return [a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u]}
function rtWrap(R,x){var W=R.x1-R.x0;while(x<R.x0)x+=W;while(x>=R.x1)x-=W;return x}
var PLANE=[[10,0,3,1],[8,1,6,1],[3,2,16,2],[0,2,3,1],[2,4,16,1],[7,5,6,1],[9,6,3,1],[1,1,2,1],[0,0,2,1]],PLCOL=['#f4f1e8','#f4f1e8','#f4f1e8','#c8522f','#8fb4c0','#f4f1e8','#f4f1e8','#c8522f','#c8522f'];
function rtPlane(x,y,face){var p=3,W=19;for(var i=0;i<PLANE.length;i++){var r=PLANE[i],rx=face>0?r[0]:W-r[0]-r[2];ca.fillStyle=PLCOL[i];ca.fillRect(Math.round(x-W*p/2+rx*p),Math.round(y-4*p+r[1]*p),r[2]*p,r[3]*p)}}
var RING=['..XXXXX..','.XX...XX.','XX.....XX','X...o...X','X..ooo..X','X...o...X','XX.....XX','.XX...XX.','..XXXXX..'];
function rtCity(x,y,lit,since){var p=3,s=9*p,r,c;
 if(lit&&since>=0&&since<1.4){var g=Math.floor(since*6)%2,k=since<.7?1:0,o=(2+Math.floor(since*8))*p+(g?p:0);ca.globalAlpha=Math.max(.2,1-since/1.4);
  for(r=0;r<9;r++)for(c=0;c<9;c++){if(RING[r].charAt(c)!=='X')continue;var dx=(c-4)*(p+o/4),dy=(r-4)*(p+o/4);ca.fillStyle='#ffb02e';ca.fillRect(Math.round(x+dx-p/2),Math.round(y+dy-p/2),p,p)}ca.globalAlpha=1}
 for(r=0;r<9;r++)for(c=0;c<9;c++){var ch=RING[r].charAt(c);if(ch==='.')continue;ca.fillStyle=lit?(ch==='X'?'#c9730e':'#ffd36a'):'#c98a22';ca.fillRect(Math.round(x-s/2+c*p),Math.round(y-s/2+r*p),p,p)}}
function artRoute(R,S){
 if(window.__artRouteBreak)throw new Error('route break');
 if(!RTP){RTP=R.segs.map(function(s,i){return rtPath(R,i)})}
 var rf=S.rf||0,rw=S.rn||0,rn=Math.min(rw,R.segs.length),e=(S.rt!=null)?t-S.rt:0,D=R.D,SP=R.sp,i,k,head=null,face=-1,ci={};
 ca.globalAlpha=1;
 for(i=0;i<R.segs.length;i++){var f=0;if(i<rf)f=1;else if(i<rn)f=Math.max(0,Math.min(1,(e-(i-rf)*D)/D));if(f<=0)break;
  var P=RTP[i],sg=R.segs[i],S0=f*P.len;
  for(var s=SP*.5;s<=S0;s+=SP){var q=rtAt(P,s);ca.fillStyle='#d98a1c';ca.fillRect(Math.round(rtWrap(R,q[0]))-4,Math.round(q[1])-1,8,3);ca.fillRect(Math.round(rtWrap(R,q[0]))-1,Math.round(q[1])-4,3,8)}
  var hp=rtAt(P,S0),h2=rtAt(P,Math.max(0,S0-6));head=[rtWrap(R,hp[0]),hp[1]];if(Math.abs(hp[0]-h2[0])>.5)face=hp[0]>h2[0]?1:-1;
  if(f>=1){ci[sg[1]]=(i<rf)?99:(e-(i-rf+1)*D)}}
 /* 都市の印: 出発地は最初から光り、着いた都市は光る(着いてすぐは光の輪がまたたく) */
 var A=R.cities;rtCity(A.tok[0],A.tok[1],true,99);
 for(var kc in ci){rtCity(A[kc][0],A[kc][1],true,ci[kc])}
 /* 区間の番号の札(089): 線を半分引いたところで、その区間の番号(1〜16)が出る。引いた番号は残る。札は区間の中ほどか、R.tag の位置(札が重なるところ)。札の位置が線から離れるときは、細い線でつなぐ */
 var mv=0;
 for(i=0;i<R.segs.length;i++){var f2=0;if(i<rf)f2=1;else if(i<rn)f2=Math.max(0,Math.min(1,(e-(i-rf)*D)/D));if(f2>0)mv=i+1;if(f2<.5)continue;
  var mp=rtAt(RTP[i],RTP[i].len*.5),mx=rtWrap(R,mp[0]),my=mp[1],tg=R.tag&&R.tag[i+1],tx=tg?tg[0]:mx,ty=tg?tg[1]:my-26;
  if(tg||Math.abs(tx-mx)+Math.abs(ty-my)>30){ca.strokeStyle='#6e4c2c';ca.lineWidth=3;ca.beginPath();ca.moveTo(mx,my);ca.lineTo(tx,ty);ca.stroke()}
  var pop=(i>=rf&&f2<1)?1.2:1,rr=19*pop;
  ca.fillStyle='#6e4c2c';ca.beginPath();ca.arc(tx,ty,rr+3,0,6.2832);ca.fill();ca.fillStyle='#fff7dc';ca.beginPath();ca.arc(tx,ty,rr,0,6.2832);ca.fill();
  ca.fillStyle='#6e4c2c';ca.font='900 '+Math.round(24*pop)+'px sans-serif';ca.textAlign='center';ca.textBaseline='middle';ca.fillText(String(i+1),tx,ty+1)}
 /* 数えるカウンター(089): 左下に「移動 n/16」、寄港を数えている会話では右に「寄港 m/15」。大きい数字で、いくつまで数えたかが見える */
 function plaque(x,label,n,mx2){ca.fillStyle='#6e4c2c';ca.fillRect(x-4,358,208,122);ca.fillStyle='#f4ecd0';ca.fillRect(x,362,200,114);
  ca.fillStyle='#8a7b55';ca.font='800 28px sans-serif';ca.textAlign='left';ca.textBaseline='alphabetic';ca.fillText(label,x+12,396);
  ca.fillStyle='#c9730e';ca.font='900 62px sans-serif';ca.fillText(n+'/'+mx2,x+12,460)}
 if(mv>0)plaque(350,'MOVES',mv,16);
 if(S.stp>0)plaque(850,'STOPS',S.stp,15);
 /* 小さい飛行機: いま飛んでいる区間の先頭。どこも引いていないときは羽田で待つ */
 if(!head)head=[A.tok[0],A.tok[1]];
 rtPlane(head[0],head[1]-14+(Math.floor(t*3)%2?-1:0),face)}

/* ============================================================
   ナイロビ出発まわり(タスク054): チェックイン・保安検査・免税店・ラウンジ・ゲートの新しい背景(1536×960・人なし)
   描く順: 背景 → 動く別素材(fx) → 相手(カウンター越し) → 人(座る人・立つ旅行者・ルル・キングを足もとの高さの順) → 手前の覆い(after)
   - fx: still=止まった重ね絵 / strip=コマ切り替え(NEAREST) / clock=時計の針(3つ) / shuttle=ベルトを1個だけ横へ(両はしのカウンターに隠れる)
         / queue=トレイが列でベルトを流れる(両はしで切る) / plane=窓の外の飛行機(ゆっくり横へ。柱の手前には出ない)
   - 人は 047 の artSway(足と影は固定・上半身だけ小さく揺れる)。座る人(sit)は影なし。
   - npcS: 話し相手(SP のキー)→ 絵。文字列=カウンター越しの係員(頭と肩だけ。clerk の top〜clip で切って下は描かない)。{p:'id'}=座る人のひとりが話し相手。{n,x,by,sw}=立つ人
   - 相手を絵に出さない声だけの場面(電話・アナウンス)は bubble の位置に「…」 */
function artDepImgs(D){var a=[];if(D.fore)a.push(D.fore);(D.fx||[]).forEach(function(f){if(f.img)a.push(f.img)});(D.people||[]).forEach(function(q){if(q.after)a.push(q.after.img)});return a}
/* タスク138: 室内の大きさ(×2)の相手が立つ場面では、ふたりも室内の大きさの後ろ姿(tk-)で出す(以前は ×1 のままで、相手の頭がキングの約2倍だった)。相手の絵はそのまま */
var ART_BIG={'o2-front-officer-blue':1,'o2-front-officer-green-1':1,'o-front-woman-blonde-suit':1,'o-front-woman-blonde-coat':1,'hnl-snorkeler-front':1,'hnl-malasada-clerk-front':1,'hnl-sunset-traveler-front':1,'n145h114-z_info2':1,'n145h114-z_shop':1,'n145h114-z_window':1,'n145h114-z_board':1,'n147h114-cust':1,'n147h114-board':1,'n147h114-ticket':1,'n153h114-guide':1,'n153h114-front':1,'n153h114-check':1,'n150h114-h_front':1,'n152h114-rail':1,'n152h114-pier':1,'n152h114-tax':1,'n151h114-quar':1,'n151h114-check':1,'n151h114-board':1};   /* タスク147: ニューヨークの専用絵(頭114px)も同じ扱い。差し替え前の汎用(o2-/blonde-suit)と頭の高さが同じなので、ふたりも大きい後ろ姿のまま */
function artDepBig(D,v){return !!(v&&typeof v==='object'&&ART_BIG[v.n]&&D.king&&D.king.n==='hall-king-back'&&!D.king.h)}
function artDepNames(D){var a=[];for(var bk0 in (D.npcS||{}))if(artDepBig(D,D.npcS[bk0])){a.push(TLU,TKG);break}
 ['lulu','king'].forEach(function(k){if(D[k])a.push(D[k].n)});(D.people||[]).forEach(function(q){a.push(q.n)});
 if(D.npcS)for(var k in D.npcS){var v=D.npcS[k];if(typeof v==='string')a.push(v);else if(v&&v.n)a.push(v.n)}return a}
function artFx(f,te,bg){var im=f.img?artImg(f.img):null,i,k;
 if(im&&(im.bad||!artOKimg(im)))return;
 if(f.k==='still'){ca.drawImage(im,f.x,f.y)}
 else if(f.k==='strip'){var fr=Math.floor((t+(f.ph||0))/f.every)%f.n;ca.drawImage(im,fr*f.fw,0,f.fw,f.fh,f.x,f.y,f.fw,f.fh)}
 else if(f.k==='fauna'){   /* 動物(タスク058): 影(背景を0.75倍に。12行の楕円)→ 上半身だけ小さく揺れる動物。per=周期の秒数・amp=揺れの画素 */
  var fw=im.naturalWidth,fA=(f.sw||fw)/2,fcx=f.sx!=null?f.sx:f.x,fr,fv;ca.fillStyle='rgba(0,0,0,.25)';
  for(fr=0;fr<12;fr++){fv=2*fA*Math.sqrt(1-((fr-5.5)/6)*((fr-5.5)/6));ca.fillRect(Math.round(fcx-fv/2),f.by-8+fr,Math.round(fv),1)}
  artSway(im,f.x,f.by,Math.floor(t*f.per+(f.x%7)*.31)%2?f.amp:0)}
 else if(f.k==='clock'){var cn=Math.floor(t/f.every);for(i=0;i<f.c.length;i++){var fc=(cn+(f.off[i]||0))%f.n;ca.drawImage(im,fc*f.fw,0,f.fw,f.fh,f.c[i][0]-f.fw/2,f.c[i][1]-f.fh/2,f.fw,f.fh)}}
 else if(f.k==='shuttle'){   /* ベルトの上の荷物1個。左のカウンターの奥から出て右のカウンターの奥へ消え、wait 秒あいてまた出てくる */
  var W=f.x1-f.x0+f.w,mv=W/f.v,u=(te%(mv+f.wait))*f.v;if(u>W)return;
  ca.save();ca.beginPath();ca.rect(f.x0,f.by-f.h-4,f.x1-f.x0,f.h+8);ca.clip();ca.drawImage(im,2*Math.round((f.x0-f.w+u)/2),f.by-f.h);ca.restore()}
 else if(f.k==='queue'){   /* トレイ(と中身)が列でベルトを流れる。x0〜x1の外は描かない(機械に入る・出てくる)。large=112×96のコマ(トレイの底は y=86)、small=88×60のコマ(底は y=58) */
  var L=f.x1-f.x0+f.gap,p;ca.save();ca.beginPath();ca.rect(f.x0,f.by-100,f.x1-f.x0,104);ca.clip();
  for(i=0;i<f.items.length;i++){var it=f.items[i],sm=it.s?1:0,cw=sm?88:112,ch=sm?60:96,bt=sm?58:86;
   p=((it.x-f.x0+f.v*te)%L+L)%L+f.x0-cw;ca.drawImage(im,it.c*cw,sm?96:0,cw,ch,2*Math.round(p/2),f.by-bt,cw,ch)}ca.restore()}
 else if(f.k==='plane'){   /* 窓の外の飛行機(1536×960の重ね絵)。左へゆっくりタキシング(機首が左)。両はしでフェード。柱・窓の桟の手前には出ない(front=背景から柱を描き直す) */
  var T=f.span/f.v,P=T+f.pause,u2=te%P;if(u2>T)return;var a=Math.max(0,Math.min(1,u2/f.fade,(T-u2)/f.fade));
  ca.save();ca.beginPath();ca.rect(f.clip[0],f.clip[1],f.clip[2],f.clip[3]);ca.clip();ca.globalAlpha=a;ca.drawImage(im,2*Math.round((f.dx0-f.v*u2)/2),0);ca.globalAlpha=1;
  for(k=0;k<f.front.length;k++){var r=f.front[k];ca.drawImage(bg,r[0],r[1],r[2],r[3],r[0],r[1],r[2],r[3])}ca.restore()}}
/* カウンター越しの相手: 頭と肩〜カウンターの高さ(clip)まで。腰より上だけ小さく伸び縮み(037)。下は描かない */
function artCounterNpc(img,x,top,clip,d,z){var w=img.naturalWidth,h=img.naturalHeight,cut=Math.round(h*.58),vis=clip-top;
 if(z&&z!==1){var dw=Math.round(w*z),dx=Math.round(x-dw/2),dc=Math.round(cut*z),sv=vis/z;   /* タスク237: z=倍率(頭をそろえる。NEAREST)。見える高さは clip まで */
  ca.drawImage(img,0,0,w,Math.min(cut,sv),dx,top-d,dw,Math.min(dc,vis)+d);if(vis>dc)ca.drawImage(img,0,cut,w,sv-cut,dx,top+dc,dw,vis-dc);return}
 var cx=Math.round(x-w/2);
 ca.drawImage(img,0,0,w,Math.min(cut,vis),cx,top-d,w,Math.min(cut,vis)+d);if(vis>cut)ca.drawImage(img,0,cut,w,vis-cut,cx,top+cut,w,vis-cut)}
/* タスク142: 頭が約140pxになる倍率。素材の頭の高さは約56px(w-・t-・o-front-officer 系)、o2-系は118px、o-front-woman-blonde-suit は112px */
function artHeadZ(n){var m=/^n(?:1(?:39|45|46|47|50|52|53|51)|254)h(\d+)-/.exec(n);if(m)return Math.round(14000/(+m[1]))/100;return /^o2-/.test(n)?1.2:(n==='o-front-woman-blonde-suit'||n==='o-front-woman-blonde-coat')?1.25:/^hnl-(?:snorkeler|malasada-clerk|sunset-traveler)-front$/.test(n)?.92:2.5}
/* タスク172(キングの決定 2026-12-11): 人物の大きさは「頭で合わせる。全身では合わせない」(タスク131)に戻す。タスク170の「全身でキングの1.04倍」は廃止。
   キングと同じ足もとの線(|足もとの差|≤ARTFIT.dy)に立つ話し相手は、頭の大きさ(帽子の上端〜あご。後ろ向きはえりまで)がキングの頭の ARTFIT.r 倍(1.05＝1.0〜1.1の中央)になる倍率で描く。
   大きすぎる人は縮め、小さすぎる人は広げる(足もと起点。絵は作り直さない)。座る人・カウンター越し(clerk)・奥に立つ人(60px超奥)・背景の人(npcS に入っていない人)は今までどおり。
   頭px は素材の値: ファイル名の h<頭px>(n1xx/fr19)・n131-=70・下の表。キングの頭px も素材の値(後ろ姿 tk=108・hall=54・正面 room=140・wide=70)。出どころはタスク138/142の実測表(test_task142.py) */
function artNHead(n){n=String(n||'').split('/').pop().replace(/\.png.*$/,'');var m=/^(?:n\d+|fr19)h(\d+)-/.exec(n);if(m)return +m[1];if(ARTNHEAD[n])return ARTNHEAD[n];if(/^n144-r_/.test(n))return 25;if(/^n131-rvn-/.test(n))return 56;if(/^n131-/.test(n))return 74;if(/^n131s-/.test(n))return 25;if(/^(?:t|w)-(?!.*-sit-)(?!.*-back(?:-|$)).*front/.test(n)||/-keeper$/.test(n))return 56;return 0}   /* n131: prep_npc131.py の目標(ドーハ74・ロヴァニエミ係員56)。汎用の前向きの立ち絵 t-/w-・店番(keeper)は56(146〜153の差し替え版 h56 と同じ頭) */
function artKHead(D,big,kimg){var K=D.king,n=big?TKG:K.n,hp=ARTKHEAD[n];if(!hp)return 0;   /* キングの頭の表示px: 大きさ指定(h)があれば その高さ÷素材の高さ(kimg=描くキングの絵)、なければ s(既定1) */
 if(K.h&&!big){if(!kimg||kimg.bad||!kimg.naturalHeight)return 0;return hp*K.h/kimg.naturalHeight}return hp*(big?1:(K.s||1))}
function artIsPt(D,q){if(!q.id||!D.npcS)return false;for(var k in D.npcS){var v=D.npcS[k];if(v&&typeof v==='object'&&v.p===q.id)return true}return false}
function artFitZ(D,q,im,qz,isP,big,kimg){var z=artFitZ0(D,q,im,qz,isP,big,kimg);return(z&&(q.z1||/^n254h/.test(q.n)))?1:z}   /* タスク254: アテネの新人物は その背景でのキングの頭×1.098 に作ってある(ファイル名の h○○)→ ちょうど倍率1で描く(粒が1列落ちたり潰れたりしない) */
function artFitZ0(D,q,im,qz,isP,big,kimg){
 if(D.king&&!q.sit&&D.hz253!=null&&(q.by||0)<(D.king.by||0)-ARTFIT.dy){var kh3=artKHead(D,big,kimg),hp3=artNHead(q.n);   /* タスク253: キングより奥(60px超)に立つ人は、地平線(hz253)からの距離の比で小さくする(話し相手=その大きさ、ほかの人=それより大きくしない) */
  if(kh3&&hp3){var off3=(D.king.by||0)-(q.by||0),dk=Math.max(off3>150?.75/ARTFIT.r:.85/ARTFIT.r,Math.min(1,((q.by||0)-D.hz253)/((D.king.by||0)-D.hz253))),z3=Math.round(kh3*ARTFIT.r*dk/hp3*1000)/1000;if(off3>150&&kh3*ARTFIT.r*dk>120)z3=Math.round(120/hp3*1000)/1000;   /* 下限はタスク237の決めごと(60〜150px奥=0.85倍・それより奥=0.75倍)、窓口の向こうは頭120px以下 */if(isP)return z3;if(qz&&qz>z3)return z3}}
 if(!D.king||!isP||q.sit||Math.abs((q.by||0)-(D.king.by||0))>ARTFIT.dy)return qz;
 var kh=artKHead(D,big,kimg),hp=artNHead(q.n);if(!kh||!hp)return qz;
 return Math.round(kh*ARTFIT.r/hp*1000)/1000}
/* タスク253(キング指摘 2026-12-16「キングとルルが店員に背を向けて立っている」): 話し相手がふたりの左か右に立つ場面は、ふたりとも相手の方を向く。
   横向きの絵 = 歩きの絵の足をそろえたコマ(room-king-walk-b=左向き・room-lulu-walk-b=右向き。反対向きは左右反転)。頭の大きさは後ろ姿と同じ(後ろ姿 108/229 ÷ 横向き 102/204 = 0.943)。
   「横に立つ」= 座っていない・キングより120px以上奥でない・ルル−60〜キング+60 の外。話している相手が横ならその向き。キング・ルルが話す番は、ずっと描かれている相手(people)が片側だけに立つならその向き(話す番だけ出る相手は、その番だけ向く)。
   窓口・カウンターの向こうの人(clerk)は相手の正面に立つので後ろ姿のまま */
var ARTSIDE253=0.943;
/* タスク254(キング指摘 2026-12-17「全部横向きになった。後ろ向き多めに」): 立って話す場面の向きは後ろ向きが基本(画面の情報量を増やさず、プレイヤーを英語に向かわせる)。
   横向き(room-king-walk-b)は歩いている場面だけ。正面(room-king-idle)は相手の顔が見える必要がある場面だけ。
   話し相手がふたりの横(同じ足もとの線)に立つと、後ろ姿のふたりが相手に背を向けて見える → ふたりの向こう側(奥)へ相手を立たせ直す(ふたりの前に相手がいる形)。
   artRS254 = 相手の立ち位置を奥へ(座る相手・すでに奥にいる相手・カウンター越しは動かさない)。3つの経路(artDep・部屋の spr・ベルトの旅行者/係員)から呼ぶ。数値は下の ART254GAP/DX/MIN/NEAR の1か所。 */
var ART254GAP=60,ART254DX=260,ART254MIN=150,ART254NEAR=20;
/* 2026-12-22夜(キング実機・ドーハ到着「相手の人物がキング・ルルより一回り大きく見える。背景のカウンター・車・椅子と比べても大きい。大きさは絶対値ではなく背景の物と比べて決める。足のラインも床に合わせる」):
   立って話す相手(カウンター越し・座る人・背景の人は別)の全身に上限を足す。数値は ART1222 の1か所。
   ・同じ足もとの線に立つ相手: 全身はキングの cap(1.1)倍まで(キング 2026-11-18「大人はキングの約1.1倍」)。
   ・ふたりより奥に立つ相手(タスク254で 60px 奥へ立たせ直した相手など): 奥のぶん上限を下げ、back(60)px 以上奥では capBack(1.0)倍まで = 画面の上でキングより背が高くならない
     (前は、奥に立たせ直しても大きさはそのままで、足もとが 60px 上・全身も 1.1〜1.5倍だったので、一回り大きく見えていた。頭でそろえる決まり(タスク172)だと、足の長い絵の人ほど全身が大きくなる)。
   ・上限より小さい相手は、そのまま(小さくしない)。縮めても、相手の頭はキングの頭の head(0.8)倍より小さくしない。
   仕上げの絵の人物(下の ART1222KEEP)と、英語スクールの先生(絵の名前が @ で始まる)は対象外(教室は人物を大きくする決まり=タスク213。先生の倍率は teacher_data.zoom)。
   gap254(場面ごと): 奥の床がせまい背景は、立たせ直す奥行きを 60px より浅くできる(回転台・車道の上に立たせない)。 */
var ART1222={cap:1.1,capBack:1,back:60,head:.8};
/* 2026-12-23(キング実機・ドーハ入国審査「こびとみたいなのが変。キングたちは大きくて、窓口の人はこびと」): 到着の組の場面(trip.js の <都市>_arr と、空港の寄り道の到着側)の人物の大きさの決まり。
   数字はこの ART1223 の1か所(恒常テスト tests/test_arrsize1223.py がここを読んで、到着の場面の全人物を数える。測る道具は tests/audit1223/arr_measure.py)。
   stand   立って話す相手・窓口に立つ人: 全身がキングの 0.9〜1.15 倍
   booth   窓口・カウンターの向こうで頭と肩だけ見える人: 頭がキングの頭の 0.9〜1.1 倍(頭だけ小さく浮いて見える形にしない。肩まで見せる)
   bgSame  背景の人(話しかけない人)で、キングと同じ床の線(足もとの差 same px 以内)に立つ人: 全身がキングの 0.85〜1.1 倍
   bgFar   背景の人で、奥にいる人: 少し小さくてよいが、全身がキングの 0.65 倍より小さい大人は置かない(置くなら大きくするか外す)。弱く見せたいときは色・動きで弱める(大きさで弱めない)
   大きさは、背景の窓口・カウンター・ドア・椅子・床の線との比で測る(ARTBG253)。足裏は、その人が立つ床の線に合わせる。
   ART1222(立って話す相手の全身の上限 1.1)・ARTBG253(背景ごとの倍率)・crowdZ(並ぶ人の倍率)はそのまま使う。奥に立つ話し相手が hz253 で 0.9 倍より小さくなる場面は、その人に fl1223(全身の下限)を付ける。
   仕上げの絵の人物(ART1222KEEP)はコードで拡大・縮小しない(範囲の外の人は、絵の作り直しとして報告する。一覧はテストの KNOWN) */
var ART1223={stand:[.9,1.15],booth:[.9,1.1],bgSame:[.85,1.1],bgFar:.85,same:60};   /* 2026-12-24 キング「キングと同じ床なら同じくらいの大きさ」: bgFar .65 → .85 */
/* 対象外: 仕上げの絵として、その背景でのキングの頭に合わせた大きさで作ってある人物(アテネ n254h・ローマ/チューリッヒ/フランクフルト n1217h・ロンドン/リスボン/ニューヨーク n1218h・シドニー n1219h・シンガポール n1220h・バンコク/パタヤ n1221h)。
   倍率1(±5%)で描く決まり(粒を欠けさせない。タスク248・各都市の人物のテスト)なので、コードでは縮めない。全身がキングより高い人は、絵の作り直しが要る人として報告した(docs/pm/deliverables/doha-play1222-size-list.md の末尾)。 */
var ART1222KEEP=/^n(?:254|12(?:1[7-9]|2\d))h\d+-/;
/* 2026-12-25(キング「窓口の向こうの話し相手の頭が小さい」): 話し相手の頭は、どの場面でもキングの頭の 0.9〜1.1 倍。数字は ART1225 の1か所。
   clerk  窓口・カウンターの向こうの人の頭が head より小さいとき、この比まで大きくする(範囲の下の方。大きくしすぎない)。
          カウンターの線(clip)は動かさない。大きくなったぶんの半分だけ上へ伸ばし、残りはカウンターに隠す(前は背が高く見えすぎていた。胸までは見える)。仕上げの絵の人物も対象(キング 2026-12-25 の依頼。ドットは NEAREST のまま)
   up     大きくなったぶんを上へ伸ばす割合(残りはカウンターに隠れる)
   head   立って話す相手の頭の下限(全身は、いちばん足の長い絵でもキングの 1.1 倍まで) */
var ART1225={head:.902,clerk:.92,up:.5};
var ARTCLHEAD1225={'n1220h118-sg_counter':148,'n1218h118-n_cab':133};   /* 2026-12-24 の作り直しで、頭がファイル名の h118 より大きい窓口の2人(実測。art/people1224.py)。もう範囲の中なので大きくしない */
function artClerk1225(z,top,clip,kHead,nHead,name){nHead=ARTCLHEAD1225[name]||nHead;if(!kHead||!nHead||!(z>0)||z*nHead>=ART1225.head*kHead)return [z,top];
 var z1=Math.round(ART1225.clerk*kHead/nHead*1000)/1000;return [z1,Math.round(clip-(clip-top)*(1+(z1/z-1)*(clip-top<1.35*nHead*z?1:ART1225.up)))]}   /* 首から上しか見えていない店員は、えりもとまで残るように全部を上へ */
/* z=いまの倍率(0/未指定は1) imH=相手の絵の高さ kH=キングの表示の高さ by/kby=相手とキングの足もと kHead=キングの頭px nHead=相手の絵の頭px(分からなければ0) → 新しい倍率 */
function artZ1222(z,imH,kH,by,kby,kHead,nHead,name){
 var z0=z||1;if(!(kH>0)||!(imH>0)||(name&&ART1222KEEP.test(String(name).split('/').pop())))return z0;
 var u=Math.max(0,Math.min(1,(kby-by)/ART1222.back)),zc=(ART1222.cap+(ART1222.capBack-ART1222.cap)*u)*kH/imH,z1=Math.min(z0,zc);
 if(kHead&&nHead){var zl=ART1222.head*kHead/nHead;if(z1<zl)z1=Math.min(z0,zl);z1=Math.max(z1,ART1225.head*kHead/nHead)}   /* 2026-12-25: 頭の下限(ART1225) */
 return Math.round(z1*1000)/1000}
function artRS254(D,q){var K=D.king,Lu=D.lulu;if(!K||!Lu||!q||q.sit||q.at1228||q.x==null||q.by==null)return q;
 var G254=D.gap254!=null?D.gap254:ART254GAP;if(D.fl1228)G254=Math.min(G254,Math.max(0,K.by-D.fl1228));   /* 2026-12-28: 床より奥(壁・水の上)へは立たせない(ARTFLOOR1228) */
 var lo=Math.min(K.x,Lu.x),hi=Math.max(K.x,Lu.x);if((q.by<=K.by-G254&&!(D.fl1228&&q.by<D.fl1228))||!(q.x>hi+ART254NEAR||q.x<lo-ART254NEAR))return q;   /* すでにふたりの向こう側(100px以上奥)なら動かさない */
 var sg=q.x>hi+ART254NEAR?1:-1,edge=sg>0?hi:lo,nd=Math.max(ART254MIN,Math.min(Math.abs(q.x-edge),ART254DX)),nx=Math.max(60,Math.min(1476,edge+sg*nd));
 return Object.assign({},q,{x:Math.round(nx),by:Math.round(K.by-G254)})}   /* ふたりの端から150〜260px(後ろ姿に隠れず、遠すぎず)・足もとは100px奥 */
function artSide253(img,cx,by,d,h,flip){var w=Math.round(img.naturalWidth*h/img.naturalHeight);
 if(flip){ca.save();ca.translate(Math.round(cx)*2,0);ca.scale(-1,1);artSwayZ(img,Math.round(cx),by,d,w,h);ca.restore()}else artSwayZ(img,Math.round(cx),by,d,w,h)}
function artDep(cf,exi,S,te){
 var D=cf.dep,bg=artImg(cf.bg),i,fx=D.fx||[],sk=artSpKey(),quiet=false;
 var S1223=(typeof G!=='undefined'&&G)?G.scene:null;   /* 2026-12-23: 再訪の会話はルルの「聞いてみよう」で始まる。その番も話し相手を画面に出す(吹き出しは出さない)。姿のない相手に話しかける形にしない */
 if((!sk||sk==='lulu')&&S1223&&/_rv_/.test(S1223.vid||'')&&S1223.d&&D.npcS&&D.npcS[S1223.d.sp]){sk=S1223.d.sp;quiet=true}
 var sv=(D.npcS&&sk)?D.npcS[sk]:null,said=false,L=[];
 if(D.ride){if(D.king)D.king.sh=0;if(D.lulu)D.lulu.sh=0}   /* 乗っている場面: 足もとの影は描かない */
 for(i=0;i<fx.length;i++)artFx(fx[i],te,bg);
 /* 話し相手が カウンター越しの係員 */
 if(typeof sv==='string'&&D.clerk&&exi[sv]){var cl=exi[sv],cs=Math.floor(t*.8)%2?3:0,ct=D.clerk.tops&&D.clerk.tops[sk]!=null?D.clerk.tops[sk]:D.clerk.top,ccl=(D.clerk.clips&&D.clerk.clips[sk])||D.clerk.clip;
  var czs=((D.clerk.zs&&D.clerk.zs[sk])||1)*(D.clerk.zf||1),c25=D.king?artClerk1225(czs,ct,ccl,artKHead(D,false,exi[D.king.n]),artNHead(sv),sv):[czs,ct];czs=c25[0];ct=c25[1];
  var cy=ct+(SAYN240()&&Math.floor(t*6)%2?-3:0);artCounterNpc(cl,D.clerk.x,cy,ccl,cs,czs);if(SAYN240()&&speaker&&!quiet)artBubble(D.clerk.x+Math.round(cl.naturalWidth*czs*.3),ct-18);said=true}
 else if(D.clerk&&D.clerk.idle&&D.npcS&&typeof D.npcS[D.clerk.idle]==='string'&&exi[D.npcS[D.clerk.idle]]&&artOKimg(exi[D.npcS[D.clerk.idle]])){var ik=D.clerk.idle,il=exi[D.npcS[ik]];   /* 直しパック 2026-12-22: 話し相手が別の人(となりのお客さん)の番も、店員はカウンターの向こうにいる(吹き出しなし) */
  var ic=(D.clerk.clips&&D.clerk.clips[ik])||D.clerk.clip,iz=((D.clerk.zs&&D.clerk.zs[ik])||1)*(D.clerk.zf||1),it=(D.clerk.tops&&D.clerk.tops[ik]!=null)?D.clerk.tops[ik]:D.clerk.top,i25=D.king?artClerk1225(iz,it,ic,artKHead(D,false,exi[D.king.n]),artNHead(D.npcS[ik]),D.npcS[ik]):[iz,it];
  artCounterNpc(il,D.clerk.x,i25[1],ic,Math.floor(t*.8)%2?3:0,i25[0])}
 if(D.fore){var fo23=artImg(D.fore);if(artOKimg(fo23))ca.drawImage(fo23,0,0)}   /* 2026-12-23: カウンターの上の商品(店員の手前) */
 /* 人: 座る人・立つ旅行者(話し相手が立つ人{n,x,by,sw}なら、それもここに入る) */
 var ppl=(D.people||[]).slice();if(sv&&typeof sv==='object'&&sv.n&&!sv.p)ppl.push({n:sv.n,x:sv.x,slide:sv.slide||0,by:sv.by,sw:sv.sw,z:sv.z,z1:sv.z1,sit:sv.sit,fl1223:sv.fl1223,at1228:sv.at1228,spk:1});   /* 2026-12-21 sit=乗っている・座っている話し相手(象使い): 影なし・立たせ直さない・大きさは絵のまま。2026-12-23 slide=横から歩いて入ってくる(知らない人・友達とばったり。spX が 360→0 のあいだ。いつもの場面の npc.slide と同じ仕組み) */
 var rs254=D.king&&D.lulu&&D.king.h;ppl.forEach(function(q,qi){var im=exi[q.n];if(!im||im.bad||!artOKimg(im))return;
  if(rs254&&(q.spk||(sv&&sv.p&&sv.p===q.id)||artIsPt(D,q)))q=artRS254(D,q);
  if(q.slide&&spX>0){var qs=q.slide;q=JSON.parse(JSON.stringify(q));q.x+=spX*2*(qs<0?-1:1)}   /* 2026-12-23: 横から歩いて入ってくる(立ち位置が決まったあとに、spX のぶんだけ横へ) */   /* タスク254: 横に立つ話し相手はふたりの向こう側へ(ふたりは後ろ姿のまま相手の方を向く) */
  var qz=q.z||((D.big2&&(q.spk||(sv&&sv.p&&sv.p===q.id)))?artHeadZ(q.n):0);   /* タスク142: big2=ふたりを約140pxの見え方(tk-×1.3)にした場面では、話し相手も頭が140pxになる倍率(artHeadZ)で出す */
  var qz0=qz;qz=artFitZ(D,q,im,qz,q.spk||(sv&&sv.p&&sv.p===q.id)||artIsPt(D,q),artDepBig(D,sv),D.king&&exi[artDepBig(D,sv)?TKG:D.king.n]);   /* タスク172: 頭でキングの1.05倍(足もと起点)。話していない話し相手(npcS の p)も同じ大きさ */
  if(D.king&&!q.sit&&!q.keep1222&&q.n.charAt(0)!=='@'&&(q.spk||(sv&&sv.p&&sv.p===q.id)||artIsPt(D,q))){var kI2=exi[artDepBig(D,sv)?TKG:D.king.n],kH2=(D.king.h&&!artDepBig(D,sv))?D.king.h:(kI2&&artOKimg(kI2)?kI2.naturalHeight:0);   /* 2026-12-22夜: 立って話す相手の全身の上限(ART1222) */
   if(kH2)qz=artZ1222(qz,im.naturalHeight,kH2,q.by||0,D.king.by||0,artKHead(D,artDepBig(D,sv),kI2),artNHead(q.n),q.n)}
  if(q.fl1223&&D.king){var kI3=exi[artDepBig(D,sv)?TKG:D.king.n],kH3=(D.king.h&&!artDepBig(D,sv))?D.king.h:(kI3&&artOKimg(kI3)?kI3.naturalHeight:0);   /* 2026-12-23(キング「こびとみたい」): 到着の場面で立って話す相手の全身の下限(fl1223=キングの全身に対する比。奥に立つ相手が hz253 で縮みすぎるのを止める。決まりは ART1223) */
   if(kH3){var zm3=Math.round(q.fl1223*kH3/im.naturalHeight*1000)/1000;if((qz||1)<zm3)qz=zm3}}
  if(qz!==qz0){var fhw=Math.round(im.naturalWidth*qz/2);q=Object.assign({},q,{x:Math.max(6+fhw,Math.min(1530-fhw,q.x))})}   /* 拡大したぶん画面の端からはみ出さないよう中心をずらす */
  if(!q.sit&&D.king&&D.lulu&&D.king.w&&Math.abs(q.by-D.king.by)<=60){var pw5=im.naturalWidth*(qz||1),K5=D.king,L5=D.lulu,hw5=Math.round(pw5/2);   /* タスク253: 横に立つ人がふたりに重ならないよう、少しだけ離す(大きさを変えた背景で近づきすぎた場面) */
   if(q.x>=K5.x){var d5=Math.round(K5.w*.42+pw5*.36);if(q.x-K5.x<d5)q=Object.assign({},q,{x:Math.min(K5.x+d5,1530-hw5)})}
   else if(q.x<=L5.x){var d6=Math.round((L5.w||K5.w)*.42+pw5*.36);if(L5.x-q.x<d6)q=Object.assign({},q,{x:Math.max(L5.x-d6,6+hw5)})}}   
  L.push({by:q.by,f:function(){if(!q.sit)artShadowP(q.x,q.by,(q.sw||Math.round(im.naturalWidth*1.15))*(qz||1));
   if(qz)artSwayZ(im,q.x,q.by,artSwayD(qi*.37+.2,1),Math.round(im.naturalWidth*qz),Math.round(im.naturalHeight*qz),q.clipY);else artSway(im,q.x,q.by,artSwayD(qi*.37+.2,1));
   if(q.after){var ai=artImg(q.after.img);if(artOKimg(ai))ca.drawImage(ai,q.after.x,q.after.y)}
   if(SAYN240()&&speaker&&!quiet&&(q.spk||(sv&&sv.p&&sv.p===q.id))){artBubble(q.x+Math.round(im.naturalWidth*(qz||1)*.3),q.by-Math.round(im.naturalHeight*(qz||1))-18);said=true}}})});
 var ck=D.cat254;if(ck){var cim=artImg(ck.img);if(artOKimg(cim))L.push({by:ck.by,f:function(){artShadowP(ck.x,ck.by,ck.sw);artCat254(cim,ck.x,ck.by)}})}   /* タスク254: アテネの猫(15-cat。別素材。しっぽ・耳・呼吸で少し動く。場面にいつもいる) */
 var fc='',fk=fc&&D.king.h&&artImg('room-king-walk-b.png'),fl=fc&&D.lulu&&D.lulu.h&&artImg('room-lulu-walk-b.png');if(fk&&!artOKimg(fk))fk=null;if(fl&&!artOKimg(fl))fl=null;   /* タスク253: 話し相手が横に立つ場面は、ふたりとも相手の方を向く横向きの絵 */
 var big=artDepBig(D,sv),lu=D.lulu&&exi[big?TLU:D.lulu.n],kg=D.king&&exi[big?TKG:D.king.n],ld=Math.floor(t*1.1+.5)%2?3:0,kd=Math.floor(t*1.1)%2?3:0;
 if(lu&&OUT.lvis)L.push({by:D.lulu.by,f:function(){if(D.lulu.h&&fl){var lh2=Math.round(D.lulu.h*ARTSIDE253),lw2=Math.round(fl.naturalWidth*lh2/fl.naturalHeight);if(D.lulu.sh)artShadow(D.lulu.x,D.lulu.by,D.lulu.sh);artLit('lulu',D.lulu.x,D.lulu.by,lw2,lh2+3,function(){artSide253(fl,D.lulu.x,D.lulu.by,ld,lh2,fc==='L')});
   if(SAYL240())artBubble(D.lulu.x+20,D.lulu.by-lh2-26);return}
  if(D.lulu.h){if(D.lulu.sh)artShadow(D.lulu.x,D.lulu.by,D.lulu.sh);artLit('lulu',D.lulu.x,D.lulu.by,D.lulu.w,D.lulu.h+3,function(){artSwayZ(lu,D.lulu.x,D.lulu.by,ld,D.lulu.w,D.lulu.h,D.lulu.clipY)});   /* 大きさ指定の後ろ姿(068): 影は描かない(同梱プレビューと同じ) */
   if(SAYL240())artBubble(D.lulu.x+20,D.lulu.by-D.lulu.h-26);return}
  if(D.shF)artShadowF(D.lulu.x,D.lulu.by-7,84,D.shF);else artShadow(D.lulu.x,D.lulu.by,56);artLit('lulu',D.lulu.x,D.lulu.by,lu.naturalWidth,lu.naturalHeight+3,function(){artSway(lu,D.lulu.x,D.lulu.by,ld)});
  if(SAYL240())artBubble(D.lulu.x+20,D.lulu.by-lu.naturalHeight-26);
  if(luHelp){ca.fillStyle='#e8452c';ca.font='800 26px sans-serif';ca.textAlign='center';ca.textBaseline='middle';ca.fillText('♪',D.lulu.x+Math.round(lu.naturalWidth*.5),D.lulu.by-lu.naturalHeight-12)}}});
 if(kg&&OUT.hvis)L.push({by:D.king.by,f:function(){if(D.king.h&&fk){if(D.king.sh)artShadow(D.king.x,D.king.by,D.king.sh);artSide253(fk,D.king.x,D.king.by,kd,Math.round(D.king.h*ARTSIDE253),fc==='R');return}
  if(D.king.h){if(D.king.sh)artShadow(D.king.x,D.king.by,D.king.sh);artSwayZ(kg,D.king.x,D.king.by,kd,D.king.w,D.king.h,D.king.clipY);return}
  if(D.shF)artShadowF(D.king.x,D.king.by-7,84,D.shF);else artShadow(D.king.x,D.king.by,70);artSway(kg,D.king.x,D.king.by,kd)}});
 /* 2026-12-21 象(キング「象は背景に焼き込まず別素材。少し動かす=上下に数pxのゆっくりした揺れ」): dep.ride={per,amp} の場面は、乗っている人(ふたり・象使い)を重ね絵(ovl の ride・over:1)と同じ上下の揺れで描き、そのあと重ね絵を上に描く(足は座面のうしろに隠れる) */
 var rdy=D.ride?Math.round(Math.sin(t*6.2832/D.ride.per)*D.ride.amp):0;
 L.sort(function(a,b){return a.by-b.by});if(D.ride){ca.save();ca.translate(0,rdy)}for(i=0;i<L.length;i++)L[i].f();if(D.ride){ca.restore();artOvl(cf,1,te)}
 if(D.cup)artCup(D.cup);
 if(D.pay&&typeof payFg==='function'&&typeof PAYFX!=='undefined'&&PAYFX){var c0=c;c=ca;ca.save();ca.translate(D.pay.ox,D.pay.oy);ca.scale(D.pay.k,D.pay.k);try{payFg(1)}catch(e){}ca.restore();c=c0}   /* 支払いの演出(061): 旧画面の座標を ox,oy + k倍で重ねる(背景を塗りつぶす片づけは art では出さない) */
 artLayOver0102(cf,S);artStrips(cf.strips,1);artMot1223(cf,1,S);
 if(SAYN240()&&speaker&&!quiet&&!speaker.ghost&&!said&&D.bubble)artBubble(D.bubble.x,D.bubble.y)}   /* 絵に出ない相手(ghost=電話の声・アナウンス)には「…」を出さない。立つ人・係員・座る人が話し相手のとき、その人の上に出す */
/* 自由会話のコーヒーカップ(タスク073): 残り時間の見せ方。数字・文字は出さない。FT.cup()=残り(1→0)。自由会話の最中だけ、テーブルの手前(先生とキング・ルルのあいだ)に大きめのカップを置き、コーヒーが少しずつ(4px刻みで12段)減っていく。cx=中心 by=受け皿の底 */
function artCup(C){
 var f=(typeof FT!=='undefined'&&FT.cup)?FT.cup():null;if(f==null)return;
 var O='#5a3a24',CUP='#f6f1e6',SH='#e0d6c0',bx=C.x-48,top=C.by-80,sx=C.x-60,i;
 artR('#5a4a3a',sx-4,C.by-12,128,4);artR('#c9bfa8',sx,C.by-8,120,8);artR('#f4eee0',sx,C.by-8,120,4);   /* 受け皿 */
 var hb=[[bx+92,top+16,20,8],[bx+104,top+16,8,32],[bx+92,top+40,20,8]];   /* 取っ手(Cの字) */
 for(i=0;i<3;i++)artR(O,hb[i][0]-4,hb[i][1]-4,hb[i][2]+8,hb[i][3]+8);
 for(i=0;i<3;i++)artR(CUP,hb[i][0],hb[i][1],hb[i][2],hb[i][3]);
 artR(O,bx-4,top-4,104,64);artR(O,bx+4,top+56,88,24);   /* 本体のふち(上は広く、下はすぼむ) */
 artR(CUP,bx,top,96,56);artR(CUP,bx+8,top+56,80,16);artR(SH,bx+80,top+4,16,52);artR(SH,bx+72,top+56,16,16);
 artR('#fffaf0',bx,top,96,4);
 artR('#d8cdb4',bx+8,top+8,80,44);   /* カップのなか(空) */
 var h=Math.round(f*40/4)*4;
 if(h>0){artR('#6b3f23',bx+8,top+52-h,80,h);artR('#8f5a34',bx+8,top+52-h,80,4)}   /* コーヒー。h=0〜40 */
 if(f>.05){var ph;for(i=0;i<2;i++){ph=(Math.floor(t*1.5)+i*2)%4;ca.globalAlpha=.5;artR('#fff',bx+28+i*28+(ph%2)*4,top-14-ph*6,8,8)}ca.globalAlpha=1}}
/* タスク250・251: 背景に重ねる別素材(ovl)。over=0 は人の後ろ(奥)、over=1 は人の前。すべて最近傍(ぼかさない)・整数画素。時間だけで動く。
   k:'tray'  ベルトの上を左(x0)から右(x1)へ横に流れ、機械の口(x1)で切れて消える(幅 dw・底 bot・周期 t 秒・4px単位)。中心 x=700 を通る。
   k:'sway'  棚の上のトムテ人形(幅 dw・左端 x・底 bot)。足もとを軸に、上へいくほど大きく左右へゆらゆら(per 秒周期・最大 amp px。4px幅の横縞ごとにずらす=ぼかさない)。
   k:'soup'  カウンターの上のスープ(幅 dw・中心 cx・器の底 bot)。湯気(上の steamH 行)だけ 0.6秒ごとに2px揺れる。
   k:'flow'  窓の外の雪。素材(窓の範囲だけ)を、窓ガラス y0〜y1 の中でゆっくり下へ(v px/秒)流してループ。型紙 mask の白い所だけに残す(看板・枠・室内には出ない)。
   k:'flame' 暖炉の炎(幅 dw・高さ dh・中心 cx・底 bot)。0.16秒ごとに4通りの形(高さ・幅・横ずれ)へ切りかえて揺らす。底は動かさない。
   k:'vortex' ジュエルの滝(2026-12-20)。重ね絵の滝の範囲(bx,by,bw,bh)に、上下のグラデーションの色(青→紫→ピンク→青)を per 秒でひと回りさせてかける。 */
var ARTSNOW={};
function artOvl(cf,over,te){var L=cf.ovl;if(!L)return;for(var i=0;i<L.length;i++){var q=L[i];if(!!q.over!==!!over)continue;var im=artImg(q.img);if(im.bad||!artOKimg(im))continue;
  if(q.k==='tray'){var dw=q.dw,dh=Math.round(q.h*q.dw/q.w),ph=(t%q.t)/q.t,x=Math.round((q.x0-dw+ph*(q.x1-q.x0+dw))/4)*4;
   ca.save();ca.beginPath();ca.rect(q.x0,0,q.x1-q.x0,AH);ca.clip();ca.drawImage(im,0,0,q.w,q.h,x,q.bot-dh,dw,dh);ca.restore()}
  else if(q.k==='drift'){var dph=(t%q.t)/q.t,dx0=Math.round((q.x0-q.w+dph*(q.x1-q.x0+q.w))/4)*4;   /* 窓の外の雲: 窓(x0〜x1・y0〜y1)の中だけを、左から右へ一定の速さで流してループ。等倍(拡大縮小しない)・4px 刻み=ドットの粒を潰さない */
   ca.save();ca.beginPath();ca.rect(q.x0,q.y0,q.x1-q.x0,q.y1-q.y0);ca.clip();ca.drawImage(im,0,0,q.w,q.h,dx0,q.y,q.w,q.h);ca.restore()}
  else if(q.k==='sway'){var sdw=q.dw,sdh=Math.round(q.h*q.dw/q.w),top=q.bot-sdh,sl=4,sy;
   for(sy=0;sy<sdh;sy+=sl){var hh=Math.min(sl,sdh-sy),k=1-(sy+hh/2)/sdh,dx=Math.round(Math.sin(t*6.2832/q.per)*q.amp*k*k),sy0=Math.round(sy*q.h/sdh),sh0=Math.max(1,Math.round(hh*q.h/sdh));
    ca.drawImage(im,0,sy0,q.w,sh0,q.x+dx,top+sy,sdw,hh)}}
  else if(q.k==='soup'){var sc=q.dw/q.w,dh2=Math.round(q.h*sc),x0=Math.round(q.cx-q.dw/2),y0=q.bot-dh2,ph2=Math.floor(t/.6)%2,sth=Math.round(q.steamH*sc),by=sth;
   ca.drawImage(im,0,q.steamH,q.w,q.h-q.steamH,x0,y0+by,q.dw,dh2-by);ca.drawImage(im,0,0,q.w,q.steamH,x0+(ph2?2:0),y0-(ph2?2:0),q.dw,sth)}
  else if(q.k==='flow'){var mk=artImg(q.mask);if(mk.bad||!artOKimg(mk))continue;var H=q.y1-q.y0,c=ARTSNOW[q.img];
   if(!c){c=document.createElement('canvas');c.width=AW;c.height=H;ARTSNOW[q.img]=c;c.mk=document.createElement('canvas');c.mk.width=AW;c.mk.height=H;var mg=c.mk.getContext('2d');mg.imageSmoothingEnabled=false;mg.drawImage(mk,0,q.y0,AW,H,0,0,AW,H);c.st=-1}
   var d=Math.floor(t*q.v)%H;if(c.st!==d){c.st=d;var g=c.getContext('2d');g.imageSmoothingEnabled=false;g.globalCompositeOperation='source-over';g.clearRect(0,0,AW,H);
    g.drawImage(im,0,q.y0,AW,H-d,0,d,AW,H-d);g.drawImage(im,0,q.y0+H-d,AW,d,0,0,AW,d);g.globalCompositeOperation='destination-in';g.drawImage(c.mk,0,0)}   /* 窓の範囲を下へ d px ずらし、はみ出した分は上から入れる(ループ) */
   ca.drawImage(c,0,q.y0)}
  else if(q.k==='vortex'){var vc=ARTSNOW['vx:'+q.img],bx=q.bx||0,by=q.by||0,bw=q.bw||im.naturalWidth,bh=q.bh||im.naturalHeight;   /* 2026-12-20 ジュエルの滝(キング「別素材で色をグラデーション変化」「青→紫→ピンク→青」): 滝の重ね絵(滝の範囲 bx,by,bw,bh だけ)に、上下のグラデーションの色を per 秒でひと回りさせて重ねる。白い所は白っぽさを残す(不透明度.55) */
   if(!vc){vc=document.createElement('canvas');vc.width=bw;vc.height=bh;ARTSNOW['vx:'+q.img]=vc}
   var vg=vc.getContext('2d'),VC=[[70,140,255],[150,80,255],[255,105,200]],vph=(t/q.per)%1;vg.imageSmoothingEnabled=false;vg.globalCompositeOperation='source-over';vg.clearRect(0,0,bw,bh);vg.drawImage(im,bx,by,bw,bh,0,0,bw,bh);
   var vcol=function(u){u=(((u%1)+1)%1)*3;var i=Math.floor(u)%3,f=u-Math.floor(u),a=VC[i],b=VC[(i+1)%3];return 'rgba('+Math.round(a[0]+(b[0]-a[0])*f)+','+Math.round(a[1]+(b[1]-a[1])*f)+','+Math.round(a[2]+(b[2]-a[2])*f)+',.55)'};
   var vgr=vg.createLinearGradient(0,0,0,bh);vgr.addColorStop(0,vcol(vph));vgr.addColorStop(.5,vcol(vph+.15));vgr.addColorStop(1,vcol(vph+.3));
   vg.globalCompositeOperation='source-atop';vg.fillStyle=vgr;vg.fillRect(0,0,bw,bh);vg.globalCompositeOperation='source-over';ca.drawImage(vc,q.x+bx,q.y+by)}
  else if(q.k==='ride'){ca.drawImage(im,q.x,q.y+Math.round(Math.sin(t*6.2832/q.per)*q.amp),q.dw,q.dh)}   /* 2026-12-21 象の重ね絵: 合成見本の位置と大きさ(dw,dh)に置き、per 秒でひと揺れ・上下 amp px(NEAREST) */
  else if(q.k==='flame'){var fm=[[0,0,0],[-6,-10,3],[4,-4,-3],[-4,6,2]][Math.floor(t/.16)%4],fw=q.dw+fm[0],fh=q.dh+fm[1];   /* [幅の差,高さの差,横ずれ] */
   ca.drawImage(im,0,0,q.w,q.h,Math.round(q.cx-fw/2+fm[2]),q.bot-fh,fw,fh)}}}
/* 2026-12-23 風の動き(キング「葉っぱとか海とか少し風感」「場面ごとに動きは1つだけ」「会話中・マイク中は止めるか極端に遅く」)。
   進み具合 p は場面ごとに持ち、速さ v をなめらかに変える: 会話の前後=1 / 会話中=slow(ごくゆっくり) / マイク中=0。急に止めない(ease 秒)。
   車は会話が始まる前だけ走り出し(走り出したら sec 秒で通りぬける)、走っているあいだは雲・葉を止める(同時に2つ動かさない)。粒を崩さないよう 2px ずつ・等倍。 */
var MOT1223={slow:.1,ease:.6,step:2};
function motIdle1223(){return typeof G==='undefined'||!G||!G.phase||G.phase==='idle'||G.phase==='clear'}
function motMic1223(){return (typeof listening!=='undefined'&&!!listening)||(typeof G!=='undefined'&&!!G&&G.phase==='listen')}
function motAt1223(q,p){var a=p*6.2832/q.per,s=q.st||MOT1223.step;
 if(q.k==='fall'){var u=(p/q.per)%1;return {x:Math.round((q.x+Math.sin(a)*q.ax)/s)*s,y:Math.round((q.y+u*q.dy)/s)*s,a:Math.max(0,Math.min(1,u/.2,(1-u)/.2))}}
 return {x:Math.round((q.x+Math.sin(a)*q.ax)/s)*s,y:Math.round((q.y+Math.sin(a*2)*(q.ay||0))/s)*s,a:1}}
function artMot1223(cf,over,S){var L=cf.mot;if(!L||!S)return;
 var M=S.mot1223||(S.mot1223={p:0,v:1,w:0,car:-1,next:null,last:t,ph:(typeof G!=='undefined'&&G)?G.phase:null}),i,q,im;
 if(M.ph!==null&&G.phase!==M.ph)M.ph=null;   /* この場面で会話が進み始めるまでは、前の場面の段階の名前が残っていても「会話の前」とみなす */
 var idle=M.ph!==null||motIdle1223(),mic=M.ph===null&&motMic1223();
 if(!over){var dt=Math.max(0,Math.min(.1,t-M.last));M.last=t;
  for(i=0;i<L.length;i++){q=L[i];if(q.k!=='car')continue;if(M.next===null)M.next=t+q.wait;
   if(M.car<0&&idle&&t>=M.next&&artOKimg(artImg(q.img)))M.car=0;
   else if(M.car>=0){M.car+=dt;if(M.car>=q.sec){M.car=-1;M.next=t+q.every}}}
  var tg=mic||M.car>=0?0:idle?1:MOT1223.slow;M.v+=(tg-M.v)*Math.min(1,dt/(MOT1223.ease/3));if(Math.abs(tg-M.v)<.01)M.v=tg;
  M.p+=dt*M.v;if(idle)M.w+=dt}
 for(i=0;i<L.length;i++){q=L[i];if(!!q.over!==!!over)continue;
  if(q.k==='frames'){im=artImg(q.imgs[Math.floor(M.w/q.step)%q.imgs.length]);for(var j=0;j<q.imgs.length;j++)artImg(q.imgs[j]);if(artOKimg(im))ca.drawImage(im,q.x,q.y);continue}
  if(q.k==='win'){motWin1223(q,M.p);continue}
  im=artImg(q.img);if(im.bad||!artOKimg(im))continue;
  if(q.k==='still'){ca.drawImage(im,q.x,q.y);continue}
  if(q.k==='belt'){var bw=q.x1-q.x0+q.w+q.gap,bx=Math.round(q.x0-q.w+(q.v*M.p+q.ph)%bw);ca.save();ca.beginPath();ca.rect(q.x0,0,q.x1-q.x0,AH);ca.clip();ca.drawImage(im,bx,q.by-q.h);ca.restore();continue}
  if(q.k==='park'){var pu=1-Math.min(1,M.p/q.sec),pd=Math.round(q.off*(q.bob?pu:pu*pu));ca.drawImage(im,Math.round(q.x-q.w/2)+pd,q.by-q.h-(q.bob&&pu>0&&Math.floor(pd/14)%2?q.bob:0));continue}
  if(q.k==='idle'){var ib=Math.round((1-Math.cos(M.p*6.2832/q.per))*q.amp/2);ca.drawImage(im,0,0,im.naturalWidth,im.naturalHeight,Math.round(q.x-q.w/2),q.by-q.h-ib,q.w,q.h);if(q.lu&&SAYL240())artBubble(q.lu[0],q.lu[1]-ib);continue}   /* 2026-12-24 止まった車: per 秒で 0→amp→0 px 上がって戻るだけ(横へは動かない)。会話中は0.1倍・マイク中は止まる(M.p) */
  if(q.k==='car'){if(M.car>=0)ca.drawImage(im,Math.round((-q.w+(AW+q.w)*M.car/q.sec)/2)*2,q.by-q.h);continue}
  var r=motAt1223(q,M.p);if(r.a<=0)continue;ca.save();ca.globalAlpha=r.a;if(q.x1){ca.beginPath();ca.rect(0,0,q.x1,AH);ca.clip()}ca.drawImage(im,r.x,r.y);ca.restore()}}   /* x1=ここから右は描かない(雲がホテルの建物の手前に出ない) */
/* 2027-01-02 おちゃの背景パックの動き(窓の景色・動くもの・滝の色)。cf.lay=下から重ねる部品(作り方は art/bguniq0102/lay.py)。
   いちばん下は静止画 *-bit.png なので、素材が1つでも読めないときは静止画のまま。
   動きは場面の時計 M: p=景色と案内板(会話の前後=1・会話中=slow・マイク中=0。急に止めない) q=乗り物と滝(マイク中だけ止まる)。画面が隠れているあいだは描かない(requestAnimationFrame) */
var LAY0102={slow:.35,ease:.6};
function layFiles0102(L){var o=[];(L||[]).forEach(function(q){['i','f','n','fr','bg','d','it'].forEach(function(k){if(typeof q[k]==='string')o.push(q[k]);else if(q[k]&&typeof q[k][0]==='string')o=o.concat(q[k])});if(q.mid)o=o.concat(layFiles0102(q.mid))});return o}
function layNight0102(){try{return typeof TOD!=='undefined'&&!!TOD.isDay&&!TOD.isDay()}catch(e){return false}}
function layClip0102(R){ca.save();ca.beginPath();R.forEach(function(r){ca.rect(r[0],r[1],r[2],r[3])});ca.clip()}
function layPart0102(im,r){ca.drawImage(im,r[0],r[1],r[2],r[3],r[0],r[1],r[2],r[3])}
/* 景色1枚を、四角 B の中に横へ流す(左右はつながる)。480px より上下に広い窓は、端の1行の色をのばす */
function layScroll0102(im,o,y,B){var W=im.naturalWidth,H=im.naturalHeight,x=B[0],e=B[0]+B[2],sx=((x+o)%W+W)%W,y0=Math.max(y,B[1]),y1=Math.min(y+H,B[1]+B[3]);
 while(x<e){var w=Math.min(e-x,W-sx);if(y1>y0)ca.drawImage(im,sx,y0-y,w,y1-y0,x,y0,w,y1-y0);
  if(y>B[1])ca.drawImage(im,sx,0,w,1,x,B[1],w,y-B[1]);if(y+H<B[1]+B[3])ca.drawImage(im,sx,H-1,w,1,x,y+H,w,B[1]+B[3]-y-H);x+=w;sx=0}}
function layRun0102(q,i,M,idle){var im=artImg(q.i),R=M.r[i]||(M.r[i]={u:-(q.w||0)});R.u+=M.dq;if(R.u<0)return;
 if(q.every&&R.u>=q.s){if(R.u>=q.s+q.every&&(idle||q.idle===0))R.u=0;return}
 var p=Math.min(1,R.u/q.s),k=q.e==='o'?1-(1-p)*(1-p):p,x=Math.round((q.a+(q.b-q.a)*k)/2)*2,y=q.y+(q.bob&&Math.floor(M.q/q.bob[1])%2?q.bob[0]:0);
 if(q.c)layClip0102([q.c]);if(q.z)ca.drawImage(im,x,y,Math.round(im.naturalWidth*q.z),Math.round(im.naturalHeight*q.z));else ca.drawImage(im,x,y);if(q.c)ca.restore()}
function layBox0102(R){var a=R[0][0],b=R[0][1],c=a+R[0][2],d=b+R[0][3];R.forEach(function(r){a=Math.min(a,r[0]);b=Math.min(b,r[1]);c=Math.max(c,r[0]+r[2]);d=Math.max(d,r[1]+r[3])});return [a,b,c-a,d-b]}
/* 絵の sy から高さ h の帯を、下へ o ずらして y0 から高さ H まで敷きつめる。1枚おきに上下を返すので、流れても継ぎ目の線が出ない */
function layTile0102(g,im,sy,h,y0,H,o,W){g.save();g.beginPath();g.rect(0,y0,W,H);g.clip();for(var k=-2,y;(y=o+k*h)<H;k++){if(y<=-h)continue;if(k%2){g.save();g.translate(0,y0+y+h);g.scale(1,-1);g.drawImage(im,0,sy,W,h,0,0,W,h);g.restore()}else g.drawImage(im,0,sy,W,h,0,y0+y,W,h)}g.restore()}
function layFall0102(q,M,nt){var w=artImg(q.i),d=artImg(q.d),W=w.naturalWidth,H=w.naturalHeight,cv0=ARTSNOW['fall:'+q.i],st=Math.floor(M.q*12);
 if(!cv0){cv0=document.createElement('canvas');cv0.width=W;cv0.height=H;ARTSNOW['fall:'+q.i]=cv0;cv0.st=null}
 if(cv0.st!==st+(nt?'n':'d')){cv0.st=st+(nt?'n':'d');var g=cv0.getContext('2d'),s=Math.round(q.v*st/12/2)*2,h=q.s1-q.s0;g.imageSmoothingEnabled=false;g.globalAlpha=1;g.globalCompositeOperation='source-over';g.clearRect(0,0,W,H);g.drawImage(w,0,0);
  g.globalCompositeOperation='source-atop';g.globalAlpha=.6;layTile0102(g,w,q.s0,h,q.t0,q.t1-q.t0,s%(h*2),W);   /* 水のすじを下へ流す(足もとの泡の所は動かさない) */
  g.globalAlpha=.55;var DH=d.naturalHeight;layTile0102(g,d,0,DH,0,H,(s*1.5)%(DH*2),W);
  var C=nt?q.night:q.day,u=(M.q/q.per)%1*C.length,i=Math.floor(u)%C.length,f=u-Math.floor(u),a=C[i],b=C[(i+1)%C.length];
  g.globalAlpha=nt?.55:.45;g.fillStyle='rgb('+[0,1,2].map(function(z){return Math.round(a[z]+(b[z]-a[z])*f)}).join(',')+')';g.fillRect(0,0,W,H);g.globalAlpha=1}
 ca.drawImage(cv0,q.x,q.y)}
/* over=1: 人より手前を通る乗り物(手前の線路の路面電車)。人に重なったまま止まらないよう、マイク中も走りきる */
function artLayOver0102(cf,S){var M=S&&S.lay0102,L=cf.lay,i,d;if(!M||!L||M.L!==L)return;for(i=0;i<L.length;i++)if(L[i].over){d=M.dq;M.dq=M.dt;layRun0102(L[i],i,M,M.ph!==null||motIdle1223());M.dq=d}}
function artLay0102(cf,S,bg){var L=cf.lay,i,q,im;if(!L||!S)return;var F=layFiles0102(L);for(i=0;i<F.length;i++)if(!artOKimg(artImg(F[i])))return;
 var M=S.lay0102;if(!M||M.L!==L)M=S.lay0102={L:L,p:0,q:0,v:1,dq:0,r:{},last:t,nt:layNight0102(),ph:(typeof G!=='undefined'&&G)?G.phase:null};
 if(M.ph!==null&&G.phase!==M.ph)M.ph=null;
 var idle=M.ph!==null||motIdle1223(),mic=M.ph===null&&motMic1223(),dt=Math.max(0,Math.min(.1,t-M.last));M.last=t;
 M.v+=((mic?0:idle?1:LAY0102.slow)-M.v)*Math.min(1,dt/(LAY0102.ease/3));M.p+=dt*M.v;M.dt=dt;M.dq=mic?0:dt;M.q+=M.dq;
 for(i=0;i<L.length;i++){q=L[i];if(q.over||q.tod==='n'&&!M.nt)continue;
  if(q.k==='win'){var B=layBox0102(q.c),fr=artImg(q.fr),far=artImg(q.f),nr=artImg(q.n),of=Math.round(q.vf*M.p/2)*2,on=Math.round(q.vn*M.p/2)*2;
   layClip0102(q.c);layScroll0102(far,of,q.y,B);layScroll0102(nr,on,q.y,B);(q.mid||[]).forEach(function(m,j){layRun0102(m,i+'m'+j,M,idle)});layPart0102(fr,B);ca.restore();
   (q.top||[]).forEach(function(r){layClip0102([r]);layScroll0102(far,of,q.y,r);layScroll0102(nr,on,q.y,r);ca.restore()});(q.keep||[]).forEach(function(r){layPart0102(bg,r)});continue}
  if(q.k==='img'){im=artImg(q.i);if(q.r)layPart0102(im,q.r);else ca.drawImage(im,0,0);continue}
  if(q.k==='put'){im=artImg(q.i);if(q.r)ca.drawImage(im,q.r[0],q.r[1],q.r[2],q.r[3],q.x,q.y,q.r[2],q.r[3]);else ca.drawImage(im,q.x,q.y);continue}
  if(q.k==='run'){layRun0102(q,i,M,idle);continue}
  if(q.k==='rows'){im=artImg(q.i);var y=q.y-Math.round((q.v*M.p)%q.per);layClip0102([q.c]);ca.drawImage(im,q.x,y);ca.drawImage(im,q.x,y+q.per*2);ca.restore();continue}
  if(q.k==='alt'){var a=Math.floor(M.p/q.s)%2;if(M.p%q.s>.08||M.p<q.s)ca.drawImage(artImg(q.i[a]),q.x[a],q.y);continue}
  if(q.k==='belt'){var W=0,n=q.it.length,per;q.it.forEach(function(z){W=Math.max(W,artImg(z).naturalWidth)});per=Math.max(q.b-q.a,(q.x[1]-q.x[0])*n);
   for(var j=0;j<n;j++){im=artImg(q.it[j]);var x=q.a+(((q.x[j]-q.a+Math.round(q.v*M.p/2)*2)%per)+per)%per,l=Math.min(x-q.a,q.b-im.naturalWidth-x),al=Math.min(1,l/q.fade);if(al<=0)continue;
    ca.globalAlpha=al;ca.drawImage(im,x,q.y[j]+(q.bob&&Math.floor(M.p/.14)%2?q.bob:0));ca.globalAlpha=1}continue}
  if(q.k==='slide'){var u=(M.p/q.t)%1,op=u<.23?0:u<.54?(u-.23)/.31:u<.85?1-(u-.54)/.31:0;q.c.forEach(function(c){var dx=Math.round(c[1]*.89*op/2)*2,hh=q.h||278;layClip0102([[c[0],q.y,c[1],hh]]);
    if(q.bit)ca.drawImage(bg,c[0],q.y,c[1],hh,c[0]+c[2]*dx,q.y,c[1],hh);else ca.drawImage(artImg(q.i),c[0]+c[2]*dx,q.y);ca.restore()});continue}
  if(q.k==='taxi'){var T=M.r[i]||(M.r[i]={u:-q.w});T.u+=M.dq;if(T.u<0)continue;layPart0102(artImg(q.bg),q.r);var v=T.u;if(v<2.99){var tx,ty;if(v<.88){tx=521+(v/.88)*77;ty=457+(v/.88)*53}else{tx=598+800*Math.pow((v-.88)/2,1.75);ty=510}ca.drawImage(artImg(q.i),Math.round(tx),Math.round(ty))}continue}
  if(q.k==='fall')layFall0102(q,M,M.nt)}}
/* 2026-12-23 9都市ぶんの足し(どれも進み具合 M.p で動く=会話中は0.1倍・マイク中は止まる。急に止めない):
   belt  ベルトの上の荷物1つ(左→右。x0〜x1 の外は描かない。端まで行ったら左から出直す。ph=はじめの位置)
   park  車・バス・トナカイ: 少し手前(off px 右)から sec 秒で決まった場所まで来て止まる。bob=歩くときの上下
   win   車内の窓の景色: 遠景と近景の2枚を、窓の四角(r=[x,幅])の中だけに流す(右へ進む電車=景色は左へ)。帯は左右がつながる
   still 動かない手前の絵(窓わく・座席。飛行機の手前に重ねる) */
function motWin1223(q,p){[[q.far,q.vf],[q.near,q.vn]].forEach(function(L){var im=artImg(L[0]);if(im.bad||!artOKimg(im))return;var W=im.naturalWidth,o=Math.round(L[1]*p)%W;
 q.r.forEach(function(r){var sx=(r[0]+o)%W,a=Math.min(r[1],W-sx);ca.drawImage(im,sx,0,a,q.h,r[0],q.y,a,q.h);if(a<r[1])ca.drawImage(im,0,0,r[1]-a,q.h,r[0]+a,q.y,r[1]-a,q.h)})})}
/* 背景に重ねる小さな動き(タスク051)。strips=[{img,x,y,n,fw,fh,step}]。NEARESTの粒のまま(拡大縮小しない)。会話の進み方にはかかわらず、時間だけで切り替わる */
/* strips の絵の名前。imgs=[...] があるときは、場面に入るたびに決めた乱数(ARTRND)で1枚を選ぶ(img だけのときは従来どおり) */
function artStripSrc(q){return q.imgs?q.imgs[ARTRND%q.imgs.length]:q.img}
function artStrips(list,over){for(var i=0;i<(list||[]).length;i++){var q=list[i],im=artImg(artStripSrc(q));if(!!q.over!==!!over||im.bad||!artOKimg(im))continue;var f=Math.floor(t/q.step)%q.n;
  if(q.sync==='beat'&&typeof songBeatN==='function'){var bn=songBeatN();if(bn>=0)f=bn%q.n}   /* タスク066: テーマ曲が鳴っているあいだは、曲の再生位置の拍に合わせて切りかえる(鳴っていないときは、ゆっくりの時間切りかえ) */
  ca.drawImage(im,f*q.fw,0,q.fw,q.fh,q.x,q.y,q.fw,q.fh)}}
/* 人物の絵の置き場: ふつうは npc/ の中。'@' で始まる名前は art/ の直下(先生の素材。タスク068) */
function artNpcSrc(n){return n.charAt(0)==='@'?n.slice(1)+'.png':'npc/'+n+'.png'}
function artOKimg(i){return i.complete&&i.naturalWidth>0}
/* この場面が使う人物の絵の名前(npc/ の中)。ひとつでも読めなければ、場面全体が今までの描画に戻る */
/* タスク237: 並ぶ人の絵の名前(t2- で始まる名前はそのまま、それ以外は w- の縮めた絵)と、頭をそろえる倍率(crowdZ={名前:倍率,'*':全員}。無ければ1) */
function artCrowdN(n){return /^t2-/.test(n)?n:'w-'+n}
function artCrowdZ(cf,n){var z=cf.crowdZ;return ((z&&(z[n]||z['*']))||1)*(cf.cz253||1)}   /* タスク253: 背景ごとの大きさ(cz253) */
function artExtra(cf){var a=[],i;if(cf.seat&&cf.seat.ca)a.push(cf.seat.ca.n);if(cf.hall)['sage','lulu','king'].forEach(function(k){if(cf.hall[k])a.push(cf.hall[k].n)});if(cf.hall&&cf.hall.clerk)a.push(cf.hall.clerk.n);if(cf.hall&&cf.hall.staff)for(var hsk in cf.hall.staff.sp)a.push(cf.hall.staff.sp[hsk]);if(cf.bartender&&cf.bartender.n)a.push(cf.bartender.n);if(cf.stage){var sg=cf.stage.singer;[sg.f,sg.a,sg.b,cf.stage.lulu.n,cf.stage.king.n].forEach(function(n){a.push(n)});(cf.stage.people||[]).forEach(function(q){a.push(q.n)})}if(cf.tk)['clerk','clerkS','lulu','king'].forEach(function(k){if(cf.tk[k])a.push(cf.tk[k].n)});(cf.crowd||[]).forEach(function(c){a.push(artCrowdN(c[0]))});
 (cf.booths||[]).forEach(function(b){a.push(b.n);if(b.sw)a.push(b.sw);if(b.by)for(var bk in b.by)a.push(b.by[bk])});if(cf.tk&&cf.tk.by)for(var tkk in cf.tk.by)a.push(cf.tk.by[tkk]);if(cf.suitImg)a.push(cf.suitImg.n);if(cf.staff)a.push(cf.staff.n);(cf.people||[]).forEach(function(q){a.push(q.n)});
 if(cf.npcS)for(var k in cf.npcS)a.push(cf.npcS[k]);if(cf.dep)a=a.concat(artDepNames(cf.dep));return a}
function artSpKey(){if(!speaker)return null;for(var k in SP)if(SP[k]===speaker)return k;return null}
/* ============================================================
   場面の環境音(タスク236。028 で作った口 __ambGo/__ambScene/__ambDuck/__ambSync をそのまま使う)
   - 場面→音の表(AMB236)は build.py が tour-src/amb236_data.py から入れる。音は tour/assets/amb/ (amb236_gen.py がコードで作ったもの)
   - 鳴るのは場面の中だけ。地図(231 の地図の音楽)・歩いている間・カール・発音教室・カラオケでは鳴らさない
   - Web Audio で鳴らす(iPhone は音声ファイルの音量を変えられないため)。ファイルは「のりしろ+1周+のりしろ」で、a〜b をくり返す
   - 音量: ファイルで小さく作ってあり、設定の「おんがく」つまみに合わせて上下。「まわりの おと」(PREF.amb)と 🔇(kd_snd)で消える。マイクで聞いている間は 0(タスク1218: 0.25秒で下げ、終わったら1.5秒で戻す)
   ============================================================ */
var AMBBASE=ARTBASE.replace(/art\/$/,'amb/');
var AMB236=/*AMB236*/null;
/* タスク1218: 環境音の初期の大きさを .8 → .5 に下げた(最初から小さければ、マイクのときに消えても気になりにくい)。
   すでに「おんがく」つまみを自分で動かしていた人(保存された値が 70 以外)は前の .8 のまま(その人が決めた大きさを変えない)。どちらにしたかは端末に1回だけ覚える */
var AMB_LEVEL=(function(){var K='kd_amb_level1218',v;try{v=localStorage.getItem(K);if(v==='old')return .8;if(v==='new')return .5;
 var p=JSON.parse(localStorage.getItem('kd_prefs_v1')||'null'),mine=!!(p&&typeof p==='object'&&typeof p.bgm==='number'&&p.bgm!==70);
 localStorage.setItem(K,mine?'old':'new');return mine?.8:.5}catch(e){return .5}})();
var AMB_FADE_OUT=.25,AMB_FADE_IN=1.5,ambDuckWas=false,ambFadeEnd=0;   /* マイクの前は 0.25秒で消し、終わったら 1.5秒でゆっくり戻す(Snd.duck と同じ数字) */
var ambAC=null,ambOut=null,ambNow=null,ambWant=null,ambKind=null,ambDuck=false,ambT=0,ambBufs={},ambUse=[],ambWait={};
function ambPref(k,d){try{if(typeof PREF!=='undefined'&&PREF&&typeof PREF[k]==='number')return PREF[k]}catch(e){}return d}
function ambOn(){try{if(localStorage.getItem('kd_snd')==='off')return false}catch(e){}return ambPref('amb',1)!==0}
function ambVol(){return Math.max(0,Math.min(1.5,ambPref('bgm',70)/70))*AMB_LEVEL}
/* いまの場面の音の名前。① 場面の id の決まり ② 場所の id と背景 ③ 場所の id ④ 背景。場面の外では鳴らさない */
function ambKeyFor(kind){var T=AMB236;if(!T)return null;
 if(typeof G!=='undefined'&&G&&G.view==='sea')return T.pl.hnbeach||null;   /* 2026-12-24 ホノルルの海のミニゲーム(sea1223.js。招待・泳いでいる間・終わりの浜辺): 東の浜辺と同じ波の音を続ける。同じ音なので鳴り直さない */
 if(typeof G==='undefined'||!G||!G.scene||(G.view!=='scene'&&G.view!=='cliff'))return (kind&&T.kind[kind])||null;   /* 場面の外: 旅の休養日の海(Snd.go('beach'))だけ */
 var S=G.scene,v=String(S.vid||''),pl=(S.pl&&S.pl.id)||S.id||'',bg=(S.d&&S.d.bg)||(S.ctx&&S.ctx.bg)||'',i;
 for(i=0;i<T.vid.length;i++)if(new RegExp(T.vid[i][0]).test(v))return T.vid[i][1];
 return T.pb[pl+'|'+bg]||T.pl[pl]||T.bg[bg]||null}
function ambCtx(){if(ambAC)return ambAC;var C=window.AudioContext||window.webkitAudioContext;if(!C)return null;
 try{ambAC=new C();ambOut=ambAC.createGain();ambOut.gain.value=0;ambOut.connect(ambAC.destination)}catch(e){ambAC=null}return ambAC}
function ambLevel(){if(!ambOut)return;var v=ambDuck?0:ambVol(),t=ambAC.currentTime,g=ambOut.gain,chg=ambDuck!==ambDuckWas,c;ambDuckWas=ambDuck;
 try{c=g.value;
  if(chg)ambFadeEnd=t+(ambDuck?AMB_FADE_OUT:AMB_FADE_IN);
  if(chg||t<ambFadeEnd){g.cancelScheduledValues(t);g.setValueAtTime(c,t);g.linearRampToValueAtTime(v,ambFadeEnd)}   /* マイクの前後: まっすぐ下げる/上げる */
  else{g.cancelScheduledValues(t);g.setTargetAtTime(v,t,.25)}}catch(e){g.value=v}}
function ambLoad(k,cb){if(ambBufs[k]){cb(ambBufs[k]);return}if(ambWait[k]){ambWait[k].push(cb);return}ambWait[k]=[cb];
 var done=function(b){var w=ambWait[k]||[];delete ambWait[k];if(!b)return;ambBufs[k]=b;ambUse.push(k);while(ambUse.length>4){var o=ambUse.shift();if(!ambNow||ambNow.k!==o)delete ambBufs[o]}w.forEach(function(f){f(b)})};
 try{fetch(AMBBASE+AMB236.snd[k].f).then(function(r){if(!r.ok)throw 0;return r.arrayBuffer()}).then(function(ab){ambAC.decodeAudioData(ab,done,function(){done(null)})}).catch(function(){done(null)})}catch(e){done(null)}}
function ambStop(){var n=ambNow;ambNow=null;if(!n)return;try{var t=ambAC.currentTime;n.g.gain.cancelScheduledValues(t);n.g.gain.setTargetAtTime(0,t,.25);n.src.stop(t+1.2)}catch(e){try{n.src.stop()}catch(e2){}}}
function ambStart(k,buf){var s=AMB236.snd[k];ambStop();
 var src=ambAC.createBufferSource(),g=ambAC.createGain(),t=ambAC.currentTime;src.buffer=buf;src.loop=true;src.loopStart=s.a;src.loopEnd=Math.min(s.b,buf.duration);
 g.gain.value=0;src.connect(g);g.connect(ambOut);src.start(t,s.a+Math.random()*(src.loopEnd-s.a)*.9);g.gain.setTargetAtTime(1,t,.3);ambNow={k:k,src:src,g:g}}
function ambApply(){ambT=0;var k=ambKind===null?null:ambKeyFor(ambKind);
 if(!ambOn()||document.hidden)k=null;ambWant=k;
 if(!k){ambStop();if(ambAC&&document.hidden){try{ambAC.suspend()}catch(e){}}return}
 if(!ambCtx())return;if(ambAC.state==='suspended'&&!document.hidden){try{var r=ambAC.resume();if(r&&r.catch)r.catch(function(){})}catch(e){}}
 ambLevel();if(ambNow&&ambNow.k===k)return;
 ambLoad(k,function(b){if(ambWant===k&&!(ambNow&&ambNow.k===k))ambStart(k,b)})}
/* 同じ一瞬に何度呼ばれても、最後の状態で1回だけ決める(場面の切りかえで G.scene が入れかわってから見る) */
function ambSched(){if(!ambT)ambT=setTimeout(ambApply,0)}
window.__ambGo=function(kind){ambKind=kind||null;ambSched()};
window.__ambScene=function(kind){if(kind)ambKind=kind;else if(ambKind===null)ambKind='scene';ambSched()};
window.__ambDuck=function(f){ambDuck=!!f;ambLevel();if(window.__songSync)window.__songSync()};   /* マイクで聞いているあいだは、曲(タスク049)も止める */
window.__ambSync=function(){ambSched()};
window.__AMB={table:AMB236,keyFor:ambKeyFor,now:function(){return ambNow?ambNow.k:null},want:function(){return ambWant},on:ambOn,vol:ambVol,duck:function(){return ambDuck}};
function ambUnlock(){if(ambWant&&ambCtx()&&ambAC.state==='suspended'&&!document.hidden){try{var r=ambAC.resume();if(r&&r.catch)r.catch(function(){})}catch(e){}}}
['pointerdown','touchend','click','keydown'].forEach(function(e){document.addEventListener(e,ambUnlock,true)});
document.addEventListener('visibilitychange',function(){ambApply();if(!document.hidden)ambUnlock()});
