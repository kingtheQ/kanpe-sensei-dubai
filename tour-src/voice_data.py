# -*- coding: utf-8 -*-
# 声の割り当て(話者→Azureの声)。タスク127で作り、タスク135で「割り当てルールv2」にした。
#
# 正本は docs/voice-assignment.md（PM作成の割り当て表＝国ごとの声のプール）。このファイルは、その表を「そのまま」読み込んで、
# 場面データの話者（国・役柄・絵の性別・登場順）から声を引く。場面ごとに声名を直書きしない（声名はこのコードのどこにも書かない。表とルルの2つだけ例外）。
#
# 決まりごと（キング決定 2026-11-27 / 2026-12-03）:
#   - ルル ＝ en-US-AnaNeural・ピッチ −6%。英会話カフェの先生 ＝ en-GB-ThomasNeural。この2つは本人にしか使わない。賢者 ＝ en-GB-AlfieNeural。
#   - en-GB-MaisieNeural と en-US-AvaNeural は全場面で禁止。
#   - キング(プレイヤー)の台詞は自動で音声化しない（タスク114）。ここには「キング」の声は無い。
#   - 表に行が無い話者（商人など）は声を決めない＝従来の読み上げのまま。勝手に声を足さない。
# 割り当てルールv2（タスク135）:
#   原則1 性別は絵が正本: 話者の性別は speaker_gender.py の登録(絵ごとの性別)。声の性別を必ず合わせる。役の行が1つしか無くても、表の行の性別は優先しない
#         (同じ国の同じ性別の声のプールから選ぶ)。髪型・pitch からの推測はしない(絵に手がかりが無い話者だけ登録表に「推測」と明記して残る)。
#   原則2 プロ役は標準の声・通常の速さ: CA・放送・入国審査・検疫・保安検査・空港係員・ホテル・案内・駅員は、標準ロケール(STD_LOCALES)の明瞭な声＋rate 1.0。
#         「現地風・ゆっくり」(その国のロケール・NPC標準の rate .95)は、地元の人の役(旅行者・地元の人・店主・店員・運転手・ガイド)だけ。CREW の寄せ先でも同じ。
#   原則3 声の重なり禁止: 同じ場面の中と、前後の場面(play_order.py の登場順)で、異なる話者に同じ声を続けて割り当てない。重なるときは、同じ国・同じ性別の別の声へずらす
#         (プロ役は標準の声の中でずらす。国のプールに空きが無いときだけ、ほかの国の同じ性別の声へ)。
#   原則4 友達は1人1声で固定: fr_<国コード>(友達13人)は、出身国のロケール(表の代替ロケールを含む)と絵の性別に合う声を1つ固定し、全場面・チャットで同じ声。
#         困りごとの相手 fr_n_<国コード> も同じ原則(性別一致・プロ役は原則2)。
import os, re, json, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOC = os.path.join(ROOT, 'docs', 'voice-assignment.md')

# ==== ルルの声の決定値(タスク171: ここ1か所。ページへは azv_payload の 'dec' で入り、azvoice.js の AZV.dec だけが読む) ====
#  voice/pitch: キング決定 2026-11-27 ／ rate: 2026-12-07(本編の .95 の台詞を 1.15。タスク154)
#  base: 本編の台詞の基準の速さ(NPC標準 .95)。ページでは AZV.luStd。ルルを読む経路はこの速さで呼び(タスク170)、AZV.rate が rate(1.15)に置きかえる
#  fmt/gain: Azure の出力形式と再生ゲイン(タスク153。hi=48kHz/192kbps・1.25)。ルル以外の Azure の声にも同じ値が効く
LULU = {'voice': 'en-US-AnaNeural', 'pitch': '-6%', 'rate': 1.15, 'base': 0.95}
AZ_OUT = {'fmt': 'hi', 'gain': 1.25}
TEACHER = {'voice': 'en-GB-ThomasNeural', 'pitch': ''}  # 同上。話者ID eikai_teacher
# タスク206(2026-12-13 キング実機: カールの声が機械音だった=表に行が無く端末の読み上げに落ちていた)。カールおじさん(話者ID carl)＝年配男性の声。
# 先生(Thomas)・賢者(Alfie)とは別の声。性別は男(表の男声)・標準 Neural。ピッチを少し下げて年配らしく。話者IDは carl.js の say(...,'carl')。表(docs/voice-assignment.md)の場面の話者ではないので、azv_payload で足す。
CARL = {'voice': 'en-US-ChristopherNeural', 'pitch': '-8%'}
FORBIDDEN = ('en-GB-MaisieNeural', 'en-US-AvaNeural')   # キングがルル候補として却下した声。NPCにも使わない
# 放送の声(2026-12-26 キング実機「アナウンスの声が見本と同じ声で違和感がある。声を変える」)。話者ID pa_ann=館内放送(女性)・pa_cap=機長(男性)。ページへは azv_payload の 'pa' で入る。
# 表(docs/voice-assignment.md)にある声の中から、①お手本(端末の読み上げ)・ルル・先生(選べる30人も)・賢者・カールと違い ②放送が出るナイロビ・ドーハ・羽田の場面に話し手として出ない 声を選んだ。
# 新しい声は足していない(有料の生成・枠の切り替えもなし)。速さは、反響があっても聞き取れるよう少しゆっくり。恒常テスト test_letterchat1226.py が①②を見る
PA_VOICE = {'ann': {'v': 'en-US-NancyNeural', 'r': .92}, 'cap': {'v': 'en-AU-DarrenNeural', 'r': .92}}
SAGE = {'voice': 'en-GB-AlfieNeural', 'pitch': ''}       # 達人賢者(タスク134・PM指定。先生とは別の声)。専用扱いにはしない(表の2行が同じ声を使っているため。docs/voice-assignment.md)
# サンタクロース(話者ID r_santa。2026-12-15 キング実機指摘)＝「おじさんの声で、優しくゆっくりまったり(早口にしない)」。年配の男声・標準 Neural(表の男声)・
# ピッチを下げて速さ .78。表(docs/voice-assignment.md)の『サンタ事務所の係員』(Alfie・若め)をサンタ本人には使わない。ページには 'rvn:r_santa'(場面の話者の表と同じ鍵)で入る。
# 声の聞こえ方は実機で確認(試聴は未確認)。ほかの話者(カール・賢者・先生・ルル)とは別の声。
SANTA = {'voice': 'en-US-GuyNeural', 'pitch': '-12%', 'rate': 0.78}
RESERVED = (LULU['voice'], TEACHER['voice'])            # 本人以外に使わない声
VOICE_RE = re.compile(r'^en-[A-Z]{2}-[A-Za-z]+Neural$')  # F0無料枠で使える標準Neural声だけ（HD・MAI系は使わない）

# 表の見出し（国名）→ 場面IDの接頭辞
COUNTRY = [('ケニア', 'nbo'), ('カタール', 'doh'), ('フィンランド', 'rvn'), ('ギリシャ', 'ath'), ('イタリア', 'rom'),
           ('スイス', 'zur'), ('ドイツ', 'fra'), ('イギリス', 'lon'), ('ポルトガル', 'lis'),
           ('アメリカ（ニューヨーク）', 'nyc'), ('アメリカ（ホノルル）', 'hnl'), ('オーストラリア', 'syd'),
           ('シンガポール', 'sin'), ('タイ', 'bkk'), ('日本', 'hnd')]
# 場面ID → 国。窓口（世界一周の航空券売り場）は羽田の中なので日本。賢者の広間・合宿は国なし。
SCENE_COUNTRY = [(r'^(nbo|doh|rvn|ath|rom|zur|fra|lon|lis|nyc|hnl|syd|sin|bkk|hnd)_', None), (r'^(ticket|win)_', 'hnd')]


