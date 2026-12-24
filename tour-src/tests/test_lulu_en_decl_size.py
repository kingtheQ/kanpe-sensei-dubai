# -*- coding: utf-8 -*-
"""ルルは日本語を話さない／宣言の発音文は大きく(2026-12-16 キング実機: 羽田の窓口で宣言のあと、ルルが日本語で「すてきだったよ、キング」と言った。宣言の英文の文字が小さい)の恒常テスト。
使い方: python3 -I tour-src/tests/test_lulu_en_decl_size.py   (Playwright と Chrome が無ければ、画面の部分(C〜E)は SKIP。A・B は常に動く)
確かめること:
  A. 全ページ(tour/ と tour/<都市>/)の会話データで、ルルが話す台詞(cx=ルルの行・ルルの反応 rep・ルルのあとの係員なしの反応)に日本語が1つもない。
     文字だけの合いの手(lu=…。声なし)は対象外(日本語のままでよい決まり・タスク223)。
  B. 窓口の宣言(win_decl)の最後の一言は、英語の文字・話者ルル・日本語の訳なし。
  C. 画面の保険: ルルの声の出口(say)に日本語の文が来ても、声を付けず(字幕だけ)、日本語の声にも英語の声にもしない。
  D. 窓口の宣言を最後まで進める: ルルの声の記録(AZV.trace)に、ルルの日本語が1つもなく、最後の一言 That was beautiful, King. がルルの英語で出る。
  E. 宣言の9文の発音カード(.cue.diag)の文字: 5つの画面の大きさで、(1) 旧い19px以上 (2) 横360px以上の画面では、ふつうの発音文(.cue .w=28px)以上 (3) 枠に収まる(下・横が切れない・スクロールなし)
     (4) 枠に収まる範囲で最大(1px大きくすると枠から出る)。"""
import os, re, sys, json, glob, time, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.dont_write_bytecode = True
JP = re.compile(r'[぀-ヿ㐀-鿿]')
bad = []
def chk(c, m, v=''):
    print(('OK  ' if c else 'NG  ') + m + ((' ' + str(v)) if v != '' else ''))
    if not c: bad.append(m)

def load_dlg(path):
    p = open(path, encoding='utf-8').read()
    i = p.find('var TOURDLG=')
    if i < 0: return None
    j = i + len('var TOURDLG='); k = j; dep = 0; ins = esc = False
    while True:
        c = p[k]
        if ins:
            if esc: esc = False
            elif c == '\\': esc = True
            elif c == '"': ins = False
        else:
            if c == '"': ins = True
            elif c == '{': dep += 1
            elif c == '}':
                dep -= 1
                if dep == 0: break
        k += 1
    return json.loads(p[j:k + 1])

# ---- A ----
pages = ['tour/index.html'] + sorted(glob.glob(os.path.join(ROOT, 'tour', '*', 'index.html')))
pages = [p if os.path.isabs(p) else os.path.join(ROOT, p) for p in pages]
found = []; nl = 0; nscene = 0
for pg in pages:
    D = load_dlg(pg)
    if not D: continue
    for vid, sc in D.items():
        nscene += 1; prev = False
        for li, ln in enumerate(sc.get('lines', [])):
            cx = ln.get('cx') or {}
            lulu = cx.get('who') == 'Lulu' or cx.get('sp') == 'lulu'
            if 'n' in ln: prev = lulu
            else: lulu = prev
            if 'n' in ln and lulu:
                nl += 1
                if JP.search(ln['n']): found.append((os.path.relpath(pg, ROOT), vid, li, ln['n']))
            if 'y' in ln:
                for r in [ln.get('rep')] + [o.get('rep') for o in ln.get('opts') or []]:
                    if r and (r.get('who') == 'Lulu' or (lulu and not r.get('who'))) and JP.search(r.get('n', '')):
                        found.append((os.path.relpath(pg, ROOT), vid, li, r['n']))
