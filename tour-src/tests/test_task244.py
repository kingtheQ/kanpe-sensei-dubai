# -*- coding: utf-8 -*-
"""タスク244(キング 2026-12-15)の恒常テスト(ブラウザ不要)。
  2.「「マップにもどる」ボタンは日本語の文字をやめ、地図のマークや記号だけにしてください。全場面でそろえてください。」
  4.「紫色で聞き返された単語は、次の発音場面でその単語だけを画面のどこかに出し、発音記号も添えてください。口の形を作りやすくするためです。例：slowly が何度やっても通らなかった。」
  M 「マップにもどる」: 場面の左上のボタン(239)と、ロビー・賢者の広間のメニューの行。15ページとも、地図の絵だけ(日本語の文字なし)・読み上げの名前は残す・押すと国の地図。
  W 聞き返された単語のカード(キングの実機確認 2026-12-15 で出し方を変えた):
    「相手が紫で聞き返したその場面で、聞き返しの文字の右隣に、大きめに表示する」「発音する場面でも見える位置に置く」
    「同じ会話の中で別の単語を間違えたら、前のカードは消えて新しい単語のカードに入れ替わる」「会話が終わったら消える」「全場面で同じ出し方」
    生成ページを node で動かし(clw244_harness.js)、聞き返し→その場で紫の文字の右(メッセージ枠の中)に単語と発音記号→言い直す番・同じ会話のあとの番でも出たまま→
    同じ単語なら1枚のまま・別の単語なら入れ替わる→会話が終わると消える→次の会話には出ない→途中でマップにもどると消える、を15ページで見る。保存キーは増やさない。
使い方: python3 tour-src/tests/test_task244.py"""
import os, re, sys, json, glob, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
n = [0]; fails = []
def ok(c, msg, info=''):
    n[0] += 1
    if not c: fails.append(msg); print('NG', msg, str(info)[:400])
JA = re.compile(r'[ぁ-んァ-ヶ一-龥]')
PAGES = sorted(f for f in glob.glob(os.path.join(ROOT, 'tour', '**', 'index.html'), recursive=True) if 'id="exitBtn"' in open(f, encoding='utf-8').read())
ok(len(PAGES) == 15, 'M0 場面のある tour のページは15(羽田・ナイロビ・13都市・エンディング)', len(PAGES))
SVG = rd('tour-src/map244.svg').strip()
ok(SVG.startswith('<svg') and 'aria-hidden="true"' in SVG and not JA.search(SVG) and '<text' not in SVG, 'M1 地図の絵(map244.svg)は絵だけ(文字なし・読み上げでは読まない)')
U239, U244 = rd('tour-src/ui239.css').strip(), rd('tour-src/ui244.css').strip()
r244 = re.search(r'#sceneView \.stage #exitBtn\.b239\.m244\{([^}]*)\}', U244).group(1)
H = int(re.search(r'height:(\d+)px', r244).group(1)); W = int(re.search(r'min-width:(\d+)px', r244).group(1))
ok(H >= 38 and W >= 44, 'M2 ボタンは高さ %dpx・幅 %dpx 以上(指で押せる大きさ。239 の 34px より大きく)' % (H, W))
ok(6 + H < 56, 'M3 チェックモードの CHECK の札(上から 56px〜)とボタン(〜%dpx)は重ならない' % (6 + H))
for f in PAGES:
    h = open(f, encoding='utf-8').read(); nm = os.path.relpath(f, ROOT)
    m = re.search(r'<button id="exitBtn"[^>]*>(.*?)</button>', h, re.S)
    b = m.group(0) if m else ''
    ok('class="b239 m244"' in b and 'aria-label="マップにもどる"' in b, 'M4 %s: 左上のボタンは 244 の形で、読み上げの名前「マップにもどる」は残る' % nm, b[:200])
    vis = re.sub(r'<[^>]+>', '', m.group(1) if m else 'x')
    ok(vis == '◀' and not JA.search(vis), 'M5 %s: ボタンに見える文字は ◀ だけ(日本語の文字なし)' % nm, vis)
    ok(SVG in b, 'M6 %s: ボタンの絵は map244.svg と同じ' % nm)
    ok(h.count("item('マップに もどる',0,function(){showMap()});map244Item(box.lastChild);") == 1 and 'function map244Item' in h,
       'M7 %s: ロビー・賢者の広間のメニューの「マップに もどる」も地図の絵にする(押すと showMap=国の地図のまま)' % nm)
    js = re.search(r'var MAP244_SVG=("(?:[^"\\]|\\.)*");', h)
    ok(js is not None and json.loads(js.group(1)) == SVG, 'M8 %s: メニューの絵もボタンと同じ絵' % nm)
    i239, i244 = h.find(U239), h.find(U244)
    ok(i239 > 0 and i244 > i239, 'M9 %s: ui244.css が入っていて、ui239.css のあと(あとに書いたものが勝つ)' % nm)
    ok(h.count('/*CLW244IPA*/') == 0 and re.search(r'var CLW244_IPA=\{"', h) is not None, 'M10 %s: 発音記号の表(CLW244_IPA)が入っている' % nm)