def parse_table(path=DOC):
    """docs/voice-assignment.md の表を読む。返す: {国コード: [ {role, voice, gender, age, roles:set} ... ]}"""
    txt = open(path, encoding='utf-8').read()
    out = collections.OrderedDict()
    cur = None
    for ln in txt.splitlines():
        m = re.match(r'^###\s+(.+?)\s*(?:—|$)', ln)
        if m:
            head = m.group(1).strip()
            cur = None
            for name, code in COUNTRY:
                if head.startswith(name):
                    cur = code
                    break
            if cur: out.setdefault(cur, [])
            continue
        if cur and ln.startswith('|'):
            cells = [c.strip() for c in ln.strip().strip('|').split('|')]
            if len(cells) < 3 or cells[0] in ('役柄', '') or set(cells[0]) <= set('-: '): continue
            role, voice, meta = cells[0], cells[1], cells[2]
            if not VOICE_RE.match(voice): continue
            g = 'f' if meta.startswith('女') else 'm' if meta.startswith('男') else '?'
            out[cur].append({'role': role, 'voice': voice, 'gender': g, 'meta': meta, 'roles': row_roles(role), 'locale': voice[:5]})
    return out


def row_roles(text):
    """表の「役柄」の文 → 役の種類の集まり"""
    r = set()
    t = re.sub(r'（[^）]*）', lambda m: m.group(0), text)
    if re.search(r'入国審査|審査官', t): r.add('IMMIG')
    if re.search(r'検疫', t): r.add('QUAR')
    if re.search(r'TSA|保安', t): r.add('SECURITY')
    if re.search(r'ホテル', t): r.add('HOTEL')
    if re.search(r'カフェ|デリ|ジェラテリア|タベルナ|パン屋|屋台', t): r.add('CAFE')
    if re.search(r'スーク|店員', t) and not re.search(r'カフェ店員|デリの店員|ジェラテリアの店員|タベルナの店員|パン屋', t): r.add('SHOP')
    if re.search(r'屋台・店員', t): r.add('SHOP')
    if re.search(r'タクシー|運転手|バス|トロリー|トゥクトゥク', t): r.add('TAXI')
    if re.search(r'駅|地下鉄', t): r.add('STATION')
    if re.search(r'インフォメーション|案内', t): r.add('INFO')
    if re.search(r'ガイド|サンタ|事務所', t): r.add('GUIDE')
    if re.search(r'空港係員|農業申告|／係員|・係員|^係員', t): r.add('AIRPORT')
    if re.search(r'CA（|機内', t): r.add('CREW')
    return r


# 話者の役柄(場面データの who ラベル・話者ID) → 役の種類。上から順に最初に当たったもの。
# 当たる役が表に無い国では、CHAIN の順に近い役へ寄せる（表にある声だけを使う）。
ROLE_RULES = [
    ('CREW', r'客室乗務員|Announcement|Captain|^CA\b'),
    ('QUAR', r'検疫'),
    ('SECURITY', r'保安検査|TSA'),
    ('IMMIG', r'入国|出国|審査|税関|Customs|SmartGate|CBP'),
    ('PAX', r'旅行者|乗客|お客さん|Traveler|Customer|家族|散歩|地元|学生|ベンチ|乗りあわせ|手紙を書|親子|持ち主|写真をたのむ|カウンターの列のとなりの人|通りすがり|Local|Commuter|Friendly|crowd'),
    ('HOTEL', r'ホテル|フロント|Loungeの受付|ラウンジの受付'),
    ('STATION', r'駅|地下鉄|Metro|改札|トラム|車掌|鉄道|切符|Station staff|Ticket checker'),
    ('TAXI', r'タクシー|運転手|ライドシェア|バス|トロリー|客引き|Karwa|舟の人|乗り場の係|Tuk-tuk|Man with a car'),
    ('INFO', r'案内|インフォメーション'),
    ('GUIDE', r'ガイド|サンタ|トナカイ|村の|村で働く|郵便'),
    ('CAFE', r'カフェ|Java House|Artcaffe|バリスタ|デリ|ジェラテリア|タベルナ|レストラン|パン屋|シェイブアイス|お茶|屋台|Ahkio|Baker'),
    ('SHOP', r'みやげ|店の人|店員|ギフトショップ|免税|レイスタンド|Safaricom|Ooredoo|香辛料|布の店|マーケット|店主|Shopkeeper|^受付の係'),
    ('AIRPORT', r'空港|チェックイン|搭乗|ゲート|手荷物|荷物|窓口|係員|係官|スタッフ|Qatar Airways|Turkish|農業|検査|職員'),
]
# 表に無い役のときの寄せ先（先に当たったものを使う）
CHAIN = {
    'IMMIG': ['IMMIG', 'AIRPORT', 'INFO'],
    'QUAR': ['QUAR', 'IMMIG', 'AIRPORT'],
    'SECURITY': ['SECURITY', 'AIRPORT', 'IMMIG'],
    'HOTEL': ['HOTEL', 'AIRPORT', 'INFO'],
    'CAFE': ['CAFE', 'SHOP', 'AIRPORT'],
    'SHOP': ['SHOP', 'CAFE', 'AIRPORT'],
    'TAXI': ['TAXI', 'STATION', 'GUIDE', 'AIRPORT'],
    'STATION': ['STATION', 'TAXI', 'INFO', 'AIRPORT'],
    'INFO': ['INFO', 'STATION', 'AIRPORT'],
    'GUIDE': ['GUIDE', 'TAXI', 'AIRPORT'],
    'CREW': ['CREW', 'AIRPORT', 'INFO'],
    'AIRPORT': ['AIRPORT', 'INFO', 'STATION', 'IMMIG'],
    'PAX': [],   # お客さん・旅行者は表に行が無い。その国の声の全体から、絵の性別に合うものをあてる
}
# 原則2: プロ役(標準の声・通常の速さ)。これ以外(旅行者・地元の人・店主・店員・運転手・ガイド)は「地元の人の役」＝その国のロケール・ゆっくり(.95)
PRO = ('CREW', 'IMMIG', 'QUAR', 'SECURITY', 'AIRPORT', 'HOTEL', 'INFO', 'STATION')
STD_LOCALES = ('en-US', 'en-GB', 'en-AU', 'en-CA')   # 標準寄りで明瞭なロケール。en-IN/KE/TZ/SG/PH/HK/ZA(地域色が強い)と en-IE/NZ は地元の人の役だけ
PRO_RATE = 1.0     # プロ役の速さ(通常)。地元の人の役は say() の NPC 標準(.95)のまま
NPC_RATE = .95
# プロ役の声が、その国の表の標準ロケールだけでは足りないとき(または国の表に標準ロケールが無いとき)に探す順(標準ロケールの中で)
STD_PREF = {'nbo': ('en-GB', 'en-AU', 'en-US', 'en-CA'), 'doh': ('en-GB', 'en-US', 'en-AU', 'en-CA'), 'rvn': ('en-GB', 'en-US', 'en-AU', 'en-CA'),
            'ath': ('en-GB', 'en-US', 'en-AU', 'en-CA'), 'rom': ('en-GB', 'en-US', 'en-AU', 'en-CA'), 'zur': ('en-GB', 'en-US', 'en-AU', 'en-CA'),
            'fra': ('en-GB', 'en-US', 'en-AU', 'en-CA'), 'lon': ('en-GB', 'en-US', 'en-AU', 'en-CA'), 'lis': ('en-GB', 'en-US', 'en-AU', 'en-CA'),
            'nyc': ('en-US', 'en-CA', 'en-GB', 'en-AU'), 'hnl': ('en-US', 'en-CA', 'en-GB', 'en-AU'), 'syd': ('en-AU', 'en-GB', 'en-US', 'en-CA'),
            'sin': ('en-GB', 'en-AU', 'en-US', 'en-CA'), 'bkk': ('en-US', 'en-GB', 'en-AU', 'en-CA'), 'hnd': ('en-US', 'en-CA', 'en-GB', 'en-AU')}
LOCAL_FAMILY = {'nbo': ('en-KE', 'en-TZ', 'en-GB', 'en-ZA'), 'doh': ('en-IN', 'en-GB', 'en-ZA'), 'rvn': ('en-IE', 'en-GB', 'en-NZ'), 'ath': ('en-GB', 'en-IE', 'en-NZ'),
                'rom': ('en-GB', 'en-IE', 'en-NZ'), 'zur': ('en-GB', 'en-IE', 'en-NZ'), 'fra': ('en-ZA', 'en-IE', 'en-GB'), 'lon': ('en-GB', 'en-IE', 'en-NZ'),
                'lis': ('en-GB', 'en-NZ', 'en-IE'), 'nyc': ('en-US', 'en-CA'), 'hnl': ('en-US', 'en-CA'), 'syd': ('en-AU', 'en-NZ', 'en-GB'),
                'sin': ('en-SG', 'en-PH', 'en-HK', 'en-IN'), 'bkk': ('en-SG', 'en-PH', 'en-HK', 'en-IN'), 'hnd': ('en-US', 'en-CA')}
