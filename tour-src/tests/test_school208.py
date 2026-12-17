# -*- coding: utf-8 -*-
"""タスク208(先生チェンジ・英語スクール)の恒常テスト(ヘッドレス)。使い方: python3 -I tour-src/tests/test_school208.py
指示書 BRIEF-208: 各都市に英語スクール(ナイロビは既存の英会話カフェを流用)・女性/男性の先生(声の割り当ては30人)・短く話せる・自由時間の最後に一度だけ
「Change teacher? ▶Yes ▶No」・Yes=最後に話した先生の声が、以降のカール場面の重ね聞き左耳と宣言の相手になる・No=前の声のまま・未選択は先生ルル・
賢者の冒頭に先生さがしの一言・進行/日付/お金に影響なし・「復習」「テスト」「測定」は出さない・チェックモードで到達できる。

(1) データ: 30人(声・速さが指示書どおり)・15都市に女1・男1・同じ声が1ページに2人いない・先生の場面が全ページに入る・AZV_MAP.tch・賢者の5行目・trip.js の素通しと夜の問い
(2) 全15ページ(通常。羽田は券の前に地図が出ないので点検): 地図にスクール(ナイロビは英会話カフェ)・札・丸・2人のはみ出し/重なりなし・押すと先生えらびの画面(英語だけ・日本語/禁止語なし)
(3) 先生の場面: 背景画(15枚)と先生の絵(30枚)が実在して読める・art id が sch_<場面>・Enter で話す→最後まで終えると地図へ戻る
(4) 進行に影響なし: 旅の骨組み(kanpe-trip-v1)と世界マップの記録(kanpe-world-v1)が1バイトも変わらない
(5) 問い: 夜の前に一度だけ(話した後は聞かない・No=声そのまま・Yes=最後に話した先生)。話していなければ2人から選ぶ。未選択はルルのまま
(6) 声: Yes のあと AZV.voiceOf('lulu') は、宣言の場面だけ先生の声と速さ。ふつうの場面のルルは変わらない。overlay.js の左耳は AZV.tsp() を使う
(7) チェックモード: 全ページの地図にスクールが出る・点検パネル(CHECK)の「先生チェンジ(208)」の行で問いが開く(地図の見た目は通常と同じ=ボタンを足さない。202)
マイク・実機の見え方・Azure の本物の声は確認できない(このテストの音声は偽物)。"""
import os, re, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'flow025'))
sys.path.insert(0, os.path.join(os.path.dirname(HERE)))
from play import serve, INIT, ROOT
import teacher_data as TD, onemap_data
import window_data as WD
from playwright.sync_api import sync_playwright

bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
def rd(rel): return open(os.path.join(ROOT, rel), encoding='utf-8').read()
JP = re.compile(u'[぀-ヿ㐀-鿿]')
BANNED = ['復習', 'テスト', '測定']

# ---------- (1) データ ----------
BRIEF_F = ['en-US-SaraNeural', 'en-US-AriaNeural', 'en-US-JennyNeural', 'en-US-AmberNeural', 'en-US-MichelleNeural', 'en-GB-SoniaNeural', 'en-GB-LibbyNeural', 'en-IE-EmilyNeural',
           'en-GB-HollieNeural', 'en-AU-NatashaNeural', 'en-CA-ClaraNeural', 'en-US-AshleyNeural', 'en-US-ElizabethNeural', 'en-US-MonicaNeural', 'en-GB-MiaNeural']
BRIEF_M = ['en-US-RogerNeural', 'en-US-GuyNeural', 'en-US-ChristopherNeural', 'en-US-DavisNeural', 'en-US-BrianNeural', 'en-GB-ThomasNeural', 'en-GB-RyanNeural', 'en-IE-ConnorNeural',
           'en-GB-ElliotNeural', 'en-AU-WilliamNeural', 'en-CA-LiamNeural', 'en-US-JacobNeural', 'en-US-EricNeural', 'en-US-JasonNeural', 'en-US-KenNeural']
BRIEF_M[14] = 'en-AU-KenNeural'   # 指示書: 豪 Ken
chk('1a 30人の声が指示書どおり(女15・男15)', [t['voice'] for t in TD.TEACHERS if t['g'] == 'f'] == BRIEF_F and [t['voice'] for t in TD.TEACHERS if t['g'] == 'm'] == BRIEF_M)
rates = dict((t['name'], t['rate']) for t in TD.TEACHERS)
chk('1b 速さ: Sara/Roger=.88・Aria/Guy=1.08・Jenny/Christopher=.96・Amber/Davis=.92・ほかは1', rates['Sara'] == rates['Roger'] == .88 and rates['Aria'] == rates['Guy'] == 1.08 and rates['Jenny'] == rates['Christopher'] == .96
    and rates['Amber'] == rates['Davis'] == .92 and all(v == 1.0 for k, v in rates.items() if k not in ('Sara', 'Roger', 'Aria', 'Guy', 'Jenny', 'Christopher', 'Amber', 'Davis')))
