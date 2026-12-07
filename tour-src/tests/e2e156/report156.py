# -*- coding: utf-8 -*-
"""タスク156: 記録をまとめて、場面ごとの合否表・数字を作る(報告書の表の部分)。
使い方: python3 tour-src/tests/e2e156/report156.py --seq SEQ.json --chk CHK.json --supp SUPP.json --static STATIC.json --visual VIS.json
         --bugs BUGS.json --fail FAIL.json --home HOME.json --shots-out DIR --md OUT.md
スクリーンショットは 順次 → 補完(地図順) → 補完(個別) の順に1枚を選び、256色に減色して DIR/<場面ID>.png に置く(リポジトリを軽くするため)。"""
import os, sys, json, re, shutil
from collections import OrderedDict, Counter
from PIL import Image
def arg(k, d=None): return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
def ld(p, d=None):
    try: return json.load(open(p))
    except Exception: return d
SEQ = ld(arg('--seq'), {'scenes': {}, 'order': [], 'pages': {}}); CHK = ld(arg('--chk'), {'scenes': {}, 'order': [], 'pages': {}})
SUPP = ld(arg('--supp'), {}); STATIC = ld(arg('--static'), []); VIS = ld(arg('--visual'), {}); BUGS = ld(arg('--bugs'), [])
FAIL = ld(arg('--fail'), []); HOME = ld(arg('--home'), {})
SH_OUT = arg('--shots-out'); MD = arg('--md')
CITY = OrderedDict([('hnd', '羽田'), ('nbo', 'ナイロビ'), ('doh', 'ドーハ'), ('rvn', 'ロヴァニエミ'), ('ath', 'アテネ'), ('rom', 'ローマ'), ('zur', 'チューリッヒ'),
                    ('fra', 'フランクフルト'), ('lon', 'ロンドン'), ('lis', 'リスボン'), ('nyc', 'ニューヨーク'), ('hnl', 'ホノルル'), ('hon', 'ホノルル'), ('syd', 'シドニー'),
                    ('sin', 'シンガポール'), ('bkk', 'バンコク')])
PAGECITY = {'tour/': '羽田・ナイロビ', 'tour/doha/': 'ドーハ', 'tour/rovaniemi/': 'ロヴァニエミ', 'tour/athens/': 'アテネ', 'tour/rome/': 'ローマ', 'tour/zurich/': 'チューリッヒ',
            'tour/frankfurt/': 'フランクフルト', 'tour/london/': 'ロンドン', 'tour/lisbon/': 'リスボン', 'tour/newyork/': 'ニューヨーク', 'tour/honolulu/': 'ホノルル',
            'tour/sydney/': 'シドニー', 'tour/singapore/': 'シンガポール', 'tour/bangkok/': 'バンコク'}
ROUTEPG = list(PAGECITY)
def city(v, pg=None):
    if v.startswith(('sage_', 'win_', 'ticket_', 'hnd_', 'camp_')): return '羽田'
    m = re.match(r'^fr_([a-z]+)_', v)
    if m:   # 友達の場面は、出るページの都市
        return PAGECITY.get(pg or HOME.get(v, ''), CITY.get(m.group(1), m.group(1)))
    m = re.match(r'^([a-z]+)_', v)
    return CITY.get(m.group(1), PAGECITY.get(pg or HOME.get(v, ''), '?')) if m else '?'
# ---- 場面の全体(分母) ----
po = json.load(open(os.path.join(ROOT, 'tour-src/play_order.json')))
UNIV = []
for v, g in po['chain']:
    if v not in UNIV: UNIV.append(v)
for v in po['isolated'] + list(HOME):
    if v not in UNIV and v not in ('win_pass', 'win_price', 'win_rb'): UNIV.append(v)   # チェック一覧の win_pass/win_price/win_rb は券ごとの場面(ticket_star 等)の別名
SCREEN = {'win_consent': '同意の画面(会話の場面ではない)', 'win_desk': 'デスクの1枚(会話の場面ではない)',
          'nbo_room': 'ホテルの部屋の「聞く」画面(場面IDの会話ではなく、seen の保存の対象外)', 'nbo_pool': 'プールの「聞く」画面(保存の対象外)',
          'nbo_show': 'ショーの「聞く」画面(保存の対象外)', 'nbo_bar_q': 'バーの「聞く」画面(保存の対象外)', 'nbo_bbar': 'バーの「聞く」画面(保存の対象外)',
          'camp_demo1': '強化合宿のお試し(合宿は seen の保存の対象外の作り)'}
