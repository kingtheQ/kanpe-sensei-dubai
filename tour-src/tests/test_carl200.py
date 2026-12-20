# -*- coding: utf-8 -*-
"""タスク200(カール遭遇UIの直し)の常設テスト(ヘッドレス)。使い方: python3 -I tour-src/tests/test_carl200.py [スクショの出力先]
(1) 会話枠の位置: 選択肢が出る前後で、カールの会話枠(.ceSay)の位置・大きさが変わらない(＝下部の固定位置)。選択肢は枠の上に重なり、枠とは重ならない
(2) 先生ルル登場の音: 練習の画面で先生ルルが現れるとき、短いチャイム(3音・約0.5秒)が1回だけ鳴る
(3) 先生ルルの大きさ: 枠(#gsLulu)の80%以下
(4) 手紙の枠: 横長(幅>高さ×1.5)・画面の幅の9割以上・手紙らしい紙(.lp)・文字は28px以上・書体は手書き風/明朝系・カンペのカード(縦長・白)ではない。
    遭遇の種類で紙がかわる(手紙/チケット/メモ)。タスク206: 単語の練習は無いので、GO のあとも便箋のまま
マイク・実機の音・実機の書体の見えかたは確認できない。"""
import os, sys, re, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_carl167.py'), encoding='utf-8').read()
exec(src.split("srv = serve(ROOT)")[0].replace("'/tmp/c167'", "'/tmp/c200'").replace("get theme(){return carlTheme.last}", "get theme(){return carlTheme.last},get chime(){return carlTeachChime.last}"))
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
Q = ("()=>{var q=function(s){var e=document.querySelector(s);if(!e)return null;var b=e.getBoundingClientRect();return [Math.round(b.left),Math.round(b.top),Math.round(b.width),Math.round(b.height)]};"
     "return {say:q('#carlEnc .ceSay'),opts:q('#carlEnc .ceOpts'),win:q('#carlEnc .ceWin')}}")
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])
    for vp in [(390, 780), (360, 640)]:
        p = mk(br); p.set_viewport_size({'width': vp[0], 'height': vp[1]}); p.add_init_script("window.__holdSR=1")
        p.goto(base + '/tour/index.html'); p.wait_for_timeout(1500); p.mouse.click(4, 450); p.wait_for_timeout(900)
        p.evaluate("()=>{__T.save.seen.nbo_immig1=1;__T.storeSave();__T.showMap()}"); p.wait_for_timeout(500)
        p.evaluate("()=>{var c=__T.carlSv();c.lu=5;c.arm=1;__T.storeSave()}")
        p.evaluate("()=>__T.onNode('bag')")
        wait(p, "()=>__T.CE&&__T.CE.log.length>=1", 10)
        seen = []
        for i in range(120):   # 台詞が進むあいだ、枠の位置を記録し続ける
            seen.append(p.evaluate(Q)['say'])
            if p.evaluate("()=>{var o=document.querySelector('#carlEnc .ceOpts');return !!o&&!o.hidden}"): break
            p.wait_for_timeout(100)
        p.wait_for_timeout(400); a = p.evaluate(Q)
        seen = [s for s in seen if s]
        tops = set(s[1] + s[3] for s in seen + [a['say']])   # 下端(＝下に固定)
        chk('1a [%dx%d] 会話枠の下端は台詞のあいだも選択肢が出たあとも同じ(下部の固定位置)' % vp, len(tops) == 1, sorted(tops))
        chk('1b [%dx%d] 選択肢が出る前後で枠の位置・大きさが同じ' % vp, seen[0][0] == a['say'][0] and seen[0][2] == a['say'][2] and seen[-1] == a['say'], (seen[-1], a['say']))
        chk('1c [%dx%d] 選択肢は枠の上に出る(枠と重ならない・画面内)' % vp, a['opts'][1] + a['opts'][3] <= a['say'][1] and a['opts'][1] >= 0, a)
        p.screenshot(path=SHOTS + '/1_choice_%dx%d.png' % vp)
        p.close()
    # ---- (2)(3)(4) 練習の画面 ----
    for k, item, vp in [(0, 'letter', (390, 780)), (1, 'ticket', (390, 780)), (2, 'memo', (390, 780)), (2, 'memo', (360, 640))]:
        p = mk(br); p.set_viewport_size({'width': vp[0], 'height': vp[1]}); item = item
        p.add_init_script("window.__holdSR=1"); p.goto(base + '/tour/index.html'); p.wait_for_timeout(1500); p.mouse.click(4, 450); p.wait_for_timeout(900); spy(p)
        p.evaluate("()=>{__T.save.seen.nbo_immig1=1;__T.storeSave();__T.showMap()}"); p.wait_for_timeout(500)
        p.evaluate("(k)=>{var c=__T.carlSv();c.n=k;c.lu=5;c.arm=1;c.named=k>=3?1:0;__T.storeSave();window.__notes=[]}", k)
        p.evaluate("()=>__T.onNode('bag')")
        wait(p, "()=>document.querySelector('#carlEnc .ceOpts')&&!document.querySelector('#carlEnc .ceOpts').hidden", 40)
        p.evaluate("()=>{window.__notes=[]}")
        p.click('#carlEnc .ceOpt[data-k="read"]')
        wait(p, "()=>document.querySelector('#mtTch')&&document.querySelector('#mtCard .lt')", 30); p.wait_for_timeout(700)
        r = p.evaluate("""()=>{var g=function(s){var e=document.querySelector(s);if(!e)return null;var b=e.getBoundingClientRect();return [b.left,b.top,b.width,b.height]};
          var lt=document.querySelector('#mtCard .lt'),cs=getComputedStyle(lt),lp=document.querySelector('#mtCard .lp');
          return {notes:window.__notes.slice(),chime:__T.chime,tch:g('#mtTch'),lulu:g('#gsLulu'),lp:g('#mtCard .lp'),stage:g('#sceneView .stage'),
           cls:document.querySelector('#mtCard').className,fs:parseFloat(cs.fontSize),ff:cs.fontFamily,bg:getComputedStyle(lp).backgroundColor,
           sv:document.getElementById('sceneView').classList.contains('mtLetter')}}""")
        chk('2 [%s %dx%d] 先生ルルが現れるとき、チャイム(3音・約0.5秒)が1回' % (item, vp[0], vp[1]), r['notes'] == [3] and r['chime'] and r['chime']['ok'] and abs(r['chime']['len'] - .5) < .01, (r['notes'], r['chime']))
        chk('3 [%s] 先生ルルは枠の80%%以下(前は100%%)' % item, r['tch'][2] <= r['lulu'][2] * .805 and r['tch'][3] <= r['lulu'][3] * .805, (r['tch'], r['lulu']))
        chk('4a [%s] 手紙の枠は横長(幅>高さ)で画面の幅の9割以上(タスク209: 紙が3〜5文になり高さが増えたので 1.5倍→1倍)' % item, r['lp'][2] > r['lp'][3] and r['lp'][2] >= r['stage'][2] * .9, (r['lp'], r['stage']))
        chk('4b [%s] 紙の種類(.lt-%s)・文字は17px以上(3〜5文の紙は長さに合わせて21〜30px。小さい画面は先生に重ならないよう最小17pxまで縮む。タスク209)・字はくっきりした丸ゴシック(217。前は手書き風)が先頭' % (item, item), ('lt-' + item) in r['cls'] and r['fs'] >= 17 and re.search(r'M PLUS Rounded', r['ff'].split(',')[0]), (r['cls'], r['fs'], r['ff'][:60]))
        chk('4c [%s] 手紙の紙は白(カンペのカード #fff8ea)でない' % item, r['bg'] not in ('rgb(255, 248, 234)', 'rgb(255, 255, 255)'), r['bg'])
        chk('4e [%s] 手紙が先生ルルの頭に重ならない' % item, r['lp'][1] + r['lp'][3] <= r['tch'][1] + 4, (r['lp'], r['tch']))
        p.screenshot(path=SHOTS + '/2_letter_%s_%d.png' % (item, vp[0]))
        if item == 'letter':
            # タスク206/209: 単語の練習は無い。GO のあとも、紙(便箋)のまま読む
            p.click('#panel .btn.go')
            wait(p, "()=>__T.MT&&__T.MT.step==='copy'", 30); p.wait_for_timeout(1500)
            w = p.evaluate("()=>{var c=document.querySelector('#mtCard');return {cls:c.className,sv:document.getElementById('sceneView').classList.contains('mtLetter'),lt:!!c.querySelector('.lt')}}")
            chk('4d GO のあとも便箋のまま(単語カードには変わらない)', w['sv'] and w['lt'] and 'word' not in w['cls'], w)
            p.screenshot(path=SHOTS + '/3_read.png')
        p.close()
if bad:
    print('NG %d件' % len(bad)); sys.exit(1)
print('すべてOK')