chk('1c 15都市に女1・男1(30人が1人ずつ)・ナイロビに Thomas(既存カフェの声)・ニューヨークに Christopher(入国審査官の声)を置かない', len(TD.CITIES) == 15 and sorted(i for v in TD.CITY_TEACHERS.values() for i in v) == sorted(t['id'] for t in TD.TEACHERS)
    and 'm06' not in TD.CITY_TEACHERS['nbo'] and 'm03' not in TD.CITY_TEACHERS['nyc'])
for t in TD.TEACHERS:
    for rel in ['tour/assets/art/' + t['art'] + '.png']:
        if not os.path.exists(os.path.join(ROOT, rel)): bad.append('絵なし ' + rel)
for c in TD.CITIES:
    if not os.path.exists(os.path.join(ROOT, 'tour/assets/art/%s-school-v1.png' % c[8])): bad.append('背景なし ' + c[8])
chk('1d 先生の絵30枚・教室の背景15枚が実在する', not [b for b in bad if b.startswith(('絵なし', '背景なし'))], [b for b in bad if b.startswith(('絵なし', '背景なし'))][:3])
D = []
TD.add(D)
txt = ' '.join(str(x) for x in D)
chk('1e 先生の場面30本・画面の台詞に「復習/テスト/測定」がない・5往復以内・メールや個人名なし', len(D) == 30 and not any(w in txt for w in BANNED) and '@' not in txt and all(len(x['pairs']) <= 5 for x in D))
chk('1f 賢者の5行目=先生さがしの一言(字幕だけ。音声ファイルは無い=f None)。1〜4行目は188のまま', len(WD.SAGE_REV) == 5 and WD.SAGE_REV[4].get('f') is None and '先生' in WD.SAGE_REV[4]['jp'])   # タスク211で賢者の音声ファイル(f)は5行とも無くなった(英語で読む)。この行が古いままで止まっていたので、211の形に合わせた
tj = rd('tour-src/trip.js'); ov = rd('tour-src/overlay.js'); az = rd('tour-src/azvoice.js'); sj = rd('tour-src/school208.js')
chk('1g trip.js: afterScene は先生の場面で日・お金に何も足さず、会話の直後の問い(SCH208.after=タスク210)だけ通す。night は聞かない', "/^[a-z]{3}_sch_[fm]\\d\\d$/.test(S0.vid||'')" in tj and 'SCH208.after(S0,cont)' in tj and 'SCH208.wantAsk' not in tj and 'function night2(cb)' in tj)
mo = rd('tour-src/mouth.js')
chk("1h カールの練習(209)の mthTeacher が window.TEACHER_NOW を読み、overlay.js の左耳は mthTeacher の話者・速さを使う(未選択=ルル)", "window.TEACHER_NOW" in mo and "AZV.prep(MTH.sent,T.rate,1.35,T.sp)" in ov and 'window.TEACHER_NOW=function' in sj)
chk('1i school208.js: 画面の文字に「復習/テスト/測定」がなく、保存は端末の中だけ(localStorage)・外へ送る処理なし', not any(w in sj for w in BANNED) and 'fetch(' not in sj and 'XMLHttpRequest' not in sj and 'localStorage' in sj)
for c in TD.CITIES:
    if c[0] == 'nbo': continue
    sp = [s for s in onemap_data.SPOTS[c[1]] if s['id'] == c[0] + 'school']
    chk('1j %s: 地図のスクールは親(%s)から枝分かれする寄り道' % (c[1], c[7]), len(sp) == 1 and sp[0].get('branch', '').split('|')[0] == c[7] and [x['id'] for x in onemap_data.SPOTS[c[1]] if 'apt' not in x['id']][-1] == c[0] + 'school')   # 2026-12-17 空港イベントの寄り道(apt)は、スクールのあとに足される

# ---------- ヘルパ ----------
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,save:save,PBY:PBY,MODES:MODES,artIdFor:artIdFor,SCH208:SCH208,TRIP:TRIP,AZV:AZV,ART:ART};"
def hooked(route):
    r = route.fetch(); body = r.text()
    if HOOK in body: body = body.replace(HOOK, EXPOSE + HOOK, 1)
    route.fulfill(response=r, body=body)
