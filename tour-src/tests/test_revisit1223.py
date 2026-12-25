# -*- coding: utf-8 -*-
"""2026-12-23 キング依頼「再訪と寄り道のボリュームを増やす」の恒常テスト。使い方: python3 tour-src/build.py のあと python3 -I -B tour-src/tests/test_revisit1223.py
キングの言葉(判定基準):
  - 全都市で場面数を50〜59から70以上へ。増やすのは再訪と寄り道だけ。必須の進行は延ばさない(再訪は任意)。
  - 空港の寄り道が薄い都市(ナイロビ0・ドーハ4・ロヴァニエミ4)は12以上。
  - 街の場所×回数(1回目/2回目/3回目)に空きが無い。到着の手続きの場所には足さない(済んだら入れない仕様)。出発ゲートの解放条件を変えない。
  - 新しい場面は既存の背景・人物の絵で成立させる(新しい絵・声は足さない)。
確かめること:
  A (ブラウザ不要) 場面の数(<都市>_ で始まる場面。ユーザーの数え方)・空港の寄り道(_x_)の数・台本の決まり(数字・使えない語・時間帯の語・往復の数・最後はお礼か別れ)・
     場所は到着の組でない・base はその場所の場面・必須の組(REQ210・DEP210・GROUPS)に新しい場面が無い・必須の流れ(play_order の chain)に入らない・
     街の場所と寄り道の場所は、どこも会話が3つ以上(1回目・2回目・3回目に空きが無い)。
  B (ブラウザ・チェックモード・全14ページ・新しい場面ぜんぶ) 1回目に会った人(base)の場面を見たあと、その場所をもう一度押すと、再訪の会話に台本の順で入る。
     base を見ていないと、再訪の会話は出ない(会っていない人が「また来たね」と言わない)。場面の絵は base の場面と同じ人(描かれる絵が同じ)・キングとルルがいる・絵の例外 0。
  到着の手続きの場所に再入場できないこと(本番モード)は test_fix1222night.py の E が見る(ここでは、到着の場所に再訪を足していないことを A3 で見る)。
  出発ゲートの解放(必須を全部終えると開く)は test_stuck1222.py(全14都市)が見る。実機(Android)の見え方・声は見ない。"""
import os, re, sys, json, time, threading, http.server, socketserver
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC)
bad = []
def chk(n, ok, v=''):
    print(('OK   ' if ok else 'NG   ') + n, (str(v)[:400] if (v != '' and not ok) else ''), flush=True)
    if not ok: bad.append(n)
rd = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()
PAGES = [('', 'nbo'), ('doha', 'doh'), ('rovaniemi', 'rvn'), ('athens', 'ath'), ('rome', 'rom'), ('zurich', 'zur'), ('frankfurt', 'fra'), ('london', 'lon'),
         ('lisbon', 'lis'), ('newyork', 'nyc'), ('honolulu', 'hnl'), ('sydney', 'syd'), ('singapore', 'sin'), ('bangkok', 'bkk')]
import rv1223_data as R, stalk_trouble as ST, fin1222_data as F

# ---------------- A ----------------
dlg = {}; grp = {}; html = {}
for page, code in PAGES:
    h = rd('tour/%sindex.html' % (page + '/' if page else '')); html[code] = h
    d = json.loads(re.search(r'var TOURDLG=(\{.*\});\n', h).group(1)); dlg[code] = d
    m = re.search(r'var PLACEGRP=\{(.*?)\}', h, re.S)
    grp[code] = dict(re.findall(r"(\w+):'(\w+)'", m.group(1))) if m else {}
    n = len([v for v in d if v.startswith(code + '_')]); x = len([v for v in d if v.startswith(code + '_') and '_x_' in v])
    chk('A1 %s: 場面が70以上(いま %d)' % (code, n), n >= 70, n)
    if code in ('nbo', 'doh', 'rvn'):
        chk('A2 %s: 空港の寄り道(_x_)が12以上(いま %d)' % (code, x), x >= 12, x)
