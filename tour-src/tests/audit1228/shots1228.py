# -*- coding: utf-8 -*-
"""2026-12-28(キング実機「Jenny先生が椅子に重なって浮いて見えます」「全都市・全場面で点検」): 全場面を実ブラウザ・390px で撮る(足もとと家具・床を目で見るための写真の元)。
  tests/audit254/shots254.py との違い: 絵の部品(#sceneA)ではなく「画面に出ている場面の枠」を撮る / 知らない人・友達は、歩き終わって止まった姿で撮る / 先生を選ぶ画面・「Change teacher?」も撮る。
  使い方: python3 -I -B shots1228.py 点検するフォルダ(リポジトリの一番上) 出力 [ページ ...] [--only vid,vid]   ('nbo' = tour/ 羽田・ナイロビ)
  出力: <出力>/<ページ>__<場面>.jpg (st_=知らない人 fr_=友達 pick_=先生を選ぶ画面 chg_=Change teacher?) と <ページ>.json(撮れた場面・エラー・外へ出ようとした通信の数)
  外部通信は全部止める(中継は呼ばない)。"""
import os, re, sys, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); TESTS = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(TESTS, 'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,PBY:PBY,DLG:DLG,startVid:startVid,ART:ART,artIdFor:artIdFor,showMap:showMap,"
          "ENC:typeof ENC!=='undefined'?ENC:null,FR:typeof FR!=='undefined'?FR:null,SCH:typeof SCH208!=='undefined'?SCH208:null};")
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "(function(){var s=7;window.__seed=function(){s=7};Math.random=function(){s=(s*16807)%2147483647;return s/2147483647}})();"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
        "function FR0(){this.start=function(){};this.stop=function(){};this.abort=this.stop}window.SpeechRecognition=FR0;window.webkitSpeechRecognition=FR0;")
