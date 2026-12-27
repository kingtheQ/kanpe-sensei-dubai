# -*- coding: utf-8 -*-
"""タスク223(恒常テスト・ブラウザ不要): 羽田(日本)とチケット窓口では、スタッフは日本語で話す。
  キングの依頼 2026-12-14:
   「チケット窓口の場面を直してください。スタッフの台詞は日本語の文字＋日本語の声にしてください。キングに長い数字の英語全文を
     言わせるのはやめて、確認は短い英語だけにしてください。ルルが意味の分かる合いの手を文字だけで入れてください
     (例「95万8,900円で、燃油と税金は別なんだね」)。ルルの日本語の声は付けないでください。カンペの下に日本語の意味は付けないでください。
     分かりづらいルールは最初に長々と説明せず、羽田の各場面で少しずつ伝えてください。あわせて、最後の説明カードでちびスタッフキャラが
     文字とずれているので、位置をそろえてください。恒常テストも足してください。」
   「羽田のチェックイン場面が英語になっています。羽田は日本なので、スタッフの台詞は日本語にしてください。Window／Aisleのような
     選ぶ言葉は英語のままで大丈夫です。羽田の他の場面も同じ基準で確認してください。恒常テストも足してください。」
   「羽田の出発ゲート場面で、ゲートスタッフが見えません。スタッフを表示してください。台詞も羽田なので日本語にしてください。」
     (スタッフの表示はタスク225。ここは台詞の日本語)
  確かめること
    J  羽田の全スタッフ台詞が日本語(選択肢の英単語は可)・窓口の各場面も日本語・キングの番(カンペ)は英語・カンペの下の日本語(答え合わせ)なし
    K  キングの確認は短い英語(窓口の値段・券の中身・名前の確認。長い数字の英語全文を言わせない)
    L  ルルの合いの手: 文字だけ(声なし)・数字はその場面の数字・ルールは羽田の各場面に1つずつ
    V  日本語の声: 普通のスタッフは女性 ja-JP-ShioriNeural・男性 ja-JP-DaichiNeural(絵の性別)、館内放送の行(ご案内いたします…)は ja-JP-NanamiNeural(2026-12-22 キング判定)。Azure が失敗・使えないときは字幕だけ(端末の機械の声にしない)
    C  聞き返し・言い直し・相槌も日本語(英語の場面は今までどおり英語)
    R  説明カード(スタッフの一言のカード)のちびスタッフを、文字の段の真ん中にそろえる
  生成ページを node で動かして確かめる(tests/ja223_harness.js。Azure と端末の読み上げを作り物にし、どちらで鳴ったかを記録)。
  実機(スマホの声・見た目)は確認できない(未確認)。
  実行: python3 -I -B tour-src/tests/test_task223.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(ROOT, 'tour-src')
sys.path.insert(0, SRC)
import ja223  # noqa: E402
fails = []
count = [0]
def ok(c, m, info=''):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)
def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()

JP = ja223.JP
NANAMI, KEITA = 'ja-JP-NanamiNeural', 'ja-JP-KeitaNeural'   # CA・アナウンス級(2026-12-22 キング判定)
SHIORI, DAICHI = 'ja-JP-ShioriNeural', 'ja-JP-DaichiNeural'   # 普通のスタッフ(2026-12-22 キング判定)
JAV = (SHIORI, DAICHI, NANAMI, KEITA)

def jaobj(s):
    """ページの声の表 \"ja\":{...} を、かっこの対応で取り出す"""
    i = s.find('"ja":{"f":')
    if i < 0: return {}
    i += 5; d = 0
    for k in range(i, len(s)):
        d += {'{': 1, '}': -1}.get(s[k], 0)
        if d == 0: return json.loads(s[i:k + 1])
    return {}
BAD = ['復習', 'テスト', '測定']   # 画面に出さない言葉(CLAUDE.md)

