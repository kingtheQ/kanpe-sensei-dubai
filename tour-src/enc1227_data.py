# -*- coding: utf-8 -*-
"""2026-12-27(キング): 知らない人の会話を、場面に合う場所だけに出す。
  きっかけ(キングの実機、ロヴァニエミの郵便局): 旅行者が突然「What is this fruit called?」と聞いてきた。画面に果物はない。
  原因: 出てよい場所が「屋外・建物の中・空港や乗り物」の3つ(enc1224_data.py)だけで、果物の話は「建物の中ならどこでも」だった。
  直し方:
    1. 知らない人の場面が借りられる背景の絵を1枚ずつ開いて見て、場所の種類(ZONE)と、絵に見える物の札(1文字)を付けた(SCENES)。
    2. 話題ごとに、出てよい場所の種類・見えていないといけない物・見えていたらおかしい物・都市・話す人の国を決めた(COND)。大きな3つの分け方(enc1224_data)はそのまま残し、その中をさらにしぼる。
    3. 絵に描かれない小物の話は、「かばんの中にある」「今日あった話」に言いかえた(知らない人は3人とも、かばんを持った絵)。
    4. 客室・タクシーの中・ゴンドラ・カラオケの個室(private)には、知らない人を入れない。
  表に無い新しい絵では、見える物も場所の種類も問わない話題だけを出す(足りないほうにたおす)。新しい背景を足したら SCENES に足す。
  札: F食べ物 R果物 Mメニューの板 L列のさく S座る所 P写真をとりたくなる物 Vいい眺め G文字の看板 Nその国のことばの看板 C雲 T木 W水辺 Hみやげ物 X窓口や机 K芝生 Uバス Aここで待つ所 Z夕日 Q古い町並み E赤い扉 cはがき B鳥"""

