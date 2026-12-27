"""リズムのテーブル 14都市×3曲の中身。言葉・メロディ・拍・場面は、全部この試作のために書いたもの(既存の曲は使わない)。
 warm=言葉の部(1行=1ます。ふつうはルルが半分言い、キングが半分で返す) lines=歌の4行 form=歌う順(L ルル / A みんな / K キング / G その場所の人、+ は半音2つ上げる)
 {x,y} は見る場所(背景の絵の中の座標)。@ は拍、/ の後ろは音程。書き方のくわしい決まりは tour_kit.py。"""
US = (('af_bella', 1.0, .012), ('am_michael', 1.0, -.01), ('af_nova', 1.06, .02))
US2 = (('af_sarah', 1.0, .012), ('am_eric', 1.0, -.01), ('am_puck', 1.04, .02))
US3 = (('af_kore', 1.02, .012), ('am_fenrir', 1.0, -.01), ('af_aoede', 1.05, .02))
UK = (('bf_emma', 1.0, .012), ('bm_george', 1.0, -.01), ('bf_isabella', 1.05, .02))
UK2 = (('bf_alice', 1.0, .012), ('bm_lewis', 1.0, -.01), ('bm_daniel', 1.04, .02))
def g(n, voice, pitch, art, w, x=640, by=842): return dict(n=n, v=dict(voice=voice, pitch=pitch, speed=.98), art=art, w=w, x=x, by=by)
def sc(a, ay, b, by, G): return dict(a=[a, ay], b=[b, by], g=[G['art'], G['x'], G['by'], G['w']])
CITY = {}
def city(k, jp, en, crowd, *songs): CITY[k] = dict(jp=jp, en=en, crowd=crowd, songs=list(songs))
def S(title, sub, G, a, b, **k):
    k.update(title=title, sub=sub, g=G, scene=sc(*a, *b, G))
    if k.get('props'): k['scene']['p'] = k.pop('props')
    return k
LAKA = 'L1 L2 L3 L4 / A1 A2 A3 A4 / K1 K2 K3 K4 / +A1 +A2 +A3 +A4'
PAIRS = 'L1 A1 / L2 A2 / L3 A3 / L4 A4 / K1 K2 K3 K4 / +A1 +A2 +A3 +A4'
GROW = 'L1 L2 / A1 A2 / L3 L4 / A3 A4 / K1 K2 K3 K4 / +A1 +A2 +A3 +A4'
DUET = 'L1 K2 L3 K4 / K1 L2 K3 L4 / A1 A2 A3 A4 / +A1 +A2 +A3 +A4'
GUEST = 'G1 G2 G3 G4 / L1 L2 L3 L4 / K1 K2 K3 K4 / +A1 +A2 +A3 +A4'
CALL = 'L1 A2 L3 A4 / G1 A2 G3 A4 / K1 A2 K3 A4 / +A1 +A2 +A3 +A4'
ROUND = 'L1 L2 L3 L4 / A1~4 A2~1 A3~2 A4~3 / K1 K2 K3 K4 / +A1~4 +A2~1 +A3~2 +A4~3'

# ============================== 東京(羽田) ==============================
G1 = g('Officer', 'am_onyx', 1.0, 'n262h118-hnd_immig', 122); G2 = g('Guard', 'af_sarah', 1.02, 'n262h133-hnd_security', 133); G3 = g('Staff', 'af_nova', 1.0, 'hgate-staff-ow-f', 118)
city('tokyo', '東京（羽田）', 'Tokyo', US,
 S('Passport, Please!', 'スクールから出国審査へ。p の音。', G1, ('tokyo-school-v1', 440), ('haneda-exit-immigration-v2', 440),
   feel='s', bpm=[92, 98, 104], key=0, scale='yo', knee='x.......x.......', clap='....x.......x...', dr=[('taiko', 'x.....x.x.......', .8, 0), ('shime', '....x.o.....x.oo', .8, 1), ('tock', '..o...o...o...o.', .5, 2)],
   bass=('ubass', '1.....1.5...1...', .7), comp=[('koto', '1.2.3.5.4.3.2.3.', .8, 1), ('flute', '........1~~~2~~~', .3, 3, 12)], mel=('koto', .9), chw='F Dm C F', ch='F Dm C+F Dm+F', chc='C',
   warm=['#passport *Passport, *passport!', 'Your *passport, *please!', '#please *Please, *please!', 'This *page, *please!', '#plane *Plane, *plane!', 'It\'s *my *plane!', '#pack *Pack, *pack!', 'I *packed it *all!',
         'G: *Passport, *please! || L: *Here you *are!', 'G: *Passport, *please! || K: *Here you *are!', 'G: *First *trip? || L: *Yes, my *first!', 'G: *First *trip? || K: *Yes, my *first!', '=L: *passport *please *plane *pack', '=A: *passport *please *plane *pack', '=A: *passport *please *plane *pack'],
   call='*Now *sing it, *King!', lines=['*Passport,/3,4 *please,/6 my/5 *passport,/4,3 *please!/4', '*Please/6 *look/6 at/5 the/4 *page!/5', '*Plane/6 to/5 the/6 *place/7 I/6 *want/5 to/4 *go!/6', '*Pack/4 it,/3 *pack/5 it,/4 *off/6 we/4 *go!/3'], form=LAKA, hey=('Hey!', 3.5), end='Go!', cams=('768,300', '400', '1100', '768')),
 S('Show Me Your Shoes', '保安検査場。sh と s の聞き分け。', G2, ('haneda-exit-immigration-v2', 440), ('haneda-security-v2', 440),
   feel='t', bpm=[96, 102, 108], key=2, scale='yo', knee='x.....x.....', clap='...x.....x.x', dr=[('taiko', 'x....ox.....', .7, 0), ('shime', '..o..o..o.oo', .8, 1), ('chup', '...x.....x..', .8, 2)],
   bass=('ubass', '1..5..1..5..', .6), comp=[('shami', '1.21.31.21.3', .8, 1), ('shami', '...x.....x..', .7, 2)], mel=('shami', 1.1), chw='F F C Dm', ch='F C+F Dm C+F', chc='C',
   warm=['#shoes *Shoes, *shoes!', '*Show me your *shoes!', '#socks *Socks, *socks!', '*See my *socks!', '#shirt *Shirt, *shirt!', 'A *short *shirt!', '#sit *Sit, *sit!', '*Sit on the *seat!',
         '*Shoes, *socks!', '*Socks, *shoes!', '*Shirt, *socks, *shoes!', '*Socks, *shoes, *shirt!', 'G: *Are these your *shoes? || L: *Sure, they *are!', 'G: *Are these your *shoes? || K: *Sure, they *are!', '=A: *shoes *socks *shirt *sit'],
   call='*Shake it, *shake it, *sing!', callcam='run', lines=['*Shoes/6 and/5 *socks,/4 and/3 *shoes/4 and/5 *socks!/6', '*Socks/7 so/6 *soft,/7 *see/6 them/5 *stop!/4', '*Shirts/6 and/5 *shoes/4 in/3 the/4 *same/5 *box!/3', '*Sit/4 for/5 a/4 *second,/6,5 then/4 *sing/5 *some!/3'], form=PAIRS, hey=('Hey!', 3.67), end='Shoes!', cams=('600', '1000', '768', '500')),
 S('Wait at the Gate', '夜の搭乗ゲート。「エー」ではなく、ei と動く音。', G3, ('haneda-security-v2', 440), ('haneda-departure-gate-v2-ow', 400),
   feel='s', bpm=[96, 100], key=-2, scale='major', knee='x.........x.....', clap='....x.......x...', dr=[('kick', 'x..o......x.....', .8, 0), ('snare', '....x.......x...', .5, 1), ('brush', '..o...o...o...o.', .7, 1), ('rim', '.......o..o....o', .6, 2)],
   bass=('ubass', '1..1..5.8..5..7.', .7), comp=[('epi', 'x~~.o~..x~~.o~~.', 1.1, 1), ('vibes', '......5.....6...', .5, 2), ('strs', 'o~~~~~~~~~~~~~~~', .35, 3, 12)], mel=('epi', 1.6), chw='FM7 Em7 Dm7 G7', ch='FM7+G7 Em7+Am7 Dm7+G7 CM7', chc='G7',
   warm=['#wait *Wait, *wait!', '*Wait a *day!', '#late *Late, *late!', 'We\'re *late, *wait!', '#gate *Gate, *gate!', '*Wait at the *gate!', '#stay *Stay, *stay!', '*Stay with *me!',
         '=L: *wait', '=K: *wait', '=L: *wait *late', '=K: *wait *late', '=L: *wait *late *gate', '=K: *wait *late *gate', '=A: *wait *late *gate *stay'],
   call='Now *play it *again, *King!', lines=['*Wait/5 a/5 *day,/6 I/5 can/6 *wait/8 a/7 *day!/6', '*Late/5 at/5 *night,/7 but/6 it\'s/5 *fine/6 to/6 *play!/7', '*Gate/4 by/4 *gate,/6 we/5 *find/4 the/5 *way!/2', '*Stay/3 with/3 me,/3 *King,/5 and/4 we\'ll/3 *be/2 *okay!/1,1'], form=DUET, hey=None, drop=1, end='Away!', cams=('500', '900', '700', '1100')))

