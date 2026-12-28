# -*- coding: utf-8 -*-
"""使い方: python3 -B tour-src/newcity/nc_build.py mad /作業場所/mad   … 本編の写しの中で新しい町のページを組み立てる(本編には書かない)"""
import os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import nckit, shadow, city_patch


def main(code, dst):
    t = time.time()
    C = nckit.City(code)
    new = dict((k, C.c[k]) for k in ('ja', 'en', 'page', 'iata', 'code'))
    shadow.copy(dst)
    city_patch.Patch.before(dst, new)
    city_patch.Patch.freetalk(dst)
    shadow.rename(dst, new)
    city_patch.Patch(dst, code).run()
    r = subprocess.run([sys.executable, '-B', 'tour-src/build.py'], cwd=dst, capture_output=True, text=True)
    out = [x for x in r.stdout.split('\n') if C.c['page'] in x or 'missing' in x and C.c['page'] in x]
    print('\n'.join(out[-6:])); print(r.stderr[-2500:]); print('%.1f秒 終了コード %d' % (time.time() - t, r.returncode))
    return r.returncode


if __name__ == '__main__': sys.exit(main(sys.argv[1], sys.argv[2]))