SCENES = {
    'cabin': """haneda-cabin-qatar-pax-v1:S haneda-cabin-turkish-pax-v1:S doha-cabin-v1:S
        cabin-above-clouds-bit:S cabin-aisle-boarding-bit:S""",
    'hall': """haneda-checkin-qatar-v1:LXG haneda-turkish-checkin-v1:LXG nairobi-checkin-v1:LXG nairobi-gate-v1:SGX athens-departure-v2:LXGN
        athens-gate-bit:SLXG bangkok-departure-v1:XGP bkk-airport-ocean:P bkk-airport-yaksha:PG doha-baggage-v1:G doha-checkin-v1:LXG doha-gate-v1:SG
        doha-lampbear-v1:PLG frankfurt-airport-info-hall-bit:XGN honolulu-arrival-v1:GXT honolulu-departure-v1:XG lis-airport-info:XG
        lisbon-baggage-bit:SG lisbon-departure-v1:XGL lisbon-gate-bit:SGXL london-airport-info-bit:SXG london-checkin-bit:LXG london-departure-v1:G
        newyork-baggage-bit:SG newyork-customs-bit:SGLX newyork-departure-v1:LXG nyc-airport-gate:SG nyc-airport-info:XG rome-arrival-exit-bit:GXN
        rome-arrival-v2:GN rovaniemi-airport-counter-bit:X rovaniemi-arrival-info-bit:XSL rovaniemi-arrivals-v1:SGN rovaniemi-baggage-bit
        rovaniemi-gate-v2:SLXGN sin-airport-counter:XG singapore-departure-v1:GX syd-trs-counter:LGX sydney-departure-v1:LXG sydney-gate-bit:SXLG
        zurich-airport-corridor-bit:SGTH
        athens-airport-exit-bit:XGH bangkok-checkin-night-bit:XG bangkok-vat-customs-bit:XG bangkok-left-luggage-bit:XG bangkok-shuttle-desk-bit:XGCU haneda-boarding-doha-bit:SGX haneda-boarding-istanbul-bit:SGX haneda-gate-lounge-bit:SC honolulu-agri-bit:XGT honolulu-baggage-bit:GTCW honolulu-checkin-bit:XGTC honolulu-dep-board-bit:SGT newyork-checkin-bit:XGC newyork-dep-board-bit:SGC rovaniemi-airport-atm-bit:GCT rovaniemi-airport-door-bit:SCT rovaniemi-airport-signs-bit:SGCT singapore-checkin-bit:XGC singapore-customs-bit:XGT singapore-dep-board-bit:SGT singapore-jewel-checkin-bit:XGT sydney-biosecurity-bit:XG""",
    'booth': """haneda-exit-immigration-v2:LG haneda-security-v2:LG nairobi-immigration:LG nairobi-security-v1:LG athens-arrival-v2:LGN
        athens-security-queue-bit:LG bangkok-arrival-v1:LGN doha-immigration-v1:LG lisbon-arrival-v1:GLN lisbon-exit-immigration-bit:GS
        london-security-bit:LG newyork-arrival-v1:LG rovaniemi-immigration-bit:LXG rovaniemi-security-v2:XGN singapore-arrival-v1:LG
        sydney-arrival-v1:LG sydney-security-bit:LG
        bangkok-immigration-queue-bit:LGC doha-passport-bit:G honolulu-tsa-bit:LGT newyork-tsa-bit:LGC singapore-egates-bit:G singapore-gate-security-bit:LSGT sydney-immig-desk-bit:G sydney-smartgate-bit:G""",
    'cafe': """nairobi-cafe-art-v1:FMSXG nairobi-cafe-java-v1:FMSXG athens-freddo-cafe:SX athens-museum-cafe:FSXVP pty-riverside-cafe:SFTWV
        frankfurt-romer-cafe-bit:FSMPCQ rome-bar-outdoor-bit:ST rome-bar:FXS syd-coffee-shop:FMX zur-lake-cafe:SWVPC
        doha-souq-tea-bit:SXP rome-trattoria-night-bit:STP zurich-tram-cafe-bit:STG""",
    'airshop': """nairobi-dutyfree-v1:HXG nairobi-sim-v1:XGLH athens-mastiha-shop-bit:HXGN doha-sim-v1:XGHN honolulu-apt-market-bit:HXG lis-airport-taxfree:HXG
        lisbon-craft-shop-bit:HXG sydney-dutyfree-bit:HXSG
        doha-sim-booth-bit:XGH honolulu-lei-stand-bit:HXPTC""",
    'lounge': """nairobi-lounge-v2:SFX doha-lounge-v1:GX syd-arrival-lounge:SXG""",
    'market': """nairobi-market-v1:HCT athens-flea-market:H doha-souq-square-v1:HP lon-leadenhall:HGPN syd-rocks-market:HCPF""",
    'nature': """nairobi-safari-v1:CTVP rovaniemi-reindeer-path-bit:CV syd-coastwalk-cliff:VPWC""",
    'stop': """nairobi-taxi-v1:GC athens-airport-taxi-bit:GA bkk-bus-change:UT doha-taxi-v1:GC fra-tram-stop:STCA honolulu-rental-bit:GCTX
        honolulu-rental-pickup-bit:GCTX lis-ferry:GWVT lis-tram-stop:SGCTPN rome-taxi-stand-bit:GA rovaniemi-airport-bus-bit:GAN
        rovaniemi-bus-stop-snow-bit:SUA syd-circular-quay-wharf:GWVPC zur-pier-tiny:WVPC
        bangkok-river-pier-bit:GWCT honolulu-bus-stop-bit:SUGCTA honolulu-skyline-bit:GCT newyork-taxi-stand-bit:GA""",
    'sight': """athens-acropolis-entrance:PTX athens-acropolis-hill-bit:PCTV athens-acropolis-view:PVT bkk-ganesha:PC bkk-marble-temple:PC bkk-palace-gate:PT
        bkk-wat-arun-base:PC pty-sanctuary:P honolulu-diamondhead-bit:GPCVTN honolulu-duke-bit:PCTW honolulu-pearl-bit:PCTGW lis-belem-tower:PCWTG
        lis-castle:PCTGSN lon-tower:PCG nyc-liberty-island:PKCWVT nyc-library-lions:PCT rome-forum-sunset:ZPVC rome-keyhole:P rome-mouth:P
        rome-trevi:PWC syd-mrs-macquarie-chair:VPWCS syd-opera-steps:PVCW""",
    'station': """athens-airport-rail-stairs-bit:SGA athens-metro-ticket-bit:G bkk-bus-counter:XSG doha-metro-v1:G doha-train-v1:SGA frankfurt-arrival-v1:GFHN
        frankfurt-departure-v1:GA frankfurt-reisezentrum-bit:XLGN lis-metro:SG lon-tube:SGA london-arrival-v1:GS london-left-luggage-bit:XGS
        london-station-info-bit:XGS newyork-airtrain-bit:SG nyc-whisper:SP rome-airport-station-bit:XGLN rome-departure-v2:GXN rome-metro
        sin-ropeway-station:G sydney-airport-station-bit:SG zurich-arrival-v1:GN zurich-departure-v1:GA zurich-locker-info-bit:SG
        bangkok-bus-ticket-bit:XGU bangkok-sat1-train-bit:SGA doha-metro-entrance-bit:G frankfurt-hbf-board-bit:GNA frankfurt-hbf-info-bit:XGN lisbon-metro-entrance-bit:GCT lisbon-metro-gates-bit:X newyork-subway-way-bit:G rome-leonardo-platform-bit:GNA rome-termini-board-bit:SGN rome-termini-tickets-bit:XGN singapore-airport-mrt-bit:XA singapore-cable-car-bit:GWVTP singapore-mrt-passage-bit:G sydney-airport-link-bit:SGA zurich-hb-board-bit:GA zurich-hb-info-bit:XG""",
    'street': """athens-anafiotika:PTQ athens-street-v2:MSHGCTPQN bangkok-street-v1:FGCPN bkk-car-traffic:CT pty-beach-sunset:ZTVP doha-souq-alley-v1:H
        fra-goethe-full:PCT frankfurt-street-v1:CPHGQN lis-hill:PCGNQ lisbon-street-v1:CPSQ london-tube-entrance-bit:UCGE newyork-street-v1:CGPH
        nyc-boxoffice:XG nyc-theatre:EPG rome-street:FSXPCTQ sin-katong:PCT zur-alley:PCQ zurich-street-v1:TGS
        athens-plaka-walk-bit:PCTQ doha-souq-bench-bit:SQ""",
    'eat': """athens-hotel-breakfast:FSWV doha-hotel-breakfast-v1:SGX doha-restaurant-v1 fra-breakfast:FSXV fra-tavern:S lis-fado-house:SPGN
        lis-hotel-breakfast:FSV lon-afternoon-tea:FSV lon-hotel-breakfast:FSVG nyc-hotel-breakfast:FSVX rome-breakfast:FSV sin-hawker-tables:SFGXN
        syd-hotel-breakfast:FSV zur-breakfast:FSV zur-fondue:FS""",
    'lobby': """athens-hotel-lobby:XS pty-hotel-lobby:XG doha-hotel-lobby-v1:SG hotel-front:XG fra-lobby:XS honolulu-hotel-front-bit:XV lis-hotel-lobby:X
        lon-hotel-lobby:XSG nyc-hotel-front:XG nyc-hotel-lobby:XSG rome-hotel-front-bit:X rovaniemi-hotel-lobby-bit:XS sin-scarlet-atrium:XS
        syd-hotel-lobby:XS zur-lobby:XS
        doha-hotel-morning-bit:XST rome-hotel-lobby-bit:XST""",
    'terrace': """athens-hotel-roof:SVP bkk-chom-arun:SWVPZC honolulu-sunset-terrace-bit:SZTWVP rome-terrace:SVP""",
    'private': """honolulu-hotel-v3 athens-hotel-v4 pty-hotel-room fra-night-window frankfurt-hotel-v2 lisbon-hotel-v2 lon-taxi london-hotel-v1 newyork-hotel-v1 nyc-taxi
        rome-hotel-v2 sin-gondola-interior singapore-ktv-v1 sydney-hotel-v2 zurich-hotel-v2
        london-hotel-night-bit""",
    'view': """athens-lycabettus-sunset:VPTZ bkk-river-night:VPW fra-observation-deck:VPCWT honolulu-hanauma-bit:VPCW lis-river-bridge:VPCWGTN
        lis-view:VPCWGTN lon-big-ben:VPCWT lon-tower-bridge:VPCW nyc-brooklyn-bridge:VPCW nyc-night-skyline:VPSW sin-merlion-day:PVCWT
        singapore-street-v1:PVWZ syd-opera-night:PVW zur-lindenhof:SVPTCWQ""",
    'foodmarket': """athens-market:FX fra-market:FX honolulu-supermarket-bit:FRHXG lis-market:FRXGN lon-borough-cheese:FXG rome-market:FR zur-market:FCPVX""",
    'museum': """athens-museum-desk:XPV bkk-wat-pho:P fra-museum:XS fra-observation-ticket:XS lis-fado-museum:PN lon-museum-entrance:PCG lon-museum-gallery:P
        nyc-library-pooh:P rome-underground:P""",
    'spa': """bkk-massage-night bkk-massage-school:PTC""",
    'foodstall': """bkk-stall:FX honolulu-malasada-bit:FXGN""",
    'shop': """pty-exchange:XG honolulu-souvenir-bit:HXG lis-tinned-fish:HX rovaniemi-giftshop-v2:HGN syd-hat-shop:H zur-chocolate:FHP zur-shop:HX
        zurich-chocolate-shop-bit:FHXG
        athens-souvenir-bit:HX doha-cloth-shop-bit:H lisbon-souvenir-bit:HX london-gift-shop-bit:HX newyork-gift-shop-bit:HX rome-souvenir-shop-bit:HX sydney-souvenir-bit:HXW zurich-kiosk-souvenir-bit:HX""",
    'pool': """pty-hotel-pool:STWP""",
    'beach': """pty-kolan-beach:WVP honolulu-beach-breakfast-bit:FWVPCT honolulu-beach-relax-bit:SWVCTP honolulu-beach-shower-bit:WCTV
        honolulu-beach-snorkel-bit:WCTV sin-sentosa-beach:WCTV syd-bondi-evening:ZVPWKB syd-bondi-flags:WVPC""",
    'park': """pty-tiger-park:PT honolulu-banyan-bit:TPW lon-park:KTSCVP nyc-central-park:KTCVPW sin-supertree-day:PCTVK sin-supertree-night:PTK
        syd-observatory-hill-night:KTP""",
    'promenade': """doha-corniche-v1:STWVP sydney-street-v1:VPWCG""",
    'airgarden': """doha-orchard-v1:TP sin-butterfly-garden:TWP sin-jewel-bg-dark:PWT
        singapore-jewel-day-bit:PWT""",
    'bridge': """fra-iron-bridge:VPCWT syd-harbour-bridge-walkway:VPWC""",
    'square': """fra-romer:FPCTXQ london-street-v1:CGPH rovaniemi-village-square-v1:PT zur-grossmunster:PCTQ""",
    'ride': """fra-tram:SV lis-tram-inside:SVGN lon-bus:SV rome-train-interior-bit:SV sin-mrt-interior:SG zurich-train-interior-bit:SV
        zurich-tram-interior-bit:S""",
    'airfood': """honolulu-apt-plate-bit:FMXG lisbon-pastry-shop-bit:FXSGMN rome-airport-bakery-bit:FMXG rome-airport-coffee-bit:FXGN
        sydney-coffee-stand-bit:FMXSG
        bangkok-food-stalls-bit:FSXG doha-karak-stall-bit:FXMG singapore-food-street-bit:FSX""",
    'hotelfront': """honolulu-hotel-parking-bit:PCT""",
    'eatshop': """honolulu-poke-bit:FXGN honolulu-shaveice-bit:FMXG lis-belem-nata:FMXGN lis-nata:FXGN lis-sardines:FXGN lon-fish-chips:FMXG lon-kebab:FMXG
        nyc-bagel:FMX sin-hawker-kopi:MXGN sin-hawker-laksa:MXGN syd-pie-shop:FG
        frankfurt-hbf-bakery-bit:FXM newyork-deli-bit:FXM rome-gelateria-front-bit:FXMG""",
    'bar': """lon-pub:SXGM rovaniemi-ahkio-v2:SXMGN""",
    'deck': """nyc-ferry:SWVPC syd-manly-ferry-deck:SWVPCG""",
    'church': """nyc-gospel:SP zur-fraumunster:SP""",
    'post': """rovaniemi-postoffice-v1:Xc syd-post-office:XHc""",
    'santa': """rovaniemi-santa-office-v4:P""",
    'garden': """sin-mist-dome:PWT""",
    'corridor': """zur-corridor""",}
