# -*- coding: utf-8 -*-
"""タスク195 常設テスト: 夜の1枚とアルバムの写真が「その日の最後の場面の実画」になっているか。python3 tour-src/tests/test_photo195.py
 (a) 全28日(スター券)＋ow券の作ってある日: その日の最後の場面を note() で記録 → 夜の写真の記録(ph.a)が、その場面の実画の名前と一致し、
     夜の1枚の canvas が実画(320×200=比率1.6・切り抜きなし)で描かれ、実画を縮めた絵と画素が近い。実画の無い場面は a を持たず従来(320×150)。
 (b) 実画の記録が無い古いセーブ(ph に a が無い・cur に art が無い): 夜の写真が出る(従来の描き方・320×150)。a が壊れた値のときも落ちる
 (c) 保存→読み込みで a が残る(clean)。不正な名前(../ や .png でないもの)は捨てる
 (d) アルバム: 実画の日の写真が実画の色で描かれる(3日分の別々の実画で、画面の写真の位置の平均色が実画に最も近い)・実画でない日は従来の幅
 (e) JS エラーなし
実画そのものが無い場面は一覧で出す(報告用)。マイク・実機は確認できない。"""
import os, re, sys, json, io
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(HERE, 'flow025'))
from play import serve
from playwright.sync_api import sync_playwright
from PIL import Image
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)
PAGE = {}   # スター券の日 → ページ(test_night181 と同じ並び)
for td, sub in {1:'',2:'',3:'',5:'',6:'doha',7:'doha',8:'rovaniemi',9:'rovaniemi',10:'rovaniemi',11:'athens',12:'athens',13:'rome',14:'zurich',15:'frankfurt',16:'london',18:'lisbon',19:'newyork',20:'newyork',21:'honolulu',22:'honolulu',23:'honolulu',24:'honolulu',25:'sydney',26:'singapore',27:'bangkok',28:'bangkok',29:''}.items(): PAGE[td] = sub
INIT = ("try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
# その日の最後の場面を、TRIP の表(ROWS・GROUPS)から決め、そのページの台詞(TOURDLG)から bg を読む
LAST = """([tk,td])=>{var r=TRIP.rowOf(td),gs=r&&r[5]||[];if(!gs.length)return null;
 var g=TRIP.GROUPS[gs[gs.length-1]];if(!g||!g.length)return null;var row=g[g.length-1],sfx=tk==='star'?'_star':'_ow',v=row[0];
 row.forEach(function(x){if(x.slice(-sfx.length)===sfx)v=x});return v}"""
NIGHT = """([tk,td,vid,bg,isev])=>{try{localStorage.removeItem('kanpe-trip-v1')}catch(e){}
 var o=document.querySelector('.trip-ov');if(o)o.remove();
 TRIP.hooks.say=function(){};TRIP.reset&&TRIP.reset();TRIP.sync();TRIP.setTicket(tk);var s=TRIP.state();
 s.day=td;s.td=td;s.ph='day';s.cur={led:[],pick:[]};
 var d={bg:bg};if(isev)d.ev=1;TRIP.note({vid:vid,d:d});s.ph='night';
 var n=TRIP.nightInfo();TRIP.night(function(){});
 return {ph:n.photo,art:TRIP.artOf({vid:vid,d:d})}}"""
PIX = """()=>new Promise(function(res){var cv=document.querySelector('.trip-photo');if(!cv)return res(null);
 var tries=0;(function w(){var ph=window.__ph;tries++;if(tries>60)return res({w:cv.width,h:cv.height,ar:cv.style.aspectRatio,data:null});
  setTimeout(function(){var g=cv.getContext('2d'),dd=g.getImageData(0,0,cv.width,cv.height).data,sm=[0,0,0],n=0;for(var i=0;i<dd.length;i+=4){sm[0]+=dd[i];sm[1]+=dd[i+1];sm[2]+=dd[i+2];n++}
   res({w:cv.width,h:cv.height,ar:cv.style.aspectRatio,mean:sm.map(function(x){return x/n})})},tries>1?0:400)})()})"""
def mean_of(path):
    im = Image.open(os.path.join(ROOT, 'tour', 'assets', 'art', path)).convert('RGB').resize((320, 200), Image.LANCZOS)
    px = im.getdata(); n = len(px); return [sum(p[i] for p in px) / n for i in range(3)]
def close(a, b, tol=14): return all(abs(a[i] - b[i]) <= tol for i in range(3))
ERR = []; noart = []
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT)
    pg = ctx.new_page(); pg.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    cur = [None]
    def openpage(sub):
        if cur[0] == sub: return
        pg.goto(base + '/tour/' + (sub + '/' if sub else '')); pg.wait_for_timeout(900); cur[0] = sub
    def dlg_bg(vid):
        return pg.evaluate("(v)=>{try{var x=(typeof TOURDLG!=='undefined'&&TOURDLG[v])||null;return x?(x.bg||''):null}catch(e){return null}}", vid)
    # TOURDLG はページの中の変数。見えないページは、生成ページの文字から bg を読む
    def bg_from_html(sub, vid):
        h = open(os.path.join(ROOT, 'tour', sub, 'index.html') if sub else os.path.join(ROOT, 'tour', 'index.html'), encoding='utf-8').read()
        m = re.search(r'"%s": \{[^{}]{0,400}?"bg": "([A-Za-z0-9_]+)"' % re.escape(vid), h)
        return m.group(1) if m else ''
    okdays = 0
    for tk, days in (('star', sorted(PAGE)), ('ow', list(range(1, 20)))):
        for td in days:
            sub = PAGE[td] if tk == 'star' else {4:'doha',5:'doha',6:'rovaniemi',7:'rovaniemi',8:'london',9:'london',10:'newyork',11:'newyork',12:'honolulu',13:'honolulu',14:'honolulu',15:'sydney',16:'singapore',17:'bangkok',18:'bangkok'}.get(td, '')
            openpage(sub)
            vid = pg.evaluate(LAST, [tk, td])
            if not vid: continue
            bg = dlg_bg(vid) or bg_from_html(sub, vid)
            r = pg.evaluate(NIGHT, [tk, td, vid, bg or 'x', False]); pg.wait_for_timeout(200)
            exp = r['art']; a = r['ph'].get('a', '')
            if not exp:
                noart.append('%s%d %s(%s) bg=%s' % (tk, td, vid, sub or 'nbo', bg)); chk('%s DAY%d 実画なしの場面は a を持たず従来の写真' % (tk, td), a == '' and pg.evaluate(PIX)['h'] == 150, vid); continue
            p = pg.evaluate(PIX)
            ok = a == exp and p['h'] == 200 and p['w'] == 320 and p['ar'].replace(' ', '') == '320/200' and close(p['mean'], mean_of(exp), 22)
            chk('%s DAY%d 夜の写真=最後の場面(%s)の実画 %s' % (tk, td, vid, exp), ok, '' if ok else (a, exp, p['w'], p['h'], p['ar'], [round(x) for x in (p['mean'] or [])], [round(x) for x in mean_of(exp)]))
            okdays += ok
    print('実画で描けた日:', okdays)
    # (b) 古いセーブ
    openpage('athens')
    r = pg.evaluate("""()=>{var o=document.querySelector('.trip-ov');if(o)o.remove();TRIP.hooks.say=function(){};TRIP.reset&&TRIP.reset();TRIP.sync();TRIP.setTicket('star');var s=TRIP.state();
      s.day=11;s.td=11;s.ph='night';s.nph={s:'ahotel',k:'day',f:0};s.cur={led:[],pick:[]};TRIP.night(function(){});return JSON.stringify(s.nph)}""")
    p = pg.evaluate(PIX); chk('(b) 実画の記録が無い古い写真は従来の描き方(320×150・描画あり)', p['h'] == 150 and p['mean'] and sum(p['mean']) > 30, p)
    r = pg.evaluate("""()=>{var o=document.querySelector('.trip-ov');if(o)o.remove();var s=TRIP.state();s.ph='night';s.nph={s:'ahotel',k:'day',f:0,a:'../x.png'};TRIP.night(function(){});return 1}""")
    p = pg.evaluate(PIX); chk('(b) 壊れた実画名でも写真は出る(従来)', p['h'] == 150 and p['mean'] and sum(p['mean']) > 30, p)
    r = pg.evaluate("""()=>{var o=document.querySelector('.trip-ov');if(o)o.remove();var s=TRIP.state();s.ph='night';s.nph={s:'ahotel',k:'day',f:0,a:'no-such-art-v9.png'};TRIP.night(function(){});return 1}""")
    pg.wait_for_timeout(600); p = pg.evaluate(PIX); chk('(b) 読めない実画名(無いファイル)でも写真は出る(従来)', p['h'] == 150 and p['mean'] and sum(p['mean']) > 30, p)
    # (c) 保存→読み込み
    r = pg.evaluate("""()=>{TRIP.reset&&TRIP.reset();TRIP.sync();TRIP.setTicket('star');var s=TRIP.state();s.day=2;s.td=2;s.ph='day';s.cur={led:[],pick:[]};
      TRIP.note({vid:'ath_hotel1',d:{bg:'ahotel'}});TRIP.save();var raw=JSON.parse(localStorage.getItem('kanpe-trip-v1'));
      raw.cur.eart='../evil.png';raw.cur.art='ok-v1.png';raw.days=[{d:1,td:1,ph:{s:'a',k:'day',f:0,a:'athens-hotel-v2.png'},led:[],pick:[]},{d:2,td:2,ph:{s:'a',k:'day',f:0,a:'x/../y.png'},led:[],pick:[]}];
      localStorage.setItem('kanpe-trip-v1',JSON.stringify(raw));return 1}""")
    pg.reload(); pg.wait_for_timeout(900)
    r = pg.evaluate("()=>{TRIP.sync();var s=TRIP.state();return {art:s.cur.art||'',eart:s.cur.eart||'',a1:s.days[0]&&s.days[0].ph.a||'',a2:s.days[1]&&s.days[1].ph.a||''}}")
    chk('(c) 保存→読み込みで実画名が残り、不正な名前は捨てられる', r == {'art': 'ok-v1.png', 'eart': '', 'a1': 'athens-hotel-v2.png', 'a2': ''}, r)
    # (d) アルバム
    pg.goto(base + '/tour/ending/'); pg.wait_for_timeout(300)
    ARTS = ['athens-hotel-v2.png', 'london-hotel-v1.png', 'hotel-front.png']
    seed = {'v':1,'trip':1,'tk':'star','day':5,'td':6,'ph':'morning','bun':1,'legs':[],'cur':{'led':[],'pick':[]},
            'days':[{'d':1,'td':1,'ph':{'s':'sage','k':'day','f':0},'led':[['ticket',958900,'JPY']],'pick':[]}] +
                   [{'d':i + 2,'td':i + 2,'ph':{'s':'ahotel','k':'day','f':0,'a':ARTS[i]},'led':[['dinner',(i + 1) * 10000,'JPY']],'pick':[]} for i in range(3)]}
    ctx2 = br.new_context(viewport={'width': 390, 'height': 780}); ctx2.add_init_script(INIT.replace('},8)}','},1800)}'))   # 読み上げを遅くして、各ページを数秒見せる
    ctx2.add_init_script("try{if(!sessionStorage.getItem('seeded')){sessionStorage.setItem('seeded','1');localStorage.setItem('kanpe-trip-v1',%s)}}catch(e){}" % json.dumps(json.dumps(seed)))
    p2 = ctx2.new_page(); p2.on('pageerror', lambda e: ERR.append(str(e)[:160]))
    p2.goto(base + '/tour/ending/'); p2.wait_for_timeout(500)
    cands = {a: mean_of(a) for a in ARTS}; hit = set(); frames = 0
    for i in range(120):
        p2.wait_for_timeout(450)
        try: p2.click('.trip-ov', timeout=300)
        except Exception: pass
        try: png = p2.locator('#scene').screenshot()
        except Exception: continue
        im = Image.open(io.BytesIO(png)).convert('RGB').resize((320, 298), Image.LANCZOS)
        box = im.crop((56, 56, 264, 183)); px = list(box.getdata()); n = len(px); m = [sum(q[k] for q in px) / n for k in range(3)]
        best = min(ARTS, key=lambda a: sum(abs(m[k] - cands[a][k]) for k in range(3)))
        if sum(abs(m[k] - cands[best][k]) for k in range(3)) < 45: hit.add(best); frames += 1
        if len(hit) == len(ARTS): break
    chk('(d) アルバムの写真が実画の色で出る(3日分の実画が、それぞれ出た)', len(hit) == len(ARTS), (sorted(hit), frames))
    br.close()
chk('(e) JS エラーなし', not ERR, ERR[:3])
print('実画の無い場面(写真は従来の絵):', len(noart)); [print('  ', x) for x in noart]
print('\nALL OK' if not bad else '\nNG: %s' % bad); sys.exit(1 if bad else 0)