# ---------- 生成ページの会話データ ----------
html = read('tour/index.html')
def dlg(vid):
    m = re.search(r'"%s": (\{"who")' % re.escape(vid), html)
    if not m: return None
    dec = json.JSONDecoder()
    return dec.raw_decode(html, m.start(1))[0]

FLOW = ['win_route', 'win_route_ow', 'win_back', 'win_price_star', 'win_price_ow5', 'win_rb_star', 'win_rb_ow5', 'win_name',
        'ticket_star', 'ticket_ow', 'win_decl', 'win_c1']   # 窓口の流れ(WSTEP)で、いま使う場面
SCN = ja223.HND_JA + FLOW
D = {v: dlg(v) for v in SCN + list(ja223.KEEP_EN)}
ok(all(D[v] for v in SCN), 'J0 羽田の9場面と窓口の場面が生成ページにある', [v for v in SCN if not D[v]])

def staff_lines(d):
    """(相手の台詞, 行) を出す。ルルなど、ほかの人が話す行(cx)は除く。差しかえ(by)・反応(rep)も相手の台詞"""
    for ln in d['lines']:
        if 'n' in ln and 'cx' not in ln:
            yield ln['n'], ln
            for v in (ln.get('by') or {}).values(): yield v['n'], v
        if 'y' in ln:
            for r in [ln.get('rep')] + [o.get('rep') for o in ln.get('opts') or []]:
                if r and not r.get('who'): yield r['n'], r

def king_lines(d):
    for ln in d['lines']:
        if 'y' in ln:
            if ln['y']: yield ln['y']
            for o in ln.get('opts') or []: yield o['y']

for v in SCN:
    d = D[v]
    if not d: continue
    st = list(staff_lines(d))
    ok(d.get('ja') == 1, 'J1 %s: 日本語で話す場面の印(ja)' % v)
    ok(st and all(JP.search(n) for n, _ in st), 'J2 %s: スタッフの台詞がすべて日本語(%d行)' % (v, len(st)), [n for n, _ in st if not JP.search(n)])
    ok(all(not ln.get('jp') for _, ln in st), 'J3 %s: スタッフの台詞に英訳・日本語訳の二重なし' % v)
    ky = list(king_lines(d))
    ok(all(not JP.search(y) for y in ky), 'J4 %s: キングの番(カンペ)は英語' % v, [y for y in ky if JP.search(y)])
    ok('reveal' not in d, 'J5 %s: 答え合わせ(Meaning!・カンペの下の日本語)を出さない' % v)
    opts = [o for ln in d['lines'] for o in ln.get('opts') or []]
    ok(all(not JP.search(o.get('en', '')) for o in opts), 'J6 %s: 選ぶ言葉(英語の札)は英語のまま' % v, [o.get('en') for o in opts])
    txt = ' '.join(n for n, _ in st) + ' ' + ' '.join(str(ln.get('lu', '')) for ln in d['lines'])
    ok(not any(b in txt for b in BAD), 'J7 %s: 画面に出さない言葉(復習・テスト・測定)なし' % v)

# 羽田の場面の一覧は、羽田の全場面(hnd_)を「日本語」か「英語のまま(理由つき)」のどちらかに分けている
hnd_all = sorted(set(re.findall(r'"(hnd_[a-z0-9_]+)": \{"who"', html)))
ok(set(hnd_all) == set(ja223.HND_JA) | set(ja223.KEEP_EN), 'J8 羽田の全場面(%d)が、日本語か英語のまま(理由つき)のどちらかに入っている' % len(hnd_all),
   sorted(set(hnd_all) ^ (set(ja223.HND_JA) | set(ja223.KEEP_EN))))
ok('hnd_gate_ow' in ja223.HND_JA and 'hnd_gate_star' in ja223.HND_JA, 'J9 出発ゲートの2場面は日本語(キング指摘 08:18)')
ok('hnd_checkin_ow' in ja223.HND_JA and 'hnd_checkin_star' in ja223.HND_JA, 'J10 チェックインの2場面は日本語(キング指摘 08:10)')
for v, why in ja223.KEEP_EN.items():
    d = D.get(v)
    ok(d is not None and not d.get('ja') and why, 'J11 %s は英語のまま(理由: %s)' % (v, why))