ok('innerHTML=MAP244_SVG' in rd('tour-src/ui244.js') and "setAttribute('aria-label','マップにもどる')" in rd('tour-src/ui244.js'),
   'M11 メニューの行は文字の span を絵に置きかえ、読み上げの名前「マップにもどる」を付ける')

# ---------- W: 聞き返された単語のカード ----------
U = rd('tour-src/ui244.js')
C = re.sub(r'/\*.*?\*/', '', U244, flags=re.S)
ok('.clw244' in C and '#sceneView .stage .clw244' not in C and 'position:absolute' not in C.split('#msg.c244', 1)[-1], 'W1 カードはメッセージ枠(#msg)の中に並べる(舞台の右上の小さい札はやめた)')
g = re.search(r'#msg\.c244\{([^}]*)\}', C).group(1)
ok('display:grid' in g and 'minmax(0,1fr) 46%' in g and 'align-items:start' in g,
   'W2 枠の中を2列: 左=本文(紫の聞き返しの文字・相手の台詞)、右=カード(右の列は枠の46%の決まった幅。文章が変わっても動かない=右固定・上そろえ)', g)
ok(re.search(r'#msg\.c244>#msgText\{grid-column:1;grid-row:1', C) and re.search(r'#msg\.c244>\.clw244\{grid-column:2;grid-row:1', C) and re.search(r'#msg\.c244>\.lu223\{grid-column:1/-1;grid-row:2', C),
   'W3 本文とカードは同じ段、羽田のルルの一言(.lu223)は下の段')