# 絵のファイル名 -> (場所の種類, 見える物の札)
ZONE = {}
for _z, _s in SCENES.items():
    for _w in _s.split():
        _n, _, _t = _w.partition(':')
        assert _n + '.png' not in ZONE, _n
        ZONE[_n + '.png'] = (_z, _t)
PRIVATE = 'private'
# 背景の名前の頭 -> 都市(旅の外で、都市のページだけで遊ぶとき用)
BGCITY = dict(cabin='HND', haneda='HND', nairobi='NBO', athens='ATH', bangkok='BKK', bkk='BKK', pty='BKK', doha='DOH', hotel='DOH', fra='FRA', frankfurt='FRA', honolulu='HNL', lis='LIS', lisbon='LIS',
              lon='LON', london='LON', newyork='JFK', nyc='JFK', rome='FCO', rovaniemi='RVN', sin='SIN', singapore='SIN', syd='SYD', sydney='SYD', zur='ZRH', zurich='ZRH')
# 場所の種類の日本語(報告の表に使う)
ZJA = dict(cabin='機内', hall='空港のホール', booth='審査・保安の窓口', cafe='カフェ', airshop='空港の店', lounge='ラウンジ', market='雑貨の市場', nature='自然', stop='乗り場', sight='名所', station='駅',
           street='通り', eat='食堂・レストラン', lobby='ホテルのロビー', terrace='テラス', private='客室・車内・個室', view='展望', foodmarket='食べ物の市場', museum='博物館', spa='マッサージ', foodstall='屋台',
           shop='店', pool='プール', beach='浜', park='公園', promenade='水辺の道', airgarden='空港の庭', bridge='橋', square='広場', ride='乗り物の中', airfood='空港の食べ物の店', hotelfront='ホテルの前',
           eatshop='食べ物の店', bar='酒場', deck='船の甲板', church='教会・合唱の会場', post='郵便局', santa='サンタの部屋', garden='屋内の庭', corridor='ホテルの廊下')
