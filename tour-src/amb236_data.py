# -*- coding: utf-8 -*-
"""タスク236(旧BRIEF-218): 場面ごとの環境音の対応表。

- 音はすべて、このゲームのために tour-src/amb236_gen.py がコードで作ったもの(録音・外部の素材は使っていない)。
  置き場所は tour/assets/amb/<名前>.mp3。作り直すときは `python3 tour-src/amb236_gen.py`(numpy と ffmpeg が要る)。
- 空港・駅の音(terminal 系・station 系の 17 本)には、現地語＋英語の場内放送が入っている(台本 pa_ann_data.py。作り方は amb236_gen.py の announce_layer)。
- 場面の音の決め方(art.js の ambKeyFor): ① 場面の id の決まり(VID) → ② 場所の id と背景(PLACE_BG) → ③ 場所の id(PLACE。全ページで重ならない) → ④ 背景の名前(BG)。
  どれにも当たらなければ鳴らさない。地図・歩いている間・カール・発音教室・カラオケでは鳴らさない(場面の外は KIND だけ)。
- 音量はファイルの中で決めてある(iPhone は音声ファイルの音量を変えられないため)。再生の音量は 設定の「おんがく」のつまみに合わせて上下し、「まわりの おと」で消せる。
"""

# 名前: (日本語の説明, 作り方の名前 amb236_gen.RECIPES のキー)
SOUNDS = {
    # --- 共通 ---
    'cabin':      ('機内: 低いエンジンの音と空調。ときどき「ポーン」と座席のサイン', 'cabin'),
    'classroom':  ('英語スクールの教室: 静かな部屋と、かべの向こうの遠い話し声・時計', 'classroom'),
    'lounge':     ('ラウンジ・ロビー: 空調と、小さな話し声とカップの音', 'lounge'),
    'room':       ('ホテルの部屋・フロント: 静かな空調と、遠い外の音', 'room'),
    'train':      ('電車の中: 低い走る音と、レールのつなぎ目の「タタン」', 'train'),
    'metro':      ('地下鉄・空港の駅: トンネルの風、電車が入って出ていく音、ドアの合図', 'metro'),
    'cafe':       ('カフェ・店の中: 話し声と食器の小さな音', 'cafe'),
    'sage':       ('賢者の広間・チケット窓口・夢: 広い石の広間の低い響き', 'sage'),
    # --- 羽田 ---
    'hnd-terminal': ('羽田の出発ロビー: ざわめき、スーツケースの車輪、やわらかい案内チャイムと、日本語と英語の案内放送', 'terminal_hnd'),
    # --- ナイロビ ---
    'nbo-terminal': ('ナイロビの空港: ざわめき、スーツケース、2音のチャイムと、スワヒリ語と英語の案内放送', 'terminal_nbo'),
    'nbo-outside':  ('ナイロビの空港の外: 夕方の風、遠い車、ハトの「クッ・クー」', 'nbo_outside'),
    'nbo-market':   ('マサイマーケット: にぎやかな人の声、木をたたく音、遠いクラクション', 'nbo_market'),
    'nbo-savanna':  ('サファリ: 草原の風、ハトの声、遠くで止まっている車のエンジン', 'nbo_savanna'),
    'nbo-cafe':     ('ナイロビのカフェ: 話し声、カップの音、窓の外の車', 'nbo_cafe'),
    # --- ドーハ ---
    'doh-terminal': ('ハマド空港: とても広い天井の響き、ざわめき、3音のチャイムと、アラビア語と英語の案内放送', 'terminal_doh'),
    'doh-arrival':  ('ハマド空港の到着(入国審査。2026-12-22 到着場面の人の層): とても広い響きの中に、まばらな話し声・ゆっくりした足音がぽつぽつ。3音のチャイムと、アラビア語と英語の案内放送', 'arrival_doh'),
    'doh-street':   ('ドーハの空港の外・駅: あたたかい風と車の流れ', 'doh_street'),
    'doh-souq':     ('スーク・ワキーフ: 路地の人の声、荷車の車輪、足音', 'doh_souq'),
    'doh-corniche': ('コルニーシュ: 海の小さな波と風', 'doh_corniche'),
    # --- ロヴァニエミ ---
    'rvn-terminal': ('ロヴァニエミ空港: 小さくて静かなロビー、2音のチャイムと、フィンランド語と英語の案内放送', 'terminal_rvn'),
    'rvn-snow':     ('雪の外: 静かな風と、雪をふむ足音', 'rvn_snow'),
    'rvn-indoor':   ('ロヴァニエミの室内: 木の部屋、暖炉の小さなパチパチ', 'rvn_indoor'),
    # --- アテネ ---
    'ath-terminal': ('アテネ空港: ざわめきとチャイムと、ギリシャ語と英語の案内放送', 'terminal_ath'),
    'ath-street':   ('アテネの街: 人の声、スクーター、ハトの声', 'ath_street'),
    'ath-taverna':  ('タベルナ: 外の席の話し声と皿の音', 'ath_taverna'),
    # --- ローマ ---
    'rom-terminal': ('フィウミチーノ空港: ざわめきとチャイムと、イタリア語と英語の案内放送', 'terminal_rom'),
    'rom-street':   ('ローマの広場: 噴水、人の声、スクーター、遠い教会の鐘', 'rom_street'),
    'rom-station':  ('テルミニ駅: 駅の広い響き、電車、ホームのチャイムと、イタリア語と英語の案内放送', 'station_rom'),
    # --- チューリッヒ ---
    'zur-station':  ('チューリッヒ中央駅: 駅の響き、電車、ホームのチャイムと、ドイツ語と英語の案内放送', 'station_zur'),
    'zur-street':   ('チューリッヒの街: トラムの「チンチン」、人の声、遠い教会の鐘', 'zur_street'),
    # --- フランクフルト ---
    'fra-station':  ('フランクフルト中央駅: 駅の響き、電車、ホームのチャイムと、ドイツ語と英語の案内放送', 'station_fra'),
    'fra-street':   ('フランクフルトの街: 車の流れ、人の声、教会の鐘', 'fra_street'),
    # --- ホノルル ---
    'hnl-terminal': ('ホノルル空港: 外に開いたロビーの風とざわめきと、英語の案内放送', 'terminal_hnl'),
    'hnl-street':   ('ワイキキの通り: 遠い波、そよ風、人の声', 'hnl_street'),
    'hnl-hotel':    ('ホノルルのホテル: 窓の外の波', 'hnl_hotel'),
    'hnl-sea':      ('ホノルルの海辺: 近い波とそよ風', 'hnl_sea'),
    # --- シドニー ---
    'syd-terminal': ('シドニー空港: ざわめきとチャイムと、英語の案内放送', 'terminal_syd'),
    'syd-harbour':  ('シドニーの港: 岸の小さな波、カモメ、遠いフェリーの汽笛', 'syd_harbour'),
    # --- シンガポール ---
    'sin-terminal': ('チャンギ空港: 静かでよく響くロビー、やわらかいチャイムと、英語の案内放送', 'terminal_sin'),
    'sin-hawker':   ('ホーカーセンター: にぎやかな人の声と、中華鍋の「カン」', 'sin_hawker'),
    'sin-bay':      ('マリーナベイ: 水の音と街の低い音', 'sin_bay'),
    # --- ニューヨーク ---
    'nyc-terminal': ('JFK空港: ざわめきとチャイムと、英語の案内放送', 'terminal_nyc'),
    'nyc-street':   ('ニューヨークの通り: 車の流れ、ときどきクラクション', 'nyc_street'),
    'nyc-hotel':    ('ニューヨークのホテル: 窓の外の街の低い音', 'nyc_hotel'),
    # --- リスボン ---
    'lis-terminal': ('リスボン空港: ざわめきとチャイムと、ポルトガル語と英語の案内放送', 'terminal_lis'),
    'lis-street':   ('リスボンの街: 路面電車の鐘、カモメ、人の声', 'lis_street'),
    # --- ロンドン ---
    'lon-station':  ('セントパンクラス駅: 高い屋根の響き、電車、チャイムと、英語の案内放送', 'station_lon'),
    'lon-street':   ('ロンドンの街: バス、人の声、遠い大きな鐘', 'lon_street'),
    'lon-terminal': ('ヒースロー空港: ざわめきとチャイムと、英語の案内放送', 'terminal_lon'),
    # --- バンコク ---
    'bkk-terminal': ('スワンナプーム空港: 広いロビーのざわめきとチャイムと、タイ語と英語の案内放送', 'terminal_bkk'),
    'bkk-street':   ('バンコクの通り: トゥクトゥクのエンジン、車の流れ', 'bkk_street'),
    'bkk-river':    ('チャオプラヤー川の船着き場: 船のエンジンと水の音', 'bkk_river'),
    'bkk-market':   ('バンコクの屋台: にぎやかな人の声と鍋の音', 'bkk_market'),
}