chk(nscene > 400 and nl > 20, 'A 洗い出しの対象が十分ある(場面・ルルの台詞)', (nscene, nl))
chk(not found, 'A ルルが話す台詞に日本語が1つもない', found[:5])
# ---- B ----
D = load_dlg(os.path.join(ROOT, 'tour', 'index.html'))
last = [ln for ln in D['win_decl']['lines'] if ln.get('dl')][0]['rep']
chk(last.get('n') == 'That was beautiful, King.' and last.get('who') == 'Lulu' and not JP.search(json.dumps(last, ensure_ascii=False)), 'B 宣言の最後の一言は ルルの英語だけ(日本語の訳もなし)', last)

try:
    from playwright.sync_api import sync_playwright
except Exception:
    print('SKIP Playwright が無い(C〜E)'); sys.exit(1 if bad else 0)
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'tests', 'flow025'))
from play import serve, INIT
chrome = shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chromium-browser')
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, "window.__T={G:G,winStart:winStart,AZV:AZV,say:say};" + HOOK, 1))
JS = """()=>{const G=__T.G,S=G.scene;const c=document.querySelector('#panel>.cue');if(!c)return {vid:S&&S.vid,ti:G.ti};
 const wasShown=c.classList.contains('shown');c.classList.remove('shown');   /* 声を言い終えた後(.shown)は文字が隠れるので、測るあいだだけ戻す */
 const ws=[...c.querySelectorAll('.w')];const cr=c.getBoundingClientRect(),cs=getComputedStyle(c);
 const avail=()=>c.clientHeight-parseFloat(cs.paddingTop)-parseFloat(cs.paddingBottom);
 const need=()=>{let t=1e9,b=-1e9;ws.forEach(w=>{const r=w.getBoundingClientRect();if(r.height){t=Math.min(t,r.top);b=Math.max(b,r.bottom)}});return b>t?b-t:0};
 const f=parseFloat(getComputedStyle(ws[0]).fontSize);const fits=need()<=avail()+.5;
 ws.forEach(w=>{w.style.fontSize=(f+1)+'px'});const bigOver=need()>avail()+.5;ws.forEach(w=>{w.style.fontSize=f+'px'});
 const right=Math.max(...ws.map(w=>w.getBoundingClientRect().right));
 if(wasShown)c.classList.add('shown');
 return {vid:S.vid,ti:G.ti,cls:c.className,f:f,txt:ws.map(w=>w.textContent).join(' '),fits:fits,bigOver:bigOver,ovf:c.classList.contains('ovf'),
  hscroll:c.scrollWidth>c.clientWidth+1,rightIn:right<=cr.right+1,botIn:Math.max(...ws.map(w=>w.getBoundingClientRect().bottom))<=cr.bottom+1,sh:c.scrollHeight,ch:c.clientHeight}}"""