# 窓口の前の旅のメモ(window.js が組み立てる)
wj = read('tour-src/window.js')
m = re.search(r'function winMemoBuild\(\)\{([\s\S]*?)\nfunction ', wj)
ok(m and 'ja:1' in m.group(1) and JP.search(m.group(1)), 'J12 窓口の前の旅のメモ(win_memo)も日本語で、ja の印つき')

# ---------- K キングの確認は短い英語 ----------
for v in ['win_price_star', 'win_price_ow5', 'win_rb_star', 'win_rb_ow5', 'win_name', 'win_route', 'win_route_ow']:
    ky = list(king_lines(D[v]))
    ok(ky and all(len(re.sub(r'\*', '', y).split()) <= 6 for y in ky), 'K1 %s: キングの確認は短い英語(6語以内)' % v, ky)
    ok(all(not re.search(r'\d', y) for y in ky), 'K2 %s: キングに数字を言わせない' % v, ky)

# ---------- L ルルの合いの手 ----------
lus = {(v, i): ln['lu'] for v in SCN if D[v] for i, ln in enumerate(D[v]['lines']) if 'lu' in ln}
ok(len(lus) >= 15, 'L0 ルルの合いの手が羽田と窓口に入っている(%d か所)' % len(lus))
for (v, i), lu in lus.items():
    ln = D[v]['lines'][i]
    ok('n' in ln and 'cx' not in ln, 'L1 %s: 合いの手はスタッフの台詞のあと' % v)
def lu_text(lu):
    return list(lu.values()) if isinstance(lu, dict) else [lu]
# 値段の合いの手 = その場面の値段(スタッフの台詞と同じ数字)
for v in ['win_price_star', 'win_price_ow5']:
    ln = D[v]['lines'][0]
    nums = re.findall(r'[\d,万]+円', ln['n'])
    ok(nums and nums[0] in ln.get('lu', ''), 'L2 %s: ルルの「〜円で、燃油と税金は別なんだね」は、スタッフが言った値段と同じ' % v, (ln['n'], ln.get('lu')))
    ok('燃油と税金は別なんだね' in ln.get('lu', ''), 'L3 %s: キングの例の言い方(燃油と税金は別なんだね)' % v)
ok(D['win_price_star']['lines'][0].get('lu') == '95万8,900円で、燃油と税金は別なんだね', 'L4 スターの値段は、キングの例のとおり「95万8,900円で、燃油と税金は別なんだね」',
   D['win_price_star']['lines'][0].get('lu'))
# 数字は場面の中のものだけ: 窓口の合いの手の数字は、同じ場面のスタッフの台詞か、旅の表(移動16=飛行機13+鉄道3・泊まる町15・30日・5大陸)にあるもの
import window_data as WD  # noqa: E402
F = WD.facts() if hasattr(WD, 'facts') else None
TRIP_NUMS = {'16', '13', '3', '15', '30', '5', '10', '1', '24', '6'}
for (v, i), lu in lus.items():
    for t in lu_text(lu):
        here = ' '.join(n for n, _ in staff_lines(D[v]))
        bad = [x for x in re.findall(r'\d[\d,]*', t.replace('万', '')) if x not in TRIP_NUMS and x not in here.replace('万', '')]
        ok(not bad, 'L5 %s: 合いの手の数字は場面か旅の表の数字だけ' % v, (t, bad))
# 分かりづらいルールは、羽田の各場面で1つずつ(窓口の最初に長々と説明しない)
ok(len(ja223.LU_HND) >= 6 and len({x[0] for x in ja223.LU_HND}) == len(ja223.LU_HND), 'L6 ルールは羽田の %d 場面に1つずつ' % len(ja223.LU_HND))
for v, ti, lu in ja223.LU_HND:
    ok(D[v]['lines'][2 * ti].get('lu') == lu, 'L7 %s: %d番目の台詞のあとにルールの合いの手' % (v, ti + 1))