TAGJA = dict(F='食べ物', R='果物', M='メニューの板', L='列のさく', S='座る所', P='写真をとりたくなる物', V='いい眺め', G='文字の看板', N='その国のことばの看板', C='雲', T='木', W='水辺', H='みやげ物', X='窓口や机',
             K='芝生', U='バス', A='待つ所', Z='夕日', Q='古い町並み', E='赤い扉', c='はがき', B='鳥')

AIR = ['hall', 'booth', 'airshop', 'airfood', 'lounge', 'airgarden', 'cabin']
EATS = ['eat', 'cafe', 'airfood', 'foodmarket', 'foodstall', 'eatshop', 'bar', 'lounge']
CALM = ['church', 'spa', 'santa', 'cabin', 'booth', 'corridor']      # 怪しい人が声をかけるのはおかしい所(係の人の目の前・静かな所)
TOWN = ['street', 'square', 'sight', 'market', 'promenade', 'view', 'park', 'bridge']
COLD = ['RVN', 'ZRH', 'FRA', 'LON', 'JFK']
SUNNY = ['NBO', 'DOH', 'ATH', 'FCO', 'LIS', 'HNL', 'SYD', 'SIN', 'BKK']
TAP = ['HND', 'RVN', 'ATH', 'FCO', 'ZRH', 'FRA', 'LON', 'LIS', 'JFK', 'HNL', 'SYD', 'SIN']     # 「水道の水、だいじょうぶだと思う」と答えてよい都市だけ
NATIVE = ['gbr', 'aus', 'can', 'irl', 'nzl', 'zaf']                   # 英語が母国語の国の人は「英語の練習をさせて」と言わない


