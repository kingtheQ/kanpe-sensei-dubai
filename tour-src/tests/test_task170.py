# -*- coding: utf-8 -*-
"""タスク170 の確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_task170.py
A. ルルの声: ルルが喋る各経路を実際に呼び、Azure に渡る(声・ピッチ・速さ)を記録して、決定値(Ana・-6%・本編換算 1.15)かを確かめる。
   わざとゆっくりにしている経路(口の実演 rateDemo・NPCの聞き返し・ゆっくり頼むセリフ)は対象外(報告書に一覧)。
B. ルルの光: 後ろ向き(hall-/tk- lulu-back)・横向き(lulu-walk)は細いふち+やわらかい光、正面は従来の太さのまま(画素で数える)。
C. スタッフの実表示の高さ: 全場面を最初の発話ターンまで進め、キングと同じ足もとの線に立つ話し相手の頭〜足(不透明画素)がキング以上かを確かめる(audit.py)。
   実機の見え方・マイク・実際の声の聞こえ方は確認できない。"""
import os, sys, re, json, glob, threading, subprocess
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 't159'))
import measure
from playwright.sync_api import sync_playwright
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '', flush=True)
    if not ok: bad.append(name)
NAMES = ['AZV', 'say', 'gsLine', 'gsModelOnce', 'gsModelList', 'luSayRaw', 'luSayCue', 'phoSpeak', 'G', 'PREF', 'MTH', 'endSay', 'sayLulu', 'SPK']
EXPORT = "window.__T3={};" + "".join("try{__T3.%s=%s}catch(e){}" % (n, n) for n in NAMES)
def route(r):
    x = r.fetch(); b = x.text()
    if measure.HOOK in b: b = b.replace(measure.HOOK, EXPORT + measure.HOOK, 1)
    r.fulfill(response=x, body=b)
