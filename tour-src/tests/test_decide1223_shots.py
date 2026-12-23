# -*- coding: utf-8 -*-
"""2026-12-23(恒常テスト・実ブラウザ): 本番テスト直しパックの決めごと5つ(キング「おすすめどおりで進める」)を画面で確かめ、390px幅で写す。
  A 水晶の録音の場面(ナイロビ・点検モード): 推し案の4行(window_data.CRYS_JP_TEXT)とルルの合いの手(CRYS_LU)が画面に出る。見出しは「水晶にあずける声(日本語)」
  B 豆知識の夢(ドーハ): 夢の最初に賢者の英語と日本語の字幕(conv_data.DREAM_TIP1221 の DOH)
  C 鉄道の区間の途中(チューリッヒ→フランクフルト・フランクフルト→ロンドン): 線路が伸びるだけで、飛行機の絵は出ない
  画面に「復習」「テスト」「測定」が出ない。
  写した画面(390px幅): ci-results/decide1223-shots/。手元: python3 -I -B tour-src/tests/test_decide1223_shots.py [出力フォルダ]"""
import os, re, sys, json, time
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zurfra1217_lib import serve, ROOT
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import window_data as WD, conv_data as CD
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'ci-results', 'decide1223-shots')
os.makedirs(OUT, exist_ok=True)
from playwright.sync_api import sync_playwright
bad = []; n = [0]
def chk(m, ok, v=''):
    n[0] += 1
    print(('OK  ' if ok else 'NG  ') + m, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(m + ' ' + str(v)[:160].replace('\n', ' '))
NG = ('復習', 'テスト', '測定')
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
LEGS = [['HND','NBO'],['NBO','DOH'],['DOH','RVN'],['RVN','ATH'],['ATH','FCO'],['FCO','ZRH'],['ZRH','FRA'],['FRA','LON'],['LON','LIS'],['LIS','JFK'],['JFK','HNL'],['HNL','AKL'],['AKL','SYD'],['SYD','SIN'],['SIN','BKK'],['BKK','HND']]
def legs(nf): return [{'i': i, 'fr': a, 'to': b, 'd': None, 'f': 1 if i < nf else 0, 'l': 1 if i < nf else 0} for i, (a, b) in enumerate(LEGS)]
HOOK = "requestAnimationFrame(frame);\n})();"
EXPO = "window.__S1223={save:save};"   # 夢の前に「最初の夢(229)は済んだ」記録をページの中の save に直接つける
def hooked(route):
    r = route.fetch(); b = r.text()
    route.fulfill(response=r, body=b.replace(HOOK, EXPO + HOOK, 1) if HOOK in b else b)
def txt(q): return q.evaluate("()=>document.body.innerText")
def scene_txt(q): return q.evaluate("()=>{var a=document.querySelector('.crys'),m=document.getElementById('msg'),p=document.getElementById('panel');return [a?a.innerText:'',m?m.innerText:'',p?p.innerText:''].join('\\n')}")   # 場面の中の文字だけ(点検モードの枠の文字は見ない)
srv, base = serve()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # ---- A 水晶の録音の場面 ----
    ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(INIT)
    q = ctx.new_page(); errs = []; q.on('pageerror', lambda e: errs.append(str(e)[:200])); q.route(re.compile(r'workers\.dev'), lambda r: r.abort())
    q.goto(base + '/tour/index.html?check=1'); q.wait_for_timeout(2000)
    q.evaluate("CRYS.chkGo('jp')"); q.wait_for_timeout(600)
    q.evaluate("(()=>{const b=[...document.querySelectorAll('button')].find(x=>x.textContent==='はい');b&&b.click()})()"); q.wait_for_timeout(900)
    r = q.evaluate("()=>{var c=document.querySelector('.crys');return c?{li:[...c.querySelectorAll('ol.decl li')].map(x=>x.textContent),h4:(c.querySelector('h4')||{}).textContent||'',msg:(document.getElementById('msg')||{}).textContent||''}:null}")
    chk('A 水晶の録音の場面が出る', bool(r), r)
    if r:
        chk('A 画面に推し案の4行が並ぶ', r['li'] == WD.CRYS_JP_TEXT, r['li'])
        chk('A ルルの合いの手が推し案の文', WD.CRYS_LU in r['msg'], r['msg'])
        chk('A 見出しは「水晶にあずける声(日本語)」', '水晶にあずける声(日本語)' in r['h4'], r['h4'])
    t = scene_txt(q); chk('A 水晶の場面に「復習」「テスト」「測定」が出ない', not any(w in t for w in NG), t[:200])
    q.screenshot(path=os.path.join(OUT, '1-crystal-record.png'))
    chk('A ページのエラーなし', not errs and not q.evaluate('window.__errs'), (errs or q.evaluate('window.__errs'))[:2])
    ctx.close()
    # ---- B 豆知識の夢(ドーハ) ----
    tip = CD.DREAM_TIP1221['DOH'][0]
    t0 = int(time.time() * 1000); day = time.strftime('%Y-%m-%d', time.gmtime(time.time() + 3 * 3600))
    trip = {'v': 1, 'trip': 1, 'rev': 187, 'tk': 'star', 'day': 4, 'td': 6, 'ph': 'day', 'bun': 1, 'r210': 1, 'legs': legs(2), 'days': [], 'cur': {'led': [], 'pick': []},
            'dd': day, 'c': {'code': 'DOH', 't0': t0 - 2 * 3600000, 'n': 0, 'ld': day, 'lp': t0}}
    seed = ("if(!sessionStorage.getItem('s')){sessionStorage.setItem('s','1');localStorage.setItem('kd_prefs_v1','{\"silent\":1}');"
            "localStorage.setItem('kanpe-tour-save-v1',%s);localStorage.setItem('kanpe-trip-v1',%s)}") % (
        json.dumps(json.dumps({'seen': {'ticket_star': 1}, 'ticket': 'star', 'dr229': 1})), json.dumps(json.dumps(trip)))
    ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(INIT + seed)
    q = ctx.new_page(); errs = []; q.on('pageerror', lambda e: errs.append(str(e)[:200])); q.route(re.compile(r'workers\.dev'), lambda r: r.abort())
    q.route(re.compile(r'/tour/doha/(index\.html)?(\?.*)?$'), hooked)
    q.goto(base + '/tour/doha/index.html'); q.wait_for_timeout(2500)
    chk('B ページの中の記録に届く', q.evaluate("()=>{try{__S1223.save.dr229=1;delete __S1223.save.tip1221;return true}catch(e){return false}}"))
    here = q.evaluate("()=>{try{return TRIP.here()}catch(e){return 'err '+e.message}}")
    chk('B ドーハにいる記録で開いた', here == 'DOH', here)
    q.evaluate("()=>{try{window.__dreamRoom(function(){})}catch(e){window.__errs.push('start: '+e.message)}}")
    seen = False; key_en = tip['n'][:24]; key_jp = tip['jp'][:12]
    for _ in range(60):
        q.wait_for_timeout(250); t = txt(q)
        if key_jp in t or key_en in t: seen = True; break
    q.wait_for_timeout(2500); t = txt(q)
    chk('B 夢の最初に、ドーハの豆知識(賢者の英語か日本語の字幕)が画面に出る', seen, t[:300])
    t2 = scene_txt(q); chk('B 夢の場面に「復習」「テスト」「測定」が出ない', not any(w in t2 for w in NG), t2[:200])
    q.screenshot(path=os.path.join(OUT, '2-tip-dream-doha.png'))
    chk('B ページのエラーなし', not errs and not q.evaluate('window.__errs'), (errs or q.evaluate('window.__errs'))[:2])
    ctx.close()
    # ---- C 鉄道の区間の途中 ----
    for name, fr, to, nf in (('ZRH-FRA', 'zurich', 'frankfurt', 7), ('FRA-LON', 'frankfurt', 'london', 8)):
        trip = {'v': 1, 'trip': 1, 'rev': 187, 'tk': 'star', 'day': 3, 'td': 6, 'ph': 'day', 'bun': 1, 'r210': 1, 'legs': legs(nf), 'days': [], 'cur': {'led': [], 'pick': []}}
        sd = ("if(location.pathname.indexOf('/world/')>=0&&!sessionStorage.getItem('s')){sessionStorage.setItem('s','1');"
              "localStorage.setItem('kanpe-trip-v1',%s);localStorage.setItem('kanpe-tour-save-v1',%s);localStorage.setItem('kanpe-world-v1',%s);localStorage.setItem('kd_snd','off');"
              "window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))})}") % (
            json.dumps(json.dumps(trip)), json.dumps(json.dumps({'seen': {'ticket_star': 1}, 'ticket': 'star'})), json.dumps(json.dumps({'v': 1, 'at': fr, 'seen': {fr: 1}, 'cleared': {}})))
        ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(sd)
        q = ctx.new_page(); errs = []; q.on('pageerror', lambda e: errs.append(str(e)[:200])); q.route(re.compile(r'workers\.dev'), lambda r: r.abort())
        q.goto(base + '/world/index.html'); q.wait_for_timeout(1200)
        ok0 = q.evaluate("()=>typeof __fly2==='function'&&typeof PKMAP!=='undefined'&&!!PKMAP.legFly&&TRIP.inTrip()")
        chk('C %s: 世界マップで旅の最中' % name, ok0)
        if not ok0: ctx.close(); continue
        q.evaluate("(t)=>__fly2(t)", to); q.wait_for_timeout(300)
        for _ in range(40):
            f = q.evaluate("()=>{var o=document.getElementById('pkmOv');return o?+o.getAttribute('data-f'):-1}")
            if f >= .45: break
            q.wait_for_timeout(80)
        st = q.evaluate("()=>{var o=document.getElementById('pkmOv');if(!o)return null;return {how:o.getAttribute('data-how'),plane:!!o.querySelector('.pkm-legplane'),h:(o.querySelector('h2')||{}).textContent||'',f:+o.getAttribute('data-f')}}")
        chk('C %s: 区間の途中で、乗り物は線路(飛行機の絵は出ない)' % name, bool(st) and st['how'] == 'train' and not st['plane'] and st['h'].startswith('🛤'), st)
        if name == 'ZRH-FRA': q.screenshot(path=os.path.join(OUT, '3-rail-zurich-frankfurt-mid.png'))
        chk('C %s: エラーなし' % name, not errs, errs[:2])
        ctx.close()
    br.close()
srv.shutdown()
for b in bad: print('失敗:', b)   # CI の注釈は最後の数行だけなので、失敗の中身を最後に並べる
print('\n%d 項目中 %d 失敗' % (n[0], len(bad)))
sys.exit(1 if bad else 0)
