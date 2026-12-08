# -*- coding: utf-8 -*-
"""タスク157 順次プレイ(156 の play156.py の写し+1か所の追加)。タスク156 の動的層をそのまま使い、
都市の場所を全部終えて地図で行き止まり(map-stuck)になったとき、次の区間へ飛べる(TRIP.canFly)なら
プレイヤーと同じく 🌏 ボタンを押して世界マップへ行く(156 はナイロビまでで止まったので、この手順が要らなかった)。
タスク156 動的層(中心): タイトルからルート順に1周目を順次プレイし、場面ごとに6項目を記録する。
使い方: python3 tour-src/tests/e2e156/play156.py [--out DIR] [--shots DIR] [--secs 秒] [--resume SNAP.json --url /tour/xxx/]
- 新しいブラウザプロファイル(まっさら)で「はじめから」。実在のプレイヤーのセーブには触れない。
- 発話ターンは無声モードの単語タップ(マイクなし)。外部通信(中継・CDN・天気)は止めて記録する(手紙の本番 /letter を叩かない)。
- 記録: DIR/result.json(場面ごと)・DIR/events.log(移り変わり)・DIR/snap/(都市ごとの保存データの写し)。ゲーム本体は変更しない。
- 進めなくなったら(同じ画面が長く続く): 不具合として記録し、ページの読み直し→それでもだめなら、その場面を「済み」にして先へ(場面そのものは補完でチェックモードから踏む)。"""
import os, sys, time, json, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'e2e156'))
from harness import *
from drive import STATE, step

def arg(k, d=None):
    return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
OUT = arg('--out', '/tmp/e157run'); SHOTS = arg('--shots', os.path.join(OUT, 'shots'))
SECS = int(arg('--secs', '14400')); RESUME = arg('--resume'); RURL = arg('--url', '/tour/')
STUCK_SCENE = 150; STUCK_MAP = 60
CHECK = '--check' in sys.argv   # チェックモードで、都市ごとの地図を順に通す(通常モードで先へ進めなくなった後の代替)
CPAGES = (arg('--pages') or '').split(',') if arg('--pages') else []
CMODES = {'tour/': ['dep', 'hret', 'eikai', 'camp']}   # 羽田・ナイロビは通常モードで踏んだ部分を除く
SAVEK = 'kanpe-tour-save-v1'   # チェックモードのページでは check_shim が chk1: へ向けかえる
HOW = '補完(チェックモードで地図を順に)' if CHECK else '順次'
for d in (OUT, SHOTS, os.path.join(OUT, 'snap')): os.makedirs(d, exist_ok=True)
EV = open(os.path.join(OUT, 'events.log'), 'a', encoding='utf-8')
def log(*a):
    s = time.strftime('%H:%M:%S ') + ' '.join(str(x) for x in a); print(s, flush=True); EV.write(s + '\n'); EV.flush()

R = {}       # vid -> 記録
PAGES = {}   # ページ -> 保存/読み直しの記録・鍵の表示のずれ
BLOCK = []   # 進めなくなった記録
ORDER = []
def rec(vid):
    if vid not in R:
        R[vid] = {'vid': vid, 'how': HOW, 'page': None, 'first': time.time(), 'console': [], 'pageerr': [], 'failed': [],
                  'maxti': 0, 'nturns': 0, 'phases': [], 'opts': 0, 'opts_ok': 0, 'end': None, 'saved': None, 'next': None,
                  'shot': False, 'plays': 0, 'note': []}
        ORDER.append(vid)
    return R[vid]

def dump():
    try:
        sv = json.loads(p.evaluate("()=>localStorage.getItem('"+SAVEK+"')") or '{}').get('seen', {})
        for v in R: R[v]['saved'] = bool(sv.get(v)) or bool(R[v].get('saved_seen'))
        for v in R:
            if sv.get(v): R[v]['saved_seen'] = True
    except Exception: pass
    json.dump({'console_ext_n': len(pr.console_ext),'order': ORDER, 'scenes': R, 'pages': PAGES, 'block': BLOCK, 'external': pr.external[-400:],
               'external_n': len(pr.external), 'media_ok': len(pr.media_ok),
               'console_other': [c for c in pr.console if c[0] is None][-100:],
               'failed_other': [c for c in pr.failed if c[0] is None][-100:]},
              open(os.path.join(OUT, 'result.json'), 'w'), ensure_ascii=False, indent=1, default=str)

