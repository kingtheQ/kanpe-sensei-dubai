# -*- coding: utf-8 -*-
"""タスク213(恒常テスト・ブラウザ不要): キングの実機フィードバック 2026-12-14 の4点。
  A マイク: 211 の「場面の絵の右下」をやめる。大きさ 88→64px。キング追加(2026-12-14): 固定サイズ・いつも画面の右下(カンペのカードの中には置かない)。場所と大きさをブラウザで測るのは test_task213b.py
  B 先生との会話(英語スクール30場面・ナイロビのカフェの先生の誘い): 選択肢は読み上げない。選んだらすぐ先生の一言へ(見本の音声・自分の発音なし)
  C 教室の人物と机の釣り合い: キング・ルル・先生を1.4倍。先生を選ぶ画面は絵を切り取らず(1536:960)、先生は場面と同じ倍率・足もとの線
  D 会話の間合い: 間(ms)は GAP213 の1か所。元の値より短い。古い待ち時間の書き方が残っていない。node で gap213 を動かす
  E 「復習」「テスト」「測定」を画面に出さない(213で足した文字)。ドバイ版・グアム版は変えない
  実機の見え方・聞こえ方(間合いの気持ちよさ、マイクの押しやすさ)はブラウザが無いので確かめられない。
  実行: python3 -I -B tour-src/tests/test_task213.py(先に python3 tour-src/build.py)"""
import glob, json, os, re, subprocess, sys
sys.dont_write_bytecode = True
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = os.path.join(ROOT, 'tour-src')
sys.path.insert(0, SRC)
fails = []
def ok(c, m):
    print(('OK   ' if c else 'FAIL ') + m)
    if not c: fails.append(m)
def rd(*p): return open(os.path.join(ROOT, *p), encoding='utf-8').read()
PAGES = sorted(p for p in glob.glob(os.path.join(ROOT, 'tour', '**', 'index.html'), recursive=True) if '/maptest/' not in p)
PG = dict((os.path.relpath(p, ROOT), open(p, encoding='utf-8').read()) for p in PAGES)
CITY = [k for k in PG if not k.endswith('ending/index.html')]
ok(len(CITY) == 14, 'ページ: 羽田(ナイロビ)＋13都市 %d' % len(CITY))

# ---- A マイク ----
for k, s in PG.items():
    if 'function place(t,b){' not in s: continue
    i = s.index('function place(t,b){'); body = s[i:s.index('\n window.addEventListener', i)]
    ok(body.startswith("function place(t,b){if(fix213(b))return;document.body.classList.remove('micstage');var c=t&&t.closest&&t.closest('.microw')?document.querySelector('#panel>.cue:not(.ovf)')")
       and 'scWrap' not in body and "add('micstage')" not in body and "bd.add('micfix')" in s, 'A1 %s: マイクはいつも画面の右下(キング追加 2026-12-14: 固定サイズ・固定の場所。fix213 が先にかかる)。場面の絵の右下・カンペのカードの中には置かない' % k)
    a = s.find('#micFab{width:88px;height:88px'); b = s.find('#micFab{width:64px;height:64px}')
    ok(b > a > 0, 'A2 %s: マイクの大きさ 64px(211 の 88px より後に書いて上書き)' % k)
css = rd('tour-src', 'ui213.css')
ok('padding-right:76px' in css and 'right:78px' in css, 'A3 ボタンの列・聞き取りの字がマイク(64px)に重ならない余白')

# ---- B 先生との会話 ----
import teacher_data as TD, data
sch = [x for x in data.D if x.get('school')]
ok(len(sch) == 30 and all(re.fullmatch(r'[a-z]{3}_sch_[fm]\d\d', x['id']) for x in sch), 'B1 スクールの場面 30(school=1)')
for k in CITY:
    s = PG[k]; ids = re.findall(r'"([a-z]{3}_sch_[fm]\d\d)":\{', s)
    if not ids: continue
    bad = [v for v in ids if not re.search(r'"%s":\{[^{}]*?"school":\s*1' % v, s) and not re.search(r'"%s":\{(?:[^{}]|\{[^{}]*\}|\[[^\[\]]*\])*?"school":\s*1' % v, s)]
    ok(not bad, 'B2 %s: 先生の場面 %d に school の印がページに入っている %s' % (k, len(ids), bad[:3]))
cj = rd('tour-src', 'cards.js')
ok('function sch213(){var S=G.scene;return !!(S&&S.d&&S.d.school)}' in cj, 'B3 先生の場面の見分け sch213')
# タスク240(キング 2026-12-15「選択肢は全ての国・全ての場面で文字だけ見せ、1つずつ発音させない」): 先生の場面だけでなく全場面で読み上げをやめたので、読み上げの輪(rd)そのものが無いことを見る
i = cj.index('function arrowOpts(T){'); ao = cj[i:cj.index('\nfunction ', i + 10)]
ok('function rd(i)' not in ao and 'say(' not in ao, 'B4 先生の場面では ▶の選択肢を読み上げない(タスク240で全場面とも読み上げない)')
m = re.search(r"else\{T\.rep=o\.rep;T\.pay=o\.pay\}(.{0,200})", cj, re.S)
ok(m and re.search(r"if\(sch213\(\)&&!o\.then\)\{G\.phase='pass';G\.tries=0;clearPanel\(\);later\([^;]*'pick',0[^;]*advance\);return\}", m.group(1)),
   'B5 先生の場面で選んだら、見本・発音なしで すぐ先生の一言へ(advance)')
