# -*- coding: utf-8 -*-
"""タスク156 (c) 補完: 順次プレイで踏めなかった場面を、チェックモード(?check=1)の場面ジャンプで1つずつ踏む。
使い方: python3 tour-src/tests/e2e156/supp156.py --catalog            … 全ページの場面一覧(チェックモードの一覧)を /tmp/e156cat.json に
        python3 tour-src/tests/e2e156/supp156.py --run RESULT.json [--out DIR] [--only vid,vid]
  RESULT.json(順次の結果)で「済」になっていない場面だけを踏む。記録は順次と同じ項目(エラー・読み込み失敗・台詞の完走・選択肢・次へ・保存)。
チェックモードの保存は専用キー chk1:… にだけ入る(通常のセーブは読まない・書かない)。保存の確認は seen(ページの中では check_shim が chk1: の専用キーへ向けかえる)。"""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import *
from drive import STATE, step
PAGES = ['tour/', 'tour/doha/', 'tour/rovaniemi/', 'tour/athens/', 'tour/rome/', 'tour/zurich/', 'tour/frankfurt/', 'tour/london/',
         'tour/lisbon/', 'tour/newyork/', 'tour/honolulu/', 'tour/sydney/', 'tour/singapore/', 'tour/bangkok/']
def arg(k, d=None): return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
CHKPREF = "try{if(!sessionStorage.getItem('__pf')){sessionStorage.setItem('__pf','1');localStorage.setItem('chk1:kd_prefs_v1',JSON.stringify({bgm:70,beat:80,voice:100,rate:1,silent:1,big:0,pitch:1.6,mode:0}))}}catch(e){}"

def open_list(q, base, page):
    q.goto(base + '/' + page + '?check=1'); q.wait_for_timeout(1800); q.mouse.click(4, 450); q.wait_for_timeout(300)
    q.evaluate("()=>{var b=document.getElementById('chkBtn');if(b)b.click()}"); q.wait_for_timeout(250)
    return q.evaluate("()=>[].map.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent.trim()})")

with sync_playwright() as pw:
    srv = serve(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = launch(pw)
    if '--catalog' in sys.argv:
        cat = {}
        ctx = new_context(br, extra_init=[CHKPREF]); q = ctx.new_page()
        for pg in PAGES:
            cat[pg] = open_list(q, base, pg); print(pg, len(cat[pg]), cat[pg][:6])
        json.dump(cat, open('/tmp/e156cat.json', 'w'), ensure_ascii=False, indent=1); br.close(); sys.exit()
    OUT = arg('--out', '/tmp/e156supp'); SH = os.path.join(OUT, 'shots'); os.makedirs(SH, exist_ok=True)
    home = json.load(open('/tmp/e156home.json'))
    cat = {}
    for v, pg in home.items(): cat.setdefault(pg, []).append(v)
    done = set()
    if arg('--run'):
        for fn in arg('--run').split(','):   # 順次・地図順の結果(カンマ区切りで複数)
            rr = json.load(open(fn))
            done |= {v for v, r in rr['scenes'].items() if r.get('saved') and not r.get('skipped')}
    only = arg('--only'); only = set(only.split(',')) if only else None
    todo = []
    for pg, vids in cat.items():
        for v in vids:
            if (only and v in only) or (not only and v not in done and v not in [t[1] for t in todo]): todo.append((pg, v))
    print('補完の対象', len(todo))
    R = json.load(open(os.path.join(OUT, 'supp.json'))) if os.path.exists(os.path.join(OUT, 'supp.json')) else {}
    for pg, v in todo:
        if v in R and not only: continue
        cur = {'v': v}
        ctx = new_context(br, extra_init=[CHKPREF]); pr = Probe(base, lambda: cur['v']); pr.attach(ctx); q = ctx.new_page()
        r = {'vid': v, 'page': pg, 'how': '補完', 'maxti': 0, 'nturns': 0, 'phases': [], 'opts': 0, 'opts_ok': 0, 'end': None, 'shot': False, 'note': []}
        try:
            lst = open_list(q, base, pg)
            ok = q.evaluate("(v)=>{var b=[].filter.call(document.querySelectorAll('#chkPan button'),function(b){var t=b.textContent.trim();return t===v||(t.indexOf('['+v+']')>=0&&t.indexOf('→')<0)})[0];if(!b)return false;b.click();return true}", v)
            q.wait_for_timeout(800); t0 = time.time(); last = None; lc = time.time(); prev = {}; vs = time.time()
            while time.time() - t0 < 240:
                s = q.evaluate(STATE)
                LISTEN = v in ('nbo_pool', 'nbo_show', 'nbo_bar_q', 'nbo_bbar', 'nbo_room')   # ホテルのプール・ショー・バー・部屋: 場面IDを持たない「聞く」画面
                insc = s.get('vid') == v or (LISTEN and s.get('view') == 'scene' and not s.get('vid'))
                if LISTEN and insc: r['listen'] = True
                if LISTEN and r.get('listen') and s.get('view') == 'map':
                    r['next'] = 'map'; r['end'] = 'listen-done'; break
                if insc:
                    r['maxti'] = max(r['maxti'], s.get('ti') or 0); r['nturns'] = s.get('nturns') or r['nturns']; ph = s.get('phase')
                    if not r['phases'] or r['phases'][-1] != ph: r['phases'].append(ph)
                    if ph == 'opts' and prev.get('phase') != 'opts': r['opts'] += 1
                    if prev.get('phase') == 'opts' and ph != 'opts': r['opts_ok'] += 1
                    if not r['shot'] and ((ph in ('cue', 'opts', 'retry') and time.time() - vs > 1.2) or (ph in ('npc', 'listen') and time.time() - vs > 1.5) or ph in ('clear', 'reveal') or time.time() - vs > 6):
                        q.screenshot(path=os.path.join(SH, v + '.png')); r['shot'] = True
                    if ph in ('clear', 'reveal'): r['end'] = ph
                sv = json.loads(q.evaluate("()=>localStorage.getItem('kanpe-tour-save-v1')") or '{}').get('seen', {})
                if sv.get(v):
                    r['saved'] = True; r['next'] = s.get('view') or 'page'
                    if s.get('vid') != v: break
                if prev.get('vid') == v and s.get('vid') != v and s.get('vid'): r['next'] = 'scene:' + s['vid']
                if s.get('view') == 'map' and prev.get('vid') == v: r['next'] = 'map'; break
                key = (s.get('url'), s.get('view'), s.get('vid'), s.get('phase'), s.get('ti'), s.get('ov'))
                if key != last: last = key; lc = time.time()
                if time.time() - lc > 120: r['note'].append('進めなくなった(%s)' % s.get('phase')); q.screenshot(path=os.path.join(OUT, 'block_%s.png' % v)); break
                if s.get('view') == 'map' and not prev.get('vid') and not r.get('listen'):
                    if time.time() - vs > 8: r['note'].append('場面が始まらない'); break
                else:
                    step(q)
                prev = s; q.wait_for_timeout(300)
            r['opened'] = ok
        except Exception as e:
            r['note'].append('EXC ' + str(e)[:120])
        r['console'] = [c[1] for c in pr.console]; r['pageerr'] = [c[1] for c in pr.pageerr]
        r['failed'] = [[c[1].replace(base, ''), c[2]] for c in pr.failed]
        R[v] = r; print(v, pg, r.get('saved'), r['end'], r['maxti'], '/', r['nturns'], r['note'][:2], len(r['console']), len(r['failed']), flush=True)
        json.dump(R, open(os.path.join(OUT, 'supp.json'), 'w'), ensure_ascii=False, indent=1)
        ctx.close()
    br.close()