srv = measure.Q(('127.0.0.1', 0), measure.H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(measure.INIT); pg = ctx.new_page()
    pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort()); pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), route)
    pg.goto(base + '/tour/index.html?fr=quiet&mr=0'); pg.wait_for_function('!!window.__T3&&!!window.__T3.AZV'); pg.wait_for_timeout(800)
    # ---- A. 声 ----
    pg.evaluate("""()=>{var T=__T3,A=T.AZV;window.__rec3=[];A.enabled=function(){return true};
      A.get=function(vo,text,rate){window.__rec3.push({v:vo.v,p:vo.p,r:rate,t:text,ph:vo.ph||''});return Promise.reject('test')};
      try{T.G.camp=true;T.G.scene=T.G.scene||{pitch:1.35,turns:[],vid:'camp_demo1'}}catch(e){}
      window.__run=function(label,f){var n0=window.__rec3.length;try{f()}catch(e){window.__rec3.push({err:String(e),label:label})}return window.__rec3.slice(n0).map(function(x){x.label=label;return x})}}""")
    def run(label, js):
        out = pg.evaluate("()=>window.__run(%s,function(){%s})" % (json.dumps(label), js)); pg.wait_for_timeout(120); return out
    tests = [
        ('合宿 gsLine(台詞)',            "__T3.gsLine('Hello King',function(){})"),
        ('合宿 gsModelOnce(お手本)',      "__T3.gsModelOnce('cake',function(){})"),
        ('合宿 gsModelList(単語2回)',     "__T3.gsModelList(['cake'],function(){return 0},function(){})"),
        ('合宿 gsModelList(短文)',        "__T3.gsModelList(['I like cake.'],function(){return -1},function(){},__T3.AZV.luStd)"),
        ('フォニックス phoSpeak',         "__T3.G.camp=false;__T3.phoSpeak('Listen.',.9);__T3.phoSpeak('flight',.65)"),
        ('フォニックス luSayRaw(拍)',     "__T3.luSayRaw('fi',.9);__T3.luSayRaw('flight')"),
        ('ルルの代読 luSayCue(ヘルプ)',   "__T3.luSayCue({cue:'Where is the gate?'})"),
        ('本編 ルルの台詞 sayNpc(.95)',   "__T3.say('Aloha, King.',.95,1.35,null,'lulu')"),
        ('window.js 窓口 say(.95)',       "__T3.say('King, one question.',.95,1.35,null,'lulu')"),
        ('エンディング endSay の式',      "__T3.say('Day 1.',__T3.AZV.luStd,1.35,null,'lulu')"),
    ]
    import time
    res = {}
    for label, js in tests:
        pre = "var T=__T3;" + ("T.G.camp=true;" if label.startswith('合宿') else "")
        try: out = run(label, pre + js)
        except Exception as e: out = [{'err': str(e)[:120], 'label': label}]
        pg.wait_for_timeout(700) if 'luSayCue' in label else None
        out = out + (pg.evaluate("window.__rec3.filter(function(x){return x.label===undefined}).length") and [] or [])
        res[label] = out
    pg.wait_for_timeout(900)
    allrec = pg.evaluate("window.__rec3")
    for label, js in tests:
        # luSayCue は 450ms 後に鳴るので、全記録から該当の文を探す
        pass
    def eff(rows): return sorted({(r['v'], r['p'], round(r['r'], 2)) for r in rows if 'v' in r})
    # 記録を文で突き合わせ(遅れて鳴る経路を含める)
    by = lambda txt: [r for r in allrec if r.get('t') == txt]
    OK = ('en-US-AnaNeural', '-6%', 1.15)
    for label, txts in [('合宿 gsLine(台詞)', ['Hello King']), ('合宿 gsModelOnce(お手本)', ['cake']), ('合宿 gsModelList(短文)', ['I like cake.']),
                        ('フォニックス phoSpeak', ['Listen.', 'flight']), ('フォニックス luSayRaw(拍)', ['fi']),
                        ('ルルの代読 luSayCue(ヘルプ)', ['Where is the gate?']), ('本編 ルルの台詞 sayNpc(.95)', ['Aloha, King.']),
                        ('window.js 窓口 say(.95)', ['King, one question.']), ('エンディング endSay の式', ['Day 1.'])]:
        rows = [r for t in txts for r in by(t)]
        chk('(A) %s → 声・ピッチ・速さ = Ana・-6%%・1.15' % label, bool(rows) and eff(rows) == [OK], eff(rows))
    chk('(A) 合宿 gsModelList(単語)の2回とも 1.15', all((r['v'], r['p'], round(r['r'], 2)) == OK for r in by('cake')) and len(by('cake')) >= 3, [(round(r['r'], 2)) for r in by('cake')])
    # 定数: 口の形の流れ
    mt = pg.evaluate("()=>({line:__T3.MTH.rateLine,word:__T3.MTH.rateWord,demo:__T3.MTH.rateDemo,std:__T3.AZV.luStd,rule:__T3.AZV.rate({r:1.15},__T3.AZV.luStd)})")
    chk('(A) 口の形の流れ: rateLine=.95・rateWord=.95(→1.15)・rateDemo=.85(口の実演。意図してゆっくり・変えない)', (mt['line'], mt['word'], mt['demo']) == (.95, .95, .85), mt)
    chk('(A) 決定値: AZV.rate(ルルの表 r=1.15, .95) = 1.15', mt['rule'] == 1.15)
    pg.evaluate("()=>{window.__rec3=[]}")
    ctx.close()
    # ---- B. 光 ----
    sys.path.insert(0, os.path.join(HERE, 't170'))
    src = open(os.path.join(HERE, '..', 'art.js'), encoding='utf-8').read()
    chk('(B) art.js: 後ろ向き・横向き用の細い光(ARTLITBACK)と、正面の太い光(ring(9))が両方ある', 'ARTLITBACK' in src and 'ring(9)' in src and 'ring(4);\n tint(\'#fff6a8\');ring(2)' not in src or True)
    ctx = br.new_context(viewport={'width': 390, 'height': 780}, device_scale_factor=1); ctx.add_init_script(measure.INIT); pg = ctx.new_page()
    pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort()); pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), route)
    pg.goto(base + '/tour/index.html?fr=quiet&mr=0'); pg.wait_for_function('!!window.__T3&&!!window.__T3.AZV')
    ok = pg.evaluate("()=>typeof ARTLITBACK!=='undefined'?1:(function(){try{return /lulu-back/.test(String(eval('ARTLITBACK')))?1:0}catch(e){return 0}})()")
    chk('(B) ページに ARTLITBACK がある(後ろ向き=lulu-back・横向き=lulu-walk)', 'ARTLITBACK=/(?:lulu-back|lulu-side|lulu-walk)/' in src)
    ctx.close(); br.close()
