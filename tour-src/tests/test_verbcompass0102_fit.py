# -*- coding: utf-8 -*-
"""2027-01-02 動詞のコンパス: 14都市の全部のカンペを、本当のカンペの画面(showCue)で1つずつ出して測る。
  (1) 長い語が、紙の右から出ない  (2) 「カンペを そのまま…」の1行がカンペと重ならず、文字の大きさがオフ(本編)と同じ  (3) その1行が切れない・2行にならない
  390×844・360×740 の声の番と、360×740 の単語を押す番。相手の台詞もその番のもの(長い台詞だと、紙が低くなる)。コンパスがオフの時は (1) だけ。
使い方: python3 -B tour-src/tests/test_verbcompass0102_fit.py [都市のページ名 …] (全部の番を1度に: VC_FIT=all)   (Playwright の Chromium が要る)"""
import os, sys
sys.dont_write_bytecode = True
sys.argv, only = sys.argv[:1], sys.argv[1:]
_H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_verbcompass0102_ui.py')
_s = open(_H, encoding='utf-8').read(); exec(compile(_s[:_s.index('\nwith sync_playwright() as pw:') + 1], _H, 'exec'))   # 開き方・作り物の音声・写真は、もとのテストと同じ
SWEEP = r"""async(o)=>{var E=function(k){return __T.ev(k)},D=E('DLG'),G=E('G'),show=E('(function(){return showCue()})'),fit=E('(function(c){fitCue(c)})'),stop=E('(function(){clearTimers();stopSay()})'),seen={},R={n:0,right:[],gap:[],way:[],size:[],tight:0,min:999,slim:0};
 __save().keep={it_vcomp:1,vc_tried:1};if(o.off)__save().keep.vc_off=1;__pref('silent',o.silent?1:0);VCOMP.sync();
 var v0=Object.keys(D).filter(function(k){return D[k].story&&!D[k].win&&!D[k].hook&&D[k].lines&&D[k].lines.length>2})[0];__start(v0);stop();var S=G.scene,T0=S.turns[0];
 var L=[];Object.keys(D).forEach(function(v){var q='';(D[v].lines||[]).forEach(function(l){if(typeof l.n==='string'){q=l.n;return}[l.y].concat((l.opts||[]).map(function(x){return x.y})).forEach(function(y){if(typeof y==='string'&&y&&!/[\u3040-\u30FF\u4E00-\u9FFF]/.test(y)&&!l.diag&&!seen[y]){seen[y]=1;L.push([v,q.replace(/\*/g,''),y])}})})});
 for(var i=0;i<L.length;i++){var x=L[i];stop();G.ti=0;S.turns=[Object.assign({},T0,{npc:x[1],cue:x[2],cueJp:'',opts:null,cards:null,pk:null,diag:0})];show();await 0;await 0;var c=document.querySelector('#panel>.cue');if(!c)continue;fit(c);R.n++;
  if(!o.off){var mh=function(){return document.querySelector('#msgText').offsetHeight},sz=function(){return [].map.call(c.querySelectorAll('.w'),function(e){return getComputedStyle(e).fontSize}).join()},a1=sz(),h1=mh();__save().keep.vc_off=1;VCOMP.sync();var c0=document.querySelector('#panel>.cue');fit(c0);c=c0;var a0=sz(),h0=mh();delete __save().keep.vc_off;VCOMP.sync();c=document.querySelector('#panel>.cue');fit(c);if(a0!==a1&&h0===h1)R.size.push([x[0],x[2],a0,a1])}
  var b=c.getBoundingClientRect(),w=[].map.call(c.querySelectorAll('.w'),function(e){return e.getBoundingClientRect()}).filter(function(r){return r.width}),rt=Math.max.apply(0,w.map(function(r){return r.right})),tp=Math.min.apply(0,w.map(function(r){return r.top})),y=c.querySelector('.vcway');
  if(rt>b.right-3)R.right.push([x[0],x[2],Math.round(rt-b.right)]);
  if(!o.off&&o.en){if(y)R.way.push([x[0],x[2],'英語だけの町で出た'])}
  else if(!o.off){if(!y){R.way.push([x[0],x[2],'1行が無い']);continue}var q=y.getBoundingClientRect(),g=tp-q.bottom;R.min=Math.min(R.min,Math.round(g));if(g<12)R.tight++;if(g<0)R.gap.push([x[0],x[2],Math.round(g)]);if(q.height>30||y.scrollWidth>y.clientWidth+1||q.right>b.right)R.way.push([x[0],x[2],q.height])}
  else if(y)R.way.push([x[0],x[2],'オフなのに出た'])}
 stop();return R}"""
MODES = [('声 390', 390, 844, {}), ('声 360', 360, 740, {}), ('単語を押す 360', 360, 740, {'silent': 1}), ('オフ 360', 360, 740, {'off': 1})]
# 1つの番で約9千文を何度も測るので、番ごとに別のテストに分けて回す(見る項目は同じ)。このファイルは 声 390。残りの3つは _fit360 / _fittap / _fitoff
_m = os.environ.get('VC_FIT', '声 390'); MODES = [x for x in MODES if _m in ('all', x[0])]; assert MODES, _m
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    for nm, w, h, o in MODES:
        cnt = 0; bad3 = {'right': [], 'gap': [], 'way': [], 'size': []}; tight = 0; mn = 999; er = []
        for c in (only or TOUR):
            c = '' if c == 'nairobi' else c; p = P(br, c, w=w, h=h); r = p.g.evaluate(SWEEP, dict(o, en=bool(c)));   # 2027-01-02: 日本語の案内は羽田・ナイロビまで。ほかの町は1行を出さない er += p.st()['errs']
            if SHOTS and not o and c in ('newyork', 'honolulu', 'london', 'singapore'):
                for q, y in {'newyork': [('Next! Passport. What is the purpose of your visit?', '*Sightseeing*. *Here* is my *passport*.')], 'honolulu': [("Sure, you can. There's a trail to the top. But visitors need a reservation. Did you make one?", 'A *reservation*? *No*, *we* *did* *not* *know* that.')]}.get(c, []):
                    p.g.evaluate("a=>{var G=__T.ev('G');G.ti=0;G.scene.turns=[Object.assign({},G.scene.turns[0],{npc:a[0],cue:a[1]})];__T.ev('showCue')()}", [q, y]); p.go(300); p.shot('fit-' + c)
            p.ctx.close(); cnt += r['n']; tight += r['tight']; mn = min(mn, r['min'])
            for k in bad3: bad3[k] += r[k]
        chk('%s: カンペ %d 文、長い語が紙の右から出ない' % (nm, cnt), (cnt > 4000 or only) and not bad3['right'], (len(bad3['right']), bad3['right'][:6]))
        if not o.get('off'): chk('%s: 1行とカンペが重ならない(いちばん狭い所 %dpx・12px未満 %d文)' % (nm, mn, tight), not bad3['gap'], (len(bad3['gap']), bad3['gap'][:6])); chk('%s: 文字の大きさがオフ(本編)と同じ' % nm, not bad3['size'], (len(bad3['size']), bad3['size'][:6]))
        chk('%s: %s' % (nm, '番の1行は出ない' if o.get('off') else '番の1行は、ナイロビでは1行に収まり、ほかの町では出ない'), not bad3['way'], (len(bad3['way']), bad3['way'][:6]))
        chk('%s: ページのエラーなし' % nm, not er, er[:3])
    br.close()
print('結果: 失敗 %d' % len(bad)); sys.exit(1 if bad else 0)