BAN = re.compile(r"\b(price|prices|cheap|cheaper|expensive|how much|beer|wine|alcohol|drunk|cocktails?|bar|pub|whisky|religion|church|mosque|god|gods|politics|vote|election|weight|how old)\b", re.I)
TIME = re.compile(r"\b(good morning|good afternoon|good evening|good night|tonight|this morning|this evening|yesterday)\b", re.I)
places = ST.places()
# 2026-12-23 キング判断(proc1223): 済んだら入れないのは「本当の手続き」だけ。店・案内・乗り場は何回でも入れる → そこには再訪を足してよい
PROC = set(re.findall(r'([a-z0-9]+):[12]', re.search(r'var PROC1223=\{(.*?)\};', rd('tour-src/onemap.js'), re.S).group(1)))
new = []; probs = []
for code, its in R.SCENES.items():
    for it in its:
        v = R.vid(code, it); new.append((code, v, it))
        if v not in dlg[code]: probs.append((v, 'ページに無い')); continue
        if it['place'] not in places or it['base'] not in places[it['place']] and it['base'] not in [s for s in dlg[code] if s.startswith(code + '_')]: probs.append((v, 'base/場所'))
        g = grp[code].get(it['place'], '')
        if it['place'] in PROC: probs.append((v, '本当の手続きの場所(済んだら入れない) %s' % it['place']))
        tv = it['turns']
        if not 4 <= len(tv) <= 5: probs.append((v, '往復 %d' % len(tv)))
        for t in tv:
            for s in (t[1], t[3]) if t[0] == 'LU' else (t[0], t[2]):
                if re.search(r'[0-9]', s) or BAN.search(s) or TIME.search(s): probs.append((v, s))
        last = tv[-1]
        if F.cue_type(last[2] if last[0] != 'LU' else last[3]) not in ('thanks', 'bye', 'wish'): probs.append((v, '最後はお礼か別れ'))
        if not re.match(r'^%s_(rv_[a-z0-9_]+|x_jkia_[a-z0-9_]+|x_dep_[a-z0-9_]+)$' % code, v): probs.append((v, 'id の形'))
chk('A3 新しい再訪・寄り道の場面 %d(台本の決まり・場所・id)' % len(new), len(new) >= 270 and not probs, probs[:6])
a4 = [v for c, v, it in new if v in dlg[c] and it['base'] in dlg[c] and dlg[c][v]['sp'] != dlg[c][it['base']]['sp']]
chk('A4 新しい場面に話し手を足していない(base の人と同じ話し手=同じ声。絵は B3 で見る)', not a4, a4[:5])
trip = rd('tour-src/trip.js')
req = re.search(r'var REQ210=\{(.*?)\};', trip, re.S).group(1); dep = re.search(r'var DEP210=\{(.*?)\};', trip, re.S).group(1)
chk('A5 必須の組(REQ210)・出発(DEP210)は変えていない',
    "NBO:['nbo_arr','nbo_market','nbo_safari','nbo_air'],DOH:['doh_arr','doh_city'],RVN:['rvn_arr','rvn_stay','rvn_night']" in req.replace(' ', '') and "BKK:'bkk_dep'" in dep)
ids = set(v for _, v, _ in new)
chk('A6 新しい場面は trip.js(組・解放・日付)に出てこない', not [v for v in ids if v in trip])
gr = [v for c in html for v in ids if re.search(r"GROUPS=\{[^;]*'%s'" % v, html[c])]
chk('A7 新しい場面はページの組(GROUPS)に入らない', not gr, gr[:5])
po = json.load(open(os.path.join(SRC, 'play_order.json'), encoding='utf-8'))
chain = set(v for v, _ in po['chain'])
chk('A8 必須の流れ(play_order の chain)に入らない・すべて任意(isolated)', not (chain & ids) and all(v in po['isolated'] for v in ids), sorted(chain & ids)[:5])
# 場所×回数: 街の場所と寄り道の場所(到着・出発の組・ハブ・スクール・空港の丸を除く)は、会話が3つ以上
import stalk_data
gap = []
for page, code in PAGES:
    rv = ST.revisits(code)
    for pid, vs in places.items():
        own = [v for v in vs if v.startswith(code + '_') and v in dlg[code]]
        if not own: continue
        g = grp[code].get(pid, '')
        if pid in PROC or g.endswith('_dep') or pid in ('eikai', 'camp'): continue   # 本当の手続き(済んだら入れない)・出発の場所・英会話カフェ(先生を選ぶ場所)・合宿は対象外。到着の店・案内・乗り場は対象
        _blk = re.search(r"place\('%s',(.*?)(?=\n\s*place\(|\n\s*\]|\Z)" % pid, rd('tour-src/build.py'), re.S)
        if _blk and re.search(r"school=", _blk.group(1)): continue  # 英語スクールは対象外(▶で選ぶ場所は、選択肢を全部やったあとに再訪が出るので対象)
        n = len(set(own)) + len([v for v in rv.get(pid, []) if v in dlg[code]])
        if n < 3: gap.append((code, pid, n))
