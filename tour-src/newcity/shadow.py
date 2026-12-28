# -*- coding: utf-8 -*-
"""新しい都市の試作(2026-12-29): 本編のファイルは1文字も変えずに、作業用の写しの中だけで新しい町を組み立てる。
 1. リポジトリを丸ごと写す(.git・docs・lab などは除く。絵は中身を写さずリンク)
 2. 写しの中で「シドニーの席」を新しい町に入れ替える(つくりが同じ=画面の形が本編と同じになる)
 3. city_patch.py が、町ごとの中身(<町>.py)を各ファイルに入れる
本編(tour/ dubai/ guam/ world/ と tour-src/ の既存ファイル)には何も書かない。"""
import os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SKIP = {'.git', '.github', 'node_modules', '__pycache__', 'newcity', 'art_src'}
TEXT = ('.py', '.js', '.css', '.json', '.html', '.txt', '.svg', '.md')


def copy(dst):
    if os.path.exists(dst): raise SystemExit('写しの置き場所がもうある: ' + dst)
    for d, ds, fs in os.walk(ROOT):
        rel = os.path.relpath(d, ROOT)
        ds[:] = sorted(x for x in ds if x not in SKIP and not (rel == 'docs/pm' and x == 'references'))
        out = os.path.join(dst, rel); os.makedirs(out, exist_ok=True)
        for f in fs:
            a, b = os.path.join(d, f), os.path.join(out, f)
            if rel.startswith('docs') and not f.endswith('.md'): continue
            if f.endswith(TEXT) or f.endswith('.csv'): shutil.copyfile(a, b)
            else: os.symlink(a, b)
    return dst


def names(new):
    """(元の文字, 新しい文字) の並び。長いものから"""
    return [('シドニー', new['ja']), ('Sydney', new['en']), ('sydney', new['page']), ('SYD', new['iata']), ('syd', new['code'])]


def rename(dst, new):
    pairs = names(new); n = 0
    for d, ds, fs in os.walk(dst):
        if '/docs' in d.replace(dst, ''): ds[:] = [x for x in ds]
        for f in fs:
            p = os.path.join(d, f)
            if not os.path.islink(p) and f.endswith(TEXT):
                s = open(p, encoding='utf-8').read(); t = s
                for a, b in pairs: t = t.replace(a, b)
                if t != s: open(p, 'w', encoding='utf-8').write(t); n += 1
            g = f
            for a, b in pairs: g = g.replace(a, b)
            if g != f: os.rename(p, os.path.join(d, g))
        for x in list(ds):
            y = x
            for a, b in pairs: y = y.replace(a, b)
            if y != x: os.rename(os.path.join(d, x), os.path.join(d, y)); ds[ds.index(x)] = y
    return n
