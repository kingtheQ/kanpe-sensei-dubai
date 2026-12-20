# -*- coding: utf-8 -*-
"""カールの流れの組み替え(2026-12-16 キング決定)の恒常テスト(ヘッドレス)。使い方: python3 -I -B tour-src/tests/test_carlcrystal.py [スクショの出力先]
旧: 「先生の声と自分の声を重ねて聞く」→ 新: 手紙を読んだあと、裏で水晶玉の声(自分の声のネイティブ発音)を作り、できたらルルが光り、ビフォー/アフターを聞く。
E. 登場のセリフは1吹き出しだけ(名乗る前・名乗ったあと・全回数)。そのあとすぐ ▶ の選択肢
F. 流れ: 選ぶ → 手紙の文を発音する(先生の一言→お手本→録音)→ 重ね聞きはしない(「Listen!」・重ね聞き・もう一度のボタンが出ない)→ カールの小話(お礼＋会話)。
   小話が始まるときに、読んだ声(ビフォー)と手紙の文を水晶玉の声づくりへ渡す(1回だけ)。声が入らなかった(無音)ときは渡さない
G. 水晶玉の声ができたら、どの場面でもルルが光る(地図のルル・場面のルル)。カール・練習の画面では光らない。場面が切りかわったあと地図で、ルルが「水晶玉、光ってる！」
H. 水晶玉のない人は、手紙を読むだけで終わる(声づくりへは渡るが何も起きない・光らない)
J. 画面に「録音」「テスト」「測定」が出ない
声づくりの中身(声を作る・聞く・しまう・消す・作れなかったとき・「いらない」のあとの再提示)は test_crystal.py。実機のマイク・声の出来・実際の作る時間は確認できない。"""
import os, sys, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
src209 = open(os.path.join(HERE, 'test_carl209.py'), encoding='utf-8').read()
pre = src209.split("with sync_playwright() as pw:")[0].replace("'/tmp/c209'", "'/tmp/ccrys'")
pre = pre.replace("window.__T={AZV:AZV,", "window.__T={CRYS:window.CRYS,SPK:SPK,ARTLIT:ARTLIT,AZV:AZV,")
exec(pre)