chk('A9 街の場所・寄り道の場所は、どこも1回目・2回目・3回目の会話がある(空き 0)', not gap, gap)
import apt_data as _apt
a11 = [(c, q['id'], len(q['v'])) for c in _apt.CODES for q in _apt.places(c) if len(q['v']) < 3]
chk('A11 空港の寄り道の丸(到着側の地図の丸)も、どこも会話が3つ以上(空き 0)', not a11, a11)
chk('A10 stalk.js: 覚えている人の再訪は base を見たあとだけ・時間帯の決まった人はその時間帯だけ', 'c.rvn&&c.rvn[v]' in rd('tour-src/stalk.js') and 'function todOk(b)' in rd('tour-src/stalk.js'))

# ---------------- ブラウザ ----------------
from playwright.sync_api import sync_playwright
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text()
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={ev:function(s){return eval(s)}};" + HOOK, 1))
INIT = ("try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}"
        "(function(){var o=CanvasRenderingContext2D.prototype.drawImage;window.__DR={};CanvasRenderingContext2D.prototype.drawImage=function(im){try{var s=im&&im.src?im.src.replace(/^.*assets\\/art\\//,''):'';if(s)window.__DR[s]=(window.__DR[s]||0)+1}catch(e){}return o.apply(this,arguments)}})();")
OUT = os.path.join(ROOT, 'ci-results', 'revisit1223-shots'); os.makedirs(OUT, exist_ok=True)
def open_page(br, page, q):
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=1); ctx.add_init_script(INIT)
    ctx.route(lambda u: not u.startswith(base), lambda r: r.abort())
    pg = ctx.new_page(); path = '/tour/%sindex.html' % (page + '/' if page else '')
    pg.route(re.compile(re.escape(path) + r'(\?.*)?$'), hooked)
    pg.goto(base + path + q); pg.wait_for_timeout(1500)
    return ctx, pg
def ev(pg, s):
    return pg.evaluate("(s)=>{try{var r=window.__T.ev(s);return r===undefined?null:JSON.parse(JSON.stringify(r))}catch(e){return 'ERR '+e.message}}", s)
NPCRE = re.compile(r'(^|[/_-])(king|lulu)([/_.-]|$)', re.I)   # honolulu の lulu は数えない
def drawn(pg, w=700):
    pg.wait_for_timeout(w); dr = pg.evaluate("Object.keys(window.__DR)")
    return set(d for d in dr if not re.search(r'(^|[/_-])(map|road|ui|icon|stamp)([/_.-]|$)', d, re.I))   # 地図・道・UI の絵は除く(背景の名前に flags などがあっても除かない)
# 2026-12-25: ホテル(中を選ぶ画面 hotel1225.js がある都市)は、💬 の付いた行を選ぶと再訪が始まる。ほかの場所は今までどおり、入るとすぐ始まる
EPJS = ("(function(){window.__EP=function(id){enterPlace(id);var p=PBY[id];if(p&&p.hin&&G.phase==='hub'){"
        "var b=[].slice.call(document.querySelectorAll('.hot1225 .dq')).filter(function(x){return x.textContent.indexOf('💬')>=0})[0];if(b)b.click()}}})()")