def _c(z=None, nz=None, all='', any='', no='', ct=None, nc=None, nn=None, wk=None, ni=0, go=0, why=''):
    """z=この種類の場所だけ nz=この種類の場所では出さない all=ぜんぶ見えていること any=どれか見えていること no=見えていたら出さない
    ct=この都市だけ nc=この都市では出さない nn=この国の人は言わない wk=この絵の人だけ ni=1 自己紹介をつけない go=1 「もう行かなきゃ」の締めを使わない"""
    return dict(z=z, nz=nz, all=all, any=any, no=no, ct=ct, nc=nc, nn=nn, wk=wk, ni=ni, go=go, why=why)


# 話題 -> 条件。書いていない話題 = その場に無い物の話をしないので、どこでも出てよい
COND = {
    # ---- その場に見える物の話
    'fruit': _c(z=['foodmarket'], all='R', why='果物が見えている食べ物の市場・店だけ'),
    'eat': _c(all='F', nz=CALM, why='食べ物が見えている所だけ'),
    'menu': _c(all='M', why='メニューの板が見えている所だけ'),
    'photo': _c(all='P', nz=['cabin', 'booth', 'spa'], why='「これの前で」の「これ」(写真をとりたくなる物)が見えている所だけ'),
    'photo_two': _c(all='P', nz=['cabin', 'booth', 'spa'], ni=1, why='ふたりの後ろに写したくなる物が見えている所だけ'),
    'parrot': _c(all='T', nz=['hall'], why='「あの木の中」の木が見えている所だけ'),
    'seat': _c(all='S', nz=['booth', 'santa', 'church'], go=1, why='座る所が見えている所だけ'),
    'say_word': _c(all='N', nc=['HND'], why='その国のことばの看板が見えている所だけ'),
    'line_end': _c(all='L', why='列のさくやベルトが見えている所だけ'),
    'go_first': _c(any='LX', nz=['cabin'], ni=1, why='順番を待つ窓口か列が見えている所だけ'),
    'spot': _c(all='V', why='いい眺めが見えている所だけ'),
    'grass': _c(all='K', why='芝生が見えている所だけ'),
    'cloud': _c(all='C', why='雲が見えている昼の空の下だけ'),
    'bus_late': _c(all='A', why='乗り物を待つ乗り場で、まだ来ていない絵だけ'),
    'zipper': _c(wk=['gshirt'], ni=1, nz=['cabin', 'ride'], why='リュックを背負った絵の人だけが聞く'),
    'closed': _c(z=['sight', 'street', 'square', 'market'], all='P', why='「あそこ」と指させる名所や店が見えている通り・名所だけ'),
    # ---- 見えていたらおかしい話
    'pancake': _c(no='FHMX', nz=EATS + ['deck', 'beach', 'nature'], why='「まわりに店が見えない」ので、店や食べ物が見えない屋外だけ'),
    'sunset': _c(no='Z', nz=AIR + ['ride', 'corridor'], nc=['RVN'], why='もう夕日が見えている所・夜・空港では聞かない'),
    'way': _c(no='Q', nz=AIR + ['ride', 'deck', 'beach', 'nature'], ct=['ATH', 'BKK', 'FRA', 'LIS', 'FCO', 'ZRH'], why='古い町のある都市で、まだ古い町にいない所だけ'),
    'red_doors': _c(z=['street', 'square', 'sight', 'stop', 'market', 'bridge', 'promenade'], no='E', why='町の中(扉をさがして歩く所)だけ'),
    'food': _c(nz=EATS + ['booth', 'cabin', 'ride'], why='もう食べ物の店にいる所では聞かない'),
    # ---- その場所でするのが自然な話
    'gift': _c(z=['shop', 'market', 'post', 'street', 'hall', 'airshop', 'foodmarket', 'lobby', 'station', 'square', 'promenade'], why='みやげをさがす店・市場・通り・空港だけ'),
    'pics_ok': _c(z=['museum', 'church', 'shop', 'eatshop', 'foodmarket', 'market', 'lobby', 'station', 'post', 'garden', 'santa', 'foodstall', 'airgarden'], why='写真をとっていいか迷う屋内だけ(審査・保安では聞かない)'),
    'wifi': _c(z=['lobby', 'cafe', 'eatshop', 'shop', 'museum', 'bar', 'lounge', 'airfood', 'eat'], why='店・宿・カフェなど、Wi-Fi をくれる所だけ'),
    'tonight': _c(nz=AIR + ['ride'], why='町にいるときだけ(空港では聞かない)'),
    'like': _c(nz=AIR, why='町にいるときだけ(空港では聞かない)'),
    'festival': _c(nz=AIR + ['ride'], ct=['ATH', 'FCO', 'ZRH', 'FRA', 'LON', 'LIS', 'JFK'], why='広場のある町だけ(空港では聞かない)'),
    'busker': _c(nz=AIR + ['ride', 'beach', 'nature', 'deck'], nc=['RVN'], why='町にいるときだけ(空港・浜・自然の中では聞かない)'),
    'tour_flag': _c(z=['sight', 'museum', 'square', 'street', 'view', 'park', 'church', 'bridge'], why='団体が集まる名所・博物館・広場だけ'),
    'balloon': _c(nz=['church', 'spa', 'santa', 'corridor'], why='静かな所では聞かない'),
    'candy': _c(nz=['booth', 'spa', 'church'], why='審査の窓口・静かな所では配らない'),
    'cookie': _c(nz=['booth', 'spa', 'church'], why='審査の窓口・静かな所では配らない'),
    'map_gift': _c(nz=['booth'], ni=1, why='審査の窓口では渡さない'),
    'song': _c(nz=['church', 'spa', 'booth', 'cabin'], why='鼻歌を歌うので、静かな所・審査の窓口では出さない'),
    'dream': _c(nz=['cabin', 'ride'], why='「ここを歩いていた」ので、乗り物の中では出さない'),
    'lost_friend': _c(nz=['cabin', 'booth', 'spa', 'corridor'], why='人をさがせる所だけ'),
    'pen': _c(nz=['ride', 'deck', 'beach', 'nature'], why='字を書ける所だけ'),
    'souvenir': _c(nz=['booth'], why='審査の窓口では聞かない'),
    'weather': _c(nz=['cabin'], why='屋外だけ'),
    # ---- 都市・季節・話す人
    'umbrella': _c(nz=['deck'], nc=['RVN', 'DOH'], ni=1, why='雨の話なので屋外の昼だけ(雪のロヴァニエミ・雨のほとんどないドーハでは言わない)'),
    'shades': _c(ct=SUNNY, ni=1, why='日ざしの強い都市の、屋外の昼だけ'),
    'selfie': _c(nc=['RVN'], why='日ざしの話なので屋外の昼だけ(冬のロヴァニエミでは言わない)'),
    'jacket': _c(ct=COLD, why='寒い都市だけ'),
    'tea': _c(ct=COLD, nz=['booth', 'cabin', 'spa', 'church'], why='寒い都市だけ'),
    'dropped': _c(ct=COLD, nz=['cabin', 'ride'], ni=1, why='手ぶくろの話なので寒い都市だけ'),
    'water': _c(ct=TAP, why='水道の水を飲んでよい都市だけ'),
    'hello': _c(nc=['LON', 'JFK', 'HNL', 'SYD', 'SIN', 'HND'], why='英語でも日本語でもない、その土地のことばがある都市だけ'),
    'practice': _c(nn=NATIVE, nz=['booth', 'spa', 'church'], why='英語が母国語の国の人は言わない'),
    'hat': _c(nn=['jpn'], why='日本の人は「日本に行ってみたい」と返さない'),
    'home_food': _c(nn=['jpn'], why='日本の人は、みそ汁をめずらしがらない'),
    'shoe': _c(nz=['cabin', 'ride'], ni=1, why='歩いている所だけ'),
    'what_day': _c(ni=1), 'awake': _c(nz=['booth']), 'pack': _c(nz=['booth']),
    # ---- 怪しい人(係の人の目の前・静かな所・機内では出さない)
    'charger': _c(nz=CALM, why='係の人の目の前・静かな所・機内では出さない'),
    'watch': _c(nz=CALM, why='係の人の目の前・静かな所・機内では出さない'),
    'sign': _c(nz=CALM, why='係の人の目の前・静かな所・機内では出さない'),
    'phone_use': _c(nz=CALM, why='係の人の目の前・静かな所・機内では出さない'),
    'see_phone': _c(nz=CALM, why='係の人の目の前・静かな所・機内では出さない'),
    'stain': _c(nz=CALM, why='係の人の目の前・静かな所・機内では出さない'),
    'alone': _c(z=TOWN + ['stop', 'beach'], why='町の通り・名所・乗り場だけ'),
    'bracelet': _c(z=TOWN + ['stop', 'beach'], why='町の通り・名所だけ'),
    'flower': _c(z=TOWN, why='町の通り・名所だけ'),
    'shortcut': _c(z=['street', 'square', 'market', 'stop'], why='細い通りのある町の中だけ'),
    'cups': _c(z=['street', 'square', 'market', 'promenade', 'bridge'], why='町の通り・広場だけ'),
    'ticket': _c(z=['sight', 'museum', 'square', 'view'], why='入場券のいる名所・博物館だけ'),
    'fake_check': _c(z=['street', 'square', 'sight', 'promenade', 'market'], why='町の通り・名所だけ'),
}