def mk(br, vw=390, vh=844):
    ctx = br.new_context(viewport={'width': vw, 'height': vh}); ctx.add_init_script(INIT)
    ctx.add_init_script("localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));window.__perr=[];window.addEventListener('error',function(e){window.__perr.push(String(e.message))});")
    p = ctx.new_page(); p.errs = []; p.on('pageerror', lambda e, p=p: p.errs.append(str(e)[:160]))
    p.route('**/*', lambda r: r.abort() if '127.0.0.1' not in r.request.url else (hooked(r) if re.search(r'/index\.html$|/$', r.request.url.split('?')[0]) else r.continue_()))
    return p
def goto(p, page, check=False):
    url = '/tour/index.html' if page == 'tour' else '/tour/%s/index.html' % page
    p.goto(base + url + ('?check=1' if check else '')); p.wait_for_timeout(1400)
    p.evaluate("()=>{document.querySelectorAll('.trip-ov,.sr-ov').forEach(function(o){o.remove()})}")
def snap(p): return p.evaluate("()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);o[k]=localStorage.getItem(k)}return o}")
GEOM = r"""(id)=>{
 var M=document.getElementById('map').getBoundingClientRect(),o=[];
 function R(e){var r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]}
 function ov(a,b,t){t=t||1;return Math.min(a[2],b[2])-Math.max(a[0],b[0])>t&&Math.min(a[3],b[3])-Math.max(a[1],b[1])>t}
 OM198.st.pos=id;OM198.render(true);
 var sp=[].slice.call(document.querySelectorAll('#omap .om-spot')).map(function(g){var l=document.querySelector('#omap .om-lbl[data-for="'+g.dataset.id+'"] .om-plate');return {id:g.dataset.id,lb:l?R(l):null,d:R(g.querySelector('.om-disc'))}});
 var me=sp.filter(function(s){return s.id===id})[0];if(!me||!me.lb)return ['no spot'];
 if(me.lb[0]<M.left||me.lb[2]>M.right||me.lb[1]<M.top||me.lb[3]>M.bottom)o.push('札がはみ出し');
 if(me.d[0]<M.left||me.d[2]>M.right||me.d[1]<M.top||me.d[3]>M.bottom)o.push('丸がはみ出し');
 sp.forEach(function(b){if(b.id===id)return;if(b.lb&&ov(me.lb,b.lb))o.push('札どうし '+b.id);var e=[b.d[0]-3,b.d[1]-3,b.d[2]+3,b.d[3]+3];if(ov(me.lb,e,2))o.push('札×丸 '+b.id);var f=[me.d[0]-3,me.d[1]-3,me.d[2]+3,me.d[3]+3];if(b.lb&&ov(f,b.lb,2))o.push('丸×札 '+b.id)});
 var ac=[].slice.call(document.querySelectorAll('#omap .om-actor image')).map(R);
 ac.forEach(function(x,k){var w=x[2]-x[0],y=[x[0]+w*.2,x[1]+(x[3]-x[1])*.15,x[2]-w*.2,x[3]];if(ov(me.lb,y,2))o.push('札×'+(k?'キング':'ルル'))});
 return o}"""
