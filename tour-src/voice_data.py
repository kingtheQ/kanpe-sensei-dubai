# -*- coding: utf-8 -*-
# タスク127 音声のAzure化: 声の割り当て(話者→Azureの声)を作る。
#
# 正本は docs/voice-assignment.md（PM作成の割り当て表）。このファイルは、その表を「そのまま」読み込んで、
# 場面データの話者（場面の国・話者の役柄・性別）から声を引く。場面ごとに声名を直書きしない（声名はこのコードのどこにも書かない。表とルルの2つだけ例外）。
#
# 決まりごと（TASK.md・キング決定 2026-11-27）:
#   - ルル ＝ en-US-AnaNeural・ピッチ −6%。英会話カフェの先生 ＝ en-GB-ThomasNeural。この2つは本人にしか使わない。
#   - en-GB-MaisieNeural と en-US-AvaNeural は全場面で禁止。
#   - キング(プレイヤー)の台詞は自動で音声化しない（タスク114）。ここには「キング」の声は無い。
#   - 表に行が無い話者（達人賢者・機内/空港の放送など）は声を決めない＝従来の読み上げのまま。勝手に声を足さない。
import os, re, json, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOC = os.path.join(ROOT, 'docs', 'voice-assignment.md')

LULU = {'voice': 'en-US-AnaNeural', 'pitch': '-6%'}     # キング決定 2026-11-27
TEACHER = {'voice': 'en-GB-ThomasNeural', 'pitch': ''}  # 同上。話者ID eikai_teacher
FORBIDDEN = ('en-GB-MaisieNeural', 'en-US-AvaNeural')   # キングがルル候補として却下した声。NPCにも使わない
SAGE = {'voice': 'en-GB-AlfieNeural', 'pitch': ''}       # 達人賢者(タスク134・PM指定。先生とは別の声)。専用扱いにはしない(表の2行が同じ声を使っているため。docs/voice-assignment.md)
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
            out[cur].append({'role': role, 'voice': voice, 'gender': g, 'meta': meta, 'roles': row_roles(role)})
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
    ('PAX', r'旅行者|乗客|お客さん|Traveler|Customer|家族|散歩|地元|学生|ベンチ|乗りあわせ|手紙を書|親子|持ち主|写真をたのむ|カウンターの列のとなりの人'),
    ('HOTEL', r'ホテル|フロント|Loungeの受付|ラウンジの受付'),
    ('STATION', r'駅|地下鉄|Metro|改札|トラム|車掌|鉄道|切符'),
    ('TAXI', r'タクシー|運転手|ライドシェア|バス|トロリー|客引き|Karwa|舟の人|乗り場の係'),
    ('INFO', r'案内|インフォメーション'),
    ('GUIDE', r'ガイド|サンタ|トナカイ|村の|村で働く|郵便'),
    ('CAFE', r'カフェ|Java House|Artcaffe|バリスタ|デリ|ジェラテリア|タベルナ|レストラン|パン屋|シェイブアイス|お茶|屋台|Ahkio'),
    ('SHOP', r'みやげ|店の人|店員|ギフトショップ|免税|レイスタンド|Safaricom|Ooredoo|香辛料|布の店|マーケット|店主|Shopkeeper'),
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
    'PAX': [],   # お客さん・旅行者は表に行が無い。その国の声の全体から、性別に合うものを順にあてる
}
# 性別の決め方(絵と声の食い違いを減らすため、場面データの話者属性から): 髪が long → 女 / cap → 男 / それ以外は声の高さ(pitch)が1.05以上なら女
# 表の行が1つしか無い役では、表の性別が優先される（表が正本）。複数の行から選ぶときと、その国の声の全体から選ぶときだけ、この性別を使う。


def load_sp_info():
    """build.py の SP 定義から hair / pitch を拾う（話者の絵の属性）"""
    src = open(os.path.join(HERE, 'build.py'), encoding='utf-8').read()
    sp = {}
    for m in re.finditer(r"SP\.([A-Za-z0-9_]+)=\{([^\n]*?)pitch:([0-9.]+)", src):
        sp.setdefault(m.group(1), {})['pitch'] = float(m.group(3))
    for m in re.finditer(r"SP\.([A-Za-z0-9_]+)=\{[^\n]*?hair:'(\w+)'", src):
        sp.setdefault(m.group(1), {})['hair'] = m.group(2)
    return sp