EXTRA_VOICE_GENDER = {LULU['voice']: 'f', TEACHER['voice']: 'm'}   # 表に行が無い専用の声(Ana=女 / Thomas=男)。Alfie は表(男)にある


def scene_country(vid):
    m = re.match(r'^(nbo|doh|rvn|ath|rom|zur|fra|lon|lis|nyc|hnl|syd|sin|bkk|hnd)_', vid)
    if m: return m.group(1)
    if re.match(r'^(ticket|win)_', vid): return 'hnd'
    return None


import teacher_data   # タスク208
FIXED_SP = ('lulu', 'eikai_teacher', 'sage')   # 声が固定の話者。どの国の場面に出ても話者IDだけがキー


def spkey(country, sp):
    """話者キー: 国のある場面の話者は '国:話者ID'、国の無い話者(賢者・友達 fr_ ・困りごとの相手 fr_n_ )と、声が固定の話者(ルル・先生・賢者)は話者IDだけ"""
    return sp if sp in FIXED_SP else (('%s:%s' % (country, sp)) if country else sp)


def classify(who, spid):
    s = '%s %s' % (who or '', spid or '')
    for role, rx in ROLE_RULES:
        if re.search(rx, who or ''):
            return role
    for role, rx in ROLE_RULES:
        if re.search(rx, s):
            return role
    return 'AIRPORT'


def speakers_of(D):
    """場面データ D から、(国, 話者ID) → {who(ラベルの集まり), vids} を集める（場面の sp と、番ごとの cx.sp）。
       同じ話者IDが別の国の場面にも出るとき（例: 搭乗ゲートの係員）は、国ごとに別の声を決める。"""
    rows = collections.OrderedDict()
    def note(sp, who, vid):
        if not sp or sp.startswith('tch_'): return   # タスク208: 先生30人は声が固定(teacher_data)。割り当ての対象外
        key = (scene_country(vid), sp)
        r = rows.setdefault(key, {'who': collections.Counter(), 'vids': []})
        r['who'][who or ''] += 1
        if vid not in r['vids']: r['vids'].append(vid)
    for d in D:
        note(d.get('sp'), d.get('who', ''), d['id'])
        for p in d.get('pairs', []):
            if isinstance(p, dict) and isinstance(p.get('cx'), dict) and p['cx'].get('sp'):
                note(p['cx']['sp'], p['cx'].get('who', ''), d['id'])
    return rows


def scene_speakers(D):
    """場面ID → [話者キー ...](その場面で声を出す話者。場面の sp と番ごとの cx.sp)"""
    out = {}
    for d in D:
        c = scene_country(d['id']); ks = []
        for s_ in [d.get('sp')] + [p['cx']['sp'] for p in d.get('pairs', []) if isinstance(p, dict) and isinstance(p.get('cx'), dict) and p['cx'].get('sp')]:
            if s_ and not s_.startswith('tch_') and spkey(c, s_) not in ks: ks.append(spkey(c, s_))
        out[d['id']] = ks
    return out


NO_AZURE = ('merchant',)   # 商人(タスク124): 声はPM未決定
SPECIAL_NBO = (('singer', 'nbo_song'), ('bartender', 'nbo_bar1'))   # 場面の話者としては出ないが、声を出す人（ナイロビのホテル）


def _std(rows):
    return [x for x in rows if x['locale'] in STD_LOCALES]


def _dedupe(seq):
    seen, out = set(), []
    for v in seq:
        if v not in seen: seen.add(v); out.append(v)
    return out


def pools(table):
    """全国の表から、性別ごと・標準かどうかの声の一覧(表の順)。専用(Ana/Thomas)と禁止の声は入れない"""
    allv = collections.OrderedDict()
    for rows in table.values():
        for x in rows:
            if x['voice'] in FORBIDDEN or x['voice'] in RESERVED: continue
            allv.setdefault(x['voice'], x)
    return allv


# タスク242: あとから足した友達(ナイロビの歌手)は、ほかの話者の声が玉突きで動かないよう「友達だけの声」にしない(ケニアの女性の声。ほかの話者は今までの声のまま。隣り合う場面の重なりは避ける)
FR_SHARED = ('fr_nbo',)
FR_TABLE = {'hon': 'hnl'}   # 友達・困りごとの国コード(fr_data) → 表の国コード(ホノルルだけ違う)


def friend_voices(table, taken=()):
    """原則4: 友達13人の声を固定する。出身国(表の国)の同じ性別の声から、友達どうしで重ならないように1人1声。返す: {'fr_<code>': 声}"""
    import fr_data
    out, used = {}, set(taken)
    allv = pools(table)
    for f in fr_data.FRIENDS:
        key = 'fr_' + f['code']
        g = _gender(key)
        if g is None: continue
        trows_ = table.get(FR_TABLE.get(f['code'], f['code']), [])
        cands = [x['voice'] for x in trows_ if x['gender'] == g and x['voice'] in allv]
        loc = [x['locale'] for x in trows_]
        cands += [v for v, x in allv.items() if x['gender'] == g and x['locale'] in loc]   # 同じロケールの声(ほかの国の行にあるもの)
        cands = _dedupe(cands)
        free = [v for v in cands if v not in used]
        pick = (free or sorted(cands, key=lambda v: sum(1 for u in out.values() if u == v)))[0]
        out[key] = pick; used.add(pick)
    return out


# 絵の性別と声の性別が食い違う既知の話者を据え置くときだけ、ここに '国:話者ID': 声の性別 を書く(声の選び方だけ、書いた性別のままになる。絵の性別は speaker_gender.py が正本。PMが声の性別を決めるまでの据え置き)。
# いま据え置き中の話者はいない(空)。タスク150の 'hnl:h_bagst': 'm' はPM決定(150の質問1)で、タスク152の 'bkk:b_guide': 'm' はPM決定(絵に合わせて女性の声へ。タスク156)で外した(声は絵＝女性に追従する)
VOICE_HOLD = {}
# 絵の性別に合わせて声を差し替えたとき、ほかの話者の声が玉突きで動かないようにするための指定。
# 1周目は従来の性別(ここに書いた性別)で全員の声を決め、そのあと2周目でこの話者だけ絵の性別に合う声へ選び直す(ほかの話者の声は1周目のまま)。
# タスク150の質問1のPM決定で 'hnl:h_bagst'(絵＝女性)を男声(Brandon)から女声へ。1周目を男のままにしないと、ホノルル3人とバンコク7人の声が玉突きで変わる
# タスク156: 'bkk:b_guide'(絵＝女性)も同じく、男声(Jason)から女声へ。1周目を男のままにしないと、ほかの話者の声が玉突きで動く
# 2026-12-15のキング指摘(2026-12-15 キング指摘「ロヴァニエミの航空会社スタッフは女性の絵なのに声がおじさん」): 全234人の絵を見直し、絵と性別が合わなかった10人を絵に合わせた。
#   ロヴァニエミ6人(ck1・ck2・Wi-Fi・バス待ち・ホテルのフロント。ck1とck2は取り違え)とロンドン4人(推測で男にしていたが絵は女性)。ほかの話者の声は動かさない。
PASS1_OLD = ('hnl:h_bagst', 'bkk:b_guide')
VOICE_PASS1 = {'hnl:h_bagst': 'm', 'bkk:b_guide': 'm',
               'rvn:r_ck1': 'f', 'rvn:r_ck2': 'm', 'rvn:r_wifi': 'm', 'rvn:r_stop': 'f', 'rvn:r_hfront': 'f',
               'lon:l_front': 'm', 'lon:l_info': 'm', 'lon:l_cafe': 'm', 'lon:l_ck': 'm'}
