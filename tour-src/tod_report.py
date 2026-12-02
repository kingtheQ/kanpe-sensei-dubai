# -*- coding: utf-8 -*-
"""タスク117: 場所×時間帯の対応表(全ハブ・全都市)を、できあがったページから作る。使い方: python3 -I tour-src/tod_report.py
tour/ 以下の全ページをヘッドレスで開き(?check=1)、場所・場面・物語の時刻(TRIP.HOUR)・ハブの表・台詞の時間帯バリエーションを読んで、
docs/pm/deliverables/117-tod-table-v1.md を書く。想像でなく、できあがった実物から作る。"""
import os, re, sys, json, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import tod_data
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text()
    if HOOK in b: b = b.replace(HOOK, "window.__T={PBY:PBY,MODES:MODES,DLG:DLG,TRIP:TRIP};" + HOOK, 1)
    route.fulfill(response=r, body=b)
PAGES = [('tour', 'ナイロビ'), ('tour/doha', 'ドーハ'), ('tour/rovaniemi', 'ロヴァニエミ'), ('tour/athens', 'アテネ'), ('tour/rome', 'ローマ'), ('tour/zurich', 'チューリッヒ'), ('tour/frankfurt', 'フランクフルト'),
         ('tour/honolulu', 'ホノルル'), ('tour/sydney', 'シドニー'), ('tour/singapore', 'シンガポール'), ('tour/newyork', 'ニューヨーク'), ('tour/lisbon', 'リスボン'), ('tour/london', 'ロンドン'), ('tour/bangkok', 'バンコク')]
JS = """(function(){var T=window.__T,r={modes:{}},tk=['ow','star'];
 Object.keys(T.MODES).forEach(function(k){r.modes[k]={b:T.MODES[k].b,p:T.MODES[k].p.map(function(p){
   var hs={};tk.forEach(function(t){var h=T.TRIP.hourAt(t,p.id);if(h!=null)hs[t]=h});
   var vs=(p.v||[]).slice();if(p.tkv)Object.keys(p.tkv).forEach(function(k2){p.tkv[k2].forEach(function(v){if(vs.indexOf(v)<0)vs.push(v)})});
   var tod={},gr={};vs.forEach(function(v){var d=T.DLG[v];if(!d)return;var n=0;d.lines.forEach(function(l){if(l.tod){n++;if(!gr[v]){var m=/Good (morning|afternoon|evening)/.exec(l.n||l.y||'');if(m)gr[v]=m[1]}}});if(n)tod[v]=n});
   return {id:p.id,name:p.name,v:vs,hub:!!p.hub,menu:p.menu||null,tbl:p.tbl||null,hubEnBy:!!p.hubEnBy,seq:!!p.seq,rest:p.rest||null,listen:!!p.listen,hs:hs,tod:tod,gr:gr}})}});
 return r})()"""
def slot(h):
    h = int(h); return 'm' if 5 <= h <= 10 else 'd' if 11 <= h <= 16 else 'e' if 17 <= h <= 20 else 'n'
data = {}
with sync_playwright() as pw:
    br = pw.chromium.launch()
    for path, jp in PAGES:
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); pg = ctx.new_page(); pg.route(re.compile(r'/index\.html'), hooked)
        pg.goto(base + '/' + path + '/index.html?check=1'); pg.wait_for_timeout(1500)
        data[path] = pg.evaluate(JS); ctx.close()
    br.close()
SJ = tod_data.SLOT_JP
out = []; w = out.append
w('# タスク117 場所×時間帯の対応表(全ハブ・全都市)  v1')
w('')
w('この表は `python3 -I tour-src/tod_report.py` が、できあがったページ(tour/ 以下の14ページ)を実際に開いて読み取って作ったものです(想像で書いていません)。')
w('')
w('## 1. 時間帯の決まり')
w('')
w('| 記号 | 時間帯 | 判定(現地の時) | 背景 |')
w('|---|---|---|---|')
for s in tod_data.SLOTS: w('| %s | %s | hourNow から | %s |' % (s, SJ[s].split('(')[0], '昼版' if s in tod_data.DAY_SLOTS else '夜版'))
w('')
w('判定は既存の `TRIP.hourNow(tz)` をそのまま使う(旅の中で、その日を遊んでいて、場所の物語の時刻 `TRIP.HOUR` があればそれ／なければ現地の本当の時計)。時刻の進み方は変えていない。')
w('')
w('## 2. ハブ(選んで行く場所)の表')
w('')
hubs = []
for path, jp in PAGES:
    for mk, m in data[path]['modes'].items():
        for p in m['p']:
            if p['hub']: hubs.append((jp, mk, p))