# 場所の id → 音(場所の id は全ページで重ならない)。ページ: 場所のならび
PLACE = {
    # 賢者の広間・羽田(tour/index.html)
    'sage': 'sage', 'ticket': 'sage',
    'hcheckin': 'hnd-terminal', 'hsec': 'hnd-terminal', 'hexit': 'hnd-terminal', 'hgate': 'hnd-terminal', 'hboard': 'hnd-terminal',
    'hplane': 'cabin', 'hreturn': 'hnd-terminal', 'hndschool': 'classroom',
    # ナイロビ
    'immig': 'nbo-terminal', 'bag': 'nbo-terminal', 'sim': 'nbo-terminal', 'taxi': 'nbo-outside',
    'hsong': 'lounge', 'hroom': 'room',
    'market': 'nbo-market', 'safari': 'nbo-savanna',
    'java': 'nbo-cafe', 'art': 'nbo-cafe',
    'qcheckin': 'nbo-terminal', 'nsec': 'nbo-terminal', 'lounge': 'lounge', 'duty': 'nbo-terminal', 'gate': 'nbo-terminal', 'qplane': 'cabin',
    'eikai': 'nbo-cafe', 'camp': 'classroom',
    # ドーハ
    'dimmig': 'doh-terminal', 'dbag': 'doh-terminal', 'dsim': 'doh-terminal', 'dride': 'doh-street',
    'calley': 'doh-souq', 'chotel': 'room', 'csouq': 'doh-souq', 'crest': 'cafe', 'cbreak': 'room', 'ccorn': 'doh-corniche',
    'dcounter': 'doh-terminal', 'dsouth': 'doh-terminal', 'dtrain': 'train', 'dnorth': 'lounge', 'dgate': 'doh-terminal',
    'dohschool': 'classroom',
    # ロヴァニエミ
    'rimmig': 'rvn-terminal', 'rbag': 'rvn-terminal', 'rlobby': 'rvn-terminal', 'rwifi': 'rvn-terminal', 'rbus': 'rvn-snow',
    'rvil': 'rvn-snow', 'rpost': 'rvn-indoor', 'rsanta': 'rvn-indoor', 'rrein': 'rvn-snow', 'rhotel': 'rvn-indoor',
    'rchk': 'rvn-terminal', 'rsec': 'rvn-terminal', 'rshop': 'rvn-terminal', 'rahk': 'rvn-indoor', 'rgate': 'rvn-terminal',
    'rvnschool': 'classroom',
    # アテネ
    'aimmig': 'ath-terminal', 'ataxi': 'ath-street',
    'acafe': 'ath-taverna', 'ashop': 'ath-street', 'ahotel': 'room',
    'acheck': 'ath-terminal', 'adepimm': 'ath-terminal', 'agate': 'ath-terminal', 'athschool': 'classroom',
    # 2026-12-16 アテネ増量の寄り道(既存の音を使う。新しい音は作っていない)
    'aacro': 'ath-street', 'aplaka': 'ath-street', 'alyca': 'ath-street', 'amarket': 'ath-street', 'afredo': 'cafe', 'aroof': 'ath-street',
    # ローマ
    'mbag': 'rom-terminal', 'minfo': 'rom-terminal', 'mtaxi': 'rom-street',
    'mcafe': 'rom-street', 'mshop': 'rom-street', 'mhotel': 'room',
    # 2026-12-16 ローマ増量の寄り道(既存の音を使う。新しい音は作っていない)
    'mforum': 'rom-street', 'mmouth': 'rom-street', 'munder': 'room', 'mtrevi': 'rom-street', 'mkey': 'rom-street', 'mmarket': 'rom-street', 'mterrace': 'rom-street',
    'mdtick': 'rom-station', 'mdplat': 'rom-station', 'mdtrain': 'train', 'romschool': 'classroom',
    # チューリッヒ
    'zarr': 'zur-station', 'zlock': 'zur-station', 'ztram': 'zur-street', 'zinfo': 'zur-station',
    'zcafe': 'cafe', 'zshop': 'zur-street', 'zhotel': 'room',
    'zlinden': 'zur-street', 'zgross': 'zur-street', 'zfrau': 'zur-street', 'zalley': 'zur-street', 'zlake': 'zur-street', 'zlindt': 'zur-street', 'zmarket': 'zur-street', 'znight': 'room',   # 2026-12-16 チューリッヒ増量の寄り道
    'zboard': 'zur-station', 'zticket': 'zur-station', 'ztrain': 'train', 'zurschool': 'classroom',
    # フランクフルト
    'farr': 'fra-station', 'fbakery': 'cafe', 'ftram': 'fra-station', 'finfo': 'fra-station',
    'fcafe': 'cafe', 'fshop': 'fra-street', 'fhotel': 'room',
    'froemer': 'fra-street', 'fsteg': 'fra-street', 'fgoethe': 'fra-street', 'fmuseum': 'fra-street', 'ftower': 'fra-street', 'fnight': 'room',   # 2026-12-17 フランクフルト増量の寄り道
    'fboard': 'fra-station', 'fticket': 'fra-station', 'ftrain': 'train', 'fraschool': 'classroom',
    # ホノルル
    'hnform': 'hnl-terminal', 'hnbag': 'hnl-terminal', 'hnlei': 'hnl-terminal', 'hntrolley': 'hnl-street',
    'hncafe': 'hnl-street', 'hnshop': 'hnl-street', 'hnhotel': 'hnl-hotel',
    'hnboard': 'hnl-terminal', 'hnticket': 'hnl-terminal', 'hngate': 'hnl-terminal',
    'hncliff': 'hnl-sea', 'hnlschool': 'classroom',
    'hnrental': 'hnl-terminal', 'hnreturn': 'hnl-terminal', 'hnbeach': 'hnl-sea', 'hnwaikiki': 'hnl-sea', 'hndiamond': 'hnl-street', 'hnpearl': 'hnl-street',   # 2026-12-18 ホノルル増量の寄り道
    # シドニー
    'simmig1': 'syd-terminal', 'simmig2': 'syd-terminal', 'squar': 'syd-terminal', 'strain': 'metro',
    'scafe': 'syd-harbour', 'sshop': 'syd-harbour', 'shotel': 'room',
    'scheck': 'syd-terminal', 'sexit': 'syd-terminal', 'sgate': 'syd-terminal', 'sydschool': 'classroom',
    'slounge': 'syd-terminal', 'strs': 'syd-terminal', 'sharbour': 'syd-harbour', 'sbridge': 'syd-harbour', 'sbondi': 'hnl-sea',   # 2026-12-18 シドニー増量の寄り道(ボンダイは港の汽笛でなく、近い波とそよ風の音を借りる)
    # シンガポール
    'sgimm1': 'sin-terminal', 'sgimm2': 'sin-terminal', 'sgcust': 'sin-terminal', 'sgmrt': 'metro',
    'sghawk': 'sin-hawker', 'sgstreet': 'sin-bay', 'sghotel': 'room', 'sgktv': 'lounge',
    'sggarden': 'sin-bay', 'sgsentosa': 'sin-bay', 'sgkatong': 'sin-bay', 'sgjewel': 'sin-terminal',   # 2026-12-19 シンガポール増量の寄り道(庭園・セントーサ・カトンは湾の音を借りる)
    'sgcheck': 'sin-terminal', 'sgboard': 'sin-terminal', 'sggate': 'sin-terminal', 'sinschool': 'classroom',
    # ニューヨーク
    'nyimmig': 'nyc-terminal', 'nybag': 'nyc-terminal', 'nycust': 'nyc-terminal', 'nytaxi': 'nyc-street',
    'nycafe': 'nyc-street', 'nyshop': 'nyc-street', 'nyhotel': 'nyc-hotel',
    'nyskate': 'nyc-street', 'nybway': 'nyc-street', 'nygospel': 'nyc-street', 'nylib': 'nyc-street', 'nyliberty': 'nyc-street', 'nybridge': 'nyc-street', 'nypark': 'nyc-street', 'nygct': 'nyc-street', 'nyarrinfo': 'nyc-terminal', 'nydepgrp': 'nyc-terminal',   # 2026-12-18 ニューヨーク増量の寄り道
    'nyboard': 'nyc-terminal', 'nyticket': 'nyc-terminal', 'nygate': 'nyc-terminal', 'nycschool': 'classroom',
    # リスボン
    'limmig': 'lis-terminal', 'lbag': 'lis-terminal', 'lmetro': 'metro',
    'lcafe': 'lis-street', 'lshop': 'lis-street', 'lhotel': 'room',
    'ltram': 'lis-street', 'lview': 'lis-street', 'lfado': 'lis-street', 'lhill': 'lis-street', 'lbelem': 'lis-street', 'lriver': 'lis-street', 'larrinfo': 'lis-terminal', 'ltaxfree': 'lis-terminal',   # 2026-12-17 リスボン増量の寄り道
    'lcheck': 'lis-terminal', 'ldepexit': 'lis-terminal', 'lgate': 'lis-terminal', 'lisschool': 'classroom',
    # ロンドン
    'uarr': 'lon-station', 'utube': 'metro', 'uinfo': 'lon-station', 'ubag': 'lon-station',
    'ucafe': 'lon-street', 'ushop': 'lon-street', 'uhotel': 'room',
    'umuseum': 'lon-street', 'uwalk': 'lon-street', 'utower': 'lon-street', 'utaxi': 'lon-street', 'utea': 'lon-street', 'ubus': 'lon-street', 'unight': 'room',   # 2026-12-17 ロンドン増量の寄り道
    'udboard': 'lon-terminal', 'udtick': 'lon-terminal', 'udgate': 'lon-terminal', 'lonschool': 'classroom',
    # バンコク
    'kimm2': 'bkk-terminal', 'kimm1': 'bkk-terminal', 'ktaxi': 'bkk-street',
    'kpier': 'bkk-river', 'kcafe': 'bkk-market', 'khotel': 'room',
    'kdtax': 'bkk-terminal', 'kdcheck': 'bkk-terminal', 'kdgate': 'bkk-terminal', 'bkkschool': 'classroom',
    'kwat': 'bkk-river', 'kmassage': 'room', 'kganesha': 'bkk-market', 'kgrab': 'bkk-street', 'kdep': 'bkk-terminal', 'kpattaya': 'bkk-river',   # 2026-12-20 パタヤ=水の音(川と海)を借りる / 2026-12-19 バンコク増量の寄り道(お寺=川・マッサージ=部屋・ガネーシャ=市場・配車アプリ=街・出発ロビー=空港の音を借りる)
}