UNREACH = {'ticket_ow': 'oneworld の券の場面。088で券はスターに統一され、通常プレイ・チェックモードの一覧とも開く手段がない',
           'win_price_ow4': '同上(oneworld の値段)', 'win_price_ow5': '同上(oneworld の値段)', 'win_rb_ow4': '同上(oneworld の読み上げ)', 'win_rb_ow5': '同上(oneworld の読み上げ)',
           'win_c2': '窓口の旧い流れ(089より前のセーブ用・2周目用)。1周目の流れからは行かない作り(window.js の注記)', 'win_c5': '同上', 'win_c7': '同上', 'win_c8': '同上',
           'win_rules': '同上', 'win_count': '同上',
           'win_back': '2回目以降に窓口へ来たときだけの挨拶。1周目では出ない作り(チェックモードの一覧から開いても飛ばされて値段の場面になる)',
           'win_memo': '前の旅のメモがあるときだけ出る。1周目では出ない作り(チェックモードの一覧から開いても飛ばされる)',
           'hnd_ev_ca_star': '機内放送(自分の声を録音して流す)の割りこみ。無声モード(マイクなし)では出ない作り(pa.js)。マイク実音声は本タスクの対象外',
           'hnd_ev_meal_star': '同上', 'hnd_ev_ca_ow': '同上・oneworld の券', 'hnd_ev_meal_ow': '同上・oneworld の券'}
# ---- 1場面の判定 ----
def judge(r):
    if r is None: return None
    gerr = len(r.get('console', [])) + len(r.get('pageerr', []))
    nt = r.get('nturns') or 0
    c1 = '○' if gerr == 0 else '×(%d)' % gerr
    c2 = '○' if not r.get('failed') else '×(%d)' % len(r['failed'])
    if r['vid'] in SCREEN or nt == 0: c3 = '—'
    else: c3 = '○' if (r.get('end') in ('clear', 'reveal') or (r.get('maxti') or 0) >= nt) else '×'
    c4 = '—' if not r.get('opts') else ('○' if r.get('opts_ok', 0) >= r['opts'] else '×')
    blocked = any('進めなくなった' in n or '始まらない' in n for n in r.get('note', []))
    c5 = '×' if blocked else ('○' if r.get('next') else '△')
    c6 = '—' if r['vid'] in SCREEN else ('○' if r.get('saved') else '×')
    if r['vid'] in SCREEN and r['vid'] != 'camp_demo1': c3 = '—'
    return [c1, c2, c3, c4, c5, c6]
rows = []; usedshot = {}
for v in UNIV:
    cand = []
    if v in SEQ['scenes']: cand.append(('順次', SEQ['scenes'][v], arg('--seq')))
    if v in CHK['scenes']: cand.append(('補完(地図順)', CHK['scenes'][v], arg('--chk')))
    if v in SUPP: cand.append(('補完(個別)', SUPP[v], arg('--supp')))
    if v in ('win_back', 'win_memo'): cand = []   # 開いても飛ばされて始まらない(UNREACH)
    if not cand:
        rows.append({'vid': v, 'city': city(v), 'how': '未到達', 'c': ['—'] * 6, 'vis': '—', 'shot': '無', 'note': UNREACH.get(v, '')}); continue
    how, r, src = cand[0]
    c = judge(r)
    shot = None
    for h, rr, s in cand:
        p = os.path.join(os.path.dirname(s), 'shots', v + '.png')
        if os.path.exists(p): shot = p; break
    vv = VIS.get(v, {}); vis = vv.get('r', '未確認' if shot else '—')
    rows.append({'vid': v, 'city': city(v, r.get('page')), 'how': how, 'c': c, 'vis': vis, 'visn': vv.get('n', ''), 'shot': '有' if shot else '無',
                 'note': '; '.join(r.get('note', [])), 'src': shot})
# ---- スクリーンショットを置く ----
if SH_OUT:
    os.makedirs(SH_OUT, exist_ok=True)
    for x in rows:
        if x.get('src'):
            im = Image.open(x['src']).convert('RGB').quantize(colors=256, method=Image.Quantize.MEDIANCUT)
            im.save(os.path.join(SH_OUT, x['vid'] + '.png'), optimize=True)
# ---- 数字 ----
reached = [x for x in rows if x['how'] != '未到達']
cnt_how = Counter(x['how'] for x in reached)
fails = [0] * 6
for x in reached:
    for i, c in enumerate(x['c']):
        if c.startswith('×'): fails[i] += 1
visc = Counter(re.sub(r'\(.*', '', x['vis']) for x in reached)
sev = Counter(b['sev'] for b in BUGS)
def st_fail(r):
    ng = [l for l in r.get('ng', []) if re.match(r'^NG\s{2}|^NG あり|^NG  ', l)]
    return r['code'] != 0 or bool(ng)
