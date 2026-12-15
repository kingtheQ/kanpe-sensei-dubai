# -*- coding: utf-8 -*-
"""タスク244(キング 2026-12-15)の恒常テスト(ブラウザ不要)。
  2.「「マップにもどる」ボタンは日本語の文字をやめ、地図のマークや記号だけにしてください。全場面でそろえてください。」
  4.「紫色で聞き返された単語は、次の発音場面でその単語だけを画面のどこかに出し、発音記号も添えてください。口の形を作りやすくするためです。例：slowly が何度やっても通らなかった。」
  M 「マップにもどる」: 場面の左上のボタン(239)と、ロビー・賢者の広間のメニューの行。15ページとも、地図の絵だけ(日本語の文字なし)・読み上げの名前は残す・押すと国の地図。
  W 聞き返された単語: 生成ページを node で動かし(clw244_harness.js)、聞き返し→同じ番には出ない→次の番から舞台の右上に単語と発音記号→
    聞き返された場面のつづきと、次の発音の場面の終わりまで出る→その場面が終わると消える、を15ページで見る。保存キーは増やさない。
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

# ---------- W: 聞き返された単語 ----------
U = rd('tour-src/ui244.js')
ok('pointer-events:none' in U244 and '.clw244' in U244 and 'right:calc(6px' in U244 and 'top:calc(6px' in U244, 'W1 札は舞台の右上(左上のマップにもどると反対)・押しても何も起きない(場面のタップのじゃまをしない)')
ok('#c79bff' in U244, 'W2 札のふちは聞き返しの紫(141 の .clw と同じ色)')
ok('localStorage' not in U and 'storeSave' not in U, 'W3 保存しない(保存キー・保存の記録を増やさない)')
ok(not JA.search(re.sub(r'/\*.*?\*/', '', re.sub(r"setAttribute\('aria-label','[^']*'\)", '', U), flags=re.S)), 'W4 画面に出す文字に日本語は無い(英語の単語と発音記号だけ。読み上げの名前を除く)')
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import clw244_ipa
ok(clw244_ipa.word('slowly') == 'ˈsloʊli', 'W5 slowly の発音記号は /ˈsloʊli/(cmudict。語末の弱い IY は i)', clw244_ipa.word('slowly'))
TOTAL_NO = set()
for f in PAGES:
    nm = os.path.relpath(f, ROOT)
    r = subprocess.run(['node', os.path.join(HERE, 'clw244_harness.js'), f, 'auto'], capture_output=True, text=True, timeout=900)
    if r.returncode != 0: print(r.stderr[-1500:]); ok(False, 'W6 %s: 動かせた' % nm); continue
    o = json.loads(r.stdout)
    ok(not o['errs'] and o['hook'] and o['wrapped'] == [True, True, True], 'W6 %s: 動かせた・聞き返し(onClarify)・自分の番(showCue)・場面の終わり(finishScene)に 244 がつながっている' % nm, o.get('wrapped'))
    ok(o.get('ipaSlowly') == '/ˈsloʊli/', 'W7 %s: slowly → /ˈsloʊli/' % nm, o.get('ipaSlowly'))
    if not o['places']:
        ok('ending' in nm, 'W8 %s: 場所が無いのはエンディングだけ' % nm); continue
    cv = o.get('cover', {}); TOTAL_NO.update(cv.get('no', []))
    ok(cv.get('n', 0) > 100 and len(cv.get('no', [])) <= max(15, cv['n'] // 25), 'W9 %s: 自分の番の単語 %d語のうち、発音記号が無いのは %d語(固有名詞など)' % (nm, cv.get('n', 0), len(cv.get('no', []))), cv.get('no'))
    S = dict((s['name'], s) for s in o['steps'])
    def shown(k): b = S[k]['box']; return [i['w'] for i in b['items']] if b and not b['hidden'] else []
    def ips(k): b = S[k]['box']; return [i['ip'] for i in b['items']] if b and not b['hidden'] else []
    tag = '%s(%s)' % (nm, ', '.join(o['places']))
    ok(S['enter1'].get('enter') == 'ok' and S['clarified']['q'] == ['slowly'], 'W10 %s: 紫で聞き返されると、言うはずだった単語(slowly)を覚える' % tag, S['clarified'])
    ok(shown('same-turn') == [], 'W11 %s: 聞き返されたその番には出さない' % tag, S['same-turn'])
    ok(shown('next-turn') == ['slowly'] and ips('next-turn') == ['/ˈsloʊli/'], 'W12 %s: 次の自分の番に、単語だけと発音記号(slowly /ˈsloʊli/)を出す' % tag, S['next-turn'])
    b = S['next-turn']['box']
    ok(b and b['role'] == 'note' and all(i['lang'] == 'en' for i in b['items']), 'W13 %s: 札は英語の単語(lang=en)' % tag)
    ok(shown('next-turn-2') == ['water', 'slowly'], 'W14 %s: 同じ単語が何度聞き返されても1つ・新しい順' % tag, S['next-turn-2'])
    ok(shown('finish1') == [] and S['finish1']['q'] == ['water', 'slowly'], 'W15 %s: 聞き返された場面が終わると札は隠れるが、単語は次の発音場面のために残る' % tag, S['finish1'])
    ok(S['enter2'].get('enter') == 'ok' and shown('scene2-cue0') == ['water', 'slowly'], 'W16 %s: 次の発音場面の最初の番から出る' % tag, S['scene2-cue0'])
    ok(shown('map-mid') == [] and shown('scene2b-cue0') == ['water', 'slowly'], 'W17 %s: 途中でマップにもどると隠れ、次に入った発音場面でまた出る(終わるまでは消えない)' % tag)
    ok(S['finish2']['q'] == [] and shown('finish2') == [], 'W18 %s: 次の発音場面が終わると消える' % tag, S['finish2'])
    ok(shown('scene3-cue0') == [], 'W19 %s: その次の場面にはもう出ない' % tag, S['scene3-cue0'])
    ok(not [k for k in o['lsKeys1'] if k not in o['lsKeys0'] and k != 'kanpe-tour-save-v1'], 'W20 %s: 244 の保存キーは無い' % tag, o['lsKeys1'])
print('タスク244: %d 件中 %d 件 OK' % (n[0], n[0] - len(fails)))
print('  発音記号が無い単語(全ページ):', ' '.join(sorted(TOTAL_NO)))
sys.exit(1 if fails else 0)