def guess_gender(spid, info):
    i = info.get(spid, {})
    if i.get('hair') == 'long': return 'f'
    if i.get('hair') == 'cap': return 'm'
    return 'f' if (i.get('pitch') or 1.0) >= 1.05 else 'm'


def scene_country(vid):
    m = re.match(r'^(nbo|doh|rvn|ath|rom|zur|fra|lon|lis|nyc|hnl|syd|sin|bkk|hnd)_', vid)
    if m: return m.group(1)
    if re.match(r'^(ticket|win)_', vid): return 'hnd'
    return None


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
        if not sp: return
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


NO_AZURE = ('merchant',)   # 商人(タスク124): 声はPM未決定
SPECIAL_NBO = (('singer', 'nbo_song'), ('bartender', 'nbo_bar1'))   # 場面の話者としては出ないが、声を出す人（ナイロビのホテル）


def build_map(D, table=None, sp_info=None):
    """話者 → 声 の対応表を作る。返す: (map, report)
       map:    {'国:話者ID': 声名, 'lulu': 声名, 'eikai_teacher': 声名}（声が決まった話者だけ）
       report: [ {key, sp, country, who, role, gender, voice, how, vids} ... ] 全話者（声なしも含む）"""
    table = table or parse_table()
    sp_info = sp_info or load_sp_info()
    spk = speakers_of(D)
    for extra, vid in SPECIAL_NBO:
        if extra in sp_info and ('nbo', extra) not in spk:
            spk[('nbo', extra)] = {'who': collections.Counter({extra: 1}), 'vids': [vid]}
    out, rep = {}, []
    rr_n, pax_n = collections.Counter(), collections.Counter()
    for (country, sp), r in spk.items():
        who = ' / '.join(k for k in r['who'] if k)
        row = {'key': ('%s:%s' % (country, sp)) if country else sp, 'sp': sp, 'country': country, 'who': who, 'vids': r['vids'],
               'voice': None, 'how': '', 'role': '', 'gender': '', 'sprite': ''}
        if sp == 'lulu':
            row.update(key='lulu', voice=LULU['voice'], how='ルル専用（キング決定。ピッチ%s）' % LULU['pitch']); out['lulu'] = LULU['voice']; rep.append(row); continue
        if sp == 'eikai_teacher':
            row.update(key='eikai_teacher', voice=TEACHER['voice'], how='英会話カフェの先生専用（キング決定。加工なし）'); out['eikai_teacher'] = TEACHER['voice']; rep.append(row); continue
        if sp == 'sage':
            row.update(key='sage', voice=SAGE['voice'], how='達人賢者（タスク134・PM指定の第一候補。加工なし）'); out['sage'] = SAGE['voice']; rep.append(row); continue
        if sp in NO_AZURE:   # 商人(タスク124)は全世界共通の固定キャラ。国ごとに声が変わらないよう、PMが1つの声を決めるまでは従来の読み上げ(ピッチ固定)のまま
            row['how'] = '全世界共通の固定キャラ。割り当て表に行が無い（PMが声を1つ決めるまで従来の読み上げのまま。タスク124）'; rep.append(row); continue
        if not country or not table.get(country):
            row['how'] = '割り当て表に行が無い（従来の読み上げのまま）'; rep.append(row); continue
        rows = table[country]
        role = classify(r['who'].most_common(1)[0][0] if r['who'] else '', sp)
        g = guess_gender(sp, sp_info)
        row['role'], row['gender'], row['sprite'] = role, g, g
        pick = None
        for rr in CHAIN.get(role, []):
            cand = [x for x in rows if rr in x['roles']]
            if not cand: continue
            use = [x for x in cand if x['gender'] == g] or cand
            k = rr_n[(country, rr, g)]; rr_n[(country, rr, g)] += 1
            pick = use[k % len(use)]
            row['how'] = '表の役「%s」%s' % (pick['role'], '' if rr == role else '（%s→%sに寄せた）' % (role, rr))
            break
        if pick is None:   # お客さん・旅行者など: その国の声の全体から、性別に合うものを順にあてる
            pool = [x for x in rows if x['gender'] == g] or rows
            k = pax_n[(country, g)]; pax_n[(country, g)] += 1
            pick = pool[k % len(pool)]
            row['how'] = 'その国の声から（%s）' % ('お客さん・旅行者など表に行が無い役' if role == 'PAX' else '表に近い役が無い')
        row['voice'] = pick['voice']
        out[row['key']] = pick['voice']
        rep.append(row)
    # 同じ場面で2人が同じ声にならないように、あとから出る人を同じ国の別の声へ（できる範囲で）
    rowby = dict((r['key'], r) for r in rep)
    for d in D:
        c = scene_country(d['id'])
        sps = []
        for s_ in [d.get('sp')] + [p['cx']['sp'] for p in d.get('pairs', []) if isinstance(p, dict) and isinstance(p.get('cx'), dict) and p['cx'].get('sp')]:
            k = ('%s:%s' % (c, s_)) if c else s_
            if s_ and k in out and k not in sps: sps.append(k)
        used = []
        for k in sps:
            v = out[k]
            if v in used and not rowby[k].get('moved'):
                g = rowby[k]['gender']
                alts = [x['voice'] for x in table[c] if x['voice'] not in used and x['gender'] == g] or [x['voice'] for x in table[c] if x['voice'] not in used]
                if alts:
                    out[k] = alts[0]; rowby[k]['voice'] = alts[0]; rowby[k]['how'] += '／同じ場面で声がかぶるので別の声へ'; rowby[k]['moved'] = True
                    v = out[k]
            used.append(v)
    return out, rep