def lsdump(p):
    return p.evaluate("()=>{var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);o[k]=localStorage.getItem(k)}return o}")

def page_of(url):
    m = re.match(r'^/(tour|world)/([a-z]*)', url)
    return (m.group(1) + '/' + (m.group(2) + '/' if m.group(2) else '')) if m else url

cur = {'v': None}
with sync_playwright() as pw:
    srv = serve(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = launch(pw)
    ctx = new_context(br, extra_init=["try{if(!sessionStorage.getItem('__pf')){sessionStorage.setItem('__pf','1');localStorage.setItem('chk1:kd_prefs_v1',JSON.stringify({bgm:70,beat:80,voice:100,rate:1,silent:1,big:0,pitch:1.6,mode:0}))}}catch(e){}"] if CHECK else None)
    pr = Probe(base, lambda: cur['v']); pr.attach(ctx)
    p = ctx.new_page()
    if CHECK:
        pi = 0; p.goto(base + '/' + CPAGES[0] + '?check=1'); p.wait_for_timeout(2000); log('CHECK-PAGE', CPAGES[0])
    elif RESUME:
        p.goto(base + '/world/'); p.evaluate("(o)=>{localStorage.clear();for(var k in o)localStorage.setItem(k,o[k])}", json.load(open(RESUME)))
        p.goto(base + RURL); p.wait_for_timeout(1500); log('RESUME', RESUME, RURL)
    else:
        p.goto(base + '/world/'); p.wait_for_timeout(1000)
        p.click('#startBtn'); p.click('#cNew'); p.wait_for_timeout(1500); log('START はじめから')
    t0 = time.time(); last_key = None; last_change = time.time(); prev = {}; tried_modes = []; reloads = 0; hubvis = {}; dqclick = {}; T_MODE_FIRST = {}
    seen_snap = None; chat_t = None; vstart = {}; ncon = npe = nfl = 0; pending_next = None; last_page = None
    while time.time() - t0 < SECS:
        try:
            s = p.evaluate(STATE)
        except Exception as e:
            p.wait_for_timeout(500); continue
        url = s['url']; pg = page_of(url); vid = s.get('vid'); cur['v'] = vid or (('hub:' + s['pl']) if s.get('hub') else None)
        # ---- エラー・読み込み失敗を場面に振り分け ----
        for c in pr.console[ncon:]:
            if c[0] and c[0] in R: R[c[0]]['console'].append(c[1])
        for c in pr.pageerr[npe:]:
            if c[0] and c[0] in R: R[c[0]]['pageerr'].append(c[1])
        for c in pr.failed[nfl:]:
            if c[0] and c[0] in R: R[c[0]]['failed'].append([c[1].replace(base, ''), c[2]])
        ncon, npe, nfl = len(pr.console), len(pr.pageerr), len(pr.failed)
        # ---- ページが変わった: 保存データの写しを取る ----
        if pg != last_page:
            snap = os.path.join(OUT, 'snap', '%02d_%s.json' % (len(os.listdir(os.path.join(OUT, 'snap'))), pg.replace('/', '_')))
            try: json.dump(lsdump(p), open(snap, 'w'))
            except Exception: pass
            log('PAGE', pg, url); last_page = pg; PAGES.setdefault(pg, {'arrive': time.strftime('%H:%M:%S'), 'reload': None, 'stale_lock': []})
        # ---- 場面の記録 ----
        if vid:
            r = rec(vid); r['page'] = r['page'] or pg
            if vid not in vstart or prev.get('vid') != vid: vstart[vid] = time.time()
            if prev.get('vid') != vid: r['plays'] += 1
            r['maxti'] = max(r['maxti'], s.get('ti') or 0); r['nturns'] = s.get('nturns') or r['nturns']
            ph = s.get('phase')
            if not r['phases'] or r['phases'][-1] != ph: r['phases'].append(ph)
            if ph == 'opts' and prev.get('phase') != 'opts': r['opts'] += 1
            if prev.get('phase') == 'opts' and prev.get('vid') == vid and ph != 'opts': r['opts_ok'] += 1
            if not r['shot'] and ((ph in ('cue', 'opts', 'retry') and time.time() - vstart[vid] > 1.2) or time.time() - vstart[vid] > 6):
                try: p.screenshot(path=os.path.join(SHOTS, vid + '.png')); r['shot'] = True
                except Exception: pass
            if ph in ('clear', 'reveal'): r['end'] = r['end'] or ph
        # 場面が終わった(場面IDが変わった・地図/別ページへ): 保存されたか・次へ進めたか
        pv = prev.get('vid')
        if pv and pv != vid:
            R[pv]['next'] = ('scene:' + vid) if vid else (s.get('view') or 'page:' + pg)
        if not vid and prev.get('vid') is None and pending_next: pass
        # ---- 地図: 読み直し(ロード)の確認を、そのページで最初に1つ場面を終えた後に1回 ----
        if s.get('view') == 'map' and not s.get('ov') and pg.startswith('tour') and PAGES[pg]['reload'] is None:
            try:
                b = json.loads(p.evaluate("()=>localStorage.getItem('"+SAVEK+"')") or '{}').get('seen', {})
                tb = p.evaluate("()=>localStorage.getItem('kanpe-trip-v1')")
                if any(R.get(v, {}).get('page') == pg and b.get(v) for v in R):
                    p.reload(); p.wait_for_timeout(2500)
                    a = json.loads(p.evaluate("()=>localStorage.getItem('"+SAVEK+"')") or '{}').get('seen', {})
                    ta = p.evaluate("()=>localStorage.getItem('kanpe-trip-v1')")
                    mp = p.evaluate("()=>window.__T?[__T.G.view,[].slice.call(document.querySelectorAll('.node .dots i.on')).length]:null")
                    ok = a == b and ta == tb
                    PAGES[pg]['reload'] = {'ok': ok, 'seen_n': len(b), 'after_view': mp, 'trip_same': ta == tb}
                    log('RELOAD', pg, ok, mp); continue
            except Exception as e:
                log('RELOAD-ERR', e)
        # ---- 鍵の表示のずれ(見た目は鍵・実際は開いている) ----
        if s.get('view') == 'map' and not s.get('ov') and pg.startswith('tour'):
            try:
                st = p.evaluate("()=>[].filter.call(document.querySelectorAll('.node'),function(n){return n.classList.contains('lock')&&__T.lockedPlace(n.dataset.id)===false}).map(function(n){return n.dataset.id})")
                if st:
                    k = [s.get('mode'), st]
                    if k not in [x[:2] for x in PAGES[pg]['stale_lock']]:
                        PAGES[pg]['stale_lock'].append([s.get('mode'), st, (json.loads(p.evaluate("()=>localStorage.getItem('kanpe-trip-v1')")) or {}).get('td')])
                        p.screenshot(path=os.path.join(OUT, 'stale_%s_%s.png' % (pg.replace('/', '_'), s.get('mode'))))
                        log('STALE-LOCK', pg, s.get('mode'), st)
            except Exception: pass
        # ---- 操作 ----
        try:
            if pg.startswith('world') and not s.get('ov'):
                a = p.evaluate("()=>{var o=[].slice.call(document.querySelectorAll('#opts .opt')).filter(function(x){return x.offsetParent});if(o.length){o[0].click();return 'gate-opt:'+o[0].textContent.trim()}return null}") or None
                if not a and time.time() - last_change > 20:
                    a = p.evaluate("()=>{var g=document.getElementById('mGate');if(g&&g.offsetParent){g.click();return 'mGate'}return null}")
                if not a: a = 'world-wait'
            elif s.get('view') == 'map' and not s.get('ov'):
                td = (json.loads(p.evaluate("()=>localStorage.getItem('kanpe-trip-v1')") or '{}') or {}).get('td')
                skiphub = [k[2] for k, n in hubvis.items() if k[0] == pg and k[1] == td and n >= 2]
                allowm = CMODES.get(pg) if CHECK else None
                a = p.evaluate("""([tried,skiphub,allowm])=>{var T=__T,P=T.PLACES,best=null,bs=1e9;
                  if(!allowm||allowm.indexOf(T.MODE)>=0)P.forEach(function(p,ix){if(T.lockedPlace(p.id))return;var vs=T.vv(p);var seen=vs.filter(function(v){return (T.save.seen[v]||0)>0}).length;
                    if(!vs.length){if(!(p.hub||p.win)||skiphub.indexOf(p.id)>=0)return;var done=(p.menu||[]).every(function(m){return T.save.seen[m[1]]});if(done||!p.menu)return}
                    else if(seen===vs.length)return;
                    var sc=(seen>0?0:1000)+ix;if(sc<bs){bs=sc;best=p}});
                  if(best){var n=document.querySelector('.node[data-id="'+best.id+'"]');n.click();return 'node:'+best.id}
                  var mb=[].slice.call(document.querySelectorAll('#modeBar .mbtn')).filter(function(x){return x.offsetParent&&!x.classList.contains('on')&&tried.indexOf(x.dataset.m)<0&&(!allowm||allowm.indexOf(x.dataset.m)>=0)});
                  if(mb.length){mb[0].click();return 'mode:'+mb[0].dataset.m}
                  return 'map-stuck'}""", [tried_modes, skiphub, allowm])
                if a == 'map-stuck' and tried_modes:   # 157: スパルタの日(朝の1枚のあとに読み直した等で合宿が閉じている)は「✈ 強化合宿」を押す(プレイヤーと同じ操作)
                    g = p.evaluate("()=>{try{var s=TRIP.state();if(!(s.ph==='day'&&TRIP.isSparta(s.td)))return null}catch(e){return null}var b=document.getElementById('boothBtn');if(b&&b.offsetParent){b.click();return 'sparta-booth'}return null}")
                    if g: a = g; tried_modes = []
                if a == 'map-stuck' and tried_modes:   # 157: 場所を全部終えた → 次の区間へ飛べるなら 🌏 で世界マップへ(プレイヤーと同じ操作)
                    g = p.evaluate("()=>{try{var nx=TRIP.nextLegTo();if(!nx||!TRIP.canFly(TRIP.AIRP[nx].id))return null}catch(e){return null}var b=[].slice.call(document.querySelectorAll('button')).filter(function(x){return x.offsetParent&&x.textContent.trim()==='🌏'});if(b.length){b[0].click();return 'globe:'+nx}return null}")
                    if g: a = g; tried_modes = []
                if a.startswith('mode:'): tried_modes.append(a[5:])
                elif a.startswith('node:'):
                    tried_modes = []; hk = (pg, td, a[5:]); hubvis[hk] = hubvis.get(hk, 0) + 1
            elif s.get('view') == 'pho':   # 157: 強化合宿(スパルタ時間)のフォニックスの1枚。無声モードでは「できた！」で進む(プレイヤーと同じ操作)
                a = p.evaluate("()=>{var b=[].slice.call(document.querySelectorAll('button')).filter(function(x){return x.offsetParent&&!x.disabled&&/^できた/.test(x.textContent.trim())});if(b.length){b[0].click();return 'camp:'+b[0].textContent.trim()}return null}") or 'camp-wait'
            else:
                # 157: 友達のチャット・手紙の画面(.frx/.ltx の ✕)が8秒以上出たままなら、プレイヤーと同じく ✕ で閉じる(156 は読み直しで抜けていた)
                cx = p.evaluate("()=>{var b=[].slice.call(document.querySelectorAll('.frx,.ltx')).filter(function(x){return x.offsetParent});return b.length}")
                if cx:
                    chat_t = chat_t or time.time()
                    if time.time() - chat_t > 8:
                        p.evaluate("()=>{var b=[].slice.call(document.querySelectorAll('.ltx,.frx')).filter(function(x){return x.offsetParent});if(b.length)b[0].click()}"); chat_t = None
                else: chat_t = None
                hk = (pg, s.get('pl'))
                a = step(p, dqDone=dqclick.get(hk, []))
                if a and a.startswith('dq:'): dqclick.setdefault(hk, []).append(a[3:])
        except Exception as e:
            a = 'EXC ' + str(e)[:100]
        key = (url, s.get('ov'), s.get('view'), vid, s.get('phase'), s.get('ti'), s.get('mode'), s.get('panel', '')[:40], s.get('msg', '')[:30])
        if key != last_key:
            last_key = key; last_change = time.time(); reloads = 0 if vid != prev.get('vid') else reloads
            log('S', json.dumps({k: s.get(k) for k in ('url', 'ov', 'view', 'mode', 'vid', 'phase', 'ti', 'nturns')}, ensure_ascii=False))
        if a and not a.startswith(('chip', 'ov-wait', 'battle-wait', 'world-wait')) and a != prev.get('_a'): log('  ->', a)
        if CHECK and a == 'map-stuck' and len(tried_modes) and time.time() - last_change > 6:
            pi = CPAGES.index(pg) + 1 if pg in CPAGES else pi + 1
            PAGES[pg]['check_done'] = time.strftime('%H:%M:%S')
            if pi >= len(CPAGES): log('CHECK-ALL-DONE'); break
            dump(); p.goto(base + '/' + CPAGES[pi] + '?check=1'); p.wait_for_timeout(2000); log('CHECK-PAGE', CPAGES[pi])
            last_change = time.time(); tried_modes = []; prev = {}; continue
        # ---- 進めなくなった ----
        lim = STUCK_SCENE if s.get('view') == 'scene' else STUCK_MAP
        if (a == 'map-stuck' and tried_modes and time.time() - last_change > 10) or time.time() - last_change > lim:
            info = {'t': time.strftime('%H:%M:%S'), 'url': url, 'state': s, 'act': a, 'vid': vid}
            p.screenshot(path=os.path.join(OUT, 'block_%d.png' % len(BLOCK)))
            json.dump(lsdump(p), open(os.path.join(OUT, 'block_%d.json' % len(BLOCK)), 'w'))
            BLOCK.append(info); log('BLOCK', json.dumps(info, ensure_ascii=False)[:600])
            if vid: R[vid]['note'].append('進めなくなった(%s)' % s.get('phase'))
            if reloads == 0:
                reloads = 1; p.reload(); p.wait_for_timeout(2500); last_change = time.time(); tried_modes = []
            else:
                if vid:   # その場面を済みにして先へ(場面そのものは補完で踏む)
                    p.evaluate("(v)=>{var s=JSON.parse(localStorage.getItem('"+SAVEK+"')||'{}');s.seen=s.seen||{};s.seen[v]=(s.seen[v]||0)+1;localStorage.setItem('"+SAVEK+"',JSON.stringify(s))}", vid)
                    R[vid]['note'].append('テスト側で済みにして先へ'); R[vid]['skipped'] = True
                    p.reload(); p.wait_for_timeout(2500); last_change = time.time(); reloads = 0; tried_modes = []
                else:
                    log('DEADEND 地図で行き止まり。終了'); break
        if '/tour/ending/' in url and s.get('view') is None and time.time() - last_change > 90:
            log('END ending page idle'); break
        s['_a'] = a; prev = s
        if time.time() - prev.get('_d', 0) > 30: dump(); s['_d'] = time.time()
        else: s['_d'] = prev.get('_d', 0)
        p.wait_for_timeout(300)
    dump()
    json.dump(lsdump(p), open(os.path.join(OUT, 'snap', 'zz_final.json'), 'w'))
    log('DONE', len(ORDER), 'scenes', round(time.time() - t0), 's')
    br.close()