# 同じ場所の中で場面ごとに分けたいとき: (場所の id, 背景の名前) → 音
PLACE_BG = {
    ('dride', 'dmetro'): 'metro',         # ドーハの乗り場: タクシーは外、メトロは駅
    ('ataxi', 'ametro'): 'metro',         # アテネの乗り場(2026-12-16: タクシーと地下鉄を1つの場所にした): タクシーは外、地下鉄は駅
    ('mtaxi', 'mtrain'): 'rom-station',   # ローマの乗り場: タクシーは外、空港電車は駅
    ('ktaxi', 'krail'): 'train',          # バンコクの乗り場: タクシーは外、空港電車は駅
    ('dgate', 'dcabin'): 'cabin',          # ドーハのゲートのあと機内へ
    ('dnorth', 'dorch'): 'doh-terminal',   # 北の広場の果樹園(屋内の大きな広場)。ラウンジだけ lounge
    ('eikai', 'schoolK'): 'classroom',     # 英会話カフェの奥の教室
}

# 2026-12-17 空港イベント(apt_data.py): 寄り道の場所には、その場面の背景(bg)と同じ音(空港の中は放送入りの terminal/station)をつける
def _apt_amb():
    try:
        import apt_data as _a
    except ImportError:
        return
    for _c in _a.CODES:
        try:
            _m = _a.city(_c)
        except ImportError:
            continue
        _bg = dict((s['id'], s['bg']) for s in _m.scenes())
        for _p in _m.PLACES:
            if _p['id'] in getattr(_a, 'MERGE', {}):   # 2026-12-20: 出発前の出来事は地図の丸にせず、起きる場所(into)の▶へ。音はその場所の音
                _into = _a.MERGE[_p['id']]['into']
                for _v in _p['v']:
                    _b = _bg.get(_v)
                    if _b in PLACE and (_into, _b) not in PLACE_BG:
                        PLACE_BG[(_into, _b)] = PLACE[_b]
                continue
            _first = None
            for _v in _p['v']:
                _b = _bg.get(_v)
                if _b in PLACE:
                    PLACE_BG[(_p['id'], _b)] = PLACE[_b]
                    _first = _first or PLACE[_b]
            if _first:
                PLACE[_p['id']] = _first
