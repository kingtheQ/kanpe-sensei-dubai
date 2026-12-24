"""写真用(この枝だけ): まとめる前(origin/main)のドーハの地図を、まとめたあとと同じ記録・同じ幅で撮る。python3 hotel1225_before.py <main の木> <出力フォルダ>"""
import os, sys, re
W, OUT = sys.argv[1], sys.argv[2]; HERE = os.path.dirname(os.path.abspath(__file__)); os.environ['HOTEL1225_SHOTS'] = OUT
s = open(os.path.join(HERE, 'test_hotel1225_ui.py'), encoding='utf-8').read(); s = s[:s.index('\nwith sync_playwright() as pw:')]
s = re.sub(r'^ROOT = .*$', lambda m: 'ROOT = %r' % W, s, flags=re.M)
exec(s)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg = opened(br, 'doha', rec('DOH', 2, 3, [], td=6)); a = groups(pg, 'DOH'); ctx.close()
    ctx, pg = opened(br, 'doha', rec('DOH', 2, 3, a)); pg.wait_for_timeout(900); print(ev(pg, "OM198.st.spots.map(function(s){return s.id})")); shot(pg, '1-doha-map-before'); ctx.close(); br.close()