# 2026-12-16 ローマ・チューリッヒのボリューム増量で足した話者(各19人)。最後に声を決める(LATE)ので、前からいる話者(ほかの都市も)の声は玉突きで動かない。隣り合う場面の重なりは今までどおり避ける
VOL_LATE = frozenset(['rom:m_trat', 'rom:m_neighbor', 'rom:m_bill', 'rom:m_barista', 'rom:m_bar2', 'rom:m_gelato2', 'rom:m_guide', 'rom:m_bfast', 'rom:m_checkout', 'rom:m_metro', 'rom:m_forum', 'rom:m_walk', 'rom:m_coin', 'rom:m_coin2', 'rom:m_mouth', 'rom:m_under', 'rom:m_keyhole', 'rom:m_market', 'rom:m_terrace', 'zur:z_watch', 'zur:z_choc', 'zur:z_fondue', 'zur:z_fneigh', 'zur:z_fbill', 'zur:z_zone', 'zur:z_lost', 'zur:z_bfast', 'zur:z_checkout', 'zur:z_linden', 'zur:z_gross', 'zur:z_frau', 'zur:z_alley', 'zur:z_boat', 'zur:z_lake', 'zur:z_lindt', 'zur:z_choc2', 'zur:z_cheese', 'zur:z_quiet', 'fra:f_baker2', 'fra:f_machine', 'fra:f_lost', 'fra:f_fruit', 'fra:f_wurst', 'fra:f_cheese', 'fra:f_tavern', 'fra:f_gruene', 'fra:f_bench', 'fra:f_tbill', 'fra:f_bfast', 'fra:f_checkout', 'fra:f_square', 'fra:f_stand', 'fra:f_bridge', 'fra:f_goethe', 'fra:f_museum', 'fra:f_tower', 'fra:f_deck', 'fra:f_night'])
# 2026-12-17 フランクフルト増量の話者(20人)。VOL_LATE の中でもいちばん最後に決める(その時点でもう決まっている雑談の知らない人 st_* の声も動かさない)
VOL_LAST = frozenset(['fra:f_baker2', 'fra:f_machine', 'fra:f_lost', 'fra:f_fruit', 'fra:f_wurst', 'fra:f_cheese', 'fra:f_tavern', 'fra:f_gruene', 'fra:f_bench', 'fra:f_tbill', 'fra:f_bfast', 'fra:f_checkout', 'fra:f_square', 'fra:f_stand', 'fra:f_bridge', 'fra:f_goethe', 'fra:f_museum', 'fra:f_tower', 'fra:f_deck', 'fra:f_night'])
# 2026-12-17 ロンドン増量の話者(19人)。フランクフルトと同じく VOL_LATE と VOL_LAST に足す(前からいる話者・雑談の人の声は動かさない)
VOL_LATE = VOL_LATE | frozenset(['lon:l_platform', 'lon:l_rain', 'lon:l_chippy', 'lon:l_pub', 'lon:l_kebab', 'lon:l_mdesk', 'lon:l_mlost', 'lon:l_tea', 'lon:l_bus', 'lon:l_cheese', 'lon:l_lead', 'lon:l_yeoman', 'lon:l_tbridge', 'lon:l_bigben', 'lon:l_park', 'lon:l_cab', 'lon:l_bfast', 'lon:l_out', 'lon:l_night'])
VOL_LAST = VOL_LAST | frozenset(['lon:l_platform', 'lon:l_rain', 'lon:l_chippy', 'lon:l_pub', 'lon:l_kebab', 'lon:l_mdesk', 'lon:l_mlost', 'lon:l_tea', 'lon:l_bus', 'lon:l_cheese', 'lon:l_lead', 'lon:l_yeoman', 'lon:l_tbridge', 'lon:l_bigben', 'lon:l_park', 'lon:l_cab', 'lon:l_bfast', 'lon:l_out', 'lon:l_night'])
# 2026-12-17 リスボン増量の話者(20人)。ロンドンと同じく VOL_LATE と VOL_LAST に足す(前からいる話者・雑談の人の声は動かさない)
VOL_LATE = VOL_LATE | frozenset(['lis:l_card', 'lis:l_nata', 'lis:l_sardine', 'lis:l_market', 'lis:l_tins', 'lis:l_brk', 'lis:l_cko', 'lis:l_tram', 'lis:l_rider', 'lis:l_luzia', 'lis:l_castle', 'lis:l_fmuseum', 'lis:l_fado', 'lis:l_belem', 'lis:l_tower', 'lis:l_bridge', 'lis:l_ferry', 'lis:l_hill', 'lis:l_askme', 'lis:l_taxfree'])
VOL_LAST = VOL_LAST | frozenset(['lis:l_card', 'lis:l_nata', 'lis:l_sardine', 'lis:l_market', 'lis:l_tins', 'lis:l_brk', 'lis:l_cko', 'lis:l_tram', 'lis:l_rider', 'lis:l_luzia', 'lis:l_castle', 'lis:l_fmuseum', 'lis:l_fado', 'lis:l_belem', 'lis:l_tower', 'lis:l_bridge', 'lis:l_ferry', 'lis:l_hill', 'lis:l_askme', 'lis:l_taxfree'])
# 2026-12-18 ニューヨーク増量の話者(19人)。ロンドン・リスボンと同じく VOL_LATE と VOL_LAST に足す(前からいる話者・雑談の人の声は動かさない)
VOL_LATE = VOL_LATE | frozenset(['nyc:n_cab', 'nyc:n_bagel', 'nyc:n_pizza', 'nyc:n_bell', 'nyc:n_brk', 'nyc:n_out', 'nyc:n_usher', 'nyc:n_box', 'nyc:n_church', 'nyc:n_lib', 'nyc:n_pooh', 'nyc:n_ferry', 'nyc:n_ranger', 'nyc:n_bridge', 'nyc:n_night', 'nyc:n_park', 'nyc:n_gct', 'nyc:n_welcome', 'nyc:n_gateag'])
VOL_LAST = VOL_LAST | frozenset(['nyc:n_cab', 'nyc:n_bagel', 'nyc:n_pizza', 'nyc:n_bell', 'nyc:n_brk', 'nyc:n_out', 'nyc:n_usher', 'nyc:n_box', 'nyc:n_church', 'nyc:n_lib', 'nyc:n_pooh', 'nyc:n_ferry', 'nyc:n_ranger', 'nyc:n_bridge', 'nyc:n_night', 'nyc:n_park', 'nyc:n_gct', 'nyc:n_welcome', 'nyc:n_gateag'])
# 2026-12-18 スケート場のスタッフ n_skate(寄り道ミニゲーム skate.js の話し相手。1人)。声は前の話者を動かさないよう、いちばん最後に決める
VOL_LATE = VOL_LATE | frozenset(['nyc:n_skate'])
VOL_LAST = VOL_LAST | frozenset(['nyc:n_skate'])
# 2026-12-18 ホノルル増量の話者(18人)。ロンドン・リスボン・ニューヨークと同じく VOL_LATE と VOL_LAST に足す(前からいる話者・雑談の人の声は動かさない)
VOL_LATE = VOL_LATE | frozenset(['hnl:h_mala', 'hnl:h_poke', 'hnl:h_mart', 'hnl:h_cashier', 'hnl:h_valet', 'hnl:h_out', 'hnl:h_rent', 'hnl:h_guard', 'hnl:h_snork', 'hnl:h_uncle', 'hnl:h_walker', 'hnl:h_duke', 'hnl:h_dinner', 'hnl:h_hula', 'hnl:h_ranger', 'hnl:h_reef', 'hnl:h_pearl', 'hnl:h_return'])
VOL_LAST = VOL_LAST | frozenset(['hnl:h_mala', 'hnl:h_poke', 'hnl:h_mart', 'hnl:h_cashier', 'hnl:h_valet', 'hnl:h_out', 'hnl:h_rent', 'hnl:h_guard', 'hnl:h_snork', 'hnl:h_uncle', 'hnl:h_walker', 'hnl:h_duke', 'hnl:h_dinner', 'hnl:h_hula', 'hnl:h_ranger', 'hnl:h_reef', 'hnl:h_pearl', 'hnl:h_return'])
VOL_LATE = VOL_LATE | frozenset(['syd:s_coffee', 'syd:s_pie', 'syd:s_hat', 'syd:s_post', 'syd:s_bfast', 'syd:s_cko', 'syd:s_lounge', 'syd:s_wharf', 'syd:s_guide', 'syd:s_photo', 'syd:s_deck', 'syd:s_stroll', 'syd:s_walker', 'syd:s_market', 'syd:s_astro', 'syd:s_lifeguard', 'syd:s_coast', 'syd:s_chips', 'syd:s_trs'])   # 2026-12-18 シドニー増量の話し相手19人(声はいちばん最後に決める＝ほかの都市の声を玉突きで変えない)
VOL_LAST = VOL_LAST | frozenset(['syd:s_coffee', 'syd:s_pie', 'syd:s_hat', 'syd:s_post', 'syd:s_bfast', 'syd:s_cko', 'syd:s_lounge', 'syd:s_wharf', 'syd:s_guide', 'syd:s_photo', 'syd:s_deck', 'syd:s_stroll', 'syd:s_walker', 'syd:s_market', 'syd:s_astro', 'syd:s_lifeguard', 'syd:s_coast', 'syd:s_chips', 'syd:s_trs'])
# 2026-12-18 シドニー増量で分かったこと: VOL_LAST の中は登場順に決めるので、必須の流れに入った新しい話者(差替)が、前の都市の寄り道の話者(例 fra:f_museum)より先に決まり、その声を玉突きで動かしていた。
# これからの増量の話者は VOL_BATCHES に1組ずつ足す。VOL_LAST のほかの話者をすべて決めたあとに、組の順で決める(前からいる話者の声は1人も動かない)
VOL_BATCHES = [frozenset(['syd:s_coffee', 'syd:s_pie', 'syd:s_hat', 'syd:s_post', 'syd:s_bfast', 'syd:s_cko', 'syd:s_lounge', 'syd:s_wharf', 'syd:s_guide', 'syd:s_photo', 'syd:s_deck', 'syd:s_stroll', 'syd:s_walker', 'syd:s_market', 'syd:s_astro', 'syd:s_lifeguard', 'syd:s_coast', 'syd:s_chips', 'syd:s_trs'])]
VOL_LATE = VOL_LATE | frozenset(['sin:sg_laksa', 'sin:sg_kopi', 'sin:sg_table', 'sin:sg_poser', 'sin:sg_night', 'sin:sg_rooms', 'sin:sg_porter', 'sin:sg_cko', 'sin:sg_counter', 'sin:sg_gguide', 'sin:sg_dome', 'sin:sg_show', 'sin:sg_cable', 'sin:sg_rider', 'sin:sg_tram', 'sin:sg_commuter', 'sin:sg_katong', 'sin:sg_bfly', 'sin:sg_jewel'])   # 2026-12-19 シンガポール増量の話し相手19人(声はいちばん最後に決める＝ほかの都市の声を玉突きで変えない)
VOL_LAST = VOL_LAST | frozenset(['sin:sg_laksa', 'sin:sg_kopi', 'sin:sg_table', 'sin:sg_poser', 'sin:sg_night', 'sin:sg_rooms', 'sin:sg_porter', 'sin:sg_cko', 'sin:sg_counter', 'sin:sg_gguide', 'sin:sg_dome', 'sin:sg_show', 'sin:sg_cable', 'sin:sg_rider', 'sin:sg_tram', 'sin:sg_commuter', 'sin:sg_katong', 'sin:sg_bfly', 'sin:sg_jewel'])
VOL_BATCHES = VOL_BATCHES + [frozenset(['sin:sg_laksa', 'sin:sg_kopi', 'sin:sg_table', 'sin:sg_poser', 'sin:sg_night', 'sin:sg_rooms', 'sin:sg_porter', 'sin:sg_cko', 'sin:sg_counter', 'sin:sg_gguide', 'sin:sg_dome', 'sin:sg_show', 'sin:sg_cable', 'sin:sg_rider', 'sin:sg_tram', 'sin:sg_commuter', 'sin:sg_katong', 'sin:sg_bfly', 'sin:sg_jewel'])]   # 2026-12-19: シドニーの組のあとに決める
VOL_LATE = VOL_LATE | frozenset(['bkk:b_arun', 'bkk:b_tomyum', 'bkk:b_curry', 'bkk:b_boat', 'bkk:b_pool', 'bkk:b_cko', 'bkk:b_pho', 'bkk:b_palace', 'bkk:b_marble', 'bkk:b_chom', 'bkk:b_riverside', 'bkk:b_mfoot', 'bkk:b_mthai', 'bkk:b_gticket', 'bkk:b_gchange', 'bkk:b_gtemple', 'bkk:b_grab', 'bkk:b_ocean', 'bkk:b_yaksha'])   # 2026-12-19 バンコク増量の話し相手19人(声はいちばん最後に決める＝ほかの都市の声を玉突きで変えない)
VOL_LAST = VOL_LAST | frozenset(['bkk:b_arun', 'bkk:b_tomyum', 'bkk:b_curry', 'bkk:b_boat', 'bkk:b_pool', 'bkk:b_cko', 'bkk:b_pho', 'bkk:b_palace', 'bkk:b_marble', 'bkk:b_chom', 'bkk:b_riverside', 'bkk:b_mfoot', 'bkk:b_mthai', 'bkk:b_gticket', 'bkk:b_gchange', 'bkk:b_gtemple', 'bkk:b_grab', 'bkk:b_ocean', 'bkk:b_yaksha'])
VOL_BATCHES = VOL_BATCHES + [frozenset(['bkk:b_arun', 'bkk:b_tomyum', 'bkk:b_curry', 'bkk:b_boat', 'bkk:b_pool', 'bkk:b_cko', 'bkk:b_pho', 'bkk:b_palace', 'bkk:b_marble', 'bkk:b_chom', 'bkk:b_riverside', 'bkk:b_mfoot', 'bkk:b_mthai', 'bkk:b_gticket', 'bkk:b_gchange', 'bkk:b_gtemple', 'bkk:b_grab', 'bkk:b_ocean', 'bkk:b_yaksha'])]   # 2026-12-19: シンガポールの組のあとに決める
VOL_LATE = VOL_LATE | frozenset(['bkk:b_pxchg', 'bkk:b_ptiger', 'bkk:b_pmahout', 'bkk:b_pcafe', 'bkk:b_plarn', 'bkk:b_ptruth', 'bkk:b_psunset'])   # 2026-12-20 パタヤの寄り道の話し相手7人(声はいちばん最後に決める＝ほかの話者の声を玉突きで変えない)
VOL_LAST = VOL_LAST | frozenset(['bkk:b_pxchg', 'bkk:b_ptiger', 'bkk:b_pmahout', 'bkk:b_pcafe', 'bkk:b_plarn', 'bkk:b_ptruth', 'bkk:b_psunset'])
VOL_BATCHES = VOL_BATCHES + [frozenset(['bkk:b_pxchg', 'bkk:b_ptiger', 'bkk:b_pmahout', 'bkk:b_pcafe', 'bkk:b_plarn', 'bkk:b_ptruth', 'bkk:b_psunset'])]   # 2026-12-20: バンコク増量の組のあとに決める
VOL_LATE = VOL_LATE | frozenset(['bkk:b_pbus'])   # 2026-12-20 追加修正: 空港のパタヤ行きバスの係(パタヤの7人の声を動かさないよう、別の組でいちばん最後に)
VOL_LAST = VOL_LAST | frozenset(['bkk:b_pbus'])
VOL_BATCHES = VOL_BATCHES + [frozenset(['bkk:b_pbus'])]
_GEN_CACHE = {}
def _gender(key):
    import speaker_gender as SG
    r = SG.gender_of(key)
    return r[0] if r else None


