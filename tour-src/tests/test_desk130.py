# -*- coding: utf-8 -*-
"""タスク130「世界一周デスク」の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_desk130.py
(1) 流れ: 賢者(sage_1) → [ticket の窓口に入る] → win_desk(世界一周デスク) → 窓口の会話(win_decl…) → 発券(ticket_star)。羽田出発(hdep)のタブが出る
(2) 画面: 題は "Round the World Desk"・背景は ticket-place-v1.png(ART.deskrtw)・カードは決まり5つ＋eチケット。日本語は出さない
(3) 数字: カードの数字はタスク088の確定値(RULE・win_rules の台詞)だけ。新しい数字がない
(4) セーブ: 既存の鍵は変えない。足したのは save.win.dk だけ。Next で dk=1、途中で出たら次もまた出る。途中の古いセーブ(step>0・宣言済み・説明済み)には出さない
(5) チェックモード(?check=1): 「CHECK」→ 窓口の流れ に win_desk があり、押すと同じ1枚が出て、Next で窓口の最初へ続く。専用の記録(chk1:)にだけ書く
リポジトリの生成物は書き換えない。マイク・実機は確認できない。"""
import os, sys, re, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import window_data as WD
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
def serve(d):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=d, **k)
        def log_message(s, *a): pass
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,save:save,winStart:winStart,startVid:startVid,PBY:PBY,DLG:DLG,onPass:onPass,WSTEP:WSTEP,setMode:setMode,enterPlace:enterPlace,"
          "modeNow:function(){return MODE},TRIP:TRIP,hdepOn:hdepOn,ARTI:(typeof ARTI!=='undefined'?ARTI:null),artIdFor:(typeof artIdFor!=='undefined'?artIdFor:null)};")
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, EXPOSE + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))")
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
SNAP = ("()=>{var G=__T.G,S=G.scene;return {vid:S&&S.vid,ph:G.phase,view:G.view,err:window.__errs.length,tk:__T.save.ticket||null,"
        "done:!!(__T.save.win&&__T.save.win.done),dk:__T.save.win?__T.save.win.dk:undefined,mode:__T.modeNow()}}")
def snap(pg): return pg.evaluate(SNAP)
def wait_vid(pg, vid, n=120):
    for _ in range(n):
        pg.wait_for_timeout(100)
        if snap(pg)['vid'] == vid: return True
    return False
def dismiss(pg):
    """旅の骨組みの「朝の1枚」(trip-ov)を閉じる。ふつうはプレイヤーがタップする。閉じると賢者の最初の会話が始まる"""
    for _ in range(8):
        pg.wait_for_timeout(300)
        if not pg.evaluate("()=>{var o=document.querySelector('.trip-ov');if(!o)return false;var b=o.querySelector('button');if(b)b.click();else o.click();return true}"): return
def enter_desk_place(pg):
    """世界マップで「チケットをえらぶ」に入るのと同じ道(enterPlace('ticket') → 券がまだなら winStart)"""
    pg.evaluate("()=>{var T=__T;T.setMode('sage');T.G.at='ticket';T.enterPlace('ticket')}")
