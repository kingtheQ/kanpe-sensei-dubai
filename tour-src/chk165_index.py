# -*- coding: utf-8 -*-
"""タスク165: チェックモードの「全都市・全場面インデックス」のデータを、ページごとに機械的に作る。

各ページ(build.py が組み立てた main の JS 文字列)から、そのページの
  - 場所の一覧(var PLACES_X=[...])  - 場面の台詞(var TOURDLG={...})  - モードの並びと名前(MODES={...})
を読み取り、チェックモードの check.js が「今の都市の全場面」を並べるための JSON を返す。
手書きの場面リストは持たない。場面が増えたら(台詞・場所・出来事の追加)、ビルドのたびに一覧も自動で増える。
開き方は check.js の既存の「場面一覧」・タスク149と同じ: 通常場面=start / ハブの聞くだけ場面=場所を開いて runStory /
場所そのもの=enterPlace / 出来事=start(…,'ev') / CAアナウンス=startPA。"""
import json, re

# 都市ページ(tour/ 直下=羽田・ナイロビ、tour/<id>/=各都市)。順番は旅の順(スター券の正本ルート=trip.js の LEGS.star: …FRA→LON→LIS→JFK→HNL→SYD→SIN→BKK)。点検パネルの「前の都市／次の都市」もこの並びから作る(タスク199)。ページが増えたらここに1行足す(テストが tour/ の実ディレクトリと突き合わせる)
CITIES = [('nbo', '羽田・ナイロビ'), ('doha', 'ドーハ'), ('rovaniemi', 'ロヴァニエミ'), ('athens', 'アテネ'), ('rome', 'ローマ'),
          ('zurich', 'チューリッヒ'), ('frankfurt', 'フランクフルト'), ('london', 'ロンドン'), ('lisbon', 'リスボン'),
          ('newyork', 'ニューヨーク'), ('honolulu', 'ホノルル'), ('sydney', 'シドニー'), ('singapore', 'シンガポール'), ('bangkok', 'バンコク')]

ENDING_WHY = 'エンディングのページは点検モード非対応(開くと通常のセーブに触れる)。本編から通しで確認する'
_D = json.JSONDecoder()
COUNTS = {}   # 都市 -> 行数(ページを全部作ったあと、build.py の最後で各ページへ差しこむ)


def _decode_after(s, marker, open_ch):
    i = s.find(marker)
    if i < 0: return None
    j = i + len(marker)
    if s[j] != open_ch: return None
    return _D.raw_decode(s, j)[0]


def _places(main):
    """var PLACES_X=[...] / ,PLACES_Y=[...] を出てくる順に読む(PLACES_AIR=PLACES_NAIR; のような代入は対象外)"""
    out = {}
    for m in re.finditer(r'PLACES_(\w+)=\[', main):
        try: out[m.group(1)] = _D.raw_decode(main, m.end() - 1)[0]
        except ValueError: pass
    return out


def _modes(main):
    """MODES={arr:{p:PLACES_X,b:'🛬 到着',...},...} の、モードの並び(キー, PLACES_X, 名前)"""
    i = main.find('MODES={')
    if i < 0: return []
    seg = main[i:i + 4000]
    return re.findall(r"(\w+):\{p:PLACES_(\w+),b:'([^']*)'", seg)


def _vids(p, dlg):
    a = []
    def add(v):
        if v and v not in a and v in dlg: a.append(v)
    for v in p.get('v') or []: add(v)
    for k in (p.get('tkv') or {}):
        for v in p['tkv'][k]: add(v)
    for m in p.get('menu') or []: add(m[1])
    return a


def _school_rows(city, dlg):
    import teacher_data
    page = 'tour' if city == 'nbo' else city
    rows = []
    for c in teacher_data.CITIES:
        if c[2] != page: continue
        pid = 'eikai' if c[0] == 'nbo' else c[0] + 'school'
        for tid in teacher_data.CITY_TEACHERS[c[0]]:
            v = teacher_data.sid(c[0], tid)
            if v in dlg: rows.append({'v': v, 'p': pid, 'n': '英語スクール(%s・%s)' % (c[3], teacher_data.TBY[tid]['name'])})
    return rows