# ============================== ドーハ ==============================
G1 = g('Seller', 'am_fenrir', .98, 'n131-doh-spice', 172); G2 = g('Captain', 'am_onyx', 1.0, 'n131-doh-dhow-captain', 210); G3 = g('Traveler', 'am_eric', 1.0, 'n131-doh-traveler-suitcase', 216)
city('doha', 'ドーハ', 'Doha', US2,
 S('This, These, Those', 'スーク。にごる th の音。近くと遠くを指します。', G1, ('doha-school-v1', 440), ('doha-souq-square-v1', 440),
   feel='s', bpm=[94, 100, 104], key=2, scale='hij', knee='x.......x.......', clap='....x.......x.x.', dr=[('dum', 'x.......xx......', .9, 0), ('tek', '..x...x.....x.o.', .8, 1), ('tek', '...-.-..--.-.-.-', .5, 2)],
   bass=('ubass', '1...1...1.5.4...', .7), comp=[('oud', '1.2.3.2.1.3.2.1.', .8, 1), ('strs', '........o~~~~~~~', .5, 2, 12)], mel=('oud', 1.1), chw='C C Bbm C', ch='C C+Db Bbm C', chc='Db',
   warm=['{200}#this *This, *this!', '{200}*This one, *please!', '{200}#these *These, *these!', '{200}*These are *nice!', '{1400}#those *Those, *those!', '{1400}*Those over *there!', '{1100}#there *There, *there!', '{1100}*There, by the *door!',
         '{200;1400@1}*This, *those!', '{1400;200@1}*Those, *these!', '{200}G: *This or *these? || L: *These are *mine!', '{1400}G: *These or *those? || K: *Those are *mine!', '{200}=L: *this *these *those *there', '=A: *this *these *those *there'],
   call='*Now *point and *sing, *King!', lines=['*This/1 is/1 the/2 *one/3 I/4 *want/5 to/4 *buy!/3', '*These/5 are/5 the/6 *ones/5 that/4 are/3 *red/4 and/3 *dry!/2', '*Those/8 are/8 the/7 *lamps/6 that/5 are/4 *up/5 so/6 *high!/5', '*There/4 is/3 the/4 *door/3 so/2 *wave/3 *goodbye!/2,1'], form=PAIRS, hey=('Hey!', 3.5), end='Yalla!', cams=('200', '260', '1400', '1000')),
 S('First Turn, Right Turn', 'コルニーシュの海辺。口を丸めて引く er の音。', G2, ('doha-souq-square-v1', 440), ('doha-corniche-v1', 335),
   feel='t', bpm=[88, 94, 98], key=0, scale='dor', knee='x.....x.....', clap='..x.x...x.x.', dr=[('dum', 'x..x..x.x...', .85, 0), ('tek', '..o.xo..o.xo', .7, 1), ('lo', '....x.....x.', .7, 2)],
   bass=('ubass', '1..1.5..1.5.', .7), comp=[('oud', '1.23.21.32.1', .7, 1), ('flute', '1~~~~~2~~3~~', .35, 2, 12)], mel=('oud', 1.1), chw='Cm Cm F Gm', ch='Cm F+Gm Bb+F Gm+Cm', chc='Gm',
   warm=['#first *First, *first!', 'My *first *bird!', '{300}#turn *Turn, *turn!', '{1200}*Turn, *turn, *turn!', '#learn *Learn, *learn!', '*Learn the *word!', '#world *World, *world!', '*Around the *world!',
         '*First, *turn!', '*Learn, *turn!', '*Turn, *learn, *turn!', 'G: *Your turn, *King? || L: *Yes, my *turn!', 'G: *Your turn, *King? || K: *Yes, my *turn!', '=A: *first *turn *learn *world'],
   call='It\'s *your *turn, *King!', lines=['*First/5 you/5 *see/6 a/5 *bird/5 in/4 the/3 *sky,/4', '*Turn/4 to/4 the/5 *sea/6 and/5 *turn/4 to/5 the/6 *side,/5', '*Learn/8 a/7 *word/6 and/5 *say/6 it/5 to/4 *me,/5', '*World,/3 you/2 are/3 *big/4 and/3 the/3 *world/2 is/1 *free!/1'], form=GROW, hey=('Hey!', 3.67), end='Turn!', cams=('300', '1000', '768', '1250')),
 S('Big Yellow Bear', '空港の大きなクマ。文がのびても、拍は同じ。', G3, ('doha-corniche-v1', 335), ('doha-lampbear-v1', 330),
   feel='s', bpm=[97, 102, 107], key=-2, scale='major', knee='x...x...x...x...', clap='....x.......x...', dr=[('tom2', 'x.......x.......', .7, 0), ('tock', '..x...x...x...x.', .7, 1), ('snare', '....x.......x.oo', .4, 2)],
   bass=('tuba', '1...5...1...5...', .8), comp=[('pizz', '..x...x...x...x.', .9, 1), ('flute', '1.2.3...3.2.1...', .3, 2, 12)], mel=('flute', 1.0), chw='C C F G', ch='C F+C F+C G+C', chc='G',
   warm=['#bear *Big *bear!', 'A *big, *big *bear!', 'A *big and *yellow *bear!', 'It\'s a *big old *yellow *bear!', '#sit *Bears *sit!', 'The *bear is *sitting!', 'The *bear will be *sitting!', 'The big *bear will be *sitting!',
         '#bye *Bye, *bear!', '*Goodbye, *bear!', 'G: Is it *real? || L: *No, it\'s a *lamp!', 'G: Is it *real? || K: *No, it\'s a *lamp!', '=L: *big *yellow *hello *bye', '=A: *big *yellow *hello *bye'],
   call='*Say *hello and *sing, *King!', lines=['*Big/1 bear,/3 *big/5 bear,/3 *sitting/6,5 in/4 the/5 *hall!/3', '*Yellow/6,5 bear,/4 *yellow/6,5 bear,/4 *taller/5,4 than/3 us/4 *all!/2', '*Hello/3,5 bear,/8 *hello/3,5 bear,/8 *where/6 do/6 you/5 *go?/4', '*Bye,/5 bye,/4 *yellow/3,4 bear,/5 I/5 *miss/4 you/3 *so!/1'], form=DUET, hey=None, end='Bye!', cams=('768', '768', '700', '768'), ratio=3.4))

# ============================== アテネ ==============================
G1 = g('Guide', 'af_kore', 1.0, 'n254h123-a_acro', 148); G2 = g('Grandma', 'bf_isabella', .96, 'n254h116-a_cat', 126); G3 = g('Seller', 'am_michael', .98, 'n254h118-a_olive', 172)
city('athens', 'アテネ', 'Athens', US3,
 S('Up, Up, Up to the Sun', 'アクロポリス。口を大きく開けない「ア」の音。7拍子です。', G1, ('athens-school-v1', 440), ('athens-acropolis-view', 440),
   feel='7', bpm=[312, 330, 348], key=0, scale='major', knee='x......x......', clap='...x.x....x.x.', dr=[('dum', 'x..x...x..x...', .7, 0), ('tek', '.oo.x.x.oo.x.x', .5, 1)],
   bass=('ubass', '1..5.1.1..5.1.', .7), comp=[('bouz', 'x.ox.x.x.ox.x.', .8, 1), ('bouz', '1.23.2.1.32.1.', .6, 2, 12)], mel=('bouz', 1.3), chw='C C F G', ch='C F G F+C', chc='G',
   warm=['#up *Up, *up!', '*Up the *hill!', '*Come *up, *up!', '#sun *Sun, *sun!', '*Up to the *sun!', '#run *Run, *run!', '*Run in the *sun!', '#fun *Fun, *fun!', '*This is *fun!',
         '*Up, *run!', '*Sun, *fun!', '*Up, *up, *run!', 'G: *Are you *up? || L: I\'m *up!', 'G: *Are you *up? || K: I\'m *up!', '=A: *up *sun *run *fun'],
   call='*Come and *sing it, *King!', lines=['0 3 7 10| *Up/1 the/2 *hill,/3 *up/5 the/4 *hill!/3', '0 3 7 10| *Sun/4 is/4 *hot,/6 but/6 *look,/5 I/4 *will!/2', '0 3 7 10| *Run/5 to/5 the/6 *top/7 and/7 *run/8 a/7 *mile!/5', '0 3 7 10| *Fun/6 for/5 *us,/4 so/4 *come/3 and/2 *smile!/1'], form=PAIRS, hey=('Opa!', 12), end='Opa!', cams=('500', '768', '1200', '900')),
 S('The Cat That Sat', 'アナフィオティカの坂道。「ア」と「エ」の間の音。だんだん速くなります。', G2, ('athens-acropolis-view', 440), ('athens-anafiotika', 440),
   feel='s', bpm=[78, 84, 92, 100, 110, 122], key=2, scale='major', knee='x...x...x...x...', clap='..x...x...x...x.', dr=[('stomp', 'x.......x.......', .6, 0), ('tek', '..o...o...o...o.', .7, 1), ('tock', 'o.o.o.o.o.o.o.o.', .3, 3)],
   bass=('ubass', '1.......5.......', .8), comp=[('bouz', '..x...x...x...x.', .9, 1), ('acc', 'o~~~~~~~o~~~~~~~', .5, 2)], mel=('mando', 1.2), chw='Am Am Dm E7', ch='Am Dm E7 Am', chc='E7',
   warm=['#cat A *cat, a *cat!', '*That *cat!', '*That *black *cat!', 'Look at *that *black *cat!', '#sat It *sat, it *sat!', 'The *cat *sat!', 'The *cat *sat *back!', 'The *black cat *sat right *back!',
         'G: Is *that your *cat? || L: *That is *that!', 'G: Is *that your *cat? || K: *That is *that!', '#fast *Fast, *fast!', '=L: *cat *sat *back *fast', '=A: *cat *sat *back *fast'],
   call='*Clap your *hands and *sing!', lines=['*Cat/6 on/6 the/7 *step/8 and/8 a/9 *cat/8 on/7 the/6 *mat!/6', '*Sat/4 in/4 the/5 *sun/6 with/6 a/5 *big/4 black/5 *hat!/4', '*Back/7 to/7 the/8 *wall/9 and/9 it\'s/8 *looking/7,7 at/8 *me!/7', '*Fast/8 as/8 a/7 *flash,/6 it/5 *jumped/5# off/5# the/7 *tree!/6'], form='L1 L2 L3 L4 / K1 K2 K3 K4 / A1 A2 A3 A4 / +K1 +K2 +K3 +K4 / +A1 +A2 +A3 +A4', hey=('Hey!', 3.5), end='Opa!', cams=('400', '1100', '700', '1250')),
 S('Five Olives, Please', '市場のオリーブ屋さん。下くちびるをかむ v の音。', G3, ('athens-anafiotika', 440), ('athens-market', 420),
   feel='s', bpm=[96, 101, 106], key=-2, scale='mix', knee='x.....x...x.....', clap='....x.......x...', dr=[('kick', 'x.....x...x.....', .7, 0), ('tek', '....x..o....x.oo', .8, 1), ('block', 'o..o..o...o..o..', .4, 2)],
   bass=('ubass', '1.....5.1...5...', .7), comp=[('bouz', 'x..x..x...x..x..', .8, 1), ('flute', '3~~~2~1~~~......', .35, 2, 12)], mel=('bouz', 1.4), chw='C Bb C Bb', ch='C Bb+C F Bb+C', chc='Bb',
   warm=['{450}#five *Five, *five!', '{450}*Five, *please!', '#love *Love, *love!', 'I *love *these!', '#leave *Leave, *leave!', '*Leave me *five!', '#very *Very, *very!', '*Very, very *good!',
         'G: How *many? || L: *Five *olives!', 'G: How *many? || K: *Five *olives!', 'G: *Do you *love them? || L: *Yes, I *love them!', 'G: *Do you *love them? || K: *Yes, I *love them!', '=L: *five *love *leave *very', '=A: *five *love *leave *very'],
   call='*Move it *over and *sing, *King!', lines=['*Five/1 for/1 *me/3 and/3 *five/5 for/4 *you!/3', '*Love/4 the/4 *green/5 and/5 the/6 *silver/7b,6 *too!/5', '*Leave/8 the/8 *big/7b one,/6 *leave/5 the/6 *small,/5', '*Very/4,3 *very/4,5 good,/6 I/6 *love/5 them/3 *all!/1'], form=GUEST, hey=('Hey!', 3.5), end='Love it!', cams=('450', '768', '1000', '700')))