# 2026-12-20 キング「(バンコクの空港の)タクシーと空港電車は外して」: 地図の乗り場はパタヤ行きのバスだけになり、
# bkk_taxi1・bkk_rail1 は旅の並び(chain)から外れた(データと話者は残す)。声は並びから決めるので、そのままだと
# バンコクの話者11人の声が玉突きで変わる。声を決めるときだけ、外す前と同じ位置(bkk_arr_bus のすぐ後ろ)に戻して、
# だれの声も変えない。
VOICE_KEEP_AFTER = {'bkk_arr_bus': ['bkk_taxi1', 'bkk_rail1']}


def _keep_voice_order(chain, isolated):
    placed = set(v for v, _ in chain)
    out = []
    for vid, g in chain:
        out.append((vid, g))
        for x in VOICE_KEEP_AFTER.get(vid, []):
            if x not in placed and x in isolated:
                out.append((x, g)); placed.add(x)
    return out, [v for v in isolated if v not in placed]



def build_map(D, table=None, sp_info=None, order=None):
    """話者 → 声 の対応表を作る(v2)。返す: (map, report)
       map:    {'国:話者ID': 声名, 'lulu': 声名, 'eikai_teacher': 声名, 'sage': 声名, 'fr_<国>': 声名 ...}（声が決まった話者だけ）
       report: [ {key, sp, country, who, role, gender, basis, voice, rate, pro, how, vids} ... ] 全話者（声なしも含む）
       order:  (chain, isolated)＝play_order.build の結果。None なら tour-src/play_order.json(build.py が書く)を読む"""
    import speaker_gender as SG
    table = table or parse_table()
    chain, isolated = order if order else load_order()
    chain, isolated = _keep_voice_order(chain, isolated)
    spk = speakers_of(D)
    sp_info = sp_info or load_sp_info()
    for extra, vid in SPECIAL_NBO:
        if extra in sp_info and ('nbo', extra) not in spk:
            spk[('nbo', extra)] = {'who': collections.Counter({extra: 1}), 'vids': [vid]}
    scn = scene_speakers(D)
    # ---- 話者の一覧(行)を、登場順に並べる ----
    rows = collections.OrderedDict()
    for (country, sp), r in spk.items():
        key = spkey(country, sp)
        if key in rows:   # ルル・先生は国ごとに行が分かれているので、1つにまとめる
            rows[key]['vids'] += [v for v in r['vids'] if v not in rows[key]['vids']]; continue
        rows[key] = {'key': key, 'sp': sp, 'country': None if sp in FIXED_SP else country, 'who': ' / '.join(k for k in r['who'] if k), 'vids': list(r['vids']), 'voice': None, 'rate': None, 'pro': False,
                     'how': '', 'role': '', 'gender': '', 'basis': '', 'memo': '', 'sprite': ''}
    first = {}
    for i, (vid, _g) in enumerate(chain):
        for k in scn.get(vid, []): first.setdefault(k, i)
    for vid in isolated:
        for k in scn.get(vid, []): first.setdefault(k, 10 ** 6)
    order_keys = sorted(rows, key=lambda k: (first.get(k, 10 ** 7), list(rows).index(k)))
    out = {}
    # ---- 固定の話者(ルル・先生・賢者) ----
    fixed = {'lulu': (LULU['voice'], 'ルル専用（キング決定。ピッチ%s）' % LULU['pitch']),
             'eikai_teacher': (TEACHER['voice'], '英会話カフェの先生専用（キング決定。加工なし）'),
             'sage': (SAGE['voice'], '達人賢者（タスク134・PM指定の第一候補。加工なし）')}
    for k, (v, how) in fixed.items():
        if k in rows:
            g = SG.gender_of(k)
            rows[k].update(voice=v, how=how, gender=g[0], basis=g[1], memo=g[2], sprite=g[0]); out[k] = v
    # ---- 友達(原則4): 1人1声で固定 ----
    fv = friend_voices(table)
    for k, v in fv.items():
        if k in rows:
            g = SG.gender_of(k)
            rows[k].update(voice=v, gender=g[0], basis=g[1], memo=g[2], sprite=g[0], role='FRIEND', rate=NPC_RATE,
                           how='友達は1人1声で固定（出身国=%s・絵の性別に合う声。全場面・チャットで同じ声）' % k[3:]); out[k] = v
    # ---- ほかの話者: 隣り合う話者の声は避ける(原則3) ----
    nb, grp = collections.defaultdict(set), collections.defaultdict(set)
    for vid, ks in scn.items():
        for a in ks:
            for b in ks:
                if a != b: nb[a].add(b)
    seq = [v for v, _ in chain]
    for i in range(len(seq) - 1):
        for a in scn.get(seq[i], []):
            for b in scn.get(seq[i + 1], []):
                if a != b: nb[a].add(b); nb[b].add(a)
    gl = collections.defaultdict(set)
    for vid, g in chain:
        for k in scn.get(vid, []): gl[g].add(k)
    for g, ks in gl.items():
        for a in ks:
            for b in ks:
                if a != b: grp[a].add(b)
    allv = pools(table)
    used_n, used_g = collections.Counter(), collections.Counter()
    # 2周目は、タスク156までの2人(PASS1_OLD)を先に、2026-12-15のキング指摘で足した話者をあとに。足した話者の1周目は従来どおりの性別なので、先の2人の声は今までと同じになる(玉突きを起こさない)
    finals = [k for k in order_keys if k in VOICE_PASS1 and k in PASS1_OLD] + [k for k in order_keys if k in VOICE_PASS1 and k not in PASS1_OLD]
    LATE = set(k for k in order_keys if rows[k]['sp'].startswith('st_') or k in VOL_LATE)   # 雑談の知らない人(タスク雑談)・ボリューム増量であとから足した話者(VOL_LATE): 最後に決める。前からいる話者の声を玉突きで動かさない
    def _assign(key, final):
        r = rows[key]; sp, country = r['sp'], r['country']
        if final and key not in out: return
        if (r['voice'] and not final) or sp in NO_AZURE:
            if sp in NO_AZURE: r['how'] = '全世界共通の固定キャラ。割り当て表に行が無い（PMが声を1つ決めるまで従来の読み上げのまま。タスク124）'
            return
        # 絵の性別(登録表)
        host = country
        if sp.startswith('fr_n_'): host = FR_TABLE.get(sp[5:], sp[5:])   # 困りごとの相手: その国(host)の表の声
        if not host or not table.get(host):
            r['how'] = '割り当て表に行が無い（従来の読み上げのまま）'; return
        g = SG.gender_of(key)
        if g is None:
            r['how'] = '性別の登録が無い（従来の読み上げのまま。speaker_gender.py に登録する）'; return
        r.update(gender=g[0], basis=g[1], memo=g[2], sprite=g[0])
        gv = VOICE_HOLD.get(key, g[0])   # 声の選び方に使う性別(通常は絵の性別と同じ)
        if key in VOICE_PASS1 and not final: gv = VOICE_PASS1[key]   # 1周目だけ従来の性別
        if final: old = out[key]; used_n[(host, old)] -= 1; used_g[old] -= 1   # 2周目: 1周目で付けた声を外して選び直す
        role = classify(r['who'].split(' / ')[0] if r['who'] else '', sp)
        r['role'] = role; pro = role in PRO; r['pro'] = pro
        trows = table[host]
        # 候補: 表の役に合う行 → その国のほかの行 → (プロ役) 標準ロケールの声 / (地元の役) 同じ性別の全国の声
        by_role, seen_r = [], set()
        for rr in CHAIN.get(role, []):
            c_ = [x for x in trows if rr in x['roles'] and x['gender'] == gv and (not pro or x['locale'] in STD_LOCALES)]
            if c_: by_role.append((rr, c_)); 
        rest = [x for x in trows if x['gender'] == gv and (not pro or x['locale'] in STD_LOCALES)]
        pref = STD_PREF.get(host, STD_LOCALES)
        ext = [x for x in allv.values() if x['gender'] == gv and (not pro or x['locale'] in STD_LOCALES) and x['voice'] != SAGE['voice']]   # 賢者の声(Alfie)は、表の行にある場合のほかは使わない
        fam = pref if pro else LOCAL_FAMILY.get(host, ())
        ext.sort(key=lambda x: fam.index(x['locale']) if x['locale'] in fam else 99)
        fam_rank = lambda v, fam=fam: fam.index(allv[v]['locale']) if allv[v]['locale'] in fam else 99
        tiers = [(('表の役「%s」' % c_[0]['role']) if i == 0 else '表の役「%s」(%s→%sに寄せた)' % (c_[0]['role'], role, rr), [x['voice'] for x in c_]) for i, (rr, c_) in enumerate(by_role)]
        tiers.append(('その国の声から' + ('(標準ロケール)' if pro else ''), [x['voice'] for x in rest]))
        tiers.append(('標準ロケールの声から(その国の表の標準の声では足りない・無い)' if pro else '近いロケールの声から(その国の表の声では足りない)', [x['voice'] for x in ext]))
        hard = set(out[k] for k in nb[key] if k in out)
        soft = set(out[k] for k in grp[key] if k in out) | set(v for k_, v in fv.items() if k_ not in FR_SHARED)   # 同じ区画の話者と、友達の声(友達だけの声にしておく。FR_SHARED の友達は除く)
        pick = None; how = ''
        for soft_on in (True, False):
            for lab, vs in tiers:
                free = [v for v in _dedupe(vs) if v not in hard and (not soft_on or v not in soft)]
                if free:
                    if lab.startswith(('その国', '表の役')): pick = min(free, key=lambda v: used_n[(host, v)])
                    else: pick = min(free, key=lambda v: (fam_rank(v), used_g[v]))   # 近いロケール優先・同じ声が集中しないように、使われた回数の少ない順
                    how = lab; break
            if pick: break
        if pick is None:   # 最後の砦: 隣と重なっても声は付ける(check が報告する)
            pick = (tiers[-1][1] or tiers[0][1])[0]; how = '空きなし（重なり）'
        tier_vs = _dedupe([v for lab, vs in tiers if lab == how for v in vs])
        ideal = min(tier_vs, key=lambda v: used_n[(host, v)]) if tier_vs else pick
        if ideal != pick and how != '空きなし（重なり）': how += '／隣の話者と声が重ならないよう別の声へ'
        if final: how += '／【声を絵の性別(%s)に差し替え(PM決定。h_bagst=タスク150の質問1・b_guide=タスク156・ロヴァニエミ5人とロンドン4人=2026-12-15のキング指摘)】従来は%s。ほかの話者の声は動かさない' % ('女性' if g[0] == 'f' else '男性', old)
        r['voice'] = pick; r['how'] = how + ('／【据え置き(タスク150)】絵は%s・声は%sのまま。PMの判断待ち' % ('女性' if g[0] == 'f' else '男性', '男' if gv == 'm' else '女') if key in VOICE_HOLD else '')
        r['rate'] = PRO_RATE if pro else NPC_RATE
        out[key] = pick; used_n[(host, pick)] += 1; used_g[pick] += 1

    for key, final in [(k, False) for k in order_keys if k not in LATE] + [(k, True) for k in finals]:
        _assign(key, final)
    # ---- 2026-12-15のキング指摘: 絵が年配の話者は、年齢感が「落ち着いた」の声へ(ほかの話者の声は動かさない) ----
    def _elder(keys):
        for key in keys:
            r = rows[key]
            if key not in out or SG.age_of(key) != 'old' or key in FIXED_SP: continue
            host = r['country']; g = SG.gender_of(key)[0]
            if not host or host not in table: continue
            cur = out[key]
            calm = [v for v, x in allv.items() if x['gender'] == g and '落ち着いた' in x['meta'] and v != CARL['voice'] and v != SAGE['voice']]
            if cur in calm: continue
            hard = set(out[k] for k in nb[key] if k in out)
            soft = set(out[k] for k in grp[key] if k in out) | set(v for k_, v in fv.items() if k_ not in FR_SHARED)
            fam = STD_PREF.get(host, STD_LOCALES) if r['pro'] else LOCAL_FAMILY.get(host, ())
            rank = lambda v: fam.index(allv[v]['locale']) if allv[v]['locale'] in fam else 99
            pick = None
            for soft_on in (True, False):
                free = [v for v in calm if v not in hard and (not soft_on or v not in soft)]
                if free: pick = min(free, key=lambda v: (rank(v), used_g[v])); break
            if pick is None: continue   # 空きなし: 重ねない(従来の声のまま)
            used_n[(host, cur)] -= 1; used_g[cur] -= 1
            out[key] = pick; used_n[(host, pick)] += 1; used_g[pick] += 1
            r['voice'] = pick
            r['how'] += '／【年配の絵に合わせ、声の年齢感を「落ち着いた」へ(2026-12-15のキング指摘)】従来は%s' % cur
    _elder(order_keys)
    for key in order_keys:   # 雑談の知らない人は、ほかの話者がすべて決まったあとに
        if key in LATE and key not in VOL_LAST: _assign(key, False)
    _elder([k for k in order_keys if k in LATE and k not in VOL_LAST])   # 2026-12-17: 後から決める(LATE)話者にも年配の絵がいる(ローマの泉のおばあさん)。LATE の声が決まったあとで「落ち着いた」へ(ほかの話者の声は動かさない)
    _later = frozenset().union(*VOL_BATCHES)
    for key in order_keys:   # 2026-12-17: そのあとに足した増量の話者(VOL_LAST)は、雑談の知らない人・年配の声の調整よりもあと(前からいる人の声を動かさない)
        if key in VOL_LAST and key not in _later: _assign(key, False)
    for batch in VOL_BATCHES:   # 2026-12-18: 新しい増量の組は、それより前の増量の話者がすべて決まったあとに(組の中は登場順)
        for key in order_keys:
            if key in batch: _assign(key, False)
    return out, list(rows.values())