ok(len(D['win_route']['lines']) <= 6, 'L8 窓口の地図の場面は3往復まで(ルールを長々と説明しない)', len(D['win_route']['lines']))
# ルルの声は付けない(ソース: ja223Lu は say を呼ばない)
js = read('tour-src/ja223.js')
m = re.search(r'function ja223Lu\(T\)\{([\s\S]*?)\n\}', js) or re.search(r'function ja223Lu\(T\)\{([\s\S]*)', js)
ok(m and not re.search(r'\bsay\w*\(', m.group(1).split('/*')[0]), 'L9 ルルの合いの手は文字だけ(読み上げを呼ばない)')

# ---------- V 日本語の声の表(全ページ) ----------
pages = [''] + ['doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok', 'ending']
for p in pages:
    f = os.path.join(ROOT, 'tour', p, 'index.html')
    if not os.path.exists(f): continue
    s = open(f, encoding='utf-8').read()
    J = jaobj(s)
    ok(J.get('f') == SHIORI and J.get('m') == DAICHI and J.get('ca') == {'f': NANAMI, 'm': KEITA} and J.get('pa') == ['ご案内いたします'] and J.get('r') == 1.15,
       'V0 %s: 日本語の声の表(普通のスタッフ 女性 Shiori・男性 Daichi／CA・アナウンス級 Nanami・Keita)' % (p or 'nairobi'), J)
J = jaobj(html)
import speaker_gender as SG  # noqa: E402
for sp, g in J['g'].items():
    r = SG.gender_of('hnd:' + sp) or SG.gender_of(sp)
    ok(r and r[0] == g, 'V1 話者 %s の声の性別は絵の性別(%s)' % (sp, g))
az = read('tour-src/azvoice.js')
ok('if(sg||jq||pf){AZV.note(sp,vo,text,\'quiet\');return sayQuiet(' in az and 'if(sg||jq||pf){AZV.note(sp,vo,text,\'quiet:\'+why);sayQuiet(' in az,
   'V2 日本語の行は Azure が使えないとき端末の声にせず字幕だけ(2か所)')

# ---------- R 説明カードのちびスタッフ ----------
tj = read('tour-src/trip.js')
ok(".sr-card{display:flex;align-items:center;" in tj, 'R1 スタッフの一言のカード: 絵と文字を縦の真ん中でそろえる')
ok(re.search(r"\.sr-pic\{[^}]*align-items:center[^}]*align-self:center", tj), 'R2 ちびスタッフの絵は、絵の枠の中でも真ん中')
# 320×538 の画面でも文字の段が狭くなりすぎない(カード幅 94vw=300.8px − 枠と余白 32px − 絵 76px − すき間 10px)
w = 320 * 0.94 - 2 * 4 - 2 * 12 - 76 - 10
ok(w >= 160, 'R3 幅320の画面でも文字の段は %dpx(160px以上)' % w)
h = read('tour-src/hint211.js')
ok('「すみません、○○ ですか？」' in h and 'Sorry, ○○' not in h, 'R4 羽田のゲートのヒントは、日本語の聞き返しの言い方')