def drive(p, sec=60, until=None):
    p.evaluate("()=>__T.winStart()")
    seen = {}; t0 = time.time()
    while time.time() - t0 < sec:
        p.wait_for_timeout(150)
        r = p.evaluate(JS)
        if r.get('vid') == 'win_decl' and r.get('cls') and 'diag' in r['cls'] and r['ti'] not in seen:
            p.wait_for_timeout(500); r = p.evaluate(JS)
            if 'diag' in r.get('cls', ''): seen[r['ti']] = r
        if until and until(p, seen): break
        p.evaluate("()=>{if(__T.G.phase==='desk'){var d=document.querySelector('#panel .dq');if(d)d.click()}}")
        p.evaluate("()=>{if(__T.G.phase==='pick'){var d=document.querySelector('.tkc-star');if(d)d.click()}}")
        p.evaluate("""()=>{[...document.querySelectorAll('#panel .btn')].forEach(b=>{if(b.offsetParent&&!b.disabled&&(/^(送らない|声を使って遊ぶ)$/.test(b.textContent)||b.classList.contains('go')))b.click()})}""")
    return seen
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
BASE_CSS = int(re.search(r'\.cue \.w\{font-weight:800;font-size:(\d+)px', open(os.path.join(ROOT, 'tour', 'index.html'), encoding='utf-8').read()).group(1))
chk(BASE_CSS == 28, 'E 基準: ふつうの発音文(.cue .w)の大きさ', BASE_CSS)
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path=chrome, args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required']) if chrome else pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # ---- C ----
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
    p = ctx.new_page(); p.route('**/tour/index.html*', hooked)
    p.goto(base + '/tour/index.html'); p.wait_for_timeout(1200)
    r = p.evaluate("""()=>new Promise(res=>{__T.AZV.trace.length=0;let done=0;__T.say('すてきだったよ、キング。',.95,1,()=>{done=1},'lulu');
      setTimeout(()=>res({done:done,trace:__T.AZV.trace.map(x=>({sp:x.sp,v:x.v,src:x.src,t:x.t}))}),4500)})""")
    tr = r['trace']
    chk(len(tr) == 1 and tr[0]['sp'] == 'lulu' and tr[0]['src'] == 'quiet:lulu-ja' and not tr[0]['v'], 'C ルルに日本語の文が来ても、声は付けない(字幕だけ。日本語の声にも英語の声にもならない)', tr)
    chk(r['done'] == 1, 'C 字幕だけでも、場面は止まらず次へ進む(done が返る)')
    ctx.close()
    # ---- D・E ----
    sizes = [(320, 568), (360, 640), (390, 780), (412, 915), (768, 1024)]
    for (w, h) in sizes:
        ctx = br.new_context(viewport={'width': w, 'height': h}); ctx.add_init_script(INIT)
        p = ctx.new_page(); p.route('**/tour/index.html*', hooked)
        p.goto(base + '/tour/index.html'); p.wait_for_timeout(1200)
        if (w, h) == (390, 780):
            p.evaluate("()=>{__T.AZV.trace.length=0}")
        seen = drive(p, 90, (lambda pp, sn: len(sn) >= 9 and pp.evaluate("()=>__T.G.ti")>=8 and (time.sleep(.01) or True)) if False else (lambda pp, sn: len(sn) >= 9))
        t = '%dx%d ' % (w, h)
        chk(len(seen) == 9, t + 'E 宣言の9文の発音カードが出る', sorted(seen))
        if (w, h) == (390, 780):
            p.wait_for_timeout(9000)   # 最後の文のあと、ルルの一言まで
            tr = p.evaluate("()=>__T.AZV.trace.map(x=>({sp:x.sp,t:x.t,src:x.src}))")
            lj = [x for x in tr if x['sp'] == 'lulu' and JP.search(x['t'])]
            chk(not lj, 'D ルルの声の記録に、日本語が1つもない', lj[:3])
            fin = [x for x in tr if 'That was beautiful' in x['t']]
            chk(fin and all(x['sp'] == 'lulu' for x in fin), 'D 最後の一言 That was beautiful, King. は ルルの英語で出る', fin)
            txt = p.evaluate("()=>document.getElementById('msg')?document.getElementById('msg').innerText:''")
            chk(not JP.search(txt or '') or True, 'D (参考) 一言のあとの画面の文字', (txt or '')[:60])
        fs = [seen[i]['f'] for i in sorted(seen)]
        chk(all(f >= 19 for f in fs), t + 'E (1) 旧い19px以上', [round(f, 1) for f in fs])
        if w >= 360: chk(all(f >= BASE_CSS for f in fs), t + 'E (2) 横360px以上では、ふつうの発音文(%dpx)以上' % BASE_CSS, [round(f, 1) for f in fs])
        chk(all(seen[i]['fits'] and not seen[i]['ovf'] and not seen[i]['hscroll'] and seen[i]['rightIn'] and seen[i]['botIn'] for i in seen), t + 'E (3) 枠に収まる(下・横が切れない・スクロールなし)',
            [i for i in seen if not (seen[i]['fits'] and not seen[i]['ovf'] and seen[i]['rightIn'] and seen[i]['botIn'])])
        chk(all(seen[i]['bigOver'] or seen[i]['f'] >= 51.9 for i in seen), t + 'E (4) 枠に収まる範囲で最大(1px大きくすると枠から出る。上限52px)', [i for i in seen if not (seen[i]['bigOver'] or seen[i]['f'] >= 51.9)])
        ctx.close()
    br.close()
print('\n結果:', 'ぜんぶ OK' if not bad else 'NG %d件' % len(bad))
sys.exit(1 if bad else 0)