# ============================== ローマ ==============================
G1 = g('Traveler', 'am_puck', 1.0, 'n1217h116-m_coin', 150); G2 = g('Guide', 'am_michael', .97, 'n1217h170-m_mouth', 156); G3 = g('Seller', 'am_fenrir', 1.0, 'n1217h170-m_market', 124)
city('rome', 'ローマ', 'Rome', US,
 S('Three Coins, Throw!', 'トレビの泉。th のあとに r が続く音。', G1, ('rome-school-v1', 440), ('rome-trevi', 480),
   feel='t', bpm=[93, 100, 107], key=-3, scale='major', knee='x.....x.....', clap='...x.....x..', dr=[('kick', 'x..o..x..o..', .7, 0), ('tek', '.oo.oo.oo.oo', .6, 1), ('block', 'x..x..x..x..', .35, 2)],
   bass=('ubass', '1..5..1..5..', .75), comp=[('mando', '.xo.xo.xo.xo', .7, 1), ('acc', 'o~~~~~o~~~~~', .5, 2)], mel=('mando', 1.3), chw='C C G G', ch='C F G G+C', chc='G',
   warm=['#three *Three, *three!', '*Three little *coins!', '#throw *Throw, *throw!', '{768,300}*Throw it *back!', '#through *Through, *through!', '*Through the *air!', '#thrill *Thrill, *thrill!', '*What a *thrill!',
         '*Three, *throw!', '*Throw it *through!', '*Three, *throw, *through!', 'G: *How many *coins? || L: *Throw *three!', 'G: *How many *coins? || K: *Throw *three!', '{768,300}=A: *three *throw *through *thrill'],
   call='*Ready to *throw and *sing?', lines=['*Three/5 little/6,6 *coins/8 in/7 my/6 *hand/5 *today,/4,3', '*Throw/6 them/6 all/5 *over/4,5 my/6 *shoulder/8,7 *away!/6,5', '*Through/7 the/7 blue/7 *air/9 and/9 the/8 *water/7,6 they/5 *go,/4', '*Thrilling/3,4 to/5 *hear/6 how/6 they/5 *splash/4 down/3 *below!/2,1'], form=LAKA, hey=('Ciao!', 3), end='Ciao!', cams=('768', '768,330', '768,300', '768')),
 S('Is It True?', '真実の口。t のあとに r が続く音。急に音が止まります。', G2, ('rome-trevi', 480), ('rome-mouth', 440),
   feel='s', bpm=[96, 100], key=0, scale='harm', knee='x.......x.......', clap='....x.......x...', dr=[('tom2', 'x.....x.x.......', .7, 0), ('rim', '....x..o....x.o.', .8, 1), ('snare', '..............xx', .35, 2)],
   bass=('ubass', '1.....5.1...5...', .75), comp=[('strs', 'x...x...x.....x.', .9, 1), ('acc', '1.2.3.5.3.2.1.2.', .5, 2)], mel=('strs', 2.0), chw='Cm Fm G Cm', ch='Cm Fm G G+Cm', chc='G',
   warm=['{900}#true *True, *true!', '{900}G: *Is it *true? || L: It\'s *true!', '{900}G: *Is it *true? || K: It\'s *true!', '#try *Try, *try!', 'G: *Try your *hand! || L: I\'ll *try, I\'ll *try!', 'G: *Try your *hand! || K: I\'ll *try, I\'ll *try!', '#trust *Trust, *trust!', 'G: You *trust me? || L: I *trust you!', 'G: You *trust me? || K: I *trust you!',
         '#trick *Trick, *trick!', 'It\'s *not a *trick!', '=L: *true *try *trust *trick', '=A: *true *try *trust *trick'],
   call='*Tell me the *truth and *sing!', lines=['*True/5 or/5 *not,/6 now/6 *tell/5 it/4 to/3 *me!/5', '*Try/6 with/6 your/7 *hand/8 and/8 *wait/7 and/6 *see!/4', '*Trust/7 the/7 *stone,/9 it/9 *knows/8 the/7 *way,/5', '*Tricks/4 will/4 *stop/3 if/3 you/2 *lie/2 *today!/7,8'], form='L1 K2 L3 K4 / G1 A2 G3 A4 / K1 K2 K3 K4 / +A1 +A2 +A3 +A4', hey=None, drop=1, end='True!', cams=('900', '500', '900', '768')),
 S('Tomato, Potato, Banana', '市場。長い単語は、まん中だけ強く。3拍子です。', G3, ('rome-mouth', 440), ('rome-market', 470), syl=1,
   feel='w', bpm=[142, 150, 158], key=0, scale='major', knee='x.....x.....', clap='..x.x...x.x.', dr=[('kick', 'x.....x.....', .6, 0), ('brush', '..x.x...x.x.', .8, 1), ('tock', '....o.....oo', .5, 2)],
   bass=('ubass', '1.....5.....', .8), comp=[('acc', '..x.x...x.x.', .8, 1), ('mando', '1~~~~~3~~~~~', .5, 2, 12)], mel=('acc', 1.8), chw='C C F G', ch='C G F G+C', chc='G',
   warm=['{500}#tomato *Tomato!', '{500}A *ripe *tomato!', '{700}#potato *Potato!', '{700}A *hot *potato!', '{1100}#banana *Banana!', '{1100}A *long *banana!', '{1400}#zucchini *Zucchini!', '{1400}A *green *zucchini!',
         '=L: *Tomato, *potato!', '=K: *Tomato, *potato!', '=L: *Banana, *zucchini!', '=K: *Banana, *zucchini!', 'G: What *is it? || L: *Tomato!', 'G: What *is it? || K: *Tomato!', '=A: 0 1.5 3 4.5| *tomato *potato *banana *zucchini'],
   call='*Sing for your *supper, *King!', lines=['0 3| *Tomato,/3,5,3 *potato,/4,6,4', '0 2 3| *Potatoes,/4,5,4 *hot/7 *potatoes,/7,9,7', '0 3| *Banana,/6,8,6 *banana,/6,9,8', '0 3| *Zucchini,/7,9,7 *tomatoes!/7,8,8'], form=PAIRS, end='Buono!', cams=('500', '700', '1100', '1400')))

# ============================== チューリッヒ ==============================
G1 = g('Watchmaker', 'bm_george', 1.0, 'n1217h107-z_watch', 131); G2 = g('Cook', 'af_nova', 1.02, 'n1217h193-z_fondue', 178); G3 = g('Captain', 'am_onyx', 1.02, 'n1217h123-z_boat', 108)
city('zurich', 'チューリッヒ', 'Zurich', UK2,
 S('Tick, Tock, Stop', '時計屋さん。短い o の音。遅い時計と速い時計が鳴ります。', G1, ('zurich-school-v1', 440), ('zur-shop', 440),
   feel='s', bpm=[100, 104], key=0, scale='major', knee='x...x...x...x...', clap='....x.......x...', dr=[('tock', 'x.......x.......', .9, 0), ('block', '....x.......x...', .7, 0), ('block', '..o...o...o...o.', .4, 1), ('crick', '.o.o.o.o.o.o.o.o', .5, 3)],
   bass=('ubass', '1...5...1...5...', .7), comp=[('box', '1.3.2.3.1.3.2.5.', .8, 1), ('pizz', '..x...x...x...x.', .8, 2)], mel=('box', 1.4), chw='C C F G', ch='C G F+G C', chc='G',
   warm=['#tock *Tick, *tock!', '*Tick, *tock, *tick, *tock!', '{250}#clock *Clock, *clock!', '{250}*Look at the *clock!', '{250}*Clock, *clock, *clock, *clock!', '#shop *Shop, *shop!', '*Clocks in the *shop!', '*Shop, *shop, *shop, *shop!', '#stop *Stop, *stop!', '*Stop the *clock!', '*Stop, *stop, *stop, *stop!',
         'G: *Is it *slow? || L: *No, it *stopped!', 'G: *Is it *slow? || K: *No, it *stopped!', '=L: *tock *clock *shop *stop', '=A: *tock *clock *shop *stop'],
   call='*Tick, *tock, *sing, *King!', lines=['*Tock/5 goes/5 the/6 *little/8,5 one,/5 *up/6 on/5 the/4 *wall,/3', '*Clocks/4 in/4 the/5 *window/7,4 are/4 *big/5 and/4 are/3 *small,/2', '*Shops/3 in/3 the/4 *city/6,4 all/5 *open/6,5 at/4 *nine,/5', '*Stop/8 for/7 a/6 *minute,/5,4 it\'s/4 *music/3,2 *time!/1'], form=LAKA, hey=('Tick, tock!', 3), end='Stop!', cams=('250', '1100', '600', '768')),
 S('Dip It in the Cheese', 'フォンデュのお店。長い ee と短い i。3拍子です。', G2, ('zur-shop', 440), ('zur-fondue', 440),
   feel='w', bpm=[136, 144, 152], key=-2, scale='major', knee='x.....x.....', clap='..x.x...x.x.', dr=[('kick', 'x.....x.....', .5, 0), ('stomp', 'x...........', .5, 1), ('tock', '..o.o...o.o.', .5, 1), ('cow', '......x.....', .4, 2)],
   bass=('tuba', '1.....5.....', .8), comp=[('acc', '..x.x...x.x.', .8, 1), ('khim', '1.2.3.5.3.2.', .5, 2, 12)], mel=('acc', 1.8), chw='C G F C', ch='C G F+G C', chc='G',
   warm=['#cheese *Cheese, *cheese, *cheese!', '*Cheese, *please!', '#dip *Dip, *dip, *dip!', '*Dip it *in!', '#eat *Eat, *eat, *eat!', '*Eat the *cheese!', '#sip *Sip, *sip, *sip!', '*Sip a bit!',
         '*Cheese, *dip!', '*Dip, *cheese!', '*Eat, *sip, *eat!', '*Sip, *sip, *eat!', 'G: *How *is it? || L: It\'s *really *big!', 'G: *How *is it? || K: It\'s *really *big!', '=A: *cheese *dip *eat *sip'],
   call='*Dip your *bread and *sing!', lines=['0 2 4| *Cheese/3 in/4 a/5 *big,/8 big/7 *pot,/5', '*Dip/4 a/5 *bit/6 of/6 *bread/7 it\'s/6 *hot!/5', '*Eat/6 it/6 *slowly,/8,7 *piece/6 by/5 *piece,/4', '0 3 5| *Sip/5 a/5 bit/5 of/4 *tea/3 with/2 the/2 *cheese!/1'], form=CALL, end='Cheese!', cams=('768', '768', '500', '1000')),
 S('Boat, Go Slow', '湖の船。「オー」ではなく、ou と動く音。最後は輪唱です。', G3, ('zur-fondue', 440), ('zur-pier', 440),
   feel='t', bpm=[84, 90], key=3, scale='major', knee='x.....x.....', clap='......x.....', dr=[('hum', 'x...........', .5, 0), ('brush', 'x..o..x..o..', .8, 1), ('cow', '...........o', .3, 2)],
   bass=('ubass', '1..5..1..5..', .7), comp=[('horn', 'x~~~~~x~~~~~', .6, 1), ('khim', '123235123235', .6, 2)], mel=('horn', 1.5), chw='C C C G', ch='C+G C+G C+G C+G', chc='G',
   warm=['{1100}#boat *Boat, *boat!', '{1100}*Boat on the *lake!', '#slow *Slow, *slow!', '*Go so *slow!', '#home *Home, *home!', 'I\'m *going *home!', '{1200}#row *Row, *row!', '{1200}*Row the *boat!',
         '*Oh, *no! It\'s *cold!', '*Hold your *coat!', '=L: *boat *slow *home *row', '=A: *boat *slow *home *row', '=A: *boat *slow *home *row'],
   call='*Slowly *now, *sing with *me!', lines=['*Boat/1 on/2 the/3 *lake,/5 don\'t/4 *go/2 too/2 *slow,/2', '*Slow/3 are/4 the/5 *waves/8 and/7 *low/7 is/6 the/5 *snow,/5', '*Home/5 is/5 the/5 *hill/3 where/3 the/3 *yellow/4,4 lights/4 *glow,/7', '*Row/8 with/7 me/6 *over,/5,3 oh/3 *over/4,2 we/2 *go!/5'], form=ROUND, hey=None, end='Ahoy!', cams=('1000', '700', '500', '1100'), ratio=4.5))