def adjacency_conflicts(out, D, order):
    """原則3の検査: 同じ場面と前後の場面で、異なる話者が同じ声になっている箇所。返す: [(場面A, 話者A, 場面B, 話者B, 声)]"""
    chain, isolated = order
    scn = scene_speakers(D)
    bad = []
    def cmp(va, vb):
        for a in scn.get(va, []):
            for b in scn.get(vb, []):
                if a != b and a in out and b in out and out[a] == out[b] and out[a] not in RESERVED:
                    bad.append((va, a, vb, b, out[a]))
    for v in scn: cmp(v, v)
    seq = [v for v, _ in chain]
    for i in range(len(seq) - 1): cmp(seq[i], seq[i + 1])
    return sorted(set(bad))


def voice_gender_map(table):
    g = dict((x['voice'], x['gender']) for rows in table.values() for x in rows)
    g.update(EXTRA_VOICE_GENDER)
    return g


def check(table, out, D=None, order=None):
    """決まりごとの検査。問題があれば文字列のリストで返す（空なら全部OK）"""
    bad = []
    for c, rows in table.items():
        for x in rows:
            if x['voice'] in FORBIDDEN: bad.append('禁止の声が表にある: %s %s' % (c, x['voice']))
            if x['voice'] in RESERVED: bad.append('専用の声が表にある: %s %s' % (c, x['voice']))
            if not VOICE_RE.match(x['voice']): bad.append('声名の形が違う: %s' % x['voice'])
    for k, v in out.items():
        if v in FORBIDDEN: bad.append('禁止の声が使われた: %s=%s' % (k, v))
        if v in RESERVED and k not in ('lulu', 'eikai_teacher'): bad.append('専用の声が他人に使われた: %s=%s' % (k, v))
        if not VOICE_RE.match(v): bad.append('声名の形が違う: %s=%s' % (k, v))
    import speaker_gender as SG
    vg = voice_gender_map(table)
    for k, v in out.items():
        g = SG.gender_of(k)
        if g is None: bad.append('性別の登録が無い話者に声が付いた: %s' % k)
        elif vg.get(v) != VOICE_HOLD.get(k, g[0]): bad.append('声の性別が絵の性別と違う: %s 絵=%s 声=%s(%s)' % (k, g[0], v, vg.get(v)))
    if D is not None and order is not None:
        for va, a, vb, b, v in adjacency_conflicts(out, D, order):
            bad.append('隣の場面で声が重なる: %s(%s) と %s(%s) が %s' % (va, a, vb, b, v))
    return bad


