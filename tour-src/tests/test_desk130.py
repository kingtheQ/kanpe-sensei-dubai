# -*- coding: utf-8 -*-
"""タスク130「世界一周デスク」の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_desk130.py
(1) 流れ: 188 で win_desk は通常の流れから外した。賢者(逆再生 sage_rev) → [窓口] → 説明(win_explain)と券選び(2026-12-21) → 窓口(ルート数え…。誓いは賢者の広間で済み) → 発券。win_desk は出ない。羽田出発(hdep)のタブが出る
    (2)(3)のカードの中身は(5)チェックモードで確かめる
(2) 画面: 題は "Round the World Desk"・背景は ticket-place-v1.png(ART.deskrtw)・カードは決まり5つ＋eチケット。日本語は出さない
(3) 数字: カードの数字はタスク088の確定値(RULE・win_rules の台詞)だけ。新しい数字がない
(4) セーブ: 既存の鍵は変えない。足したのは save.win.dk だけ。Next で dk=1、途中で出たら次もまた出る。途中の古いセーブ(step>0・宣言済み・説明済み)には出さない
(5) チェックモード(?check=1): 「CHECK」→ 窓口の流れ に win_desk があり、押すと同じ1枚が出て、Next で窓口の最初へ続く。専用の記録(chk1:)にだけ書く
リポジトリの生成物は書き換えない。マイク・実機は確認できない。"""
import os, sys, re, json, threading, http.server, socketserver, time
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
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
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

    # ---------- タスク188: 決まりのカード(win_desk)は通常の流れから外した(ルールは旅の途中の「効く場面」で初めて言う)。
    #            通常モードでは「出ない」ことを確かめ、カードの中身(2)(3)はチェックモード(5)で確かめる ----------
    # ---------- (1) 流れ(通常モード): 賢者(逆再生) → 券を選ぶ → 窓口(デスクは出ない) → 発券 → 羽田出発 ----------
    pf = newpage()
    chk('はじめから: 最初は逆再生の賢者(sage_rev。188)', wait_vid(pf, 'sage_rev'), snap(pf)['vid'])
    # 2026-12-21(キング決定): 賢者の広間で旅立ちの誓い(sage_decl)を読み、そのままチケットセンターへ。説明(win_explain)の最後に「どっちにしますか？」で券を選ぶ
    #   (賢者の広間の会話の途中で地図から窓口へ入る道はない: 最初の会話の間は ◀ を出さない)
    exp = False; t_end = time.time() + 900
    while time.time() < t_end:
        pf.wait_for_timeout(80); s0 = snap(pf)
        if s0['vid'] == 'win_explain': exp = True
        if pf.query_selector('.tkc-star'): break
        if s0['vid'] == 'win_consent':
            pf.evaluate("()=>{[].slice.call(document.querySelectorAll('#panel .btn')).filter(function(b){return /^(送らない|声を使って遊ぶ)$/.test(b.textContent)}).forEach(function(b){b.click()})}")
        elif s0['ph'] in ('cue', 'cuing', 'listen'): pf.evaluate("()=>__T.onPass()")
        elif s0['ph'] == 'oathfeel': pf.evaluate("()=>{var b=document.querySelector('#panel .dq');if(b)b.click()}")
        elif pf.query_selector('.btn.go'): pf.evaluate("()=>document.querySelector('.btn.go').click()")
        elif s0['ph'] in ('rev', 'oath1221', 'npc'): pf.evaluate("()=>{var m=document.getElementById('msg');if(m)m.click()}")
    chk('誓いのあと、チケットセンターの説明(win_explain)のあと券選び。win_desk は出ない', exp and pf.query_selector('.tkc-star') is not None and snap(pf)['vid'] != 'win_desk', snap(pf))
    pf.evaluate("()=>document.querySelector('.tkc-star').click()")
    seen = ['win_explain']
    def note():
        v = snap(pf)['vid']
        if v and (not seen or seen[-1] != v): seen.append(v)
    fin = False
    for i in range(3000):
        pf.wait_for_timeout(50); s = snap(pf); note()
        if s['tk'] and s['done'] and i > 5: fin = True; break
        v = s['vid']
        if v == 'win_consent':
            pf.evaluate("()=>{[].slice.call(document.querySelectorAll('#panel .btn')).filter(function(b){return /^(送らない|声を使って遊ぶ)$/.test(b.textContent)}).forEach(function(b){b.click()})}")
        elif v == 'win_desk': pf.evaluate("()=>{var b=document.querySelector('#panel .dq');if(b)b.click()}")
        elif s['ph'] == 'opts': pf.evaluate("()=>{var b=document.querySelector('.dq');if(b)b.click()}")
        elif pf.query_selector('.btn.go'): pf.evaluate("()=>document.querySelector('.btn.go').click()")
        elif s['ph'] == 'cue': pf.evaluate("()=>__T.onPass()")
    seen = [v for v in seen if v != 'win_consent']
    print('   通しの流れ:', ' > '.join(seen))
    chk('通し: 説明と券選び → 窓口(ルート数え…。誓いは賢者の広間で済み) → ticket_star。win_desk は1回も出ない', fin and seen[:2] == ['win_explain', 'win_route'] and seen[-1] == 'ticket_star' and 'win_desk' not in seen, seen)
    dp = False
    for i in range(3000):
        pf.wait_for_timeout(50)
        if pf.evaluate("()=>!!__T.TRIP.departPending()"): dp = True; break
        s = snap(pf)
        if s['ph'] == 'opts': pf.evaluate("()=>{var b=document.querySelector('.dq');if(b)b.click()}")
        elif pf.query_selector('.btn.go'): pf.evaluate("()=>document.querySelector('.btn.go').click()")
        elif s['ph'] == 'cue': pf.evaluate("()=>__T.onPass()")
        else: pf.evaluate("()=>{var p=document.querySelector('#pkmOv');if(p){var b=p.querySelector('.pkmbs .main');if(b&&!b.hidden)b.click();else p.click();return}var o=document.querySelector('.trip-ov');if(o){var b2=o.querySelector('button');if(b2)b2.click();else o.click()}}")   # 2026-12-21: 世界マップを渡す1枚・飛行機・DAY 1 もタップで進む
    chk('ticket_star のあと: 旅の骨組みが「羽田で出発待ち」(departPending)になり、羽田出発(hdep)へ進める', dp and pf.evaluate("()=>!!__T.hdepOn()"), dp)
    pf.evaluate("()=>__T.setMode('hdep')"); pf.wait_for_timeout(800)
    chk('羽田出発のモード(hdep)に入れる', snap(pf)['mode'] == 'hdep', snap(pf)['mode'])
    # タスク198: タブは廃止。羽田の1枚地図に 羽田出発(hdep)のスポットが出て、賢者のスポット・タブは出ない
    pf.evaluate("()=>{if(__T.G.view!=='map')OM198.showMap()}"); pf.wait_for_timeout(500)
    tabs = pf.evaluate("()=>({ids:[].map.call(document.querySelectorAll('#omap .om-spot'),function(g){return g.dataset.id}),tabs:[].filter.call(document.querySelectorAll('.mbtn'),function(b){return b.getClientRects().length}).length})")
    chk('羽田出発(hdep)のスポットが地図に出て、賢者は出ない(タブなし・198)', 'hcheckin' in tabs['ids'] and 'sage' not in tabs['ids'] and tabs['tabs'] == 0, tabs)
    saved = pf.evaluate("()=>JSON.parse(localStorage.getItem('kanpe-tour-save-v1')||'{}')")
    chk('セーブの鍵: dk は付かない(デスクを通らない)・券は star・win.tk に選んだ券', saved.get('ticket') == 'star' and not saved.get('win', {}).get('dk') and saved.get('win', {}).get('tk') == 'star', saved.get('win'))
    chk('通しでエラーなし', snap(pf)['err'] == 0, snap(pf)['err'])
    # ---------- (4b) 古いセーブにも出さない ----------
    for label, win in [('窓口の途中(step 3・説明済み)', {'step': 3, 'm': {}, 'cont': 5, 'pick': 'star', 'ver': 2, 'dd': 1, 'rr': 1, 'vis': 1}),
                       ('宣言だけ済んだ(step 0・dd=1)', {'step': 0, 'm': {}, 'cont': 5, 'pick': None, 'ver': 2, 'dd': 1, 'vis': 1}),
                       ('旧形式のセーブ(step 6・ver なし)', {'step': 6, 'm': {}, 'cont': 5, 'pick': 'star'}),
                       ('デスク前の古いセーブ(step 0・dk なし)', {'step': 0, 'm': {}, 'cont': 5, 'pick': None, 'ver': 2, 'vis': 1})]:
        px = newpage(); wait_vid(px, 'sage_rev')
        px.evaluate("(w)=>{var T=__T;delete T.save.ticket;T.save.win=w;T.winStart()}", win); px.wait_for_timeout(1500)
        chk('通常モード: %s には win_desk を出さない' % label, snap(px)['vid'] != 'win_desk', snap(px)['vid'])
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
    # (2)(3) カードの中身(188: 通常の流れから外したので、ここで確かめる)
    card = pc.evaluate("()=>{var c=document.querySelector('#panel .vdesk');if(!c)return null;return {head:(c.querySelector('.vh')||{}).textContent,rows:[].map.call(c.querySelectorAll('li'),function(x){return x.textContent}),et:(c.querySelector('.vet')||{}).textContent,"
                       "btn:[].map.call(document.querySelectorAll('#panel .dq'),function(b){return b.textContent}),msg:document.getElementById('msgText')?document.getElementById('msgText').textContent:''}}")
    chk('題は英語で "Round the World Desk"(上のメッセージ枠に1回だけ。カードには重ねない)', card and card['head'] is None and card['msg'] == 'Round the World Desk', (card or {}).get('msg'))
    chk('eチケットの一言(紙の受け取りはない)', card and card['et'] == WD.DESK_ETICKET, card and card['et'])
    chk('ボタンは ▶ Next の1つだけ', card and len(card['btn']) == 1 and card['btn'][0].replace('▶', '').strip() == 'Next', card and card['btn'])
    chk('日本語は画面に出ない(題・決まり・eチケット・ボタン)', card and not JP.search(' '.join([' '.join(card['rows']), card['et'] or '', ' '.join(card['btn']), card['msg'] or ''])))
    pc.wait_for_timeout(800)
    chk('背景の絵は deskrtw(ticket-place-v1.png)', pc.evaluate("()=>__T.artIdFor(__T.G.scene)") == 'deskrtw')
    nums = set(int(x) for x in re.findall(r'\d+', ' '.join(card['rows']))) if card else set()
    allowed = {WD.RULE['stops'], WD.RULE['moves'], WD.RULE['same_country'], WD.RULE['days_min'], WD.STOP_HOURS}
    chk('カードの数字は088の確定値(15・16・3・10・24)だけ: %s' % sorted(nums), nums == allowed, nums ^ allowed)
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