def _apt_rows(city, dlg):
    """2026-12-17 空港イベント: 各都市の寄り道2か所の場面(実行時に build.py の apt_patch が足す場所なので、ここで一覧に入れる)"""
    import apt_data
    rows = []
    for c in apt_data.CODES:
        if apt_data.PAGE[c] != city: continue
        for p in apt_data.places(c):
            for v in p['v']:
                if v in dlg: rows.append({'v': v, 'p': p['id'], 'n': p['name']})
    return rows


def build_index(main, city, ev_slots, ending=False):
    """そのページの全場面。行: v=場面ID p=場所ID n=場所の名前 k=開き方(省略=s: start / hl=ハブの聞くだけ / place=場所 / ev=出来事 / pa / win / desk / none)"""
    dlg = _decode_after(main, 'var TOURDLG=', '{') or {}
    pls = _places(main)
    groups, seen_pl = [], set()
    for key, pk, label in _modes(main):
        if key == 'camp': continue   # タスク202: 合宿(旧デモ)は全インデックスに出さない(部品としては残る)
        rows = []
        for p in pls.get(pk, []):
            if p['id'] in seen_pl: continue
            seen_pl.add(p['id'])
            vs = _vids(p, dlg)
            for v in vs:
                r = {'v': v, 'p': p['id'], 'n': p.get('name') or p['id']}
                if p.get('hub'): r['h'] = 1
                rows.append(r)
            if p.get('hub') and p.get('tbl'):
                hv = []
                for k in p['tbl']:
                    for sl in ('m', 'd', 'e', 'n'):
                        v = (p['tbl'][k] or {}).get(sl)
                        for v in (v if isinstance(v, list) else [v]):   # 2026-12-16: 値が配列(差替: 地下鉄の2回目)のときは全部を一覧に入れる
                            if v and v not in dlg and v not in hv: hv.append(v)
                for v in hv: rows.append({'v': v, 'p': p['id'], 'n': p.get('name') or p['id'], 'k': 'hl'})
            if not vs or p.get('listen') or p.get('rest'):
                rows.append({'v': p['id'], 'p': p['id'], 'n': p.get('name') or p['id'], 'k': 'place'})
        if rows: groups.append({'t': label, 'r': rows})
    sch = _school_rows(city, dlg)   # タスク208: 英語スクールの先生の場面(実行時に school208.js が足す場所なので、ここで一覧に入れる)
    if sch: groups.append({'t': '🏫 英語スクール(208)', 'r': sch})
    apt = _apt_rows(city, dlg)
    if apt: groups.append({'t': '✈ 空港イベント(寄り道)', 'r': apt})
    ev, seen = [], set()
    for s in ev_slots:
        v = s.get('vid')
        if v and v in dlg and v not in seen:
            seen.add(v); ev.append({'v': v, 'p': s.get('key') or '', 'n': '出来事', 'k': 'ev'})
    if ev: groups.append({'t': '割りこみ・顔なじみ(出来事の場面)', 'r': ev})
    if city == 'nbo':   # CAアナウンスと窓口の流れは、羽田・ナイロビのページにだけある
        groups.append({'t': 'CAアナウンス(羽田の機内)', 'r': [{'v': 'PA ca', 'p': 'hplane', 'n': 'CAアナウンス 通し', 'k': 'pa', 'a': 'ca'},
                                                              {'v': 'PA meal', 'p': 'hplane', 'n': '機内食の場面だけ', 'k': 'pa', 'a': 'meal'}]})
        m = re.search(r"var WSTEP=\[([^\]]*)\]", main)
        ws = re.findall(r"'([^']+)'", m.group(1)) if m else []
        if ws: groups.append({'t': '窓口の流れ(選んだ段から先へ進む)', 'r': [{'v': 'sage_rev', 'p': 'sage', 'n': '賢者(逆再生・188)', 'k': 's'}, {'v': 'pick221', 'p': 'sage', 'n': '賢者の広間のチケット選び(221・見るだけ)', 'k': 's'}, {'v': 'win_desk', 'p': 'ticket', 'n': '世界一周デスク', 'k': 'desk'}] + [{'v': w, 'p': 'ticket', 'n': '窓口', 'k': 'win'} for w in ws]})
        groups.append({'t': 'エンディング', 'r': [{'v': 'ending', 'p': '', 'n': 'エンディング', 'k': 'none', 'why': ENDING_WHY}]})
    COUNTS[city] = sum(len(g['r']) for g in groups)
    return json.dumps({'city': city, 'cities': [{'id': c, 'n': n} for c, n in CITIES], 'groups': groups}, ensure_ascii=False, separators=(',', ':'))