# ============================== フランクフルト ==============================
G1 = g('Driver', 'am_eric', 1.0, 'n145-f_tram', 116); G2 = g('Seller', 'af_bella', 1.0, 'n1217h118-f_wurst', 142); G3 = g('Traveler', 'af_kore', 1.04, 'n1217h185-f_bridge', 124)
city('frankfurt', 'フランクフルト', 'Frankfurt', US2,
 S('Next Stop, Exit', 'トラム。x の音（クとスをくっつける）。4つ打ちです。', G1, ('frankfurt-school-v1', 440), ('fra-tram', 440),
   feel='s', bpm=[112, 118, 122], key=-3, scale='major', knee='x...x...x...x...', clap='....x.......x...', dr=[('sub', 'x...x...x...x...', .75, 0), ('rim', '..x...x...x...x.', .5, 1), ('block', '.......o..o....o', .5, 2), ('snare', '....x.......x...', .35, 3)],
   bass=('synb', '..1...1...1...5.', .6), comp=[('syn', '1..3..2.1..3..5.', .8, 1), ('pad', 'x~~~~~~~~~~~~~~~', .7, 2)], mel=('syn', 1.6), chw='Am Am F G', ch='Am F C+G Am', chc='E7',
   warm=['#next *Next, *next!', '*What\'s *next?', '#six *Six, *six!', '*Next is *six!', '#fix *Fix, *fix!', '*Fix the *box!', '#exit *Exit, *exit!', '*Next to the *exit!',
         '=L: *next', '=K: *next', '=L: *next *six', '=K: *next *six', '=L: *next *six *fix', '=K: *next *six *fix', '=A: *next *six *fix *exit', 'G: *Next *stop? || L: *Six, the *exit!', 'G: *Next *stop? || K: *Six, the *exit!', '=A: *next *six *fix *exit'],
   call='*Next up, *you *sing, *King!', lines=['*Next/6 stop/6 *next/8 stop/6 *mind/5 the/5 *door!/6', '*Six/6 is/6 the/6 *exit/8,8 for/6 *you/5 and/4 *more!/3', '*Fix/5 your/5 *bag,/7 there\'s/6 *extra/5,4 *room,/5', '*Exit/4,4 to/5 the/5 *market,/7,5 *taxi/7,6 *zoom!/6'], form='L1 L2 L3 L4 / A1 A2 A3 A4 / K1 K2 / A3 A4 / K1 K2 K3 K4 / +A1 +A2 +A3 +A4', hey=('Next!', 3.5), end='Exit!', cams=('400', '900', '1100', '600')),
 S('Bread, Bright and Brown', 'レーマー広場。b のあとに r が続く音。文は後ろから作ります。', G2, ('fra-tram', 440), ('fra-romer', 440),
   feel='s', bpm=[98, 104, 110], key=0, scale='major', knee='x...x...x...x...', clap='..x...x...x...x.', dr=[('stomp', 'x...x...x...x...', .5, 0), ('snare', '..o...o...o...oo', .4, 1), ('cow', '........x.......', .4, 3)],
   bass=('tuba', '1...5...1...5...', .85), comp=[('acc', '..x...x...x...x.', .9, 1), ('brass', '........1.2.3.2.', .4, 2, 12)], mel=('acc', 1.8), chw='C C G G', ch='C G F+C G+C', chc='G',
   warm=['{1300}#bread *Bread, *bread!', '{1300}The *bread!', '{1300}*Bring the *bread!', '{1300}*Bring the brown *bread!', '#bring *Bring, *bring!', 'To *me!', '*Bring it to *me!', '*Bring it *back to *me!', '#bright *Bright, *bright!', 'The *sky!', 'The *bright blue *sky!',
         '{1300}G: *Brown or *bright? || L: *Brown *bread, please!', '{1300}G: *Brown or *bright? || K: *Brown *bread, please!', '=L: *bread *bring *brown *bright', '=A: *bread *bring *brown *bright'],
   call='*Bring your *big voice, *King!', lines=['*Bread/5 for/5 a/5 *friend/3 and/3 *bread/4 for/4 the/4 *king,/2', '*Bring/4 me/4 the/4 *mustard,/2,2 oh/3 *bring,/4 bring,/6 *bring!/5', '*Brown/8 as/8 the/8 *roof/6 and/6 as/6 *warm/5 as/4 the/3 *sun,/3', '*Bright/4 is/4 the/4 *day,/7 so/6 *break/5 it/3 and/2 *run!/1'], form=PAIRS, hey=('Hey!', 3), end='Bravo!', cams=('1300', '1300', '600', '900')),
 S('Lock and Key', '鉄の橋。A and B の and は、ほとんど消えます。', G3, ('fra-romer', 440), ('fra-iron-bridge', 440),
   feel='s', bpm=[88, 92, 96], key=-1, scale='major', knee='x.......x.......', clap='....x.......x...', dr=[('kick', 'x.....x.x.......', .7, 0), ('brush', '..x...x...x...x.', .8, 1), ('snare', '....o.......o...', .45, 2)],
   bass=('ubass', '1.....1.5...5...', .75), comp=[('piano', 'x...o...x...o...', 1.0, 1), ('strs', 'o~~~~~~~~~~~~~~~', .5, 2, 12), ('slack', '1.2.3.2.5.3.2.3.', .4, 3)], mel=('piano', 1.8), chw='CM7 Am7 F G', ch='C+Am F+G Em+Am F+F+G+C', chc='G',
   warm=['#lock *Lock. *Key!', '*Lock and *key!', '*Lock and *key, *lock and *key!', '#you *You. *Me!', '*You and *me!', '*You and *me, *you and *me!', '#up *Up. *Down!', '*Up and *down!', '*Up and *down, *up and *down!', '#now *Now. *Then!', '*Now and *then!', '*Now and *then, *now and *then!',
         '=A: *lock *you *up *now'],
   call='*Rock and *roll and *sing!', lines=['*Lock/5 and/5 *key/8 on/7 a/6 *bridge/5 in/4 the/5 *sun,/3', '*You/4 and/4 *me,/8 and/7 the/6 *day/7 has/6 *begun,/5,5', '*Up/5 and/5 *down/7 goes/7 the/6 *boat/8 on/7 the/6 *Main,/6', '*Now/6 and/5 *then/4 we/4 will/3 *meet/2 here/2 *again!/2,1'], form=GROW, hey=None, end='Yeah!', cams=('768', '500', '300', '1000'), link={'main': 'mˈIn'}))

# ============================== ロンドン ==============================
G1 = g('Staff', 'bf_alice', 1.0, 'n1218h154-l_platform', 134); G2 = g('Waitress', 'bf_emma', 1.0, 'n1218h201-l_tea', 138); G3 = g('Traveler', 'bm_lewis', 1.0, 'n1218h123-l_bigben', 132)
city('london', 'ロンドン', 'London', UK,
 S('Mind the Gap', '地下鉄のホーム。ぬけた言葉を、キングが入れます。', G1, ('london-school-v1', 440), ('lon-tube', 480),
   feel='s', bpm=[106, 111, 116], key=2, scale='major', knee='x.......x.......', clap='....x.......x...', dr=[('kick', 'x.......x.......', .7, 0), ('snare', '....x.......x...', .5, 1), ('tom1', '..............xx', .4, 2)],
   bass=('ubass', '1..3..5.8..5..3.', .75), comp=[('organ', '..x...x...x...x.', 1.1, 1), ('epi', '..x...x...x...x.', .7, 1), ('brass', 'x.....x.........', .5, 3, 12)], mel=('brass', 1.5), chw='C C F G', ch='C F Dm+G C', chc='G',
   warm=['G: *Mind the *gap! || L: *Mind the *gap!', '#gap *Gap, *gap!', 'L: *Mind the *___! || K: *Gap!', '#stand *Stand, *stand!', '*Stand on the *right!', 'L: *___ on the *right! || K: *Stand!', '#step *Step, *step!', '*Step on the *train!', 'L: *___ on the *train! || K: *Step!', '#hold *Hold, *hold!', '*Hold my *hand!', 'L: *Hold my *___! || K: *Hand!',
         'G: *Mind the *___! || K: *Gap!', 'G: *Step on the *___! || K: *Train!', '=L: *mind *stand *step *hold', '=A: *mind *stand *step *hold'],
   call='*Doors are *open, *sing, *King!', lines=['*Mind/5 the/5 *gap,/8 and/7 *mind/6 the/6 *door,/5', '*Stand/4 on/4 the/4 *right,/6 there\'s/5 *room/4 for/3 *more,/2', '*Step/5 on/5 the/5 *train/7 and/7 *find/8 a/9 *seat,/8', '*Hold/8 on/7 *tight,/6 and/5 *move/4 your/2 *feet!/1'], form='L1 L2 L3 L4 / K1 A2 K3 A4 / A1 A2 A3 A4 / K1 K2 K3 K4 / +A1 +A2 +A3 +A4', hey=('Hey!', 3.5), end='Mind the gap!', cams=('768', '500', '1100', '700')),
 S('A Cup of Tea', 'ティールーム。of がくっつく音（cup of, lot of）。', G2, ('lon-tube', 480), ('lon-afternoon-tea', 440),
   feel='t', bpm=[92, 97, 102], key=0, scale='major', knee='x.....x.....', clap='...x.....x..', dr=[('brush', 'x.oo..x.oo..', .8, 1), ('tock', '...x.....x.o', .6, 1)],
   bass=('tuba', '1..5..1..5..', .75), comp=[('honky', '...x.....x..', 1.2, 1), ('honky', '..3..5..3..2', .7, 2, 12), ('flute', '1~~~~~3~~~~~', .35, 3, 12)], mel=('honky', 1.6), chw='C A7 D7 G7', ch='C+A7 D7+G7 C+F D7+D7+G7+C', chc='G7', chend='C',
   warm=['#cup_of *Cup. *Of!', '*Cup_of, *cup_of!', 'A *cup_of *tea!', '#lot_of *Lot. *Of!', '*Lot_of, *lot_of!', 'A *lot_of *cream!', '#bit_of *Bit. *Of!', '*Bit_of, *bit_of!', 'A *bit_of *jam!', '#one_of *One. *Of!', '*One_of, *one_of!', '*One_of *each!',
         'G: *What would you *like? || L: A *cup_of *tea!', 'G: *What would you *like? || K: A *cup_of *tea!', '=A: *cup_of *lot_of *bit_of *one_of'],
   call='*Pour the *tea and *sing, *King!', lines=['*Cup_of/5,4 *tea,/3 a/4 *cup_of/5,6 *tea,/5', '*Lot_of/6,5 *cream/4 for/3 *you/2 and/3 *me,/4', '*Bit_of/5,6 *jam/8 up/7 *on/6 the/7 *top,/8', '*One_of/7,6 *each,/5 and/4 *then/3 we/2 *stop!/1'], form=PAIRS, hey=('More tea!', 2), end='Cheers!', link={'cup_of': 'kˈʌpəv', 'lot_of': 'lˈɑTəv', 'bit_of': 'bˈɪTəv', 'one_of': 'wˈʌnəv'}, cams=('768', '900', '500', '768')),
 S('What, When, Where, Why?', 'ビッグベン。w の音と、聞く時の音の上がり下がり。', G3, ('lon-afternoon-tea', 440), ('lon-big-ben', 440),
   feel='s', bpm=[99, 104, 109], key=-3, scale='major', knee='x.......x.......', clap='....x.......x...', dr=[('tbell', 'x...............', .8, 0), ('kick', 'x.....x.x.x.....', .7, 1), ('snare', '....x.......x...', .5, 2)],
   bass=('ubass', '1.1.1.1.5.5.5.5.', .6), comp=[('piano', 'x..x..x.x..x..x.', 1.0, 1), ('organ', 'o~~~~~~~o~~~~~~~', .6, 3)], mel=('piano', 1.8), chw='C G Am F', ch='C+G Am+F C+G F+F+G+C', chc='G', chend='C',
   warm=['{1100}#what *What, *what?', '{1100}*What\'s the *time?', '#when *When, *when?', '*When does it *ring?', '#where *Where, *where?', '*Where is the *bus?', '#why *Why, *why?', '*Why is it *late?',
         'G: *What\'s the *time? || L: It\'s *time for *tea!', 'G: *What\'s the *time? || K: It\'s *time for *tea!', 'G: *Where do we *go? || L: *Wait and *see!', 'G: *Where do we *go? || K: *Wait and *see!', '=L: *what? *when? *where? *why?', '=A: *what? *when? *where? *why?', '=A: *what? *when? *where? *why?'],
   call='*Ask me *why and *sing, *King!', lines=['*What/3 is/3 the/4 *time/5 on/5 the/6 *big/8 tall/7 *clock?/9', '*When/8 will/8 it/7 *ring/6 for/6 the/5 *whole/4 long/4 *block?/6', '*Where/5 is/5 the/5 *bus/8 with/8 a/7 *seat/6 for/5 *two?/7', '*Why/4 don\'t/4 we/4 *walk/3 with/2 the/2 *sky/3 so/2 *blue?/1'], form=DUET, hey=None, end='Why not?', cams=('1000,300', '1000,300', '400', '768')))