with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required', '--use-fake-ui-for-media-stream', '--use-fake-device-for-media-stream'])

    # ================= E. 登場は1吹き出し =================
    p = mk(br); open_carl(p)
    E = p.evaluate("""()=>{var C=__T.CARL,o=[];
      [false,true].forEach(function(nm){for(var n=0;n<=17;n++){var c=__T.carlSv();c.named=nm?1:0;var sc=__T.carlScript?__T.carlScript(n):null;o.push({n:n,named:nm,len:sc?sc.meet.length:-1,line:sc?sc.meet[0][1]:'',face:sc?sc.meet[0][0]:''})}});return o}""") if p.evaluate("()=>typeof __T.carlScript") == 'function' else None
    p.close()
    if E is None:
        # carlScript は __T に出ていないので、実際に出して数える
        E = []
        for k in [0, 1, 3, 5]:
            p = mk(br); open_carl(p)
            p.evaluate("(k)=>{var c=__T.carlSv();c.n=k;c.lu=5;c.arm=1;c.named=k>=3?1:0;__T.storeSave()}", k)
            p.evaluate("()=>__T.onNode('bag')")
            wait(p, "()=>document.querySelector('#carlEnc .ceOpts')&&!document.querySelector('#carlEnc .ceOpts').hidden", 40)
            r = p.evaluate("()=>({log:__T.CE.log.map(function(x){return [x.f,x.t]}),opts:document.querySelectorAll('#carlEnc .ceOpt').length,sel:document.querySelector('#carlEnc .ceOpt.sel .nm').textContent})")
            E.append((k, r))
            p.close()
        chk('E1 登場のセリフは1吹き出しだけ(1・2・3・4・6回目)。そのあとすぐ ▶ の選択肢2つ・先頭が選択', all(len(r['log']) == 1 and r['opts'] == 2 and r['sel'] == "Sure! I'll read it." for k, r in E), [(k, r['log']) for k, r in E])
        chk('E2 1吹き出しに「挨拶＋お願い」(Could you read…/help me again)が入る・名乗ったあとは It\'s me, Carl. から', all(re.search(r'Could you|Can you|Would you', r['log'][0][1]) for k, r in E) and all("It's me, Carl" in r['log'][0][1] for k, r in E if k >= 3), [r['log'][0][1] for k, r in E])
        chk('E3 登場の顔は手紙を差し出す顔(offer)', all(r['log'][0][0] == 'offer' for k, r in E), [r['log'][0][0] for k, r in E])

    # ================= F・H. 流れ =================
    p = mk(br); open_carl(p)
    p.evaluate("""()=>{window.__lb=[];var C=window.CRYS;var o=C.letterBegin;C.letterBegin=function(t,r){window.__lb.push({t:t,size:r&&r.blob?r.blob.size:-1,ms:r?r.ms:-1,ce:!!(__T.CE&&__T.CE.after),type:r&&r.blob?r.blob.type:''});return o.apply(this,arguments)}}""")
    to_choice(p, 0); to_go(p)
    p.evaluate("()=>{window.__says=[];window.__ends=[];window.__rec=[]}")
    steps, pressed, snap, last = drive(p, 120)
    wait(p, "()=>__T.CE&&__T.CE.after&&__T.CE.log.length>=3", 60); p.wait_for_timeout(300)
    d = p.evaluate("()=>({says:window.__says.map(function(s){return s[0]}),lb:window.__lb,thanks:__T.CE?__T.CE.log.map(function(x){return x.t}):[],btn:window.__btnL.length,txt:window.__texts2.join(' ')})")
    paper0 = ' '.join(p.evaluate("()=>__T.CARL.letters.HND.paper") if False else p.evaluate("()=>(__T.CE&&__T.CE.sc?__T.CE.sc.paper:[])"))
    chk('F1 段は 先生の一言→お手本→録音 だけ(話し終えたらそのまま終わる)。重ね聞き・「もう一度」のボタンの段がない', steps == ['copy', 'rec'], steps)
    chk('F2 先生が「Listen, then copy me!」→手紙の全文を1回(お手本)。「Listen!」(重ね聞きの合図)は言わない', 'Listen, then copy me!' in d['says'] and 'Listen!' not in d['says'] and d['says'].count(paper0) == 1, d['says'])
    chk('F3 「もう一度発音する」のボタンが一度も出ない', d['btn'] == 0 and '🎤 もう一度発音する' not in d['txt'], d['btn'])
    lb = d['lb']
    chk('F4 カールの小話が始まるとき、読んだ声(ビフォー)と手紙の文を水晶玉の声づくりへ渡す(1回だけ・文は手紙の全文)', len(lb) == 1 and lb[0]['t'] == paper0 and lb[0]['size'] > 0 and lb[0]['ms'] > 0, lb)
    chk('F5 小話(お礼＋会話)がある・カールの小話は2つ以上の台詞', len(d['thanks']) >= 3, d['thanks'])
    st_ = p.evaluate("()=>({cl:(window.CRYS.state().save.cl)||null,lit:window.CRYS.lit(),glow:document.body.classList.contains('spk-lulu')})")
    chk('H1 水晶玉のない人: 声づくりへ渡しても何も作らない・光らない', st_['cl'] is None and not st_['lit'] and not st_['glow'], st_)
    wait(p, "()=>!__T.CE", 40)
    p.close()

    # 無音(声が入らなかった)ときは渡さない
    p = mk(br); open_carl(p)
    p.evaluate("()=>{window.__lb=[];var C=window.CRYS;var o=C.letterBegin;C.letterBegin=function(t,r){window.__lb.push(1);return o.apply(this,arguments)};window.__silent=1}")
    to_choice(p, 0); to_go(p)
    steps2, pressed2, snap2, last2 = drive(p, 120)
    p.wait_for_timeout(1500)
    nlb = p.evaluate("()=>window.__lb.length")
    chk('F6 声が入らず(無音)に終わったときは、水晶玉の声づくりへ渡さない', nlb == 0, nlb)
    p.close()

    # ================= G. 光る =================
    p = mk(br); open_carl(p)
    p.evaluate("""()=>{var s=window.CRYS.state().save;s.got=1;s.bag=1;s.age='y';s.cl={ph:'ready',t:Date.now()};window.__T.storeSave()}""")
    p.wait_for_timeout(700)
    g1 = p.evaluate("""()=>{var a=document.querySelector('#omap .om-lulu image');var an=a?getComputedStyle(a).animationName:'';return {lit:window.CRYS.lit(),spk:window.__T.SPK.lit('lulu'),body:document.body.classList.contains('spk-lulu'),map:!!a,anim:an,view:window.__T.G.view}}""")
    chk('G1 できたら、喋っていなくても ルルが光る(話者ハイライトと同じ光・地図のルルも光る)', g1['lit'] and g1['spk'] and g1['body'] and g1['map'] and g1['anim'] == 'spkLulu', g1)
    # 場面の中(art の canvas)でも artLit が呼ばれて光る
    n0 = p.evaluate("()=>window.__T.ARTLIT.n")
    p.evaluate("()=>{window.__T.startVid(window.__T.PBY.bag,'nbo_bag1',null)}"); p.wait_for_timeout(2500)
    g2 = p.evaluate("()=>({n:window.__T.ARTLIT.n,view:window.__T.G.view})"); g2['n0'] = n0
    chk('G2 場面の中でもルルが光る(場面の絵のルルに、話者ハイライトと同じ光の描きかたが当たる)', g2['n'] > n0, g2)
    # カールの画面では光らない
    p.evaluate("()=>{window.__T.showMap()}"); p.wait_for_timeout(300)
    p.evaluate("()=>{var c=__T.carlSv();c.n=0;c.lu=5;c.arm=1;c.named=0;__T.storeSave();__T.onNode('bag')}"); p.wait_for_timeout(1500)
    g3 = p.evaluate("()=>({lit:window.CRYS.lit(),spk:window.__T.SPK.lit('lulu'),ce:!!window.__T.CE})")
    chk('G3 カールの画面のあいだは、光らない(光るのは別れたあと)', g3['ce'] and not g3['lit'], g3)
    p.close()

    # 場面が切りかわって地図に落ち着いたら、ルルが「水晶玉、光ってる！」→ ▶ 2択
    p = mk(br); open_carl(p)
    p.evaluate("""()=>{var s=window.CRYS.state().save;s.got=1;s.bag=1;s.age='y';s.cl={ph:'ready',t:Date.now()};window.__T.storeSave()}""")
    p.wait_for_timeout(2600)
    e0 = p.evaluate("()=>!!document.querySelector('.crysov')")
    p.evaluate("()=>{window.__T.G.sid++;}"); p.wait_for_timeout(5200)
    e1 = p.evaluate("""()=>{var o=document.querySelector('.crysov');return o?{t:o.innerText,btn:[].map.call(o.querySelectorAll('button'),function(b){return b.textContent}),lit:window.CRYS.lit()}:null}""")
    chk('G4 光りはじめた場面のままでは言わない', not e0, e0)
    chk('G5 場面が切りかわって地図に落ち着いたら、ルル「水晶玉、光ってる！」→ ▶声の水晶玉をきく／▶水晶玉をしまう', e1 and '水晶玉、光ってる！' in e1['t'] and e1['btn'] == ['▶声の水晶玉をきく', '▶水晶玉をしまう'] and not e1['lit'], e1)
    chk('J1 画面に「録音」「テスト」「測定」が出ない(ルルのせりふ・選択肢)', e1 and not re.search(r'録音|テスト|測定', e1['t']), e1 and e1['t'])
    p.screenshot(path=SHOTS + '/g5_event.png')
    p.close()

print('\n' + ('全部OK' if not bad else 'NG %d件: %s' % (len(bad), bad)))
sys.exit(1 if bad else 0)