_apt_amb()

# 場面の id の決まり(正規表現 → 音)。場所より先に見る
VID = [
    (r'^doh_immig', 'doh-arrival'),        # 2026-12-22: 到着の最初の場面(入国審査)は、人の密度に合ったざわめきの音(ARRIVAL)。場所の表(PLACE)は今までどおり
    (r'^dream', 'sage'),                   # 夢の場面(229)は賢者の広間と同じ
    (r'^(hnd|nbo)_ev_(ca|meal|f_captain|f1_ribbon)', 'cabin'),   # 機内のできごと
    (r'^(hnd|nbo)_plane', 'cabin'),
    (r'_sch_[fm]\d', 'classroom'),         # 英語スクール
]

# 場所が分からないとき、背景の名前 → 音
BG = {'schoolK': 'classroom', 'campK': 'classroom', 'cabinQ': 'cabin', 'cabinT': 'cabin', 'sage': 'sage', 'tdesk': 'sage', 'rtmap': 'sage'}

# 場面の外(地図の上)で音楽の名前だけが来たとき → 音。旅の休養日の海の画面(trip.js の calmSea)は Snd.go('beach')。
# 場面の中では使わない(ドーハのコルニーシュ・ロヴァニエミのトナカイも snd が beach のため)
KIND = {'beach': 'hnl-sea'}