# ============================== リスボン ==============================
G1 = g('Driver', 'am_michael', .96, 'n1218h116-l_tram', 128); G2 = g('Baker', 'af_sarah', 1.02, 'n1218h118-l_nata', 132); G3 = g('Singer', 'am_onyx', 1.02, 'n1218h154-l_fado', 126)
city('lisbon', 'リスボン', 'Lisbon', US3,
 S('Pull the Bell', '28番のトラム。単語の終わりの、暗い l の音。', G1, ('lisbon-school-v1', 440), ('lis-tram-inside', 440),
   feel='s', bpm=[99, 104, 110], key=2, scale='major', knee='x...x...x...x...', clap='....x...x.x.....', dr=[('tom2', 'x...x...x...x...', .5, 0), ('shime', '..x.o.x...x.o.xx', .6, 1), ('tbell', '......x.......x.', .5, 1)],
   bass=('tuba', '1...5...1...5...', .75), comp=[('acc', '..x.x...x.x.x...', .8, 1), ('fado', '1.2.3.5.3.2.1.2.', .5, 2)], mel=('acc', 1.8), chw='C G G C', ch='C+G G+C F+C G+C', chc='G', chend='C',
   warm=['#bell *Bell, *bell!', '*Pull the *bell!', '*Bell, *bell, *bell!', '#hill *Hill, *hill!', '*Up the *hill!', '*Hill, *hill, *hill!', '#small *Small, *small!', '*Small little *tram!', '*Small, *small, *small!', '#pull *Pull, *pull!', '*Pull it *well!', '*Pull, *pull, *pull!',
         'G: *Is it *full? || L: *Still a *seat!', 'G: *Is it *full? || K: *Still a *seat!', '=L: *bell *hill *small *pull', '=A: *bell *hill *small *pull'],
   call='*All *aboard and *sing, *King!', lines=['*Bell/5 of/5 the/4 *tram,/3 hear/4 the/4 *bell/5 go/6 *ding,/5', '*Hills/4 to/4 *climb/2 and/3 *hills/4 to/5 *sing,/4', '*Small/6 yellow/6,6 *tram/8 on/7 a/6 *small/5 old/4 *street,/3', '*Pull/2 the/2 *bell/7 and/7 *feel/8 the/7 *beat!/8'], form=LAKA, hey=('Ding ding!', 3), end='Ding ding!', cams=('768', '300', '900', '1200')),
 S('Pick It Up, Eat It Up', 'ナタのお店。3つの単語がくっつきます（pick it up）。', G2, ('lis-tram-inside', 440), ('lis-nata', 440),
   feel='s', bpm=[100, 106, 112], key=-1, scale='major', knee='x..x....x.......', clap='....x..x....x...', dr=[('tom1', 'x..x..x...x.x...', .5, 0), ('hi', '..o...o.o...o.o.', .8, 1), ('lo', '....x..x....x..x', .8, 2)],
   bass=('ubass', '1..1..5...1.5...', .75), comp=[('fado', '1.3.2.3.5.3.2.3.', .7, 1), ('ukul', '..x...x...x..x..', .8, 2)], mel=('fado', 1.4), chw='C F C G', ch='C F C G+C', chc='G', chend='C',
   warm=['{768}#pick *Pick. *It. *Up!', '*Pick_it *up!', '*Pick_it_up, *pick_it_up!', '#warm *Warm. *It. *Up!', '*Warm_it *up!', '*Warm_it_up, *warm_it_up!', '#eat *Eat. *It. *Up!', '*Eat_it *up!', '*Eat_it_up, *eat_it_up!', '#wrap *Wrap. *It. *Up!', '*Wrap_it *up!', '*Wrap_it_up, *wrap_it_up!',
         'G: One *more? || L: *Yes, *wrap_it_up!', 'G: One *more? || K: *Yes, *wrap_it_up!', '=A: *pick_it_up *warm_it_up *eat_it_up *wrap_it_up'],
   call='*Pick up the *beat and *sing!', lines=['*Pick_it_up,/5,5,6 *pick_it_up,/7,7,8 *nice/6 and/5 *hot,/3', '*Warm_it_up,/4,4,5 *warm_it_up,/6,6,7 *that/6 hits/5 the/4 *spot,/2', '*Eat_it_up,/5,5,6 *eat_it_up,/8,8,9 *mmm,/8 so/7 *sweet,/8', '*Wrap_it_up,/6,6,5 *wrap_it_up,/4,4,3 *one/2 more/2 *treat!/1'], form=GROW, hey=('Yum!', 3.5), end='Yum!', link={'pick_it': 'pˈɪkɪt', 'warm_it': 'wˈɔɹmɪt', 'eat_it': 'ˈiTɪt', 'wrap_it': 'ɹˈæpɪt', 'pick_it_up': 'pˈɪkɪTˌʌp', 'warm_it_up': 'wˈɔɹmɪTˌʌp', 'eat_it_up': 'ˈiTɪTˌʌp', 'wrap_it_up': 'ɹˈæpɪTˌʌp'}, cams=('768', '900', '600', '768')),
 S('Yesterday We Walked', 'ファドの家。昔のことを言う ed は、小さい t の音。', G3, ('lis-nata', 440), ('lis-fado-house', 440),
   feel='s', bpm=[84, 88], key=-3, scale='major', knee='x.......x.......', clap='....o.......o...', dr=[('stomp', 'x.......x.......', .35, 1), ('tek', '......o.......o.', .4, 2)],
   bass=('ubass', '1...5...1...5...', .7), comp=[('fado', '1.3.2.3.5.3.2.3.', .9, 1), ('slack', 'x.......x.......', .8, 1), ('strs', 'o~~~~~~~~~~~~~~~', .5, 3)], mel=('fado', 1.7), chw='Am Dm E7 Am', ch='Am Dm+G C E7+Am', chc='E7', chend='Am',
   warm=['#walked *Walk, *walked!', 'I *walked to the *sea!', '#looked *Look, *looked!', 'I *looked at the *sky!', '#missed *Miss, *missed!', 'I *missed my *home!', '#danced *Dance, *danced!', 'We *danced all *night!',
         'G: You *walk? || L: I *walked, I *walked!', 'G: You *dance? || K: I *danced, I *danced!', '=L: *walked *looked *missed *danced', '=A: *walked *looked *missed *danced', '=A: *walked *looked *missed *danced'],
   call='*Softly *now, *sing with *me!', lines=['*Walked/6 by/6 the/7 *river/8,9 when/9 the/8 *light/7 was/6 *low,/5', '*Looked/4 at/4 the/5 *houses/6,5 with/4 their/4 *windows/5,6 *aglow,/5,3', '*Missed/5 you/5 so/5 *much,/8 but/8 the/8 *sea/9 could/8 not/7 *stay,/8', '*Danced/7 in/7 the/7 *dark/8 till/7 the/6 *break/5# of/5# *day!/6'], form='G1 G2 G3 G4 / L1 A2 L3 A4 / K1 K2 K3 K4 / +A1 +A2 +A3 +A4', hey=None, end='Bravo!', cams=('768', '400', '768', '1100'), ratio=4.5))

# ============================== ニューヨーク ==============================
G1 = g('Guide', 'am_puck', 1.0, 'n1218h154-n_park', 140); G2 = g('Skater', 'af_aoede', 1.02, 'n1218h154-n_skate', 118); G3 = g('Singer', 'am_fenrir', .98, 'n1218h154-n_church', 124)
city('newyork', 'ニューヨーク', 'New York', US2,
 S('Walk and Talk', 'セントラルパーク。口をたてに開く「オー」の音。歌わずに、リズムで話します。', G1, ('newyork-school-v1', 440), ('nyc-central-park', 440),
   feel='s', bpm=[95, 99], key=-2, scale='blu', voice='rap', knee='x.........x.....', clap='....x.......x...', dr=[('sub', 'x..o......x..o..', .8, 0), ('snare', '....x.......x...', .6, 0), ('rim', '..o...o...o...oo', .5, 1), ('tock', '.......o.......o', .5, 2)],
   bass=('ubass', '1..1....7.1..5..', .85), comp=[('epi', 'x~~~~~....o~~~..', 1.1, 1), ('vibes', '......3.....2...', .5, 2, 12)], mel=('epi', 1.), chw='Cm7 Fm7 Cm7 G7', ch='Cm7 Fm7 Cm7 G7', chc='G7', chend='Cm7',
   warm=['#walk *Walk, *walk!', '*Walk in the *park!', '#talk *Talk, *talk!', '*Talk on the *phone!', '#hot *Hot, *hot!', 'A *hot, hot *dog!', '#coffee *Coffee, *coffee!', 'A *small *coffee!',
         '=L: *Walk and *talk, *walk and *talk!', '=K: *Walk and *talk, *walk and *talk!', 'G: *You want a *dog? || L: A *hot *dog, please!', 'G: *You want a *dog? || K: A *hot *dog, please!', '=A: *walk *talk *hot *coffee'],
   call='*Drop the *beat and *talk, *King!', lines=['*Walk/1 on/1 the/1 *left/1 when/1 the/1 *light/1 turns/1 *white!/1', '*Talk/1 to/1 a/1 *dog/1 that/1 is/1 *twice/1 my/1 *height!/1', '*Hot/1 dog,/1 *mustard,/1,1 *on/1 the/1 *run!/1', '*Coffee/1,1 is/1 *gone,/1 but/1 the/1 *day/1 has/1 *begun!/1,1'], form='L1 L2 / K1 K2 / L3 L4 / K3 K4 / L1 A2 L3 A4 / K1 K2 K3 K4 / A1 A2 A3 A4', hey=None, end='Coffee!', cams=('300', '900', '1200', '768'), ratio=5),
 S('Spin, Slide, Stop!', '公園のスケート場。s から始まる、つながった子音。走るジャズです。', G2, ('nyc-central-park', 440), ('nyc-skate-rink', 440),
   feel='t', bpm=[111, 116, 122], key=1, scale='major', knee='x.....x.....', clap='...x.....x..', dr=[('brush', 'x..x.ox..x.o', .9, 0), ('kick', 'x.....x.....', .4, 1), ('snare', '.....o.....x', .3, 2)],
   bass=('walk', '1..3..5..6..', .9), comp=[('piano', 'x....x......', 1.0, 1), ('vibes', '..5..3..2..3', .6, 2, 12)], mel=('vibes', 1.8), chw='C6 Am7 Dm7 G7', ch='C6+Am7 Dm7+G7 Em7+A7 Dm7+Dm7+G7+C6', chc='G7', chend='C6',
   warm=['#skate *Skate, *skate!', '*Skate, *skate, *skate!', '*Skate with *me!', '#spin *Spin, *spin!', '*Spin, *spin, *spin!', '*Spin *around!', '#slide *Slide, *slide!', '*Slide, *slide, *slide!', '*Slide to the *side!', '#stop *Stop, *stop!', '*Stop, *stop, *stop!', '*Stop right *there!',
         '*Skate, *spin!', '*Slide, *stop!', '*Spin, *slide, *stop!', 'G: *Still on your *feet? || L: I\'m *still on my *feet!', 'G: *Still on your *feet? || K: I\'m *still on my *feet!', '=L: *skate *spin *slide *stop', '=A: *skate *spin *slide *stop'],
   call='*Start the *band and *sing, *King!', lines=['*Skate/5 on/5 the/6 *ice/8 like/7 a/6 *star/5 in/4 the/3 *sky,/3', '*Spin/4 till/4 the/5 *city/6,5 goes/4 *spinning/3,2 on/2 *by,/2', '*Slide/7 on/7 one/8 *foot/9 and/8 you/7 *look/6 so/5 *cool,/5', '*Stop/4 with/4 a/5 *smile/6 like/5 you/4 *own/3 the/2 *school!/1'], form=DUET, hey=None, end='Stop!', cams=('768', '300', '1200', '768')),
 S('Sing, Ring, Bring', '教会の合唱。ng の音は、鼻にひびかせて終わります。', G3, ('nyc-skate-rink', 440), ('nyc-gospel', 440),
   feel='t', bpm=[84, 88, 92], key=-3, scale='major', knee='x.....x.....', clap='...x.....x..', dr=[('stomp', 'x.....x.....', .6, 0), ('clap', '...x.....x..', .5, 2), ('tom2', '.....x.....x', .4, 1)],
   bass=('ubass', '1....15..5.6', .85), comp=[('organ', 'x~~~~~x~~~~~', 1.1, 1), ('piano', '..o..x..o..x', .9, 1)], mel=('organ', 1.4), chw='C F C G', ch='C F+C F G+C', chc='G', chend='C',
   warm=['#sing *Sing, *sing!', '*Sing a *song!', '#ring *Ring, *ring!', '*Ring the *bell!', '#bring *Bring, *bring!', '*Bring a *friend!', '#long *Long, *long!', '*All day *long!',
         'G: *Can you *sing it? || A: *We can *sing it!', 'G: *Can you *sing it? || K: *I can *sing it!', '=L: *sing *ring *bring *long', '=A: *sing *ring *bring *long', '=A: *sing *ring *bring *long'],
   call='*Everybody *sing it *with me!', lines=['*Sing/5 in/5 the/5 *morning,/8,6 *sing/5 it/3 *strong,/5', '*Ring/6 in/6 the/8 *evening,/6,5 *ring/3 it/2 *long,/3', '*Bring/8 a/8 *little/9,8 *friend/6 to/6 *share,/8', '*Long/5 as/5 we\'re/6 *together,/5,3,2 *love/2 is/2 *there!/1'], form='G1 A1 / G2 A2 / G3 A3 / G4 A4 / K1 K2 K3 K4 / +A1 +A2 +A3 +A4', hey=('Yeah!', 3.67), end='Yeah!', cams=('768,330', '768', '768,330', '768')))