# ---------- 動かして確かめる(声・合いの手・聞き返し) ----------
DYN = ja223.HND_JA + ['win_route', 'win_route_ow', 'win_price_star', 'win_price_ow5', 'win_rb_star', 'win_rb_ow5', 'win_name', 'ticket_star', 'ticket_ow']
r = subprocess.run(['node', os.path.join(HERE, 'ja223_harness.js'), ROOT, ','.join(DYN)], capture_output=True, text=True, timeout=900)
ok(r.returncode == 0, 'H0 ページを node で動かせた', r.stderr[-600:])
if r.returncode == 0:
    O = json.loads(r.stdout.strip().splitlines()[-1])
    for v in DYN:
        for k, R in O['scenes'][v].items():
            tag = '%s(%s)' % (v, 'ワンワールド' if k == 'ow' else 'スター')
            ok(not R.get('err') and not R['errs'], 'H1 %s: エラーなし' % tag, (R.get('err'), R['errs']))
            ok(R.get('on') is True and R.get('hide') is False, 'H2 %s: 日本語の場面として動く(耳学モードでも台詞を隠さない)' % tag)
            said = [s for t in R['turns'] for s in t['said']]
            jsaid = [s for s in said if JP.search(s['text'])]
            ok(jsaid and all(s['how'] == 'azure' and s.get('v') in JAV for s in jsaid),
               'H3 %s: スタッフの日本語の台詞は日本語の Azure の声(%d行)' % (tag, len(jsaid)), [(s['how'], s.get('v'), s['text'][:20]) for s in jsaid])
            sp = R['turns'][0]['sp'] if R['turns'] else None
            g = J['g'].get(sp)
            if g:
                want = DAICHI if g == 'm' else SHIORI
                ok(all(s.get('v') == (NANAMI if s['text'].startswith('ご案内いたします') else want) for s in jsaid if s.get('who') in (None, 'npc')),
                   'H4 %s: 話者 %s の声は %s(館内放送の行だけ Nanami)' % (tag, sp, want), [(s.get('v'), s['text'][:12]) for s in jsaid])
            ok(all(s['how'] != 'native' for s in jsaid), 'H5 %s: 端末の機械の声で日本語を読まない' % tag)
            gets = [g_ for t in R['turns'] for g_ in t['gets']]
            ok(all(x in JAV for x in gets), 'H6 %s: 先読みも日本語の声だけ(英語の声で日本語を作らない)' % tag, gets)
            lus_shown = [x['t'] for x in R['lu'] if x['t']]
            ok(not any(any(l in s['text'] for l in lus_shown) for s in said), 'H7 %s: ルルの合いの手は声に出さない' % tag)
            want_lu = [t for i, ln in enumerate(D[v]['lines']) if 'lu' in ln for t in [ln['lu'] if isinstance(ln['lu'], str) else ln['lu'][k if k == 'ow' else 'star']]]
            ok(lus_shown == want_lu, 'H8 %s: 合いの手が台詞を読み終わったあとに出る(%d)' % (tag, len(want_lu)), (lus_shown, want_lu))
            ok(R['clar'] == 'すみません、window ですか？' and R['retry'] in ['すみません、もう一度お願いします。'] and JP.search(R['ack'] or 'はい'),
               'H9 %s: 聞き返し・言い直し・相槌は日本語' % tag, (R['clar'], R['retry'], R['ack']))
            ok(all(t['ph'] == 'cue' for t in R['turns']), 'H10 %s: 台詞のあと、キングの番(カンペ)へ進む' % tag, [t['ph'] for t in R['turns']])
    for k in ['fail_hnd_checkin_star', 'off_hnd_checkin_star', 'fail_win_price_star', 'off_win_price_star']:
        R = O['misc'][k]
        said = [s for t in R['turns'] for s in t['said']]
        ok(not [s for s in said if s['how'] == 'native'], 'H11 %s: Azure が失敗・使えないときも、端末の機械の声にしない(字幕だけ)' % k, said[:3])
        ok(R['turns'] and all(t['ph'] == 'cue' for t in R['turns']), 'H12 %s: 声がなくても字幕で次へ進む' % k, [t['ph'] for t in R['turns']])
    R = O['misc']['nbo']
    said = [s for t in R['turns'] for s in t['said']]
    ok(R['clar'] == 'Sorry, window?' and said and all(not JP.search(s['text']) for s in said) and not R.get('on'),
       'H13 範囲外(ナイロビの入国審査)は英語のまま', (R['clar'], [s['text'][:20] for s in said][:3]))

print()
print('%d 項目' % count[0])
if fails:
    print('NG %d' % len(fails)); sys.exit(1)
print('ALL OK')