bw = int(re.search(r'#msg>\.clw244 b\{[^}]*font-size:(\d+)px', C).group(1)); iw = int(re.search(r'#msg>\.clw244 \.ip\{[^}]*font-size:(\d+)px', C).group(1))
ok(bw >= 28 and iw >= 20, 'W4 大きめ: 単語 %dpx・発音記号 %dpx(前の札は 18px・14px。本文は 19〜27px)' % (bw, iw))
ok('#c79bff' in C and 'pointer-events:none' in C, 'W5 ふちは聞き返しの紫(141 の .clw と同じ色)・押しても何も起きない')
ok('localStorage' not in U and 'storeSave' not in U, 'W6 保存しない(保存キー・保存の記録を増やさない)')
ok(not JA.search(re.sub(r'/\*.*?\*/', '', re.sub(r"setAttribute\('aria-label','[^']*'\)", '', U), flags=re.S)), 'W7 画面に出す文字に日本語は無い(英語の単語と発音記号だけ。読み上げの名前を除く)')
ok('onPass=function' in U and 'advance=function' in U and 'x.ti!==G.ti' in U and 'ti:G.ti' in U, 'W8a 文章を言い終えたとき(onPass・advance)と、番が変わったとき(x.ti!==G.ti)に消す')
ok(U.count('onClarify=function') == 1 and 'finally{try{clw244Set(tgt)}' in U, 'W8 全場面で同じ出し方: 聞き返し(onClarify)の1か所から出す(紫の文字を出したあとで、その右に置く)')
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import clw244_ipa
ok(clw244_ipa.word('slowly') == 'ˈsloʊli', 'W9 slowly の発音記号は /ˈsloʊli/(cmudict。語末の弱い IY は i)', clw244_ipa.word('slowly'))
TOTAL_NO = set()
for f in PAGES:
    nm = os.path.relpath(f, ROOT)
    r = subprocess.run(['node', os.path.join(HERE, 'clw244_harness.js'), f, 'auto'], capture_output=True, text=True, timeout=900)
    if r.returncode != 0: print(r.stderr[-1500:]); ok(False, 'W10 %s: 動かせた' % nm); continue
    o = json.loads(r.stdout)
    ok(not o['errs'] and o['hook'] and o['wrapped'] == [True, True, True, True], 'W10 %s: 動かせた・聞き返し・自分の番・会話の終わり・マップ/次の会話に 244 がつながっている' % nm, o.get('wrapped'))
    ok(o.get('ipaSlowly') == '/ˈsloʊli/', 'W11 %s: slowly → /ˈsloʊli/' % nm, o.get('ipaSlowly'))
    if not o['places']:
        ok('ending' in nm, 'W12 %s: 場所が無いのはエンディングだけ' % nm); continue
    cv = o.get('cover', {}); TOTAL_NO.update(cv.get('no', []))
    ok(cv.get('n', 0) > 100 and len(cv.get('no', [])) <= max(15, cv['n'] // 25), 'W13 %s: 自分の番の単語 %d語のうち、発音記号が無いのは %d語(固有名詞など)' % (nm, cv.get('n', 0), len(cv.get('no', []))), cv.get('no'))
    S = dict((x['name'], x) for x in o['steps'])
    def cw(k): c = S[k]['card']; return (c['w'], c['ip']) if c and c['n'] == 1 and c['afterText'] and S[k]['c244'] else None
    tag = '%s(%s)' % (nm, ', '.join(o['places']))
    ok(S['enter1'].get('enter') == 'ok' and S['enter1']['card'] is None, 'W14 %s: 聞き返される前はカードなし' % tag, S['enter1'])
    ok(cw('clarified') == ('slowly', '/ˈsloʊli/'), 'W15 %s: 聞き返されたその場で、紫の文字のすぐ右(メッセージ枠の中)に slowly /ˈsloʊli/ が出る' % tag, S['clarified'])
    c = S['clarified']['card']
    ok(c and c['role'] == 'note' and c['lang'] == 'en' and c['ipCls'] == 'ip', 'W16 %s: カードは英語の単語(lang=en)と発音記号' % tag)
    ok(cw('retry') == ('slowly', '/ˈsloʊli/'), 'W17 %s: 言い直して発音する番でも出たまま' % tag, S['retry'])
    ok(cw('same-word') == ('slowly', '/ˈsloʊli/'), 'W19 %s: 同じ単語がまた聞き返されてもカードは1枚' % tag, S['same-word'])
    ok(cw('other-word') == ('water', '/ˈwɔːtɚ/'), 'W20 %s: 同じ会話で別の単語を聞き返されたら、前のカードは消えて新しい単語(water)のカードに入れ替わる' % tag, S['other-word'])
    ok(S['passed']['card'] is None and not S['passed']['c244'], 'W20a %s: その単語の文章を言い終えたら(onPass)消える' % tag, S['passed'])
    ok(cw('clarified-again') == ('water', '/ˈwɔːtɚ/'), 'W20b %s: 言い終えたあとに聞き返されたら、また出る' % tag, S['clarified-again'])
    ok(S['next-turn']['card'] is None and not S['next-turn']['c244'], 'W18 %s: 次の番に進んだら持ち越さない(ずっと出しておかない)' % tag, S['next-turn'])
    ok(cw('turn2-clarified') == ('slowly', '/ˈsloʊli/'), 'W18a %s: 次の番で聞き返されたら、その番だけ出る' % tag, S['turn2-clarified'])
    ok(S['advanced']['card'] is None and not S['advanced']['c244'], 'W20c %s: ルルが代わりに言って進む(advance)ときも消える' % tag, S['advanced'])
    ok(S['finish1']['card'] is None and not S['finish1']['c244'], 'W21 %s: 会話が終わったら消える' % tag, S['finish1'])
    ok(S['enter2'].get('enter') == 'ok' and S['enter2']['card'] is None, 'W22 %s: 次の会話には前の会話のカードは出ない' % tag, S['enter2'])
    ok(cw('clar2') is not None and S['map-mid']['card'] is None and S['enter2b']['card'] is None, 'W23 %s: 会話の途中でマップにもどったら消え、もう一度入っても出ない' % tag)
    ok(not [k for k in o['lsKeys1'] if k not in o['lsKeys0'] and k != 'kanpe-tour-save-v1'], 'W24 %s: 244 の保存キーは無い' % tag, o['lsKeys1'])
print('タスク244: %d 件中 %d 件 OK' % (n[0], n[0] - len(fails)))
print('  発音記号が無い単語(全ページ):', ' '.join(sorted(TOTAL_NO)))
sys.exit(1 if fails else 0)