with sync_playwright() as p:
    br = p.chromium.launch(args=['--no-sandbox'])
    tot = 0
    for page, code in [x for x in PAGES if not os.environ.get('RV_ONLY') or x[1] in os.environ['RV_ONLY'].split(',')]:
        its = R.SCENES.get(code, [])
        if not its: continue
        ctx, pg = open_page(br, page, '?check=1'); ev(pg, EPJS)
        byp = {}
        for it in its: byp.setdefault(it['place'], []).append(it)
        order_bad = []; art_bad = []; need_bad = []; who_bad = []; tod_bad = []
        for pid, lst in byp.items():
            ev(pg, "save.seen={};showMap()")
            # base を見ていないと再訪は出ない
            ev(pg, "save.seen={};" + "".join("save.seen[%s]=1;" % json.dumps(v) for v in places[pid] if v.startswith(code + '_') and v not in [x['base'] for x in lst]) + "showMap();__EP(%s)" % json.dumps(pid))
            got = ev(pg, "G.scene&&G.scene.vid")
            if got and (got in [R.vid(code, x) for x in lst]): need_bad.append((pid, got))
            # base を見たあと: 台本の順(今までの再訪が先)
            olds = [v for v in ST.revisits(code).get(pid, []) if v not in [R.vid(code, x) for x in lst]]
            seen = dict((x['base'], 1) for x in lst); seen.update(dict((v, 1) for v in olds))
            if ev(pg, "!!(PBY[%s]&&PBY[%s].hub)" % (json.dumps(pid), json.dumps(pid))):   # ▶で選ぶ場所: 選択肢を全部やったあとに再訪が出る(proc1223)
                seen.update(dict((m, 1) for m in ev(pg, "(PBY[%s].menu||[]).map(function(m){return m[1]})" % json.dumps(pid)) or []))
            for i, it in enumerate(lst):
                v = R.vid(code, it)
                tl = ev(pg, "(window.TODONLY&&window.TODONLY[%s])||''" % json.dumps(it['base']))
                if tl:   # 時間帯の決まった人(朝食など): その時間帯の外では出ない → その時間帯にして続ける
                    no = [x for x in 'mden' if x not in tl][0]
                    ev(pg, "TOD.__n0=TOD.__n0||TOD.now;TOD.now=function(){return %s};save.seen=%s;showMap();__EP(%s)" % (json.dumps(no), json.dumps(seen), json.dumps(pid)))
                    if ev(pg, "G.scene&&G.scene.vid") == v: tod_bad.append((v, no))
                    ev(pg, "TOD.now=function(){return %s}" % json.dumps(tl[0]))
                else:
                    ev(pg, "if(TOD.__n0)TOD.now=TOD.__n0")
                ev(pg, "save.seen=%s;showMap()" % json.dumps(seen))
                ev(pg, "startVid(PBY[%s],%s,null)" % (json.dumps(pid), json.dumps(it['base']))); pg.evaluate("window.__DR={}")
                a = drawn(pg); bv = ev(pg, "G.scene&&G.scene.vid")
                if not set(x for x in a if not NPCRE.search(x)): a |= drawn(pg, 1500)   # 説明の札などで背景が出るのが遅い場面は、もう少し待って見る
                ev(pg, "save.seen=%s;showMap()" % json.dumps(seen)); pg.evaluate("window.__DR={}")
                ev(pg, "__EP(%s)" % json.dumps(pid))
                got = ev(pg, "G.scene&&G.scene.vid")
                # 同じ場所の、ほかの人(base)の再訪がまだ残っていて先に出ることがある(台本の順は人ごと)。その人の分を見たことにして続ける
                guard = 0
                while got != v and got in [R.vid(code, x) for x in lst] and guard < 8:
                    seen[got] = 1; ev(pg, "save.seen=%s;showMap();__EP(%s)" % (json.dumps(seen), json.dumps(pid))); got = ev(pg, "G.scene&&G.scene.vid"); guard += 1
                if got != v: order_bad.append((pid, v, got)); seen[v] = 1; continue
                b = drawn(pg)
                aa = set(x for x in a if not NPCRE.search(x)); bb = set(x for x in b if not NPCRE.search(x))   # キング・ルルは歩いて入る間の絵(walk)と立ち絵(idle)があるので、ほかの絵(背景・相手)で比べる
                if not (aa and aa <= bb) or not any(re.search(r'(^|[/_-])king([/_.-]|$)', x, re.I) for x in b) or not any(re.search(r'(^|[/_-])lulu([/_.-]|$)', x, re.I) for x in b):
                    art_bad.append((v, bv, sorted(a)[:4], sorted(b)[:4]))
                if ev(pg, "G.scene.d.who") != ev(pg, "DLG[%s].who" % json.dumps(it['base'])): who_bad.append(v)
                if i == 0 and len(os.listdir(OUT)) < 60: pg.screenshot(path=os.path.join(OUT, '%s.png' % v))
                seen[v] = 1; tot += 1
        er = ev(pg, "(window.__ARTERR&&window.__ARTERR.n||0)+(window.__ARTERR1222&&window.__ARTERR1222.n||0)")
        chk('B1 %s: base を見たあと、もう一度押すと再訪に台本の順で入る(%d場面)' % (code, len(its)), not order_bad, order_bad[:4])
        chk('B2 %s: base を見ていないと、再訪の会話は出ない' % code, not need_bad, need_bad[:4])
        chk('B3 %s: 絵は base の場面と同じ人・キングとルルがいる' % code, not art_bad, art_bad[:3])
        chk('B4 %s: 札は base の人と同じ・絵の例外 0' % code, not who_bad and not er, (who_bad[:3], er))
        chk('B6 %s: 時間帯の決まった人(朝食・夜景など)の再訪は、その時間帯の外では出ない' % code, not tod_bad, tod_bad[:3])
        ctx.close()
    chk('B5 再訪・寄り道の場面をブラウザで入った数(270以上)', tot >= 270, tot)
    br.close()
print('NG %d' % len(bad) if bad else 'ALL OK')
sys.exit(1 if bad else 0)
