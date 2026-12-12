import sys, threading, http.server, socketserver, json
from playwright.sync_api import sync_playwright
import os
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads=True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=ROOT,**k)
    def log_message(s,*a): pass
srv=Q(('127.0.0.1',0),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
port=srv.server_address[1]
HOOK="requestAnimationFrame(frame);\n})();"
def hooked(route):
    r=route.fetch(); body=r.text()
    if HOOK in body: body=body.replace(HOOK,"window.__M=function(){return {MODE:MODE,setMode:setMode,PLACES:PLACES,G:G}};"+HOOK,1)
    route.fulfill(response=r,body=body)
pages={'tour/':['sage','hdep','hret','arr','stay','air','dep','eikai'],'tour/doha/':['arr','city','dep'],'tour/rovaniemi/':['arr','stay','dep'],'tour/athens/':['arr','city','dep'],'tour/rome/':['arr','city','dep'],'tour/zurich/':['arr','city','dep'],'tour/frankfurt/':['arr','city','dep'],'tour/honolulu/':['arr','city','dep'],'tour/sydney/':['arr','city','dep']}
JS="""()=>{var m=document.getElementById('map'),mr=m.getBoundingClientRect(),out=[],ns=[].slice.call(m.querySelectorAll('.node'));
 var bx=ns.map(function(n){var a=n.getBoundingClientRect(),l=n.querySelector('.nm').getBoundingClientRect();return {id:n.dataset.id,L:Math.min(a.left,l.left),R:Math.max(a.right,l.right),T:a.top,B:Math.max(a.bottom,l.bottom),nL:a.left,nR:a.right,nT:a.top,nB:a.bottom}});
 bx.forEach(function(b){if(b.L<mr.left-1||b.R>mr.right+1||b.T<mr.top-1||b.B>mr.bottom+1)out.push(b.id+' はみ出し')});
 for(var i=0;i<bx.length;i++)for(var j=i+1;j<bx.length;j++){var a=bx[i],b=bx[j];if(!(a.R<=b.L||b.R<=a.L||a.B<=b.T||b.B<=a.T))out.push(a.id+'×'+b.id+' 重なり')}
 var cv=document.getElementById('mapbg');return {w:mr.width,h:mr.height,out:out,asp:(m.clientWidth/m.clientHeight),bg:cv?cv.style.background:''}}"""
sizes=[(390,844),(412,915),(768,1024)]
tot=0
with sync_playwright() as p:
    b=p.chromium.launch()
    for vw,vh in sizes:
        for page,modes in pages.items():
            pg=b.new_page(viewport={'width':vw,'height':vh})
            pg.route(lambda u: u.startswith('http://127.0.0.1') and (u.split('?')[0].endswith('/') or u.split('?')[0].endswith('index.html')),hooked)
            pg.add_init_script("try{localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))}catch(e){}")
            pg.goto(f'http://127.0.0.1:{port}/{page}?check=1'); pg.wait_for_timeout(1300)
            for m in modes:
                pg.evaluate("(m)=>{__M().setMode(m)}",m); pg.wait_for_timeout(350)
                if pg.evaluate("()=>!!(window.OM198&&OM198.on())"):
                    # タスク198(2026-12-12 キング決定): 都市の地図は「1枚の地図(道型UI)」。背景は svg#omap の画像で、#map いっぱいに敷く(126 の「全体が入る箱」は廃止)。
                    # 重なり・はみ出し・余白の検査は tour-src/tests/test_onemap198.py が受け持つ。ここでは背景の絵があることだけ確かめる
                    h=pg.evaluate("()=>{var i=document.querySelector('#omap .om-bg image');return i?i.getAttribute('href'):''}")
                    if 'map-bg' not in h: print(vw,vh,page,m,'背景の絵なし(198)'); tot+=1
                    continue
                r=pg.evaluate(JS)
                if 'map-bg' not in r['bg']: print(vw,vh,page,m,'背景の絵なし'); tot+=1
                if abs(r['asp']-(0.625 if m=='sage' else 0.5714))>0.01: print(vw,vh,page,m,'縦横比がずれ',round(r['asp'],4)); tot+=1
                if r['out']: print(vw,vh,page,m,round(r['w']),round(r['h']),round(r['asp'],4),r['out']); tot+=len(r['out'])
            pg.close()
    b.close()
"""タスク126: 都市マップの背景(全体表示・ボタンの重なり/はみ出しなし)。使い方: python3 tour-src/tests/test_citymap126.py"""
print('NG件数',tot)
sys.exit(1 if tot else 0)