# ループの長さ(秒)と、前後ののりしろ(秒)。のりしろは MP3 の頭と終わりの余白をよけるため
# チャイムや鐘・電車が入る音は 60 秒で1周(同じできごとが30秒ごとにくり返されて耳につかないように)。ほかは 30 秒
PERIOD = 30.0
LONG = {'cabin', 'metro', 'rom-street', 'zur-street', 'fra-street', 'lon-street', 'syd-harbour', 'lis-street',
        'nyc-street', 'bkk-street', 'bkk-river', 'nbo-market', 'sin-hawker', 'ath-street', 'nbo-outside'}
PAD = 0.3
SR = 22050
BITRATE = '32k'


def period_of(key):
    r = SOUNDS[key][1]
    return 60.0 if (key in LONG or r.startswith('terminal') or r.startswith('station') or r.startswith('arrival')) else PERIOD

# 音の大きさのめあて(1周ぶんの RMS、dBFS)。会話の声(およそ -16〜-20 dBFS)より 14 dB 以上小さく
# 2026-12-22(キング決定): 到着場面の音。人の密度(arr1222_data の dens)とざわめきを合わせる。放送の台本・チャイムは、その空港の音(ann)と同じものを使う。
#   talkers=話し声の人数 / rt=残響の秒(広さ) / steps=足音の人数(1周あたり) / gap=足音の間(秒。大きいほどゆっくり) / wheels=スーツケースの車輪の回数 / crowd_db=話し声の層の大きさ / ann_db=放送の層の大きさ(放送は、ざわめきより +2〜5 dB の決まりに入るように)
#   音の大きさのめあて(LEVEL)も密度に合わせる: まばらな空港は、ふつうの空港の音(-36)より小さく
ARRIVAL = {
    'doh-arrival': dict(ann='doh-terminal', city='doh', dens=1, talkers=4, rt=3.2, steps=3, gap=0.66, wheels=2, crowd_db=-5.0, ann_db=-6.5),
}
LEVEL = {'default': -36.0, 'doh-arrival': -39.0, 'room': -44.0, 'classroom': -43.0, 'sage': -40.0, 'lounge': -40.0, 'cabin': -35.0, 'train': -36.0}
PEAK_MAX = -14.0   # どの瞬間も これより大きくしない(dBFS)


def js_table():
    """art.js に入れる表(JSON にできる形)"""
    return {
        'snd': {k: {'f': k + '.mp3', 'a': PAD, 'b': PAD + period_of(k)} for k in SOUNDS},
        'pl': PLACE,
        'pb': {a + '|' + b: v for (a, b), v in PLACE_BG.items()},
        'vid': [[r, k] for r, k in VID],
        'bg': BG,
        'kind': KIND,
    }


def check():
    used = set(PLACE.values()) | set(PLACE_BG.values()) | set(k for _, k in VID) | set(BG.values()) | set(KIND.values())
    miss = sorted(k for k in used if k not in SOUNDS)
    assert not miss, 'amb236: 表にない音 %r' % miss
    unused = sorted(k for k in SOUNDS if k not in used)
    assert not unused, 'amb236: どこにも使っていない音 %r' % unused
    return True
