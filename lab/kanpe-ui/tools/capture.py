# -*- coding: utf-8 -*-
"""本編(tour/)の実物の画面から、デモに使う部品を写し取る: 当たっている CSS だけ・場面の絵・画面の骨組み(HTML)。
使い方: python3 -B lab/kanpe-ui/tools/capture.py [chromium の場所]   → lab/kanpe-ui/src/ の game.css, desk.html, oath.html, desk.webp, sage.webp, mic.png を書きかえる
本編のファイルは読むだけ(書きかえない)。外への通信は harness が止める。"""
import base64, io, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE))); OUT = os.path.join(os.path.dirname(HERE), 'src')
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'tests', 'e2e156'))
import harness
from harness import serve, INIT, sync_playwright
harness.EXPOSE = harness.EXPOSE[:-2] + (",showCue:function(){return showCue()},showMap:function(){try{return showMap()}catch(e){}},"
    "startAny:function(v){var P=PBY.ticket||PBY[Object.keys(PBY)[0]];return startVid(P,v,'ev')},"
    "stopAll:function(){try{clearTimers()}catch(e){}try{stopSay()}catch(e){}}};")
PREF = "try{localStorage.setItem('chk1:kd_prefs_v1',JSON.stringify({bgm:0,beat:0,voice:0,rate:1,silent:0,big:0,pitch:1.6,mode:0}))}catch(e){}"
FAKESR = "(function(){function FS(){window.__sr=this}FS.prototype.start=function(){var s=this;setTimeout(function(){s.onstart&&s.onstart({})},5)};FS.prototype.abort=FS.prototype.stop=function(){};window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();"
CUE = "(a)=>{var G=__T.G,L=G.scene.turns;__T.stopAll();G.ti=a[0];if(a[1])L[a[0]].cue=a[1];if(a[2])L[a[0]].npc=a[2];G.phase='npc';__T.showCue();document.getElementById('who').textContent=(L[a[0]].ctx?L[a[0]].ctx.who:G.scene.d.who)||''}"
# いまの画面に当たっている規則だけを、元の順番のまま集める(疑似クラス・疑似要素は外して当たりを見る)
CSS = r"""()=>{var out=[];function hit(sel){return sel.split(/,(?![^(]*\))/).some(function(s){s=s.replace(/::?(before|after|active|focus-visible|hover|disabled)/g,'').trim()||'*';
    s=s.replace(/\.(ev|on|ovf|ovfm|diag|chipm|live|shown)\b/g,'');if(!s||/^[>+~]/.test(s))s='*';try{return !!document.querySelector(s)}catch(e){return false}})}
  function walk(rs){var o='';for(var i=0;i<rs.length;i++){var r=rs[i];if(r.type===1){if(hit(r.selectorText))o+=r.cssText+'\n'}else if(r.type===4||r.type===12){var x=walk(r.cssRules).replace(/\n/g,' ');if(x)o+='@'+(r.type===4?'media ':'supports ')+(r.conditionText||r.media.mediaText)+'{'+x+'}\n'}else if(r.type===7)o+=r.cssText.replace(/\n/g,' ')+'\n'}return o}
  [].forEach.call(document.styleSheets,function(s){try{out.push(walk(s.cssRules))}catch(e){}});return out.join('')}"""


def open_scene(br, base, pg, vid, h=780, dsf=1):
    ctx = br.new_context(viewport={'width': 390, 'height': h}, device_scale_factor=dsf)
    for s in (INIT, PREF, FAKESR): ctx.add_init_script(s)
    p = ctx.new_page(); harness.Probe(base, lambda: '').attach(ctx)
    p.goto(base + '/' + pg + '?check=1'); p.wait_for_selector('#chkBtn', state='attached', timeout=60000); p.wait_for_timeout(900); p.mouse.click(4, 450)
    p.evaluate("(v)=>{__T.stopAll();__T.showMap();__T.startAny(v)}", vid)
    for _ in range(60):
        p.wait_for_timeout(120)
        if p.evaluate("(v)=>{var G=__T.G;return !!(G.scene&&G.scene.vid===v&&(G.scene.turns||[]).length)}", vid): break
    p.wait_for_timeout(1500); return ctx, p


def launch(pw, exe=None):
    a = ['--no-sandbox', '--autoplay-policy=no-user-gesture-required']
    return pw.chromium.launch(executable_path=exe, args=a + ['--use-gl=angle', '--use-angle=swiftshader']) if exe else pw.chromium.launch(args=a)


def main(exe=None):
    from PIL import Image
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]; css = []
    with sync_playwright() as pw:
        br = launch(pw, exe)
        for name, pg, vid, ti, cv, img in (('desk', 'tour/doha/', 'doh_dep_checkin', 0, 'sceneA', 'desk.webp'), ('oath', 'tour/', 'sage_decl', 1, 'spt1221', 'sage.webp')):
            ctx, p = open_scene(br, base, pg, vid); p.evaluate(CUE, [ti, '', '']); p.wait_for_timeout(1300)
            b = base64.b64decode(p.evaluate("(i)=>document.getElementById(i).toDataURL('image/png')", cv).split(',')[1])
            Image.open(io.BytesIO(b)).convert('RGB').save(os.path.join(OUT, img), 'WEBP', **({'lossless': True} if img == 'desk.webp' else {'quality': 82}), method=6)
            css.append(p.evaluate(CSS))
            html = p.evaluate("()=>{var s=document.getElementById('sceneView').cloneNode(true);var c=s.querySelectorAll('canvas');[].forEach.call(c,function(x){x.remove()});return s.innerHTML}")
            cls = p.evaluate("()=>[document.body.className,document.getElementById('sceneView').className,document.getElementById('micFab').outerHTML]")
            open(os.path.join(OUT, name + '.html'), 'w', encoding='utf-8').write('<!-- body: %s / sceneView: %s -->\n%s\n<!-- mic -->\n%s\n' % (cls[0], cls[1], html, cls[2]))
            ctx.close()
        br.close()
    import difflib      # 2つの場面の規則を、本編での順番のまま1つにまとめる(CSS は順番で勝ち負けが変わるため)
    A, B = [[r for r in x.split('\n') if r] for x in css]; o = []
    for op, i, j, k, l in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        o += A[i:j] if op in ('equal', 'delete') else (A[i:j] + B[k:l])
    t = '\n'.join(o); t = re.sub(r'url\("?data:[^)]*\)', 'none', t)
    open(os.path.join(OUT, 'game.css'), 'w', encoding='utf-8').write('/* 本編の実物の画面(tour/doha の doh_dep_checkin と tour の sage_decl)に当たっている CSS の写し。tools/capture.py が作る。手で直さない */\n' + t + '\n')
    m = os.path.join(ROOT, 'tour', 'assets', 'art', 'mic-large-v1.png')
    if os.path.exists(m): open(os.path.join(OUT, 'mic.png'), 'wb').write(open(m, 'rb').read())
    print('css', len(t), sorted((f, os.path.getsize(os.path.join(OUT, f))) for f in os.listdir(OUT)))


if __name__ == '__main__': main(sys.argv[1] if len(sys.argv) > 1 else None)