PAGES = ['nbo', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
START = "(v)=>{var T=__T,pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){pl=T.PBY[k];break}}if(!pl)for(var k2 in T.PBY){if(T.PBY[k2].v&&T.PBY[k2].v.length){pl=T.PBY[k2];break}}T.G.evCont=null;T.startVid(pl,v,'ev')}"
BASES = "(st)=>{var r=[],seen={};Object.keys(__T.PBY).forEach(function(id){var pl=__T.PBY[id];if(!pl||pl.school)return;var B=__T.ENC.baseOf(id,st);if(!B)return;var a=__T.artIdFor({vid:B.v,d:__T.DLG[B.v],hub:null,ctx:null});if(seen[a])return;seen[a]=1;r.push([B.pl.id,B.v])});return r}"


def main():
    root, out = os.path.abspath(sys.argv[1]), sys.argv[2]; args = sys.argv[3:]; only = None
    if '--only' in args: i = args.index('--only'); only = set(args[i + 1].split(',')); args = args[:i] + args[i + 2:]
    os.makedirs(out, exist_ok=True); srv = serve(root); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--no-sandbox'])
        for page in args or PAGES:
            R = {'ok': [], 'err': {}, 'blocked': {}}
            ctx = br.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2); ctx.add_init_script(INIT); pg = ctx.new_page()
            def stop(r):
                h = re.sub(r'^https?://([^/]+).*$', r'\1', r.request.url); R['blocked'][h] = R['blocked'].get(h, 0) + 1; r.abort()
            pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), stop)
            def hk(route):
                x = route.fetch(); b = x.text(); assert HOOK in b; route.fulfill(response=x, body=b.replace(HOOK, EXPOSE + HOOK, 1))
            pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)

            def fresh():
                pg.goto('%s/tour/%sindex.html?ev=all&fr=quiet&mr=0' % (base, '' if page == 'nbo' else page + '/')); pg.wait_for_function('!!window.__T'); pg.wait_for_timeout(500); pg.mouse.click(4, 375)

            def shot(key, sel, full=False):
                p = os.path.join(out, page + '__' + key + '.jpg')
                if full: pg.screenshot(path=os.path.join(out, page + '__' + key + '@full.jpg'), type='jpeg', quality=72)
                b = pg.evaluate("(s)=>{var e=document.querySelector(s);if(!e)return null;var r=e.getBoundingClientRect();return [r.left,r.top,r.width,r.height]}", sel)
                if not b or b[2] < 50 or b[3] < 50: raise RuntimeError('枠が出ていない ' + sel)
                pg.screenshot(path=p, type='jpeg', quality=74, clip={'x': max(0, b[0]), 'y': max(0, b[1]), 'width': min(390, b[2]), 'height': min(844 - max(0, b[1]), b[3])}); R['ok'].append(key)

            def settle():
                pg.wait_for_timeout(200)
                pg.evaluate('()=>{if(__T.G.scene)__T.G.scene.artT0=-100}')
                for _ in range(12):   # 歩いて来る人は、止まって正面を向いた姿まで進める
                    w = pg.evaluate('()=>{var S=__T.G.scene;if(!S||!S.d||!S.d.wk1222)return 2;if(!S.wk1222||S.wk1222.t0==null)return 0;S.wk1222.t0=performance.now()-60000;return 1}')
                    if w: break
                    pg.wait_for_timeout(250)
                pg.wait_for_timeout(420)
            fresh()
            vids = [x for l in pg.evaluate("()=>{var r=[];for(var k in __T.PBY){var v=__T.PBY[k].v;if(v)r.push(v)}return r}") for x in l]
            vids += pg.evaluate('()=>Object.keys(__T.DLG)'); jobs = [('v', v, v, i) for i, v in enumerate(dict.fromkeys(vids))]
            for st, pre in ((1, 'st_'), (0, 'fr_')):
                try: jobs += [(pre, pre + v, pid, i) for i, (pid, v) in enumerate(pg.evaluate(BASES, st))]
                except Exception as ex: R['err'][pre] = str(ex)[:160]
            for code in pg.evaluate("()=>{var D=__T.SCH&&__T.SCH._D();return D?D.here:[]}"): jobs += [('pick', 'pick_' + code, code, 0), ('chg', 'chg_' + code, code, 0)]
            if page != PAGES[0]: jobs = [j for j in jobs if j[1] not in COMMON]
            jobs.sort(key=lambda j: j[1] in LAST)
            for kind, key, arg, i in jobs:
                if only and key not in only: continue
                for turn in (0, 1):
                    try:
                        pg.evaluate('()=>window.__seed()')
                        if kind in ('pick', 'chg'):
                            if kind == 'pick': pg.evaluate("(c)=>{var p=c==='nbo'?__T.PBY.eikai:__T.PBY[c+'school'];__T.SCH.open(p||{id:c,code:c})}", arg)
                            else: pg.evaluate("(c)=>{__T.SCH.after({vid:__T.SCH._D().c[c].v[0]},function(){})}", arg)
                            pg.wait_for_timeout(500); shot(key, '#sch208 .sw', True); pg.keyboard.press('Escape'); pg.wait_for_timeout(150); break
                        if kind == 'v': pg.evaluate(START, arg)
                        elif kind == 'st_': pg.evaluate('(p)=>{__T.ENC.stranger(p)}', arg)
                        else: pg.evaluate("([p,i])=>{try{__T.showMap()}catch(e){}var f=Object.keys(__T.FR.D.f);__T.ENC.friend(p,{fr:f[i%f.length],nomsg:1})}", [arg, i])
                        settle(); shot(key, 'body' if re.match(FULL, key) else '#sceneView .stage', '_sch_' in key)
                        if key in LAST or re.match(FULL, key): fresh()   # 画面いっぱいの場面・カードの札は、次の場面に重なって残る
                        break
                    except Exception as ex:
                        if turn: R['err'][key] = str(ex)[:160]
                        try: fresh()
                        except Exception as e2: R['err'][key] = 'fresh ' + str(e2)[:120]
            json.dump(R, open(os.path.join(out, page + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0); ctx.close(); print(page, len(R['ok']), 'err', R['err'], 'blocked', R['blocked'], flush=True)
        br.close()


# 全部の都市のページに同じものが入っている古い場面(練習・ナイロビの元の場面)。1ページ目(nbo)でだけ撮る
COMMON = set()
LAST = {'camp_demo1'}            # 口の形の練習のカードが画面に残るので、いちばん最後に撮る
FULL = r'(sage_|pick221|dream|win_decl)'   # 縦長の全画面の場面(賢者の広間・夢・宣言)は、画面全体を撮る
if __name__ == '__main__':
    p = os.path.join(HERE, 'common1228.txt')
    if os.path.exists(p): COMMON = set(open(p, encoding='utf-8').read().split())
    main()