fj = rd('tour-src', 'freetalk.js'); i = fj.index('function showChoice(){'); sc = fj[i:fj.index('function declined', i)]
ok('say(' not in sc and 'addEventListener' in sc, 'B6 カフェの先生の誘い(はい/いいえ)も読み上げない。押せばすぐ進む')
for k in CITY:
    if 'nbo_sch_' in PG[k] or 'sch213' in PG[k]:
        ok('function rd(i)' not in PG[k] and "if(sch213()&&!o.then)" in PG[k], 'B7 %s: 生成ページに B4・B5 が入っている' % k)

# ---- C 教室の人物と机 ----
sj = rd('tour-src', 'school208.js')
ok("lulu:{n:'hall-lulu-back',x:330,by:936,w:181,h:280,sh:80},king:{n:'hall-king-back',x:560,by:936,w:207,h:347,sh:109}" in sj,
   'C1 教室のキング 207×347・ルル 181×280(1.4倍)、足もとの影つき')
ok(abs(TD.KING_HEAD - 54 * 347 / 114.0) < 1e-9, 'C2 先生の倍率の元(キングの頭)も 347 の高さから')
from PIL import Image
k0 = Image.open(os.path.join(ROOT, 'tour', 'assets', 'art', 'npc', 'hall-king-back.png'))
ok(round(k0.width * 347 / k0.height) in (206, 207, 208), 'C3 キングの縦横比は素材のまま(%dx%d)' % k0.size)
css8 = re.search(r"var CSS='(.*?)';\n", sj, re.S).group(1)
ok('cover' not in css8 and 'aspect-ratio:1536/960' in css8 and 'background-size:100% 100%' in css8, 'C4 先生を選ぶ画面: 教室の絵を切り取らない(1536:960のまま)')
ok("#sch208 .st8{position:absolute;bottom:2.5%" in css8 and "im.naturalHeight*z/960*100" in sj, 'C5 先生を選ぶ画面: 先生は場面と同じ足もとの線(936/960)・同じ倍率')
ok("o.className='opt';r.appendChild(o)" in sj, 'C6 先生を選ぶ画面: 選択肢は絵の下(絵の上に重ねない)')

# ---- D 間合い ----
import importlib.util
bp = rd('tour-src', 'build.py')
g = re.search(r"GAP213 = dict\((.*?)\)\ndef gap213_patches", bp, re.S).group(1)
G = dict((k, (None if a == 'None' else int(a), int(b))) for k, a, b in re.findall(r"(\w+)=\((None|\d+), (\d+)\)", g))
ok(set(G) == {'cue', 'mic', 'live', 'ok', 'rep', 'sent', 'sample', 'opt', 'pick'}, 'D1 間の表(GAP213) 9項目')
ok(all(v[0] is None or v[1] < v[0] for v in G.values()), 'D2 どの間も元の値より短い ' + ', '.join('%s %s→%s' % (k, v[0], v[1]) for k, v in G.items()))
ok(G['cue'][1] + G['mic'][1] <= 250, 'D3 相手が言い終わってからマイクが開くまで %dms(元 750ms)' % (G['cue'][1] + G['mic'][1]))
OLD = ["later(250,showCue)", "later(500,function(){if(G.kick)", "later(350,advance)", "later(300,function(){if(G.phase==='opts')",
       "later(1500,function(){if(rec===r&&listening&&act.classList.contains('prep'))micLive(act)})}c", "(t,.95,G.scene.pitch,cb)},function(){later(450,advance)}"]
for k, s in PG.items():
    gm = re.search(r'var GAP213=(\{[^}]*\});function gap213\(k,d\)', s)
    left = [o for o in OLD if o in s]
    ok(gm and json.loads(gm.group(1)) == dict((x, v[1]) for x, v in G.items()) and not left, 'D4 %s: 間の表が入り、古い待ち時間が残っていない %s' % (k, left))
    used = set(re.findall(r"gap213\('(\w+)'", s))
    ok(used <= set(G), 'D5 %s: 使っている間の名前はすべて表にある %s' % (k, sorted(used - set(G))))
    ok(s.index('var GAP213=') < s.index('function later(ms,fn){') if 'var GAP213=' in s else False, 'D6 %s: 表は later より前に定義' % k)
for f in ('cards.js', 'conv.js', 'window.js', 'ui197.js', 'freetalk.js', 'diag.js'):
    t = rd('tour-src', f)
    ok(not re.search(r"(?<![?.])\bgap213\(", re.sub(r"window\.gap213\?gap213\(", '', t)), 'D7 %s: 表が無いページでも止まらない(window.gap213 を確かめてから使う)' % f)
js = re.search(r"(var GAP213=\{[^}]*\};function gap213\(k,d\)\{[^}]*\})", PG['tour/index.html']).group(1)
r = subprocess.run(['node', '-e', js + ";console.log(JSON.stringify([gap213('cue',250),gap213('mic',500),gap213('pick',9),gap213('nope',777)]))"], capture_output=True, text=True, timeout=30)
ok(r.returncode == 0 and json.loads(r.stdout) == [G['cue'][1], G['mic'][1], 0, 777], 'D8 node: gap213 が表の値を返し、表に無い名前は元の値のまま %s' % r.stdout.strip())

# ---- E ----
NG = ['復習', 'テスト', '測定']
vis = css + ''.join(re.findall(r"'([^']*)'", re.sub(r'/\*.*?\*/', '', sj, flags=re.S)))
ok(not any(w in vis for w in NG), 'E1 213で触った画面の文字に「復習」「テスト」「測定」がない')
for f in ('dubai/index.html', 'guam/index.html'):
    p = os.path.join(ROOT, f)
    if os.path.exists(p): ok('gap213' not in rd(f) and 'ui213' not in rd(f), 'E2 %s は変えない' % f)

print('\n失敗 %d' % len(fails), fails)
sys.exit(1 if fails else 0)
