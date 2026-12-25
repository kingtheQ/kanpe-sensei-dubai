"""写真用(この枝だけ): 直す前(origin/main)のドーハの地図を、直したあとと同じ記録・同じ幅で撮り、重なりを同じ測り方で数える。main の木の tour-src/tests に写してから動かす: python3 dohhall1225_before.py <出力フォルダ>"""
import os, sys
os.environ['DOHHALL1225_SHOTS'] = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); from test_dohhall1225_ui import *
import test_dohhall1225_ui as T; ev = T.ev
with T.sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg = opened(br, 'doha', rec('DOH', 2, 3, [], td=6)); a = groups(pg, 'DOH'); ctx.close()
    for w, h in ((390, 844), (412, 915), (360, 800), (320, 568)):
        ctx, pg = opened(br, 'doha', rec('DOH', 2, 3, a), w, h); pg.wait_for_timeout(900)
        if w == 390: day(pg); at(pg, 'dride'); shot(pg, '1-doha-map-before')
        m = ev(pg, LAY); print('LAY前 %d 重なり %d: %s' % (w, sum(map(len, m.values())), json.dumps({k: v for k, v in m.items() if v}, ensure_ascii=False)[:1500])); ctx.close()
    br.close()