st_tot = len(STATIC); st_ng = [r for r in STATIC if st_fail(r)]
out = []
P = out.append
P('<!-- report156.py が作った表 -->')
P('## 数字')
P('')
P('| 項目 | 値 |'); P('|---|---|')
P('| 対象の場面(場面IDの総数) | %d |' % len(rows))
P('| 踏んだ場面 | %d(順次 %d・補完(地図順) %d・補完(個別) %d) |' % (len(reached), cnt_how.get('順次', 0), cnt_how.get('補完(地図順)', 0), cnt_how.get('補完(個別)', 0)))
P('| 踏めなかった場面 | %d |' % (len(rows) - len(reached)))
for i, n in enumerate(['① JSエラー', '② 読み込み失敗', '③ 台詞が最後まで', '④ 選択肢', '⑤ 次へ進める', '⑥ セーブ']):
    P('| %s の失敗(×) | %d |' % (n, fails[i]))
P('| 目視: 問題なし / NG / 要確認 | %d / %d / %d |' % (visc.get('問題なし', 0), sum(v for k, v in visc.items() if k.startswith('NG')), sum(v for k, v in visc.items() if k.startswith('要確認'))))
P('| 不具合: ブロッカー / 重大 / 軽微 | %d / %d / %d |' % (sev.get('ブロッカー', 0), sev.get('重大', 0), sev.get('軽微', 0)))
P('| 静的層: 全本数 / 合格 / 不合格 | %d / %d / %d |' % (st_tot, st_tot - len(st_ng), len(st_ng)))
P('')
P('## 静的層(既存テスト)の不合格一覧 — すべて本タスクの変更前からあるもの(本タスクはゲーム本体を変更していない)')
P('')
P('| テスト | 終了コード | NGの行(先頭) |'); P('|---|---|---|')
for r in st_ng:
    ng = [l for l in r.get('ng', []) if not re.match(r'^NG(:| ?=| ?件数)', l)]
    tl = [l.strip() for l in (r.get('tail') or []) if l.strip()]
    key = [l for l in tl if 'intercepts' in l or 'Error' in l or 'not visible' in l]
    tail = ng[0] if ng else (key[-1] if key else (tl[-1] if tl else ''))
    code = '時間切れ(%d秒)' % r['sec'] if r['code'] == 'timeout' else r['code']
    P('| %s | %s | %s |' % (r['test'], code, tail.replace('|', '/')[:170]))
P('')
P('## 場面ごとの合否表')
P('')
P('チェック項目: ①JSエラー0件 ②画像・音声の読み込み失敗0件 ③台詞が最後まで進む ④選択肢が機能する(—=選択肢なし) ⑤場面の終わりから次へ進める ⑥セーブ(場面の完了が保存に入る)。ロード(読み直し)は都市ごとの表を参照。')
P('')
P('| 場面ID | 都市 | 到達方法 | ① | ② | ③ | ④ | ⑤ | ⑥ | 目視 | スクショ | メモ |'); P('|---|---|---|---|---|---|---|---|---|---|---|---|')
for x in rows:
    memo = '; '.join(t for t in [x.get('visn', ''), x.get('note', ''), SCREEN.get(x['vid'], '')] if t)
    P('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % tuple([x['vid'], x['city'], x['how']] + x['c'] + [x['vis'], x['shot'], memo.replace('|', '/')]))
P('')
P('## ロード(読み直し)の確認 — ページごとに、場面を1つ終えたあとに再読み込みして、保存(seen)と旅の記録が同じで地図に戻れるか')
P('')
P('| ページ | 到達方法 | 結果 | 済んだ場面の数(読み直し前) | 読み直し後の画面 |'); P('|---|---|---|---|---|')
for src, how in ((SEQ, '順次'), (CHK, '補完(地図順)')):
    for pg, d in src.get('pages', {}).items():
        rl = d.get('reload')
        if rl: P('| %s | %s | %s | %s | %s |' % (pg, how, '○' if rl['ok'] else '×', rl['seen_n'], rl['after_view']))
        elif pg.startswith('tour'): P('| %s | %s | — | — | (場面を終える前にページを離れたため未実施) |' % (pg, how))
open(MD, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
json.dump({'rows': len(rows), 'reached': len(reached), 'how': cnt_how, 'fails': fails, 'vis': visc, 'sev': sev, 'static': [st_tot, st_tot - len(st_ng), len(st_ng)],
           'unreached': [x['vid'] for x in rows if x['how'] == '未到達']}, sys.stdout, ensure_ascii=False, indent=1, default=str)