# ============================== ホノルル ==============================
G1 = g('Swimmer', 'af_nova', 1.02, 'hnl-snorkeler-front', 140); G2 = g('Staff', 'am_puck', 1.02, 'n150-h_ice', 138); G3 = g('Traveler', 'af_sarah', 1.0, 'hnl-sunset-traveler-front', 150)
city('honolulu', 'ホノルル', 'Honolulu', US3,
 S('Wave, Wind, Water', 'ワイキキの浜。口をすぼめて始める w の音。', G1, ('honolulu-school-v1', 440), ('honolulu-beach-relax-bit', 440),
   feel='t', bpm=[92, 97, 102], key=0, scale='major', knee='x.....x.....', clap='...x.....x..', dr=[('ipu', 'x....xx..x..', .8, 0), ('tek', '...o.....o..', .6, 1), ('hi', '..o..o..o..o', .4, 2)],
   bass=('ubass', '1..5..1..5..', .75), comp=[('ukul', 'x.sx.sx.sx.s', 1.0, 1), ('steel', '1~~~~~3~~~~~', .45, 2, 12)], mel=('steel', 1.5), chw='C C7 F G7', ch='C F C+G7 F+F+G7+C6', chc='G7', chend='C6',
   warm=['{300}#wave *Wave, *wave!', '{300}*Wave at the *wave!', '#wind *Wind, *wind!', '*Wind in the *west!', '{300}#water *Water, *water!', '{300}*Warm, warm *water!', '#way *Way, *way!', '*Way out *there!',
         '{300}*Wave, *wind!', '*Water, *wave!', '*Wind, *water, *wave!', 'G: *What a *wave! || L: *Wow, what a *wave!', 'G: *What a *wave! || K: *Wow, what a *wave!', '=A: *wave *wind *water *way'],
   call='*We will *wait for *you, *King!', lines=['*Wave/3 after/4,5 *wave/6 comes/5 to/5 *wash/3 my/2 *feet,/1', '*Wind/4 on/4 the/5 *water/6,5 is/4 *wild/6 and/5 *sweet,/4', '*Water/5,4 is/3 *warm,/5 so/6 *why/8 don\'t/6 we/5 *swim?/5', '*Way/6 past/5 the/4 *white/5 ones,/4 *watch/2 me/3 *win!/1'], form=PAIRS, hey=('Woo!', 3.67), end='Aloha!', cams=('200', '1100', '400', '768')),
 S('Nice Ice, Twice', 'シェイブアイスのお店。アイと動いて、s で終わる音。', G2, ('honolulu-beach-relax-bit', 440), ('honolulu-shaveice-bit', 440),
   feel='s', bpm=[104, 110, 116], key=-3, scale='mix', knee='x.....x...x.....', clap='x..x..x...x.x...', dr=[('kick', 'x...x...x...x...', .5, 0), ('tom1', '..x...xx..x...xx', .4, 1), ('block', 'x..x..x...x.x...', .5, 2)],
   bass=('ubass', '1..1..5.1..1..5.', .7), comp=[('surf', '1.3.2.3.5.3.2.3.', .9, 1), ('organ', '....x.x.....x.x.', .8, 2)], mel=('surf', 1.7), chw='C Bb F C', ch='C Bb+C F+Bb C', chc='Bb', chend='C',
   warm=['{1300}#ice *Ice, *ice!', '{1300}*Shave the *ice!', '#nice *Nice, *nice!', 'It\'s *so *nice!', '#twice *Twice, *twice!', 'I *came here *twice!', '#rice *Rice, *rice!', '*Ice, not *rice!',
         '=L: *ice', '=K: *ice', '=L: *nice *ice', '=K: *nice *ice', '=L: *twice, *nice *ice', '=K: *twice, *nice *ice', 'G: *Rice or *ice? || L: *Ice, nice *ice!', 'G: *Rice or *ice? || K: *Ice, nice *ice!', '=A: *ice *nice *twice *rice'],
   call='*Say it *twice and *sing, *King!', lines=['*Ice/5 in/5 a/5 *cone/7b with/6 a/5 *rainbow/6,5 on/4 *top,/5', '*Nice/8 and/8 *cold,/7b and/6 I/6 *don\'t/5 want/4 to/4 *stop!/3', '*Twice/4 in/4 a/4 *day,/6 oh/6 the/7b *price/8 is/7b *right,/6', '*Rice/5 can/5 *wait/4 for/3 *another/3,2,2 *night!/1'], form=GROW, hey=('Nice!', 3.5), end='Nice!', cams=('1300', '768', '500', '1300')),
 S('Down, Down, Sundown', '夕日のテラス。ア から ウ へ動く音。ふたりで歌います。', G3, ('honolulu-shaveice-bit', 440), ('honolulu-sunset-terrace-bit', 440),
   feel='t', bpm=[78, 82], key=2, scale='major', knee='x.....x.....', clap='...o.....o..', dr=[('ipu', 'x.....x..o..', .6, 0), ('brush', '...x.....x..', .7, 1)],
   bass=('ubass', '1....51.....', .75), comp=[('slack', '123532123532', .9, 1), ('steel', '3~~~~~2~~~~~', .5, 2, 12), ('pad', 'x~~~~~~~~~~~', .8, 3)], mel=('slack', 1.9), chw='C F C G', ch='C+Em F+C Am+F G+C', chc='G', chend='C6',
   warm=['{1000}#down *Down, *down!', '{1000}*Sun goes *down!', '#sound *Sound, *sound!', '*Hear the *sound!', '#now *Now, *now!', '*Right here, *now!', '#round *Round, *round!', '*Turn *around!',
         'G: *How is it *now? || L: *Wow, just *wow!', 'G: *How is it *now? || K: *Wow, just *wow!', '=A: *down *sound *now *round'],
   call='*Out *loud *now, *King!', lines=['*Down/8 goes/8 the/7 *sun/6 on/5 the/4 *edge/5 of/4 the/3 *town,/3', '*Sound/4 of/4 the/5 *waves/6 and/5 the/4 *birds/3 all/2 *around,/1,2', '*Now/3 is/3 the/4 *hour,/5 no/6 *clouds/8 in/7 the/6 *way,/5', '*Round/6 comes/5 the/4 *moon/3 at/2 the/1 *end/2 of/2 the/2 *day!/1'], form='L1 K2 L3 K4 / G1 L2 G3 L4 / K1 K2 K3 K4 / +A1 +A2 +A3 +A4', hey=None, end='Aloha!', cams=('1000', '400', '1100', '768'), ratio=4.5))

# ============================== シドニー ==============================
G1 = g('Lifeguard', 'am_eric', 1.02, 'n1219h154-s_lifeguard', 138); G2 = g('Traveler', 'am_michael', .95, 'n1219h139-s_deck', 196); G3 = g('Star man', 'am_eric', .97, 'n1219h154-s_astro', 168)
city('sydney', 'シドニー', 'Sydney', US,
 S('Sun, Sand, Surf, Swim', 'ボンダイビーチ。旗と旗の間で泳ぎます。s と sw の音。', G1, ('sydney-school-v1', 440), ('syd-bondi-flags', 440),
   feel='s', bpm=[103, 108, 113], key=-1, scale='mix', knee='x...x...x...x...', clap='....x.x.....x...', dr=[('kick', 'x...x...x...x...', .55, 0), ('snare', '....x.......x...', .5, 1), ('tom2', '..x...x...x.x.x.', .4, 1), ('tom1', '..............xx', .4, 3)],
   bass=('ubass', '1.1.1.5.1.1.7.5.', .65), comp=[('surf', '1.1.2.3.5.3.2.1.', 1.0, 1), ('organ', 'o~~~~~~~o~~~~~~~', .7, 3)], mel=('surf', 1.8), chw='Am Am G F', ch='C G+C F+C G+C', chc='G', chend='C',
   warm=['#sun *Sun, *sun!', '*Sun in the *sky!', '#sand *Sand, *sand!', '*Sit on the *sand!', '#surf *Surf, *surf!', '{200}*See the *surf!', '#swim *Swim, *swim!', '*Swim with *me!',
         '=L: *sun *sand', '=K: *sun *sand', '=L: *sun *sand *surf', '=K: *sun *sand *surf', '=A: *sun *sand *surf *swim', 'G: *Where do you *swim? || L: *Between the *flags!', 'G: *Where do you *swim? || K: *Between the *flags!', '=A: *sun *sand *surf *swim'],
   call='*Stand up *straight and *sing, *King!', lines=['*Sun/5 on/5 my/6 *skin/5 and/4 a/3 *smile/5 on/4 my/3 *face,/2', '*Sand/2 in/2 my/3 *shoes/4 all/3 *over/2,3 the/2 *place,/1', '*Surf/6 rolling/6,6 *in/5 and/4 the/4 *sky/6 so/5 *wide,/5', '*Swim/7b in/7b the/6 *middle,/5,4 *stay/3 *inside!/2,1'], form=LAKA, hey=('Hey!', 3), end='Splash!', cams=('768', '1100', '200', '500')),
 S('Hello, Harbour', 'マンリーへ行く船。はく息の h の音。船乗りの歌の形です。', G2, ('syd-bondi-flags', 440), ('syd-manly-ferry-deck', 440),
   feel='t', bpm=[92, 98, 104], key=2, scale='dor', knee='x.....x.....', clap='x..x..x..x..', dr=[('stomp', 'x..x..x..x..', .6, 0), ('tom2', '..o..o..o..o', .4, 2)],
   bass=('ubass', '1..1..1..5..', .7), comp=[('acc', 'x.ox.ox.ox.o', .8, 1), ('banjo', '123123123123', .5, 2, 12)], mel=('acc', 1.8), chw='Cm Cm Bb Cm', ch='Cm Cm+Bb Cm Bb+Cm', chc='Bb', chend='Cm',
   warm=['#hello *Hello, *hello!', '*Hello, my *friend!', '#hold *Hold, *hold!', '*Hold your *hat!', '#high *High, *high!', '*How *high!', '#home *Home, *home!', '*Head for *home!',
         'G: *Hey, hey, *hey! || A: *Ho, ho, *ho!', 'G: *Hey, hey, *hey! || K: *Ho, ho, *ho!', 'G: *Who has a *hat? || L: *He has a *hat!', 'G: *Who has a *hat? || K: *He has a *hat!', '=A: *hello *hold *high *home'],
   call='*Heave and *haul and *sing, *King!', lines=['*Hello,/1,3 old/3 *harbour,/4,3 *how/5 have/4 you/3 *been?/2', '*Hold/5 on/6 your/7 *hat/8 when/7 the/5 *wind/4 comes/3 *in!/5', '*High/8 on/8 the/8 *hill/9 is/8 the/7 *house/5 I/4 *know,/5', '*Home/4 is/4 a/3 *whistle/2,1 and/2 a/3 *heave/2 and/1 *ho!/1'], form=CALL, end='Heave ho!', cams=('300', '900', '1000', '768')),
 S('Star Light, Far, Far', '天文台の丘の夜。口を大きく開けて、奥で引く ar の音。小さい声から始めます。', G3, ('syd-manly-ferry-deck', 440), ('syd-observatory-hill-night', 440),
   feel='s', bpm=[80, 84], key=0, scale='major', knee='x...............', clap='........o.......', dr=[('hum', 'x...............', .5, 0), ('brush', '....x.......x...', .6, 1), ('kick', 'x.......x.o.....', .5, 2)],
   bass=('ubass', '1.......5.......', .75), comp=[('box', '1.3.5.3.2.3.5.3.', .8, 1), ('pad', 'x~~~~~~~~~~~~~~~', 1.0, 1), ('strs', 'o~~~~~~~o~~~~~~~', .5, 3, 12)], mel=('box', 2.0), chw='CM7 Am7 FM7 G', ch='C+Em F+C Am+Em F+C', chc='G', chend='CM7',
   warm=['{450,250}#star *Star, *star!', '{450,250}*Star in the *sky!', '#dark *Dark, *dark!', '*Not so *dark!', '#far *Far, *far!', '*Not too *far!', '#heart *Heart, *heart!', '*Close to my *heart!',
         'G: *Where are *you? || L: *Not so *far!', 'G: *Where are *you? || K: *Not so *far!', '{450,250}=L: *star *dark *far *heart', '=A: *star *dark *far *heart'],
   call='*Start very *softly, *King!', lines=['*Star/5 on/5 the/5 *tower,/8,7 *star/6 on/5 the/4 *hill,/5', '*Dark/4 is/4 the/4 *harbour,/6,5 the/4 *night/3 is/2 *still,/3', '*Far/6 from/6 my/6 *home/8 but/7 I/6 *feel/5 no/4 *fear,/5', '*Heart/4 of/4 the/4 *city,/3,2 *sing/2 to/2 me/2 *here!/1'], form='L1 L2 L3 L4 / K1 K2 K3 K4 / +A1 +A2 +A3 +A4', hey=None, end='Good night!', cams=('450,250', '400', '1000', '768'), ratio=4.5))