# ---- 場面の登場順(build.py が play_order.json に書く) ----
ORDER_JSON = os.path.join(HERE, 'play_order.json')
def save_order(order):
    chain, isolated = order
    json.dump({'chain': [list(x) for x in chain], 'isolated': list(isolated)}, open(ORDER_JSON, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
def load_order():
    if not os.path.exists(ORDER_JSON): raise SystemExit('tour-src/play_order.json がありません。先に python3 tour-src/build.py を実行してください(場面の登場順を書き出します)')
    j = json.load(open(ORDER_JSON, encoding='utf-8'))
    return [tuple(x) for x in j['chain']], j['isolated']


def load_sp_info():
    """build.py の SP 定義から hair / pitch を拾う（コード描画の絵の属性。性別の判定には使わない。報告用）"""
    src = open(os.path.join(HERE, 'build.py'), encoding='utf-8').read()
    sp = {}
    for m in re.finditer(r"SP\.([A-Za-z0-9_]+)=\{([^\n]*?)pitch:([0-9.]+)", src):
        sp.setdefault(m.group(1), {})['pitch'] = float(m.group(3))
    for m in re.finditer(r"SP\.([A-Za-z0-9_]+)=\{[^\n]*?hair:'(\w+)'", src):
        sp.setdefault(m.group(1), {})['hair'] = m.group(2)
    return sp


def azv_payload(D, order=None):
    """ページに差しこむ JSON（声名の対応表）。声名はここだけ。rate=プロ役だけ通常の速さ(1.0)で読む話者。"""
    order = order or load_order()
    out, rep = build_map(D, order=order)
    bad = check(parse_table(), out, D, order)
    if bad: raise SystemExit('声の割り当てが決まりに合いません:\n  ' + '\n  '.join(bad))
    rate = dict((r['key'], r['rate']) for r in rep if r['voice'] and r['pro'])
    rate['lulu'] = LULU['rate']   # タスク154: ルルの .95 の台詞を 1.15 に(check.js の聞き比べ「Ana 速め 1.15」と同じ SSML rate +15%)
    dec = {'lulu': {'v': LULU['voice'], 'p': LULU['pitch'], 'r': LULU['rate'], 'base': LULU['base']}, 'fmt': AZ_OUT['fmt'], 'gain': AZ_OUT['gain']}   # タスク171: 決定値の1か所
    assert out.get('lulu') == LULU['voice'], 'ルルの声が決定値と違う'
    # タスク206: カールおじさんの声(話者ID carl)。場面の話者ではないので上の検査(check)の外で足し、ここで決まりを確かめる
    vg = voice_gender_map(parse_table())
    assert VOICE_RE.match(CARL['voice']) and CARL['voice'] not in FORBIDDEN and CARL['voice'] not in RESERVED, 'カールの声が決まりに合わない'
    assert CARL['voice'] != SAGE['voice'], 'カールの声が賢者と同じ'
    assert vg.get(CARL['voice']) == 'm', 'カールの声は男声の表にある声'
    out['carl'] = CARL['voice']; out_pitch = {'lulu': LULU['pitch'], 'carl': CARL['pitch']}
    # サンタ(2026-12-15): 専用の声・ピッチ・速さ。男声の表にある声であることを確かめる
    assert VOICE_RE.match(SANTA['voice']) and SANTA['voice'] not in FORBIDDEN and SANTA['voice'] not in RESERVED, 'サンタの声が決まりに合わない'
    assert SANTA['voice'] not in (CARL['voice'], SAGE['voice']), 'サンタの声がカール・賢者と同じ'
    assert SANTA['rate'] <= .8, 'サンタは早口にしない(.8 以下)'
    out['rvn:r_santa'] = SANTA['voice']; out_pitch['rvn:r_santa'] = SANTA['pitch']; rate['rvn:r_santa'] = SANTA['rate']   # 国つきの鍵(場面の話者の表と同じ形)。azvoice.js の voiceOf は国つきの鍵でもピッチを引く
    for r in rep:
        if r['key'] == 'rvn:r_santa':
            r.update(voice=SANTA['voice'], rate=SANTA['rate'], how='サンタ専用(2026-12-15 キング指摘: おじさんの声・低め・ゆっくり。ピッチ%s・速さ%s)' % (SANTA['pitch'], SANTA['rate']))
    # 2026-12-20(キング): ルル呼び出しの出来事の「知らない人」(enc1220_data.py)。話者ID enc_<国>_<性別>。国の英語の声(表にある声・性別一致)、
    # Azure に国の英語の声がない韓国・日本・中国(台湾)は、その国の多言語の声(英語として読む。azvoice.js の ml)
    import enc1220_data
    ml = {}
    for _sp, (_v, _ml) in sorted(enc1220_data.voices().items()):
        _g = _sp.rsplit('_', 1)[1]
        if _ml:
            assert re.match(r'^(ko-KR|ja-JP|zh-CN)-[A-Za-z]+MultilingualNeural$', _v), ('知らない人の多言語の声', _sp, _v)
            ml[_sp] = 1
        else:
            assert VOICE_RE.match(_v) and _v not in FORBIDDEN and _v not in RESERVED, ('知らない人の声が決まりに合わない', _sp, _v)
            assert vg.get(_v) == _g, ('知らない人の声の性別が表と違う', _sp, _v, vg.get(_v))
        assert _v not in (CARL['voice'], SAGE['voice'], SANTA['voice']), ('知らない人の声がカール・賢者・サンタと同じ', _sp)
        out[_sp] = _v
    # タスク208: 先生30人(声は BRIEF-208 のとおり teacher_data の1か所)。先生の一覧(tch)を渡す(先生チェンジで選んだ先生の声を、カールの重ね聞きと宣言で使う)
    tsp, trate, tch = teacher_data.azv_entries()
    bad = teacher_data.check()
    if bad: raise SystemExit('先生の声・台詞が決まりに合いません:\n  ' + '\n  '.join(bad))
    # 先生30人は sp/rate の表(285人の割り当て・性別と絵の照合)には入れず、tch(先生ID→声・速さ)だけに置く。azvoice.js の voiceOf が tch_ の話者をここから引く
    return {'sp': out, 'pitch': out_pitch, 'rate': rate, 'dec': dec, 'tch': tch, 'ml': ml, 'pa': dict((k, dict(v)) for k, v in PA_VOICE.items())}, rep


def report_md(rep):
    """対応した話者の一覧（Markdown）"""
    import speaker_gender as SG
    names = dict((c, n) for n, c in COUNTRY)
    n_ok = sum(1 for r in rep if r['voice'])
    guess = [r for r in rep if r['voice'] and r['basis'] in SG.GUESS]
    lines = ['# 話者→声の対応表（自動生成。割り当てルールv2・タスク135）', '',
             '正本は `docs/voice-assignment.md`（声のプール）と `tour-src/speaker_gender.py`（絵の性別の登録）。このファイルは `python3 tour-src/build.py` が作り直す（手で直さない）。', '',
             '- 声が決まった話者: **%d人**（全 %d人）。表に行が無い話者（商人）は従来の読み上げのままです。' % (n_ok, len(rep)),
             '- 性別は絵の登録（根拠の記号: n=ファイル名・表示名 / v=絵を見て判断 / g=絵を見て判断(曖昧=推測) / h=コード描画の髪型 / w=表示名 / p=絵に手がかりが無く pitch から推測）。声の性別は全員これに一致。',
             '- プロ役（CA・入国審査・検疫・保安検査・空港係員・ホテル・案内・駅員）は標準ロケール(en-US/GB/AU/CA)の声＋通常の速さ(rate 1.0)。地元の人の役はその国のロケール・ゆっくり(.95)。',
             '- 推測で性別を決めた話者（根拠 g / p）: **%d人**' % len(guess), '']
    cc = collections.OrderedDict()
    for r in rep: cc.setdefault(r['country'] or '', []).append(r)
    for c, rs in cc.items():
        lines.append('## %s' % ('%s（%s）' % (names.get(c, c), c) if c else '国なし（賢者・合宿・ルル・先生・友達 fr_・困りごとの相手 fr_n_）'))
        lines.append('')
        lines.append('| 話者ID | 場面での役 | 声 | 速さ | 絵の性別（根拠） | 決め方 |')
        lines.append('|---|---|---|---|---|---|')
        for r in rs:
            sx = {'f': '女', 'm': '男', '': '-'}[r['gender'] or '']
            lines.append('| %s | %s | %s | %s | %s%s | %s |' % (r['sp'], (r['who'] or '-').replace('|', '/'), r['voice'] or '（なし・従来の読み上げ）',
                                                          ('%.2f' % r['rate']) if r['rate'] else '-', sx, ('(%s)' % r['basis']) if r['basis'] else '', r['how']))
        lines.append('')
    return '\n'.join(lines)


if __name__ == '__main__':
    import sys
    sys.path.insert(0, HERE)
    sys.dont_write_bytecode = True
    import data
    order = load_order()
    out, rep = build_map(data.D, order=order)
    print(len(out), 'voices assigned;', sum(1 for r in rep if not r['voice']), 'without')
    print('\n'.join(check(parse_table(), out, data.D, order)) or 'check OK')
