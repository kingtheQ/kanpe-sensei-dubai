#!/usr/bin/env python3
"""今の中継のコード(main の relay/worker.js)に、水晶の試作の入口 /crystal だけを足した1枚を作る。
使い方: python3 build_worker.py <元の worker.js> <出力先>。足すだけで、元の行は道の一覧の2行のほか変えない。"""
import os, sys
s = open(sys.argv[1], encoding='utf-8').read(); part = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'crystal-part.js'), encoding='utf-8').read()
def rep(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
assert '/crystal' not in s
rep("export default {\n", part + "export default {\n")
rep("url.pathname !== '/report') return json({ error: 'not_found' }", "url.pathname !== '/report' && url.pathname !== '/crystal') return json({ error: 'not_found' }")
rep("    if (url.pathname === '/report') return handleReport(request, env, cors);\n", "    if (url.pathname === '/report') return handleReport(request, env, cors);\n    if (url.pathname === '/crystal') return handleCrystal(request, env, cors); // 水晶玉の試作だけ\n")
open(sys.argv[2], 'w', encoding='utf-8').write(s); print(sys.argv[2], len(s.encode()), 'bytes')
