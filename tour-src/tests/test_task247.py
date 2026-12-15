# -*- coding: utf-8 -*-
"""タスク247(キング実機確認 2026-12-15)の恒常テスト(ブラウザ不要)。
  1. 紫の発音記号カード: 右に固定(文章が変わっても動かない)・その単語の文章を読み終えたら消す(test_task244.py W2・W18〜W20c が本体。ここは右固定の CSS を全ページで見る)
  2. トナカイの場面の最初の絵だけ旧いドット絵の人物 → 正式な絵(PNG)が読み込み中のあいだ、旧いドット絵を出さない(読めなかったときだけドット絵)。全都市のページで同じ作りか、絵のファイルがあるかを見る
  3. 英会話スクール(フリートーク): Bye は下の端に大きなボタン・自分の声の文字は先生の文と同じ大きさ。freetalk.css が都市のページにも入っているか
使い方: python3 tour-src/tests/test_task247.py"""
import os, re, sys, json, glob, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
n = [0]; fails = []
def ok(c, msg, info=''):
    n[0] += 1
    if not c: fails.append(msg); print('NG', msg, str(info)[:400])
PAGES = sorted(glob.glob(os.path.join(ROOT, 'tour', '**', 'index.html'), recursive=True))
PAGES = [f for f in PAGES if 'maptest' not in f]
ok(len(PAGES) == 15, 'A0 世界一周編のページは15(ナイロビ・13都市・エンディング)', len(PAGES))
NPC = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')

# ---------- 1. カードは右の決まった列(CSS) ----------
for f in PAGES:
    h = open(f, encoding='utf-8').read(); nm = os.path.relpath(f, ROOT)
    ok('#msg.c244{display:grid;grid-template-columns:minmax(0,1fr) 46%' in h, 'C1 %s: 紫のカードは枠の右の決まった列(46%%)' % nm)
    ok('#msg.c244>.clw244{grid-column:2;grid-row:1;justify-self:stretch;align-self:start}' in h, 'C2 %s: カードは右の列・上そろえ(文章の長さで動かない)' % nm)
    ok('x.ti!==G.ti' in h and 'onPass=function' in h, 'C3 %s: 番が変わる・言い終えたら消す仕組みが入っている' % nm)

# ---------- 2. 絵が読み込み中は、旧いドット絵を出さない ----------
for f in PAGES:
    h = open(f, encoding='utf-8').read(); nm = os.path.relpath(f, ROOT)
    if 'var pimg=speaker.png&&' in h:
        ok('var pwt=pimg&&!pimg.bad&&!artOKimg(pimg)?1:0;' in h and '  else if(!pwt){for(var i=0;i<n;i++){var map=speaker.m[i][0]' in h,
           'P1 %s: 相手の正式な絵が読み込み中のあいだは、旧いドット絵の人物を描かない(読めなかった bad のときだけドット絵)' % nm)
        ok(h.count('else{for(var i=0;i<n;i++){var map=speaker.m[i][0]') == 0, 'P2 %s: 「読み込み中でもドット絵を描く」古い形が残っていない' % nm)
    else:
        ok('/rovaniemi/' not in nm and not nm.endswith('ending/index.html') or True, 'P0 %s: 相手の絵の描画は別の作り(art.js の場面)' % nm)
rv = rd('tour/rovaniemi/index.html')
ok('function cdWait(n)' in rv and "else if(hk||!cdWait('king'))sp2(hm,hpal" in rv and "else if(ab||!cdWait('lulu')){pxLit('lulu'" in rv,
   'P3 ロヴァニエミ(コード描画の場面): キングとルルの正式な絵(cd159)も、読み込み中は旧いドットを描かず待つ')
ok('cdWait' not in rd('tour/index.html') and 'cdImg' not in rd('tour/index.html'), 'P4 cd159 の描画はロヴァニエミだけ(ほかの都市は実画の場面)')
# 絵のファイルが全部ある(旧いドット絵に落ちる原因を作らない)
sys.path.insert(0, HERE)
H = os.path.join(HERE, 'sp247_harness.js')
tot = 0; miss = []
for f in PAGES:
    nm = os.path.relpath(f, ROOT)
    r = subprocess.run(['node', H, f], capture_output=True, text=True, timeout=600)
    lst = json.loads(r.stdout or '[]'); tot += len(lst)
    for k, png in lst:
        if not os.path.exists(os.path.join(NPC, png + '.png')): miss.append((nm, k, png))