def _o(y, rep, end=0): return dict(y=y, rep=rep, end=end)


# その場の物に頼らない、どこでも言える話題(出てよい場所をしぼった分、1周で同じ話題を出さないために足した)
TOPICS_NEW = [
    dict(k='awake', kind='ask', lit="How do you stay awake?",
         can="I'm so sleepy after my long trip, but it's too early for bed. How do you stay awake?",
         o=[_o("I walk around a lot.", "Good idea. Then I'll keep walking!"),
            _o("I don't! I sleep early.", "Ha ha! That sounds nice, too.")]),
    dict(k='pack', kind='ask', lit="Any tips for packing light?",
         can="My bag is so heavy, and you look like a good traveler. Do you have any tips for packing light?",
         o=[_o("Bring fewer shoes!", "Ha ha, you're right. I brought too many."),
            _o("Sorry, I always pack too much.", "Me too! Then we are the same.")]),
    dict(k='wish', kind='nice', lit="I hope your trip is amazing!",
         can="I don't know you, but I hope your trip is amazing. Someone said that to me today, and it felt so nice.",
         o=[_o("That's so kind. You too!", "Thank you! Now tell someone else."),
            _o("Thank you! You made me smile.", "Good! That was my plan.")]),
    dict(k='job', kind='odd', lit="Can you guess my job?",
         can="Let's play a little game. Can you guess my job? I ask everyone, and nobody ever gets it right.",
         o=[_o("Are you a teacher?", "Close! I drive the school bus."),
            _o("Are you a chef?", "No, but I love to eat! I'm a dentist.")]),
    dict(k='plant', kind='odd', lit="My plant is home alone!",
         can="Oh no, I just remembered my plant at home. Nobody is there to talk to it. Do you think it misses me?",
         o=[_o("Ha ha! I'm sure it does.", "Then I'll sing to it when I get home."),
            _o("Maybe your neighbor can visit it?", "Good idea! I'll send a message.")]),
    dict(k='pet', kind='talk', lit="Do you have a pet at home?",
         can="I miss my dog so much. He is at my mother's house now. Do you have a pet at home?",
         o=[_o("No, but I want one.", "You should get one! They are the best."),
            _o("No, but I love dogs, too!", "Then you understand me. Ha ha.")]),
    dict(k='forgot', kind='talk', lit="Did you forget anything at home?",
         can="I always forget something when I travel. This time, it was my toothbrush! Did you forget anything at home?",
         o=[_o("Yes, my slippers!", "Ha ha! I know that feeling."),
            _o("No, I made a list.", "A list! You're smarter than me.")]),
]