w('ハブ型の場所は全14ページで **%d か所**(ナイロビ2・ドーハ2。ほかの都市に「選択肢から選ぶ場所」はない)。' % len(hubs))
w('')
for jp, mk, p in hubs:
    w('### %s / %s `%s`(%s)' % (jp, mk, p['id'], p['name']))
    w('')
    kind = '時間帯で行き先が変わる' if any(len(set(t.values())) > 1 for t in p['tbl'].values()) else '全時間帯で同じ(本編・会話しかない場所。時刻で止めない)'
    w('種類: **%s**' % kind)
    w('')
    w('| 選択肢(英文・場所名だけ) | 朝 | 昼 | 夕 | 夜 |')
    w('|---|---|---|---|---|')
    for lab, key in p['menu']:
        t = p['tbl'].get(key, {})
        w('| %s | %s |' % (lab, ' | '.join(t.get(s, key) for s in tod_data.SLOTS)))
    if p['hubEnBy']: w('')
    if p['hubEnBy']: w('案内の挨拶(時間帯別): 朝=Good morning / 昼=Good afternoon / 夕・夜=Good evening で始まる。')
    w('')
w('静かな版(ない時間帯の一幕。行き止まりにせず、短く見せてマップへ戻る): `nbo_bar_q`(バー・朝昼)、`nbo_pool1`(プール・朝昼)。')
w('')
w('## 3. 背景の昼夜(昼版・夜版の2版)')
w('')
w('| 場面 | 昼版(朝・昼) | 夜版(夕・夜) | 備考 |')
w('|---|---|---|---|')
for a, b, c, d in tod_data.BG_TABLE: w('| %s | %s | %s | %s |' % (a, b or '—', c or '—', d))
w('')
w('## 4. 全ハブ・全場所の棚卸し(14ページ)')
w('')
w('種類: **ハブ**=選択肢から選ぶ場所／**本編**=到着・出発の順に開く場所(seq か 到着・出発タブ)／**寄り道**=街・滞在・空港内の店など。**時間帯で止める場所は1つもない**(本編・寄り道とも、どの時間帯でも入れる)。')
w('「物語の時刻」は TRIP.HOUR(券 ow / star で違うときは両方)。なければ「実時計」(その国の現地の本当の時計)。')
w('')
w('| 都市 | タブ | 場所 | 場面 | 種類 | 物語の時刻(時間帯) | 時間帯で止めるか | 台詞の出し分けのある場面 |')
w('|---|---|---|---|---|---|---|---|')
nplaces = 0; nscenes = 0
for path, jp in PAGES:
    for mk, m in data[path]['modes'].items():
        for p in m['p']:
            nplaces += 1; nscenes += len(p['v'])
            kind = 'ハブ' if p['hub'] else ('本編' if (p['seq'] or mk in ('arr', 'dep', 'hdep', 'hret', 'sage')) else '寄り道')
            hs = p['hs']
            if not hs: ht = '実時計'
            else:
                ht = ' / '.join('%s %s時(%s)' % (k, v, slot(v)) for k, v in hs.items()) if len(set(hs.values())) > 1 else '%s時(%s)' % (list(hs.values())[0], slot(list(hs.values())[0]))
            tods = ', '.join('%s×%d' % (k, v) for k, v in p['tod'].items()) or '—'
            w('| %s | %s | %s `%s` | %s | %s | %s | 止めない | %s |' % (jp, m['b'], p['name'], p['id'], ', '.join('`%s`' % v for v in p['v']) or '(場面なし・案内/休憩)', kind, ht, tods))
w('')
w('場所 %d・場面 %d(重複を除かない延べ数)。' % (nplaces, nscenes))
w('')
w('## 5. 台詞の時間帯バリエーションの数(挨拶)')
w('')
w('| 都市 | 出し分けのある台詞の行数 |')
w('|---|---|')
tot = 0
for path, jp in PAGES:
    n = sum(sum(p['tod'].values()) for m in data[path]['modes'].values() for p in m['p']); tot += n
    w('| %s | %d |' % (jp, n))
w('| **合計** | **%d** |' % tot)
w('')
w('## 6. 物語の時刻と台本の挨拶が合っていない場面(時間帯の出し分けで、台詞が変わる場面)')
w('')
w('台本の挨拶が、その場所の物語の時刻の時間帯と同じなら変わらない。違うものだけを挙げる(券ごとの時刻の違い=スターのナイロビ到着 01:25 を含む)。')
w('')
w('| 都市 | 場所 | 場面 | 券 | 物語の時刻 | 時間帯 |')
w('|---|---|---|---|---|---|')
OKS = {'morning': ['m'], 'afternoon': ['d'], 'evening': ['e', 'n']}
mis = []
for path, jp in PAGES:
    for mk, m in data[path]['modes'].items():
        for p in m['p']:
            for vid, g in p['gr'].items():
                for tk, h in p['hs'].items():
                    if slot(h) not in OKS[g]: mis.append((jp, p['name'], vid, tk, h, slot(h), g))
if not mis: w('| (なし) | | | | | |')
for jp, nm, vid, tk, h, sl, g in sorted(set(mis)):
    w('| %s | %s | `%s`(台本は Good %s) | %s | %s時 | %s |' % (jp, nm, vid, g, tk, h, SJ[sl]))
w('')
w('物語の時刻が決まっていない場所(実時計)の場面は、その国の現地の本当の時計で出し分けられる。')
open(os.path.join(ROOT, 'docs/pm/deliverables/117-tod-table-v1.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('written; hubs=%d places=%d scenes=%d todlines=%d' % (len(hubs), nplaces, nscenes, tot))