JP = re.compile(r'[぀-ヿ㐀-鿿]')
NUMW = {3: 'three', 10: 'ten', 15: 'fifteen', 16: 'sixteen', 24: 'twenty-four'}

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    def newpage(url='/tour/', ctx=None):
        ctx = ctx or br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(re.compile(r'/tour/(index\.html)?(\?.*)?$'), hooked)
        pg.goto(base + url); pg.wait_for_function("window.__T"); dismiss(pg); return pg

    # ---------- (1) 流れ: 賢者 → デスク → 窓口 ----------
    pg = newpage()
    ok = wait_vid(pg, 'sage_1')
    chk('はじめから: 最初は賢者の広間の会話(sage_1)', ok, snap(pg)['vid'])
    order = ['sage_1']
    enter_desk_place(pg)
    ok = wait_vid(pg, 'win_desk'); order.append(snap(pg)['vid'])
    chk('賢者のあと、窓口に入ると最初に win_desk(世界一周デスク)が出る', ok, snap(pg))
    chk('win_desk は画面の段階 desk', snap(pg)['ph'] == 'desk')
    # ---------- (2) 画面の中身 ----------
    card = pg.evaluate("()=>{var c=document.querySelector('#panel .vdesk');if(!c)return null;return {head:(c.querySelector('.vh')||{}).textContent,rows:[].map.call(c.querySelectorAll('li'),function(x){return x.textContent}),et:(c.querySelector('.vet')||{}).textContent,"
                       "btn:[].map.call(document.querySelectorAll('#panel .dq'),function(b){return b.textContent}),msg:document.getElementById('msgText')?document.getElementById('msgText').textContent:''}}")
    chk('カードがある', bool(card), card)
    chk('題は英語で "Round the World Desk"(上のメッセージ枠に1回だけ。カードには重ねない)', card and card['head'] is None and card['msg'] == 'Round the World Desk', (card or {}).get('msg'))
    chk('決まりは5つ・088の台詞と同じ並び(window_data.desk_rows)', card and card['rows'] == WD.desk_rows() and len(card['rows']) == 5, card and card['rows'])
    chk('eチケットの一言(紙の受け取りはない)', card and card['et'] == WD.DESK_ETICKET and 'e-ticket' in card['et'] and 'no paper ticket' in card['et'], card and card['et'])
    chk('ボタンは ▶ Next の1つだけ', card and len(card['btn']) == 1 and card['btn'][0].replace('▶', '').strip() == 'Next', card and card['btn'])
    chk('日本語は画面に出ない(題・決まり・eチケット・ボタン)', card and not JP.search(' '.join([' '.join(card['rows']), card['et'] or '', ' '.join(card['btn']), card['msg'] or ''])))
    # 背景
    pg.wait_for_timeout(800)
    aid = pg.evaluate("()=>__T.artIdFor(__T.G.scene)")
    chk('背景の絵は deskrtw(ticket-place-v1.png)', aid == 'deskrtw', aid)
    ld = pg.evaluate("()=>{var im=__T.ARTI&&__T.ARTI['ticket-place-v1.png'];return im?{src:im.src.split('/').pop(),w:im.naturalWidth,h:im.naturalHeight,bad:!!im.bad}:null}")
    chk('背景の画像が読めている(1536×960)', isinstance(ld, dict) and ld.get('src') == 'ticket-place-v1.png' and ld.get('w') == 1536 and ld.get('h') == 960 and not ld.get('bad'), ld)
    os.makedirs('/tmp/desk130', exist_ok=True)
    pg.screenshot(path='/tmp/desk130/desk-390x780.png')
    # ---------- (3) 数字は088の確定値だけ ----------
    nums = set(int(x) for x in re.findall(r'\d+', ' '.join(card['rows']))) if card else set()
    allowed = {WD.RULE['stops'], WD.RULE['moves'], WD.RULE['same_country'], WD.RULE['days_min'], WD.STOP_HOURS}
    chk('カードの数字は088の確定値(15・16・3・10・24)だけ: %s' % sorted(nums), nums == allowed, nums ^ allowed)
    lines = pg.evaluate("()=>(__T.DLG.win_rules.lines||[]).map(function(l){return (l.n||'')}).join(' ').toLowerCase()") or ''
    if not lines:
        lines = pg.evaluate("()=>JSON.stringify(__T.DLG.win_rules).toLowerCase()")
    miss = [w for k, w in NUMW.items() if k in allowed and w not in lines.replace('twenty four', 'twenty-four')]
    chk('その数字は win_rules(088の台詞)にも同じ数で出ている', not miss, miss)
    # ---------- (4) Next → 窓口の会話へ。セーブの鍵 ----------
    keys_before = set(pg.evaluate("()=>Object.keys(localStorage)"))
    pg.evaluate("()=>document.querySelector('#panel .dq').click()")   # 朝の1枚(trip-ov)が重なっていても押せるよう JS で押す
    nxt = None
    for _ in range(80):
        pg.wait_for_timeout(100); s = snap(pg)
        if s['vid'] and s['vid'] != 'win_desk': nxt = s; break
    order.append(nxt['vid'] if nxt else None)
    chk('Next のあとは窓口の会話(win_decl。声の同意の1枚はそのあいだに入ってよい)', nxt and nxt['vid'] in ('win_consent', 'win_decl', 'win_memo'), nxt)
    chk('Next で save.win.dk=1', snap(pg)['dk'] == 1)
    saved = pg.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-tour-save-v1')||'{}')")
    chk('既存の鍵は壊れていない: ticket が無いまま・win に step/m/cont/ver がある', 'ticket' not in saved and all(k in saved.get('win', {}) for k in ('step', 'm', 'cont', 'ver')) and saved['win'].get('dk') == 1, sorted(saved.get('win', {}).keys()))
    chk('新しい localStorage の鍵は増えていない(キー名の追加なし)', set(pg.evaluate("()=>Object.keys(localStorage)")) <= keys_before | {'kanpe-tour-save-v1'}, set(pg.evaluate("()=>Object.keys(localStorage)")) - keys_before)
    # 同じセーブでもう一度窓口に入る: デスクは出ない
    pg.reload(); pg.wait_for_function("window.__T"); pg.wait_for_timeout(1500)
    pg.evaluate("()=>{var T=__T;T.G.view==='scene'&&0;T.winStart()}")
    pg.wait_for_timeout(1200)
    chk('dk=1 のセーブで窓口に入り直しても、デスクはもう出ない', snap(pg)['vid'] != 'win_desk', snap(pg)['vid'])
    chk('エラーなし', snap(pg)['err'] == 0, snap(pg)['err'])
    # 通しで発券まで: デスクの Next のあと(窓口の会話)→ ticket_star → 羽田出発のタブ
    def drive_to_ticket(pg):
        last = None
        for i in range(2500):
            pg.wait_for_timeout(50); s = snap(pg)
            if s['vid'] and s['vid'] != last: last = s['vid']
            if s['tk'] and s['done'] and i > 5: return True
            v = s['vid']
            if v == 'win_consent':
                pg.evaluate("()=>{[].slice.call(document.querySelectorAll('#panel .btn')).filter(function(b){return b.textContent==='送らない'}).forEach(function(b){b.click()})}")
            elif v == 'win_desk':
                pg.evaluate("()=>{var b=document.querySelector('#panel .dq');if(b)b.click()}")
            elif s['ph'] == 'opts':
                pg.evaluate("()=>{var b=document.querySelector('.dq');if(b)b.click()}")
            elif pg.query_selector('.btn.go'): pg.evaluate("()=>document.querySelector('.btn.go').click()")
            elif s['ph'] == 'cue': pg.evaluate("()=>__T.onPass()")
        return False
    pf = newpage()
    wait_vid(pf, 'sage_1')
    seen = ['sage_1']
    def note():
        v = snap(pf)['vid']
        if v and (not seen or seen[-1] != v): seen.append(v)
    enter_desk_place(pf)
    last = None; fin = False
    for i in range(3000):
        pf.wait_for_timeout(50); s = snap(pf); note()
        if s['tk'] and s['done'] and i > 5: fin = True; break
        v = s['vid']
        if v == 'win_consent':
            pf.evaluate("()=>{[].slice.call(document.querySelectorAll('#panel .btn')).filter(function(b){return b.textContent==='送らない'}).forEach(function(b){b.click()})}")
        elif v == 'win_desk': pf.evaluate("()=>{var b=document.querySelector('#panel .dq');if(b)b.click()}")
        elif s['ph'] == 'opts': pf.evaluate("()=>{var b=document.querySelector('.dq');if(b)b.click()}")
        elif pf.query_selector('.btn.go'): pf.evaluate("()=>document.querySelector('.btn.go').click()")
        elif s['ph'] == 'cue': pf.evaluate("()=>__T.onPass()")
    seen = [v for v in seen if v != 'win_consent']
    print('   通しの流れ:', ' > '.join(seen))
    chk('通し: 賢者 → win_desk → 窓口(win_decl…) → ticket_star の順', fin and seen[:3] == ['sage_1', 'win_desk', 'win_decl'] and seen[-1] == 'ticket_star' and seen.count('win_desk') == 1, seen)
    # ticket_star(搭乗券)の場面を終えるまで進める。終えると旅の骨組みが「羽田で出発待ち」(departPending)になる
    dp = False
    for i in range(3000):
        pf.wait_for_timeout(50)
        if pf.evaluate("()=>!!__T.TRIP.departPending()"): dp = True; break
        s = snap(pf)
        if s['ph'] == 'opts': pf.evaluate("()=>{var b=document.querySelector('.dq');if(b)b.click()}")
        elif pf.query_selector('.btn.go'): pf.evaluate("()=>document.querySelector('.btn.go').click()")
        elif s['ph'] == 'cue': pf.evaluate("()=>__T.onPass()")
        else: pf.evaluate("()=>{var o=document.querySelector('.trip-ov button');if(o)o.click()}")
    chk('ticket_star のあと: 旅の骨組みが「羽田で出発待ち」(departPending)になり、羽田出発(hdep)へ進める', dp and pf.evaluate("()=>!!__T.hdepOn()"), dp)
    pf.evaluate("()=>__T.setMode('hdep')"); pf.wait_for_timeout(800)
    chk('羽田出発のモード(hdep)に入れる', snap(pf)['mode'] == 'hdep', snap(pf)['mode'])
    tabs = pf.evaluate("()=>[].map.call(document.querySelectorAll('[data-m]'),function(b){return [b.dataset.m,!!b.hidden]})")
    hd = [t for t in tabs if t[0] == 'hdep']; sg = [t for t in tabs if t[0] == 'sage']
    chk('羽田出発(hdep)のタブが出て、賢者のタブは隠れる', hd and not hd[0][1] and sg and sg[0][1], tabs)
    chk('通しでエラーなし', snap(pf)['err'] == 0, snap(pf)['err'])

    # ---------- (4b) 途中で閉じたら次もまた出る / 古いセーブには出さない ----------
    pa = newpage(); wait_vid(pa, 'sage_1'); enter_desk_place(pa); wait_vid(pa, 'win_desk')
    pa.evaluate("()=>{var T=__T;T.G.view='map'}")   # Next を押さずに離れた
    pa.reload(); pa.wait_for_function("window.__T"); pa.wait_for_timeout(1200)
    enter_desk_place(pa)
    chk('Next を押さずに離れたら、次に来たときも win_desk が出る', wait_vid(pa, 'win_desk', 60), snap(pa)['vid'])
    for label, win in [('窓口の途中(step 3・説明済み)', {'step': 3, 'm': {}, 'cont': 5, 'pick': 'star', 'ver': 2, 'dd': 1, 'rr': 1, 'vis': 1}),
                       ('宣言だけ済んだ(step 0・dd=1)', {'step': 0, 'm': {}, 'cont': 5, 'pick': None, 'ver': 2, 'dd': 1, 'vis': 1}),
                       ('旧形式のセーブ(step 6・ver なし)', {'step': 6, 'm': {}, 'cont': 5, 'pick': 'star'})]:
        px = newpage(); wait_vid(px, 'sage_1')
        px.evaluate("(w)=>{var T=__T;delete T.save.ticket;T.save.win=w;T.winStart()}", win); px.wait_for_timeout(1500)
        chk('古いセーブ: %s には出さない' % label, snap(px)['vid'] != 'win_desk', snap(px)['vid'])
        px.context.close()

    # ---------- (5) チェックモード ----------
    pc = newpage('/tour/?check=1')
    pc.wait_for_selector('#chkBtn'); pc.wait_for_timeout(1500)
    pc.click('#chkBtn'); pc.wait_for_selector('#chkPan:not([hidden])')
    btns = pc.evaluate("()=>[].map.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent})")
    chk('チェックモード: 窓口の流れに win_desk のボタンがある', 'win_desk' in btns, [b for b in btns if b.startswith('win_')])
    ix = btns.index('win_desk'); wi = btns.index('win_memo') if 'win_memo' in btns else None
    chk('win_desk は窓口の流れの先頭(win_memo より前)', wi is not None and ix < wi, (ix, wi))
    pc.evaluate("()=>{[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent==='win_desk'})[0].click()}")
    chk('チェックモード: win_desk を押すと世界一周デスクの1枚が出る', wait_vid(pc, 'win_desk', 60), snap(pc)['vid'])
    cc = pc.evaluate("()=>{var c=document.querySelector('#panel .vdesk');return c?[].map.call(c.querySelectorAll('li'),function(x){return x.textContent}):null}")
    chk('チェックモードでも同じカード(5つの決まり)', cc == WD.desk_rows(), cc)
    pc.evaluate("()=>document.querySelector('#panel .dq').click()")
    ok2 = False
    for _ in range(60):
        pc.wait_for_timeout(100)
        if snap(pc)['vid'] in ('win_consent', 'win_decl', 'win_memo'): ok2 = True; break
    chk('チェックモード: Next のあと窓口の最初(win_decl 等)へ続く', ok2, snap(pc)['vid'])
    lk = pc.evaluate("()=>({real:localStorage.getItem('kanpe-tour-save-v1'),all:Object.keys(localStorage)})")
    raw = pc.evaluate("()=>{var S=Storage.prototype,i,out=[];for(i=0;i<localStorage.length;i++)out.push(localStorage.key(i));return out}")
    chk('実際の保存キーはすべて chk1: か共有設定(kanpe-set-v1・kd_snd)', all(k.startswith('chk1:') or k in ('kanpe-set-v1', 'kd_snd') for k in raw), raw)
    chk('チェックモードでエラーなし', snap(pc)['err'] == 0, snap(pc)['err'])
    # 窓口の段のボタンは、デスクを飛ばして直接その段へ
    pd = newpage('/tour/?check=1'); pd.wait_for_selector('#chkBtn'); pd.wait_for_timeout(1500)
    pd.click('#chkBtn'); pd.wait_for_selector('#chkPan:not([hidden])')
    pd.evaluate("()=>{[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent==='win_price'})[0].click()}")
    pd.wait_for_timeout(1500)
    chk('チェックモード: win_price などの段ボタンはデスクを飛ばして直接その段へ', snap(pd)['vid'] in ('win_price_star',), snap(pd)['vid'])
    br.close()
srv.shutdown()
print('\n結果:', 'すべて OK' if not bad else 'NG %d件: %s' % (len(bad), bad))
sys.exit(1 if bad else 0)