# 締めの種類(CLOSE の順): t=手伝ってもらったお礼(聞く話題のあとだけ) g=「もう行かなきゃ」(座った人・機内・乗り物の中では使わない) a=どの話題のあとでも
CLOSE_T = {"Thanks a lot! Enjoy your trip!": 't', "Thank you! Have a good one!": 't', "You're so kind. Thank you!": 't', "Thanks again! Bye-bye!": 't',
           "Okay, I should go now. Bye!": 'g', "I have to run. Take care!": 'g'}


def close_kinds(close):
    miss = [k for k in CLOSE_T if k not in [c[0] for c in close]]
    assert not miss, miss
    return [CLOSE_T.get(c[0], 'a') for c in close]


def cond_js(k):
    """ゲームに入れる形(空の条件は入れない)"""
    return dict((q, v) for q, v in COND.get(k, {}).items() if v and q != 'why')


def fine(k, bg, city='', nat='', wk=''):
    """話題 k が、背景 bg で出てよいか(enc1220.js の fine と同じ決まり。大きな3つの分け方と昼夜は enc1224_data のほう)"""
    c = COND.get(k) or _c()
    if (c['ct'] and city and city not in c['ct']) or (c['nc'] and city in c['nc']): return False
    if (c['nn'] and nat in c['nn']) or (c['wk'] and wk and wk not in c['wk']): return False
    Z = ZONE.get(bg)
    if not Z: return not (c['z'] or c['nz'] or c['all'] or c['any'] or c['no'])
    z, t = Z
    if z == PRIVATE: return False
    if (c['z'] and z not in c['z']) or (c['nz'] and z in c['nz']): return False
    return all(x in t for x in c['all']) and (not c['any'] or any(x in t for x in c['any'])) and not any(x in t for x in c['no'])


def payload():
    return dict((b, z + ':' + t) for b, (z, t) in ZONE.items())