# ============================== シンガポール ==============================
G1 = g('Cook', 'af_bella', 1.03, 'n1220h118-sg_laksa', 112); G2 = g('Guide', 'am_adam', 1.0, 'n1220h154-sg_gguide', 192); G3 = g('Neighbor', 'bf_isabella', .97, 'n1220h154-sg_katong', 114)
city('singapore', 'シンガポール', 'Singapore', US2,
 S('Good Soup, Cool Spoon', 'ホーカーのラクサ屋さん。短い oo と長い oo。', G1, ('singapore-school-v1', 440), ('sin-hawker-laksa', 440),
   feel='s', bpm=[98, 104, 108], key=-3, scale='pen', knee='x.....x.x.......', clap='....x.......x...', dr=[('kick', 'x.....x.x.....x.', .75, 0), ('snare', '....x..o....x...', .5, 1), ('block', '..o.o...o.o...o.', .5, 1), ('cow', 'x.......x.......', .3, 3)],
   bass=('ubass', '1..1..8.7..5..3.', .8), comp=[('epi', '..x..x....x..x..', 1.1, 1), ('khim', '5.3.2.3.1.2.3.2.', .55, 2, 12)], mel=('khim', 1.8), chw='C6 Am7 C6 G', ch='C6 Am7 F+G C6', chc='G', chend='C6',
   warm=['#soup *Soup, *soup!', '*Hot, hot *soup!', '#spoon *Spoon, *spoon!', '*Where\'s my *spoon?', '#good *Good, *good!', '*Look, it\'s *good!', '#cool *Cool, *cool!', '*Blow, it\'s too *hot!',
         '*Soup, *good!', '*Good, *cool!', '*Good, *soup, *cool!', 'G: *Good or too *hot? || L: *Good, good *soup!', 'G: *Good or too *hot? || K: *Good, good *soup!', '=L: *soup *spoon *good *cool', '=A: *soup *spoon *good *cool'],
   call='*Move your *spoon and *sing, *King!', lines=['*Soup/5 in/5 a/5 *bowl/6 with/5 a/4 *big/5 white/4 *spoon,/3', '*Spoon/3 it/3 up/4 *slow/5 and/4 it\'s/3 *gone/2 too/2 *soon!/1', '*Good/6 for/6 the/6 *soul/8 and/7 *good/6 for/5 the/6 *day,/5', '*Cool/5 it/5 *down/4 and/4 *blow/3 it/2 *away!/2,1'], form=PAIRS, hey=('Good!', 3.5), end='So good!', cams=('768', '500', '900', '1100')),
 S('Glow and Grow', 'スーパーツリーの夜。gl と gr の聞き分け。電子音の曲です。', G2, ('sin-hawker-laksa', 440), ('sin-supertree-night', 420),
   feel='s', bpm=[96, 100, 104], key=0, scale='major', knee='x.......x.......', clap='....x.......x...', dr=[('sub', 'x.......x.o.....', .75, 0), ('snare', '....x.......x...', .5, 1), ('tom1', '...........o..xx', .4, 2)],
   bass=('synb', '1.1.8.1.1.1.8.5.', .55), comp=[('syn', '1.2.3.5.3.2.1.3.', .9, 1), ('pad', 'x~~~~~~~~~~~~~~~', 1.0, 1), ('syn', '..5...6...5...3.', .5, 3, 12)], mel=('syn', 2.0), chw='Am F C G', ch='Am F C G+Am', chc='G', chend='Am',
   warm=['{768,250}#glow *Glow, *glow!', '{768,250}*See the lights *glow!', '#grow *Grow, *grow!', '*Watch the trees *grow!', '#glass *Glass, *glass!', '*Shine like *glass!', '#grass *Grass, *grass!', '*Sit on the *grass!',
         '*Glow, *grow!', '*Grow, *glow!', '*Glass, *grass!', '*Grass, *glass, *glow!', '*Grow, *glow, *grow!', '=A: *glow *grow *glass *grass'],
   call='*Glad you\'re *here, now *sing, *King!', lines=['*Glow/6 in/6 the/7 *dark/8 like/7 a/6 *hundred/5,5 *moons,/4', '*Grow/4 to/4 the/5 *sky/6 on/5 the/4 *beat/6 of/5 the/4 *tune,/3', '*Glass/5 all/5 *around/5,8 and/7 the/6 *city/7,6 in/5 *blue,/7', '*Grass/7 at/7 my/7 *feet/5 and/5 I\'m/6 *dancing/7,7 with/7 *you!/6'], form=GROW, hey=('Glow!', 3), end='Glow!', cams=('768,250', '768,120', '1200,250', '768')),
 S('Four Doors, One More', 'カトンの、色とりどりのドア。口を丸めたまま引く or の音。', G3, ('sin-supertree-night', 420), ('sin-katong', 440),
   feel='s', bpm=[96, 101, 106], key=-2, scale='major', knee='x.....x...x.....', clap='x..x..x...x..x..', dr=[('tom2', 'x.....x.x.....x.', .45, 0), ('rim', 'x..x..x...x..x..', .5, 1), ('brush', 'x.x.x.x.x.x.x.x.', .4, 2)],
   bass=('ubass', '1.....5.5.....1.', .8), comp=[('slack', '..x..x..x..x.x..', 1.0, 1), ('flute', '3~~~~~2~~~1~~~~~', .4, 2, 12)], mel=('vibes', 2.0), chw='CM7 Dm7 G7 CM7', ch='CM7 Dm7+G7 Em7+Am7 Dm7+Dm7+G7+CM7', chc='G7', chend='CM7',
   warm=['{300}#door *Door, *door!', '{300}*Knock on the *door!', '{1200}#four *Four, *four!', '{1200}*Four pretty *doors!', '#more *More, *more!', 'Just *one door *more!', '#floor *Floor, *floor!', '*Up to the top *floor!',
         'G: *Which one is *yours? || L: *Door number *four!', 'G: *Which one is *yours? || K: *Door number *four!', 'G: You *want some *more? || L: *One, just one *more!', 'G: You *want some *more? || K: *One, just one *more!', '=L: *door *four *more *floor', '=A: *door *four *more *floor'],
   call='*Open the *door and *sing, *King!', lines=['*Door/5 after/5,4 *door/3 in/4 the/5 *warm/8 morning/7,6 *light,/7', '*Four/6 in/6 a/6 *row,/4 they/5 are/4 *yellow/6,5 and/4 *white,/5', '*More/5 for/5 the/6 *eyes/7 than/6 I/5 *saw/6 them/5 *before,/3,6', '*Floor/4 full/4 of/4 *flowers/2,3 and/4 *one/5 open/4,2 *door!/1'], form=DUET, hey=None, end='Once more!', cams=('300', '1200', '900', '600')))

# ============================== バンコク ==============================
G1 = g('Dancer', 'af_kore', 1.04, 'n1221h154-b_arun', 246); G2 = g('Keeper', 'am_michael', 1.0, 'n1221h154-b_pmahout', 162); G3 = g('Cook', 'af_nova', 1.0, 'n1221h118-b_curry', 150)
city('bangkok', 'バンコク', 'Bangkok', US3,
 S('Step by Step, Stairs', 'ワット・アルンの階段。st の音。一段ずつ、音も高くなります。', G1, ('bangkok-school-v1', 440), ('bkk-wat-arun-base', 440),
   feel='s', bpm=[84, 92, 100, 108], key=0, scale='pen', knee='x.......x.......', clap='....x.......x...', dr=[('tom2', 'x.....o.x...o...', .6, 0), ('ching', '....x.......x...', .7, 1), ('chup', 'x.......x.......', .8, 1), ('tom1', '..o..o....o..oo.', .4, 2)],
   bass=('ubass', '1.......5...1...', .7), comp=[('ranat', '1.2.3.5.3.5.3.2.', .9, 1), ('khim', '1...3...2...3...', .5, 2, 12)], mel=('ranat', 2.2), chw='C C Am G', ch='C Am F+G G+C', chc='G', chend='C',
   warm=['#step *Step, *step!', 'One *step!', '*Step by *step!', '#stairs *Stairs, *stairs!', '*Steep *stairs!', '{768,560}*Steep stone *stairs!', '#stop *Stop, *stop!', '*Stop and *look!', '{768,420}*Stop at the *statue!', '#stand *Stand, *stand!', '*Stand *still!', '{768,300}*Stand still and *smile!',
         'G: *Still not *tired? || L: *Still going *strong!', 'G: *Still not *tired? || K: *Still going *strong!', '{768,300}=L: *step *stairs *stop *stand', '=A: *step *stairs *stop *stand'],
   call='*Start from the *bottom and *sing!', lines=['*Step/1 by/1 *step/2 on/2 the/2 *old/3 stone/3 *way,/4', '*Stairs/4 to/4 the/4 *top/5 at/5 the/5 *start/6 of/5 the/4 *day,/5', '*Stop/6 for/6 the/6 *breeze/7 on/7 your/6 *face/5 so/5 *sweet,/6', '*Stand/8 so/7 *tall/6 with/5 the/5 *stars/4 at/3 your/2 *feet!/1'], form=LAKA, hey=('Step!', 3.5), end='Stand up!', cams=('768', '768,560', '768,420', '768,280')),
 S('Elephant, Elephant', '川のゾウ。長い単語は、頭だけ強く（ELephant）。', G2, ('bkk-wat-arun-base', 440), ('pty-elephant-river', 440), syl=1,
   feel='t', bpm=[82, 87, 92], key=-3, scale='mix', knee='x.....x.....', clap='...x.....x..', dr=[('taiko', 'x.....x.....', .7, 0), ('lo', '..o..o..o..o', .7, 1), ('ching', '...x.....x..', .5, 2)],
   bass=('tuba', '1..5..1..5..', .9), comp=[('ranat', '123.21123.21', .8, 1), ('horn', 'x~~~~~......', .5, 3)], mel=('horn', 2.0), chw='C C F G', ch='C F+C F G+C', chc='G', chend='C',
   warm=['#elephant *Elephant, *elephant!', '*Big *elephant!', '#wonderful *Wonderful, *wonderful!', '*What a *wonderful *day!', '#animal *Animal, *animal!', '*Beautiful *animal!', '#family *Family, *family!', '*One big *family!',
         '*Elephant, *family!', '*Wonderful, *animal!', 'G: *Hungry *elephant? || L: *Give him a *banana!', 'G: *Hungry *elephant? || K: *Give him a *banana!', '=A: *elephant *wonderful *animal *family'],
   call='*Slowly and *heavily, *sing, *King!', lines=['*Elephant,/5,4,3 *elephant,/5,4,3 *down/2 by/3 the/4 *water,/5,5', '*Wonderful,/6,5,4 *wonderful,/6,5,4 *mother/3,4 and/5 *daughter,/6,6', '*Animal,/8,7b,6 *animal,/8,7b,6 *walking/5,5 so/5 *slow,/8', '*Family,/4,4,4 *family,/3,3,3 *now/2 we/2 must/2 *go!/1'], form=GUEST, hey=('Hey!', 3), end='Bye bye!', props=[['pty-elephant-overlay', 330, 330, 600]], cams=('768', '400', '1100', '768')),
 S('Chili, Chicken, Cheap', 'カレーの屋台。ch の音。はじく弦が走ります。', G3, ('pty-elephant-river', 440), ('bkk-stall', 440),
   feel='s', bpm=[102, 107, 112], key=2, scale='dor', knee='x...x...x...x...', clap='..x...x...x...x.', dr=[('kick', 'x...x...x...x...', .7, 0), ('tom1', '...o..x....o..xx', .5, 1), ('chup', '..x...x...x...x.', .8, 1), ('cow', '....x.......x...', .3, 2)],
   bass=('ubass', '1..1.1..5..5.7..', .8), comp=[('phin', '1.1323.21.13235.', .9, 1), ('organ', '..x...x...x...x.', .8, 2)], mel=('phin', 2.0), chw='Cm Cm Bb Cm', ch='Cm Eb+Bb Cm Bb+Cm', chc='Bb', chend='Cm',
   warm=['#chili *Chili, *chili!', '*Much too much *chili!', '#chicken *Chicken, *chicken!', '*Chicken and *rice!', '#cheap *Cheap, *cheap!', '*Such a cheap *lunch!', '#choose *Choose, *choose!', '*Choose one of *each!',
         'G: *Which one, *chief? || L: The *chicken, *please!', 'G: *Which one, *chief? || K: The *chicken, *please!', 'G: *How much *chili? || L: *Not too *much!', 'G: *How much *chili? || K: *Not too *much!', '=L: *chili *chicken *cheap *choose', '=A: *chili *chicken *cheap *choose', '=A: *chili *chicken *cheap *choose'],
   call='*Catch your *breath and *sing, *King!', lines=['*Chili/1,1 on/1 the/2 *left/3 and/3 *chili/5,4 on/3 the/2 *right,/1', '*Chicken/3,3 in/3 the/4 *middle,/5,4 *what/4 a/3 *bite!/2', '*Cheap/5 for/5 *each/7 and/7 *good/8 for/7 *lunch,/5', '*Choose/4 my/4 *chair/3 and/3 *watch/2 me/2 *munch!/1'], form='L1 L2 L3 L4 / G1 A2 G3 A4 / K1 K2 K3 K4 / +A1 +A2 +A3 +A4', hey=('Hot!', 3), end='Too hot!', cams=('600', '1000', '400', '768')))