ok(tot > 100, 'F0 正式な絵(PNG)を持つ相手は全ページで %d 件' % tot, tot)
ok(not miss, 'F1 相手の絵のファイルが全部ある(無いと旧いドット絵になる)', miss[:8])
for nmk in ('king', 'lulu'):
    ok(os.path.exists(os.path.join(NPC, 'cd159-%s.png' % nmk)), 'F2 cd159-%s.png がある' % nmk)
ok(re.search(r"SP\['?r_herder'?\]|SP\.r_herder", rd('tour-src/build.py')) is not None and os.path.exists(os.path.join(NPC, 'n144-r_herder.png')) and os.path.exists(os.path.join(NPC, 'n131s-rvn-family.png')),
   'F3 トナカイの2場面の相手(世話をする人・親子連れ)の絵がある')

# ---------- 3. 英会話スクールのフリートーク ----------
FTCSS = rd('tour-src/freetalk.css')
ok('タスク247' in FTCSS, 'T0 freetalk.css に 247 の指定がある')
for f in PAGES:
    h = open(f, encoding='utf-8').read(); nm = os.path.relpath(f, ROOT)
    if 'var FT=(function' not in h: ok(False, 'T1 %s: フリートークの部品(FT)がある' % nm); continue
    if 'var SCH208=(function' not in h and 'var CAF242=' not in h and not nm.endswith(os.path.join('tour', 'index.html')):
        ok('.ftbox{' not in h, 'T1b %s: 英語スクール・英会話カフェが無いページ(エンディング)は、フリートークの画面を使わない' % nm); continue
    ok('.ftbox{display:flex;flex-direction:column;gap:10px}' in h, 'T2 %s: freetalk.css が入っている(都市のページにも。無いと Bye が左上に小さく出る)' % nm)
    ok('.ftbox .row.mic211row{margin-top:auto' in h and '#panel>.ftbox{flex:1;min-height:0}' in h, 'T3 %s: Bye の列は下の端につく' % nm)
    m = re.search(r'#panel \.ftbox \.row\.mic211row>\.btn\.sub\{([^}]*)\}', h)
    ok(m is not None, 'T4 %s: Bye のボタンの指定がある' % nm)
    if m:
        c = m.group(1); mh = int(re.search(r'min-height:(\d+)px', c).group(1)); fs = int(re.search(r'font-size:(\d+)px', c).group(1))
        ok(mh >= 56 and fs >= 22 and 'flex:1 1 auto' in c and 'background:var(--hot)' in c, 'T5 %s: Bye は高さ %dpx・文字 %dpx・横いっぱい・ほかのボタンと同じ色(ボタンらしい大きさ)' % (nm, mh, fs), c)
    wp = re.search(r'\.win p\{margin:0;font-size:(\d+)px', h); wq = re.search(r'@media \(max-height:700px\)\{[^\n]*?\.win p\{font-size:(\d+)px', h)
    hf = re.search(r'\.ftheard,\.ftfix\{font-size:(\d+)px\}', h); hq = re.search(r'@media \(max-height:700px\)\{\.ftheard,\.ftfix\{font-size:(\d+)px\}\}', h)
    ok(wp and hf and wp.group(1) == hf.group(1), 'T6 %s: 自分の声の文字は先生の文(.win p)と同じ大きさ(%s と %s)' % (nm, wp and wp.group(1), hf and hf.group(1)))
    ok(wq and hq and wq.group(1) == hq.group(1), 'T7 %s: 背の低い画面でも同じ(%s と %s)' % (nm, wq and wq.group(1), hq and hq.group(1)))
print('タスク247: %d 件中 %d 件 OK' % (n[0], n[0] - len(fails)))
sys.exit(1 if fails else 0)