def check(table, out):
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
    return bad


def azv_payload(D):
    """ページに差しこむ JSON（声名の対応表）。声名はここだけ。"""
    out, rep = build_map(D)
    bad = check(parse_table(), out)
    if bad: raise SystemExit('声の割り当てが決まりに合いません:\n  ' + '\n  '.join(bad))
    return {'sp': out, 'pitch': {'lulu': LULU['pitch']}}, rep


def report_md(rep):
    """対応した話者の一覧（Markdown）"""
    names = dict((c, n) for n, c in COUNTRY)
    n_ok = sum(1 for r in rep if r['voice'])
    mism = [r for r in rep if r['voice'] and r['sprite'] and r['voice'] and _vgender(r) not in ('', r['sprite'])]
    lines = ['# タスク127 話者→声の対応表（自動生成）', '',
             '正本は `docs/voice-assignment.md`。このファイルは `python3 tour-src/build.py` が作り直す（手で直さない）。', '',
             '- 声が決まった話者: **%d人**（全 %d人）。割り当て表に行が無い話者は従来の読み上げのままです。' % (n_ok, len(rep)),
             '- 「絵の性別（推定）」は、場面データの話者の絵（髪型・声の高さ）から推定した値。表の声の性別と違う人は ⚠ を付けた（表が正本なので声は表のとおり。絵を直すか表を直すかはPM判断）。',
             '']
    cc = collections.OrderedDict()
    for r in rep: cc.setdefault(r['country'] or '', []).append(r)
    for c, rs in cc.items():
        lines.append('## %s' % ('%s（%s）' % (names.get(c, c), c) if c else '国なし（賢者・合宿・ルル・先生）'))
        lines.append('')
        lines.append('| 話者ID | 場面での役 | 声 | 絵の性別（推定） | 決め方 |')
        lines.append('|---|---|---|---|---|')
        for r in rs:
            vg = _vgender(r)
            flag = ' ⚠' if (r['voice'] and r['sprite'] and vg and vg != r['sprite']) else ''
            lines.append('| %s | %s | %s | %s%s | %s |' % (r['sp'], (r['who'] or '-').replace('|', '/'), r['voice'] or '（なし・従来の読み上げ）',
                                                          {'f': '女', 'm': '男', '': '-'}[r['sprite'] or ''], flag, r['how']))
        lines.append('')
    return '\n'.join(lines)


_TABLE_G = None
def _vgender(r):
    """声の性別（表の性別）。表に無い声（ルル・先生）は ''"""
    global _TABLE_G
    if _TABLE_G is None:
        _TABLE_G = dict((x['voice'], x['gender']) for rows in parse_table().values() for x in rows)
    return _TABLE_G.get(r['voice'], '')


if __name__ == '__main__':
    import sys
    sys.path.insert(0, HERE)
    sys.dont_write_bytecode = True
    import data
    out, rep = build_map(data.D)
    print(len(out), 'voices assigned;', sum(1 for r in rep if not r['voice']), 'without')
    print('\n'.join(check(parse_table(), out)) or 'check OK')