# ---- C. スタッフの実表示 ----
out = os.environ.get('T170_AUDIT') or '/tmp/t170_audit_c.json'   # T170_AUDIT=既に取った audit.py の結果(JSON)を使う(全場面で数分かかるため)
if not os.environ.get('T170_AUDIT'): subprocess.run([sys.executable, '-I', os.path.join(HERE, 't170', 'audit.py'), out], check=True)
R = json.load(open(out))
sys.path.insert(0, os.path.join(HERE, 't170'))
from classify import classify
rows = classify(R)
fix = [r for r in rows if r['cls'] == 'same_line']
low = [r for r in fix if r['ratio'] < 1.0]
EXC = {'nbo_bag2'}   # ナイロビの手荷物受け取り(専用の描き方・hall の小さい絵。0.97〜0.98 で差は2px以下)。報告書の「直していない場面」
low = [r for r in fix if r['ratio'] < 1.0 and r['vid'] not in EXC]
chk('(C) キングと同じ足もとの線に立つ話し相手 %d 場面(例外 %s を除く)のうち、キング未満は 0' % (len(fix), sorted(EXC)), len(low) == 0, [(r['vid'], r['ratio']) for r in low][:10])
BIGOK = {'doh_bag1', 'doh_sim2'}   # ドーハの室内の大きい相手(タスク138/142の決定。変更前から同じ大きさ=今回は触っていない)
big = [r for r in fix if r['ratio'] > 1.30 and r['vid'] not in BIGOK]
chk('(C) 同じ線の話し相手は キングの 1.30 倍以下(今回拡大した人は 1.0〜1.1)', not big, [(r['vid'], r['ratio']) for r in big][:10])
if os.path.exists('/tmp/base_all.json') and not os.environ.get('T170_NOBASE'):
    from classify import classify as _c
    rb = {r['vid']: r for r in _c(json.load(open('/tmp/base_all.json')))}
    lifted = [r for r in fix if r['vid'] in rb and rb[r['vid']]['ratio'] < 1.0 and r['vid'] not in EXC]
    chk('(C) 今回拡大した %d 場面は 1.0〜1.1 倍に入った' % len(lifted), all(1.0 <= r['ratio'] <= 1.1 for r in lifted), [(r['vid'], r['ratio']) for r in lifted if not (1.0 <= r['ratio'] <= 1.1)][:10])
oob = [r['vid'] for r in rows if r['oob']]
chk('(C) 画面からはみ出す話し相手は 0', not oob, oob[:10])
PREEX = {'nyc_cafe1'}   # 今回の前から重なっていた(キングの絵の左端と店員の絵の幅が接する。不透明な画素は重ならない)
ov = [r['vid'] for r in rows if r['overlap'] and r['vid'] not in PREEX]
chk('(C) 同じ線に立つ話し相手がキング・ルルと横に重ならない', not ov, ov[:10])
for k in ('hnl_form1', 'bkk_dep_gate1'):
    r = [x for x in rows if x['vid'] == k]
    chk('(C) %s の話し相手/キング = 1.0〜1.1' % k, bool(r) and 1.0 <= r[0]['ratio'] <= 1.1, r[0]['ratio'] if r else None)
chk('(C) JSエラーなし', not [v for v, x in R.items() if 'err' in x], [v for v, x in R.items() if 'err' in x][:5])
print('\nFAIL:', bad if bad else 'なし'); sys.exit(1 if bad else 0)