OVL = "()=>{var r=document.getElementById('sch208');return r&&!r.hidden?{txt:r.innerText,rows:[].map.call(r.querySelectorAll('.opt button'),function(b){return b.textContent}),n:r.querySelectorAll('img.st8').length}:null}"
def play_scene(p, limit=900, answer=True):
    for _ in range(limit):
        p.wait_for_timeout(60)
        # タスク210: 会話の直後に「Change teacher?」が出る。answer=True は No で閉じて先へ(地図へ戻るまで見る)。False は、出たところで止まる
        if p.evaluate("()=>{var r=document.getElementById('sch208');return !!r&&!r.hidden&&/Change teacher\\?/.test(r.innerText)}"):
            if not answer: return 'ask'
            p.evaluate("()=>{var b=document.querySelectorAll('#sch208 .opt button');b[b.length-1].click()}"); p.wait_for_timeout(300)
        p.evaluate("()=>{var g=document.querySelector('.btn.go');if(g&&g.offsetParent)g.click();var j=document.querySelector('.jcard');if(j&&j.offsetParent)j.click()}")
        if p.evaluate("()=>__T.G.view") == 'map': return True
    return False

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
PAGES = []
for c in TD.CITIES:
    PAGES.append((c[2], c))
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])

    # ---------- (2)(3)(4) 全15都市 ----------
    for page, c in PAGES:
        code, key, _pg, jp, en, f, m, par, bgf = c
        tag = '%s(%s)' % (key, code)
        p = mk(br); goto(p, page, check=(code == 'hnd'))
        mode = 'eikai' if code == 'nbo' else 'sch'
        sid = 'eikai' if code == 'nbo' else code + 'school'
        p.evaluate("(m)=>{OM198.setMode(m)}", mode); p.wait_for_timeout(450)
        ids = p.evaluate("()=>OM198.st.spots.map(function(s){return s.id})")
        chk('2a %s 地図にスクールがある(%s)・鍵/霞みなし' % (tag, sid), sid in ids and p.evaluate("(id)=>{var s=document.querySelector('#omap .om-spot[data-id=\"'+id+'\"]');return !!s&&s.getAttribute('class').indexOf('lock')<0&&s.getAttribute('class').indexOf('future')<0}", sid), ids[-3:])
        g = p.evaluate(GEOM, sid)
        chk('2b %s スクールの札・丸・2人のはみ出し/重なりなし' % tag, not g, g)
        t0 = snap(p)
        p.evaluate("(id)=>OM198.tap(id)", sid); p.wait_for_timeout(2300)
        o = p.evaluate(OVL)
        chk('2c %s 先生えらびの画面: 英語だけ・先生の名前・Back・禁止語なし' % tag, o is not None and not JP.search(o['txt']) and not any(w in o['txt'] for w in BANNED)
            and o['rows'][-1].startswith('Back') and TD.TBY[TD.CITY_TEACHERS[code][0]]['name'] in o['rows'][0] and TD.TBY[TD.CITY_TEACHERS[code][1]]['name'] in o['rows'][1] and o['n'] == 2, o)
        tid = TD.CITY_TEACHERS[code][0]
        p.keyboard.press('Enter'); p.wait_for_timeout(1500)
        vid = TD.sid(code, tid)
        st = p.evaluate("()=>({vid:__T.G.scene&&__T.G.scene.vid,art:__T.artIdFor(__T.G.scene)})")
        chk('3a %s 先生の場面が始まる(%s)・art id=sch_%s' % (tag, vid, vid), st['vid'] == vid and st['art'] == 'sch_' + vid, st)
        ok_img = all(os.path.exists(os.path.join(ROOT, 'tour/assets/art', x)) for x in [bgf + '-school-v1.png', TD.TBY[tid]['art'] + '.png'])
        chk('3b %s 背景画と先生の絵が実在する' % tag, ok_img)
        done = play_scene(p)
        chk('3c %s 先生の場面を最後まで終えると地図へ戻る・JSエラーなし' % tag, done and not p.errs, p.errs[:2])
        t1 = snap(p)
        chk('4a %s 旅の骨組み(kanpe-trip-v1)と世界マップの記録(kanpe-world-v1)が1バイトも変わらない' % tag, t0.get('kanpe-trip-v1') == t1.get('kanpe-trip-v1') and t0.get('kanpe-world-v1') == t1.get('kanpe-world-v1'))
        if code == 'nbo':   # ナイロビ: 既存の英会話カフェの先生(場面 nbo_eikaiwa1)も同じ入口の3つめ
            p.evaluate("(id)=>OM198.tap(id)", sid); p.wait_for_timeout(2000)
            o = p.evaluate(OVL)
            chk('3d nbo 入口は先生2人+Cafe teacher(既存カフェ)+Back', o is not None and len(o['rows']) == 4 and o['rows'][2].startswith('Cafe teacher'), o)
            p.keyboard.press('ArrowDown'); p.keyboard.press('ArrowDown'); p.keyboard.press('Enter'); p.wait_for_timeout(1500)
            chk('3e nbo 3つめは既存の nbo_eikaiwa1(203・068の動きを壊さない)', p.evaluate("()=>__T.G.scene&&__T.G.scene.vid") == 'nbo_eikaiwa1')
        p.context.close()

    # ---------- (5)(6) 問いと声(ホノルル。同じ仕組みが全ページに入っている) ----------
    p = mk(br); goto(p, 'honolulu', check=False)
    chk('5a 未選択: 声の先生は無し(sp() が null)・夜に問いは出ない(スクールに行っていない)', p.evaluate("()=>__T.SCH208.sp()") is None and p.evaluate("()=>__T.SCH208.wantAsk()") is False)
    p.evaluate("()=>{OM198.setMode('sch')}"); p.wait_for_timeout(400)
    p.evaluate("()=>OM198.tap('hnlschool')"); p.wait_for_timeout(2000)
    p.keyboard.press('ArrowDown'); p.keyboard.press('Enter'); p.wait_for_timeout(1400)   # Christopher
    chk('5b 話した先生が記録される(最後に話した人=Christopher m03)', p.evaluate("()=>__T.SCH208.state().last.hnl") == 'm03')
    # タスク210(キング決定 2026-12-13。208の「自由時間の最後に一度だけ」を上書き): 先生との会話が終わった直後に、その場で聞く。何度でも。はなれた先生はもう選べない
    play_scene(p, answer=False); p.wait_for_timeout(600)
    o = p.evaluate(OVL)
    chk('5c 先生との会話が終わった直後に、その場で問いが出る(210)。夜の前には聞かない(wantAsk は偽)', o is not None and 'Change teacher?' in o['txt'] and p.evaluate("()=>__T.SCH208.wantAsk()") is False, o)
    chk('5d 問い: 「Change teacher?」と Yes(Christopher) / No(英語だけ)', o is not None and [r.split('\n')[0][:3] for r in o['rows']][:2] == ['Yes', 'No'] and 'Christopher' in o['rows'][0] and not JP.search(o['txt']), o)
    p.keyboard.press('ArrowDown'); p.keyboard.press('Enter'); p.wait_for_timeout(900)   # No
    chk('5e No: 声は前のまま(未選択=ルル)・地図へ戻る', p.evaluate("()=>__T.SCH208.sp()") is None and p.evaluate(OVL) is None and p.evaluate("()=>__T.G.view") == 'map', p.evaluate("()=>__T.G.view"))
    p.evaluate("()=>{window.__nd=0;__T.TRIP.night(function(){window.__nd++})}"); p.wait_for_timeout(600)
    chk('5f 夜の1枚のまえには聞かない(210)', p.evaluate(OVL) is None)
    p.evaluate("()=>{[].forEach.call(document.querySelectorAll('.trip-ov'),function(o){o.remove()})}")
    p.evaluate("()=>{__T.SCH208.ask(function(){},'hnl')}"); p.wait_for_timeout(1200)   # 点検の入口と同じ。Yes
    p.keyboard.press('Enter'); p.wait_for_timeout(600)
    chk('5g Yes: 最後に話した Christopher の声(tch_m03)が選ばれ、端末の中(kanpe-teacher-v1)に保存される', p.evaluate("()=>__T.SCH208.sp()") == 'tch_m03' and '"sel":"m03"' in snap(p).get('kanpe-teacher-v1', ''), (p.evaluate("()=>__T.SCH208.sp()"), snap(p).get('kanpe-teacher-v1')))
    # 声
    v = p.evaluate("""()=>{var A=__T.AZV,G=__T.G,S0=G.scene,r={};
      G.scene={vid:'hnl_cafe1',turns:[],ctx:{}};var n=A.voiceOf('lulu');r.normal=n&&n.lu?1:0;
      G.scene={vid:'win_decl',turns:[],ctx:{}};var d=A.voiceOf('lulu');r.decl=d?{v:d.v,r:d.r,lu:d.lu||0}:null;
      G.scene={vid:'x',turns:[{diag:'decl_end'}],ctx:{}};var ti=G.ti;G.ti=0;var e=A.voiceOf('lulu');G.ti=ti;r.end=e?{v:e.v,lu:e.lu||0}:null;
      G.scene=S0;r.tsp=A.tsp();r.rate=A.rate(A.voiceOf(A.tsp()),A.luStd);return r}""")
    chk('6a Yes のあと: 宣言(win_decl / 終わりの宣言)の相手は先生の声(Christopher・.96)・ふつうの場面のルルは変わらない', v['normal'] == 1 and v['decl'] and v['decl']['v'] == 'en-US-ChristopherNeural' and not v['decl']['lu'] and v['end'] and v['end']['v'] == 'en-US-ChristopherNeural' and v['tsp'] == 'tch_m03' and abs(v['rate'] - .96) < .001, v)
    tn = p.evaluate("()=>window.TEACHER_NOW()")
    chk('6a2 カールの練習の受け口 TEACHER_NOW(): Christopher・名前札・声tch_m03・速さ.96・絵のPNG', tn and tn['id'] == 'm03' and tn['en'] == 'Christopher' and tn['name'] == 'Christopher先生' and tn['sp'] == 'tch_m03' and abs(tn['rate'] - .96) < .001 and tn['img'].endswith('teacher/m03-christopher.png'), tn)
    p.evaluate("()=>__T.SCH208.reset()")
    chk('6b0 未選択は TEACHER_NOW()=null(先生ルルのまま)', p.evaluate("()=>window.TEACHER_NOW()") is None)
    chk('6b 選びなおし(reset)で未選択=ルルにもどる', p.evaluate("()=>__T.SCH208.sp()") is None and p.evaluate("()=>{var G=__T.G,S0=G.scene;G.scene={vid:'win_decl',turns:[]};var d=__T.AZV.voiceOf('lulu');G.scene=S0;return d&&d.lu?1:0}") == 1)
    # ---- タスク210: 何度でも・一方向(ここは未選択に戻したあと) ----
    VM, VF = p.evaluate("()=>{var c=__T.SCH208._D().c.hnl;return [c.v[c.t.indexOf('m03')],c.v[c.t.indexOf('f03')]]}")
    def after(vid):
        p.evaluate("(v)=>{window.__ac=0;__T.SCH208.after({vid:v},function(){window.__ac++})}", vid); p.wait_for_timeout(900); return p.evaluate(OVL)
    o = after(VM); chk('5f2 何度でも: 同じ先生ともう一度話すと、また聞かれる', o is not None and 'Change teacher?' in o['txt'], o)
    p.keyboard.press('Enter'); p.wait_for_timeout(600)   # Yes → Christopher
    chk('5f3 Yes: その時から Christopher(m03)。続きへ進む', p.evaluate("()=>__T.SCH208.sel()") == 'm03' and p.evaluate("()=>window.__ac") == 1)
    o = after(VM); chk('5f4 いまの先生と話しても、問いは出ない(すぐ続きへ)', o is None and p.evaluate("()=>window.__ac") == 1, o)
    o = after(VF); p.keyboard.press('Enter'); p.wait_for_timeout(600)   # Jenny へ変える
    chk('5f5 別の先生(Jenny)へ変えられる。はなれた Christopher は覚えられる(used)', p.evaluate("()=>__T.SCH208.sel()") == 'f03' and p.evaluate("()=>__T.SCH208.state().used") == ['m03'], p.evaluate("()=>__T.SCH208.state()"))
    o = after(VM); chk('5f6 一方向: はなれた先生(Christopher)と話しても、もう問いは出ない(選べない)', o is None and p.evaluate("()=>window.__ac") == 1 and p.evaluate("()=>__T.SCH208.sel()") == 'f03', o)
    o = after('nbo_eikaiwa1'); chk('5f7 スクールの先生でない場面(ナイロビの Cafe teacher)では出ない', o is None and p.evaluate("()=>window.__ac") == 1, o)
    p.evaluate("()=>__T.SCH208.reset()"); p.evaluate("()=>{var s=__T.SCH208.state();if(s.used.length)throw new Error('used not reset')}")
    # 話していない→Yes→2人から選ぶ
    p.evaluate("()=>{__T.SCH208.ask(function(){},'hnl')}"); p.wait_for_timeout(1000)
    p.keyboard.press('Enter'); p.wait_for_timeout(900)
    o = p.evaluate(OVL)
    chk('5h 話していないまま Yes: 2人から選ぶ画面(Jenny / Christopher)', o is not None and 'Jenny' in o['rows'][0] and 'Christopher' in o['rows'][1] and o['n'] == 2, o)
    p.keyboard.press('Enter'); p.wait_for_timeout(500)
    chk('5i 選ぶと Jenny(tch_f03)の声になる', p.evaluate("()=>__T.SCH208.sp()") == 'tch_f03')
    p.context.close()
    # AZV_MAP.tch: 全ページ
    for c in TD.CITIES:
        t = rd('tour/index.html' if c[2] == 'tour' else 'tour/%s/index.html' % c[2])
        m = re.search(r'"tch":(\{.*?\}\})', t)
        ok = m is not None and all(('"%s":{' % x['id']) in m.group(1) for x in TD.TEACHERS) and all(x['voice'] in t for x in TD.TEACHERS)
        if not ok: bad.append('AZV tch ' + c[2])
    chk('6c 全15ページ(14ファイル)の AZV_MAP に30人の声(tch)が入っている', not [b for b in bad if b.startswith('AZV tch')], [b for b in bad if b.startswith('AZV tch')][:3])

    # ---------- (6d) エンディング(先生えらびの部品が無いページ): 端末に保存された選択だけを読んで、終わりの宣言の相手が先生の声になる ----------
    ctx = br.new_context(viewport={'width': 390, 'height': 844}); ctx.add_init_script(INIT)
    ctx.add_init_script("localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));localStorage.setItem('kanpe-teacher-v1',JSON.stringify({sel:'f03',last:{},vis:{},asked:{}}));")
    pe = ctx.new_page(); pe.errs = []; pe.on('pageerror', lambda e: pe.errs.append(str(e)[:160]))
    def hooked_e(route):
        r = route.fetch(); body = r.text()
        if HOOK in body: body = body.replace(HOOK, "window.__T={G:G,AZV:AZV};" + HOOK, 1)
        route.fulfill(response=r, body=body)
    pe.route('**/*', lambda r: r.abort() if '127.0.0.1' not in r.request.url else (hooked_e(r) if re.search(r'/index\.html$|/$', r.request.url.split('?')[0]) else r.continue_()))
    pe.goto(base + '/tour/ending/index.html'); pe.wait_for_timeout(1500)
    ve = pe.evaluate("""()=>{var A=__T.AZV,G=__T.G,S0=G.scene,ti=G.ti;G.scene={vid:'ending',turns:[{diag:'decl_end'}],ctx:{}};G.ti=0;var d=A.voiceOf('lulu');G.scene={vid:'ending',turns:[{diag:'x'}],ctx:{}};var n=A.voiceOf('lulu');G.scene=S0;G.ti=ti;
      return {decl:d?{v:d.v,lu:d.lu||0,r:d.r}:null,normal:n&&n.lu?1:0,tsp:A.tsp()}}""")
    chk('6d エンディング: 選択が保存されていれば終わりの宣言の相手は Jenny(en-US-JennyNeural・.96)・ふつうの台詞のルルは変わらない・JSエラーなし', ve['decl'] and ve['decl']['v'] == 'en-US-JennyNeural' and abs(ve['decl']['r'] - .96) < .001 and ve['normal'] == 1 and not pe.errs, (ve, pe.errs[:2]))
    ctx.close()

    # ---------- (7) チェックモード ----------
    for page, c in PAGES:
        code = c[0]
        p = mk(br); goto(p, page, check=True)
        mode = 'eikai' if code == 'nbo' else 'sch'; sid = 'eikai' if code == 'nbo' else code + 'school'
        p.evaluate("(m)=>{OM198.setMode(m)}", mode); p.wait_for_timeout(350)
        ids = p.evaluate("()=>OM198.st.spots.map(function(s){return s.id})")
        p.click('#chkBtn'); p.wait_for_timeout(500)
        has = p.evaluate("()=>[].some.call(document.querySelectorAll('#chkPanel button, .chk-pan button, button'),function(b){return b.textContent.indexOf('Change teacher?')===0})")
        panel_ok = p.evaluate("()=>[].some.call(document.querySelectorAll('button'),function(b){return /^sch_|_sch_[fm]\\d\\d$/.test(b.textContent.trim())})")
        p.evaluate("()=>{[].forEach.call(document.querySelectorAll('button'),function(b){if(b.textContent.indexOf('Change teacher?')===0)b.click()})}"); p.wait_for_timeout(900)
        o = p.evaluate(OVL)
        chk('7 %s(%s) チェックモード: 地図にスクール・点検パネルに先生の場面と「Change teacher?」の行があり、押すと問いが開く' % (c[1], code), sid in ids and has and panel_ok and o is not None and 'Change teacher?' in o['txt'], (ids[-2:], has, panel_ok))
        p.context.close()

    # ---------- (8) 新しいゲームと先生(キングの判断 2026-12-13): 「はじめから」=未選択(先生ルル)に戻す・「つづきから」と2周目=引き継ぐ ----------
    TKEY = 'kanpe-teacher-v1'; TVAL = json.dumps({'sel': 'm03', 'last': {'hnl': 'm03'}, 'vis': {'hnl': 1}, 'asked': {'hnl': 1}})
    WSAVE = json.dumps({'v': 1, 'at': 'guam', 'seen': {'haneda': 1, 'guam': 1}, 'cleared': {'haneda': 1, 'guam': 1}})
    def wctx(local):   # 最初のページだけに入れる(あとから開くページで上書きしない)
        c = br.new_context(viewport={'width': 390, 'height': 780}); c.add_init_script(INIT)
        body = ''.join("localStorage.setItem(%s,%s);" % (json.dumps(k), json.dumps(v)) for k, v in local.items())
        c.add_init_script("try{if(!localStorage.getItem('__i208')){localStorage.setItem('__i208','1');localStorage.setItem('kd_prefs_v1',JSON.stringify({setSeen:1}));%s}}catch(e){}" % body)
        return c
    def wpage(c):
        q = c.new_page(); q.route('**/*', lambda r: r.abort() if '127.0.0.1' not in r.request.url else (hooked(r) if re.search(r'/tour/.*(index\.html|/)$', r.request.url.split('?')[0]) and '/ending/' not in r.request.url else r.continue_()))
        return q
    def title(q):
        q.goto(base + '/world/'); q.wait_for_timeout(700); q.click('#startBtn'); q.wait_for_timeout(250)
    def tget(q): return q.evaluate("(k)=>localStorage.getItem(k)", TKEY)
    # 8a 静的: 先生のキーを消すのは world の「はじめから」(clearTeacher)だけ。エンディング・旅の各ページ・ソースは消さない
    srcs = {}
    for dp, dn, fn in os.walk(ROOT):
        if '/.git' in dp or '/tests' in dp or '/docs' in dp or 'docs_unused' in dp: continue
        for f in fn:
            if f.endswith(('.js', '.html', '.py')):
                t = open(os.path.join(dp, f), encoding='utf-8', errors='ignore').read()
                if 'kanpe-teacher-v1' in t: srcs[os.path.relpath(os.path.join(dp, f), ROOT)] = t
    rm = sorted(k for k, t in srcs.items() if re.search(r"removeItem\(\s*['\"]kanpe-teacher-v1", t))
    w = rd('world/index.html')
    chk('8a 先生のキーを消すのは world の「はじめから」だけ(cYes と記録なしの はじめから)。つづきから・エンディング・旅のページは消さない', rm == ['world/index.html'] and w.count('clearTeacher();') == 2
        and "TRIP.reset();clearTeacher();viaSet(beginNewFromSet)" in w and "else{clearTeacher();viaSet(beginNewFromSet)}" in w and "$('cCont').addEventListener('click',function(){if($('cCont').getAttribute('aria-disabled')==='true')return;blip();viaSet(resume210)});" in w and 'clearTeacher' not in w[w.index('function resume210('):w.index('function resume210(') + 400], rm)   # 210: つづきから は resume210(滞在中の都市の地図へ直接。先生は消さない)
    # 8b はじめから(記録あり → 確認の Yes): 先生も未選択に戻る
    c = wctx({TKEY: TVAL, 'kanpe-world-v1': WSAVE, 'kanpe-tour-save-v1': json.dumps({'v': 1})}); q = wpage(c); errs8 = []; q.on('pageerror', lambda e: errs8.append(str(e)[:160]))
    title(q)
    chk('8b0 前提: 先生(Christopher)を選んだ記録がある', tget(q) == TVAL)
    q.click('#cNew'); q.wait_for_timeout(300)
    chk('8b1 確認(はい/いいえ)が出る', q.evaluate("()=>{var e=document.getElementById('cmdAsk');return !!(e&&!e.hidden)}"))
    q.click('#cNo'); q.wait_for_timeout(200)
    chk('8b2 確認で「いいえ」なら先生はそのまま', tget(q) == TVAL)
    q.click('#cNew'); q.wait_for_timeout(300); q.click('#cYes'); q.wait_for_timeout(300)
    chk('8b3 はじめから(確認で「はい」): 先生の記録が消える=未選択(先生ルル)', tget(q) is None)
    for _ in range(80):
        if '/tour/' in q.url: break
        q.wait_for_timeout(100)
    q.goto(base + '/tour/honolulu/index.html'); q.wait_for_timeout(1400)
    chk('8b4 はじめからの後の旅のページ: TEACHER_NOW()=null(先生ルル)・声の先生なし・JSエラーなし', q.evaluate("()=>window.TEACHER_NOW()") is None and q.evaluate("()=>__T.SCH208.sp()") is None and not errs8, errs8[:2])
    c.close()
    # 8c はじめから(旅の記録がない端末で、先生のキーだけ残っていた場合): それでも未選択に戻る
    c = wctx({TKEY: TVAL}); q = wpage(c); title(q)
    q.click('#cNew'); q.wait_for_timeout(300)
    chk('8c はじめから(記録なし・確認なし): 先生の記録が消える', tget(q) is None)
    c.close()
    # 8d つづきから: 引き継ぐ
    c = wctx({TKEY: TVAL, 'kanpe-world-v1': WSAVE}); q = wpage(c); title(q)
    q.click('#cCont'); q.wait_for_timeout(500)
    chk('8d1 つづきから: 先生の記録はそのまま', tget(q) == TVAL)
    q.goto(base + '/tour/honolulu/index.html'); q.wait_for_timeout(1400)
    tn = q.evaluate("()=>window.TEACHER_NOW()")
    chk('8d2 つづきからの後の旅のページ: 選んだ先生(Christopher・tch_m03)が引き継がれる', tn and tn['id'] == 'm03' and q.evaluate("()=>__T.SCH208.sp()") == 'tch_m03', tn)
    c.close()
    # 8e 2周目: 旅を終えて(エンディング→「Close the album」→世界マップ)次の旅へ。先生は引き継ぐ
    c = wctx({TKEY: TVAL, 'kanpe-world-v1': WSAVE}); q = wpage(c)
    q.goto(base + '/tour/ending/index.html'); q.wait_for_timeout(1500)
    chk('8e1 エンディングを開いても先生の記録はそのまま', tget(q) == TVAL)
    q.goto(base + '/world/?map=1'); q.wait_for_timeout(800)
    chk('8e2 アルバムを閉じた先(世界マップ ?map=1)でも先生の記録はそのまま', tget(q) == TVAL and q.evaluate("()=>{var e=document.getElementById('sMap');return !!(e&&e.offsetParent)}"))
    q.goto(base + '/tour/index.html'); q.wait_for_timeout(1400)
    tn = q.evaluate("()=>window.TEACHER_NOW()")
    chk('8e3 次の旅(世界一周編のページ)でも選んだ先生(Christopher)が続く', tn and tn['id'] == 'm03', tn)
    c.close()
    br.close()
print('結果:', 'すべてOK' if not bad else 'NG %d件: %s' % (len(bad), bad[:8]))
sys.exit(1 if bad else 0)