# ============================== ロヴァニエミ ==============================
G1 = g('Neighbor', 'af_bella', 1.0, 'n144-r_shop1', 130); G2 = g('Keeper', 'am_eric', .98, 'n144-r_herder', 150); G3 = g('Santa', 'am_santa', 1.0, 'n250h145-r_santa', 140)
city('rovaniemi', 'ロヴァニエミ', 'Rovaniemi', UK2,
 S('Slow, Small Snow', '雪の村。s から始まる、つながった子音（sl sm sn）。静かな3拍子です。', G1, ('rovaniemi-school-v1', 440), ('rovaniemi-village-square-v1', 440),
   feel='w', bpm=[136, 142, 148], key=0, scale='major', knee='x.....x.....', clap='....o.....o.', dr=[('hum', 'x...........', .4, 0), ('brush', '..x.x...x.x.', .6, 1), ('tbell', 'x...........', .35, 2)],
   bass=('ubass', '1.....5.....', .7), comp=[('box', '1.3.5.3.2.3.', 1.0, 1), ('strs', 'o~~~~~o~~~~~', .6, 2, 12)], mel=('box', 2.0), chw='C Em F G', ch='C F+C F G+C', chc='G', chend='C',
   warm=['{300}#snow *Snow, *snow, *snow!', '{300}*Look, it\'s *snow!', '#slow *Slow, *slow, *slow!', '*Go so *slow!', '#small *Small, *small, *small!', '*Small white *stars!', '#smile *Smile, *smile, *smile!', '*Smile for *me!',
         '*Snow, *slow!', '*Small, *smile!', '*Slow, *small, *snow!', 'G: *How is the *snow?@2 || L: *Slow and *small!', 'G: *How is the *snow?@2 || K: *Slow and *small!', '=L: *snow *slow *small *smile', '=A: *snow *slow *small *smile'],
   call='*Softly, *softly, *sing, *King!', lines=['0 1.5 3 4.5| *Snow/5 on/5 the/4 *trees/3 and/4 *snow/5 on/5 the/6 *hill,/5', '0 1.5 3 4.5| *Slow/6 are/6 the/5 *steps/4 and/5 the/6 *night/8 is/7 so/6 *still,/5', '0 1.5 3 4.5| *Small/8 is/8 the/7 *light/6 in/6 the/6 *window/4,5 at/6 *nine,/5', '0 1.5 3 4.5| *Smile/5 at/5 the/5 *moon/3 and/3 the/4 *moon/2 will/2 *shine!/1'], form=LAKA, end='Snow!', cams=('300', '768', '1200', '768,300'), ratio=4.5),
 S('Ready, Reindeer, Run', 'トナカイの道。口を丸めて、舌をつけない r の音。', G2, ('rovaniemi-village-square-v1', 440), ('rovaniemi-reindeer-path-bit', 440),
   feel='s', bpm=[106, 112, 118], key=2, scale='major', knee='x...x...x...x...', clap='..x...x...x...x.', dr=[('block', 'x.oox.oox.oox.oo', .4, 1), ('stomp', 'x...x...x...x...', .5, 0), ('tbell', '..x...x...x...x.', .3, 2)],
   bass=('tuba', '1...5...1...5...', .85), comp=[('acc', '..x...x...x...x.', .9, 1), ('banjo', '1.231.231.231.23', .5, 2, 12)], mel=('acc', 1.9), chw='Am Am Dm E7', ch='Am Dm+Am G+C E7+Am', chc='E7', chend='Am',
   warm=['#ready *Ready, *ready!', '*Ready to *ride?', '#rope *Rope, *rope!', '*Right hand, *rope!', '#reindeer *Reindeer, *reindeer!', '*Red *reindeer!', '#road *Road, *road!', '*Right down the *road!',
         '*Ready, *rope!', '*Reindeer, *road!', '*Rope, *road, *ready!', 'G: *Are you *ready? || L: *Yes, I\'m *ready!', 'G: *Are you *ready? || K: *Yes, I\'m *ready!', '{run}*Run, run, *run! ', '{run}=A: *ready *rope *reindeer *road'],
   call='*Ride with the *rhythm and *sing!', callcam='C', lines=['*Ready/6,6 or/6 *not,/8 we\'re/8 *racing/9,8 *away,/6,6', '*Rope/4 in/4 my/4 *hand,/6 *red/4 on/3 my/2 *sleigh,/3', '*Reindeer/5,5 *run/7 and/6 *ring/8 a/6 *bell,/5', '*Road/7 like/7 a/7 *river,/9,8 I/7 *ride/5# it/7 so/5# *well!/6'], form='L1 L2 L3 L4 / K1 K2 K3 K4 / A1 A2 A3 A4 / K1 K2 K3 K4 / +A1 +A2 +A3 +A4', hey=('Hey!', 3), end='Whoa!', cams=('run', 'run', 'run', 'run'), props=[['rovaniemi-reindeer-1223', 1060, 590, 300], ['rovaniemi-reindeer-1223', 120, 610, 270]]),
 S('Dear Santa, a Little Letter', 'サンタの部屋。母音にはさまれた t は、軽くはじく音。', G3, ('rovaniemi-reindeer-path-bit', 440), ('rovaniemi-santa-office-v4', 440),
   feel='t', bpm=[96, 101, 106], key=-3, scale='major', knee='x.....x.....', clap='...x.....x..', dr=[('brush', 'x..x.ox..x.o', .8, 0), ('tbell', 'x.....x.....', .35, 1), ('kick', 'x.....x.....', .4, 1), ('snare', '...o.....o..', .3, 2)],
   bass=('walk', '1..3..5..3..', .85), comp=[('piano', '...x.....x..', 1.1, 1), ('box', '5.32.35.32.3', .6, 2, 12)], mel=('piano', 1.9), chw='C Am F G7', ch='C+Am F+G7 C+C7 F+F+G7+C6', chc='G7', chend='C6',
   warm=['G: *Ho, ho, *ho! || L: *Hello, *Santa!', '#letter *Letter, *letter!', 'I *wrote a *letter!', '#little *Little, *little!', 'A *little *better!', '#water *Water, *water!', '*Hot *water!', '#getting *Getting, *getting!', '*Getting so *late!',
         'G: *Who wrote the *letter? || L: *Little old *me!', 'G: *Who wrote the *letter? || K: *Little old *me!', 'G: *What do you *want? || L: A *better *hat!', 'G: *What do you *want? || K: A *better *hat!', '=A: *letter *little *water *getting'],
   call='*Santa is *waiting, *sing, *King!', lines=['*Letter/5,5 for/5 *Santa,/6,5 *put/3 it/4 right/5 *here,/8', '*Little/4,4 white/4 *hat/6 on/5 a/4 *little/2,3 brown/4 *deer,/5', '*Water/6,6 is/6 *hot/8 and/7 the/6 *butter/5,6 is/5 *sweet,/4', '*Getting/3,3 a/3 *better/5,4 *seat/3 for/2 my/2 *feet!/1'], form='G1 G2 G3 G4 / L1 A2 L3 A4 / K1 K2 K3 K4 / +A1 +A2 +A3 +A4', hey=('Ho ho!', 3), end='Ho ho ho!', cams=('1300', '300', '768', '900')))

# 1ますめ: ルルの1行で、その場所へ動く
INTRO = dict(l.split(' ', 1) for l in '''\
tokyo1 *Off we *go to the *passport *line!
tokyo2 *Shoes *off? It's *security *time!
tokyo3 *Here's our *gate, and the *sky is *dark!
doha1 *Off to the *souq, in the *sun, we *go!
doha2 *Down to the *sea, let's *walk and *sing!
doha3 *Look over *there! It's a *big, big *bear!
athens1 *Up to the *rock, in the *sun, we *go!
athens2 *Down the *steps to the *old white *houses!
athens3 *Into the *market, for *something *green!
rome1 *Here is the *fountain! *Coins, *please!
rome2 *Here is the *face with the *big stone *mouth!
rome3 0 3| *Off to the *market!
zurich1 *In this *shop, the *clocks all *talk!
zurich2 0 3| *Time for *cheese!
zurich3 *Down to the *lake, here *comes the *boat!
frankfurt1 *Jump on the *tram and *ride the *beat!
frankfurt2 *Here in the *square, I *smell some *bread!
frankfurt3 *Out on the *bridge, see *all those *locks!
london1 *Down, down, *down to the *train we *go!
london2 *Time for a *break and a *nice hot *drink!
london3 *Look at the *tower, so *big, so *tall!
lisbon1 *All on *board the *yellow *tram!
lisbon2 *Follow the *smell to the *custard *tarts!
lisbon3 A *dark little *room and a *sad *guitar!
newyork1 *Off to the *park for a *morning *stroll!
newyork2 *Lace up your *skates, it's *cold out *there!
newyork3 *Open the *door and *hear the *choir!
honolulu1 *Down to the *beach, put your *feet in the *sand!
honolulu2 It's *so, so *hot! I *need some *ice!
honolulu3 *Come and *see the *end of the *day!
sydney1 *Off to the *beach, let's *find the *flags!
sydney2 *All on *deck, the *ferry is *going!
sydney3 *Up on the *hill, the *night is *clear!
singapore1 *Hungry, *King? Let's *find some *soup!
singapore2 *Out in the *garden, the *trees have *lights!
singapore3 *Pink and *blue and *yellow *houses!
bangkok1 *Here is the *temple, as *tall as the *sky!
bangkok2 *Down by the *river, *who is *that?
bangkok3 *Follow your *nose to the *curry *pot!
rovaniemi1 0 3| *Out in the *cold!
rovaniemi2 *Into the *snow, it's *time to *ride!
rovaniemi3 *Knock, knock, *knock on the *old wood *door!'''.split('\n'))
for _c, _q in CITY.items():
    for _i, _x in enumerate(_q['songs'], 1): _x['warm'] = ['=L: ' + INTRO[_c + str(_i)]] + _x['warm']
