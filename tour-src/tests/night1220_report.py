# -*- coding: utf-8 -*-
"""夜間テスト(2026-12-20)の結果(night1220_walk.py の walk.json と写真)を、都市ごとの問題一覧にまとめる。
使い方: python3 -I tour-src/tests/night1220_report.py <結果のフォルダ(ページごとのフォルダが並ぶ)> <出力フォルダ>
出力: summary.json(機械で読む一覧)、<都市>-sheet-*.jpg(場面ごとの写真のコンタクトシート)、problems/(問題の場面の写真)"""
import os, re, sys, json, glob, shutil, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.dont_write_bytecode = True
import data, voice_data as V, speaker_gender as SG
from PIL import Image, ImageDraw, ImageFont
SRC, DST = sys.argv[1], sys.argv[2]
os.makedirs(os.path.join(DST, 'problems'), exist_ok=True)
D = dict((x['id'], x) for x in data.D)
VG = V.voice_gender_map(V.parse_table())
try: FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 15)
except Exception: FONT = None
PAGES = collections.OrderedDict()
for f in sorted(glob.glob(os.path.join(SRC, '*', 'walk.json'))):
    j = json.load(open(f, encoding='utf-8')); pg = j['page']
    P = PAGES.setdefault(pg, dict(scenes=[], map=None, dirs=[]))
    P['scenes'] += j['scenes']; P['dirs'].append(os.path.dirname(f))
    if j.get('map'): P['map'] = j['map']
    if j.get('cut'): P['cut'] = P.get('cut', 0) + 1
def norm(t): return re.sub(r'[^a-z0-9 ]', '', re.sub(r'[*]', '', str(t)).lower()).strip()
def _pd(p): return p if isinstance(p, dict) else ({'n': p[0], 'y': p[2]} if isinstance(p, (list, tuple)) and len(p) >= 3 else {})
def npc_lines(v):
    d = D.get(v)
    return set(norm(_pd(p).get('n', '')) for p in (d['pairs'] if d else []) if _pd(p).get('n'))
def king_lines(v):
    d = D.get(v); out = set()
    for p in (d['pairs'] if d else []):
        p = _pd(p)
        if p:
            if p.get('y'): out.add(norm(p['y']))
            for o in p.get('opts') or []:
                if isinstance(o, dict) and o.get('y'): out.add(norm(o['y']))
    return out
out = collections.OrderedDict()
for pg, P in PAGES.items():
    rows = []
    for r in P['scenes']:
        v = r['vid']; issues = []
        # 進行
        if not r['done']:
            s = r.get('stuck') or {}
            issues.append(('進行', '最後まで進めない(%s ti=%s「%s」)' % ((s.get('ph') if isinstance(s, dict) else s), (s.get('ti') if isinstance(s, dict) else ''), (s.get('msg', '')[:50] if isinstance(s, dict) else '')), 'stuck'))
        if r.get('nudges'):
            issues.append(('進行', '自動では次へ進まず、画面のボタンを押して進めた(%d回: %s)' % (len(r['nudges']), ', '.join(sorted(set(str(n.get('what')) for n in r['nudges'])))[:80]), 'turn'))
        for o in r.get('opts', []):
            if o.get('read_before'): issues.append(('文字', '選択肢が選ぶ前に読み上げられた: %s' % o['read_before'][0][:40], 'opts'))
            if any(o.get('imgs') or []): issues.append(('文字', '選択肢に絵・記号がある', 'opts'))
            if not o.get('spoken_after'): issues.append(('文字', '選んだ文が選んだあとに読まれなかった(ti=%s)' % o.get('ti'), 'opts'))
        for c in r.get('cards', []):
            if any(x.get('ico') for x in c['cards']): issues.append(('文字', '選択肢のカードに絵文字の絵がある: %s' % ' / '.join(x['t'] for x in c['cards'])[:50], 'cards'))
            if c.get('read_before'): issues.append(('文字', 'カードが選ぶ前に読み上げられた', 'cards'))
        for b in r.get('banned', []): issues.append(('文字', '画面に「復習/テスト/測定」: %s' % b[:40], 'turn'))
        for c in r.get('cuejp', []): issues.append(('文字', 'カンペの下に日本語訳: %s' % c[:30], 'cue'))
        # 声
        nl, kl = npc_lines(v), king_lines(v)
        country = V.scene_country(v)
        prev = None
        for t in r.get('trace', []):
            tx = norm(t.get('t', '')); sp = t.get('sp') or ''; vv = t.get('v') or ''; src = t.get('src') or ''
            if src.startswith('quiet:lulu-ja'): issues.append(('声', 'ルルの行に日本語(字幕だけ・声なし): %s' % t.get('t', '')[:30], 'turn')); continue
            if vv and not vv.startswith('en-') and not (vv.startswith('ja-JP') and country == 'hnd'):
                issues.append(('声', '英語でない声 %s(%s)' % (vv, sp), 'turn'))
            if vv.startswith('ja-JP') and country == 'hnd': pass
            is_npc = any(tx and (tx[:25] in n or n[:25] in tx) for n in nl if n)
            is_king = any(tx and (tx[:25] in k or k[:25] in tx) for k in kl if k)
            if is_npc and not is_king and not vv:
                issues.append(('声', '相手の台詞に声が決まっていない(端末の機械の声になる): %s「%s」' % (sp or '話者なし', t.get('t', '')[:30]), 'turn'))
            if sp and vv and sp not in ('lulu',):
                key = V.spkey(country, sp); g = SG.gender_of(key) or SG.gender_of(sp)
                vg = VG.get(vv)
                if g and vg and g[0] != vg and key not in getattr(V, 'VOICE_HOLD', {}):
                    issues.append(('声', '絵と声の性別が違う: %s 絵=%s 声=%s(%s)' % (sp, g[0], vv, vg), 'turn'))
            if prev and sp and prev[0] and sp != prev[0] and vv and vv == prev[1] and 'lulu' not in (sp, prev[0]):
                issues.append(('声', '隣り合う話者が同じ声: %s と %s が %s' % (prev[0], sp, vv), 'turn'))
            if sp and vv: prev = (sp, vv)
        # 絵
        if r.get('artfail'): issues.append(('絵', '絵が読めない: %s' % ', '.join(r['artfail'])[:60], 'turn'))
        dr = r.get('dr') or {}
        bgs = [k for k in dr if not re.search(r'(king|lulu|hero|buddy|n\d|t-|w-|ca-|sprite|chibi|face|strip|overlay)', k, re.I)]
        if not dr: issues.append(('絵', '場面の絵(画像)が1枚も描かれていない(コードで描いた仮の絵・単色の可能性)', 'turn'))
        # 音
        a = r.get('amb') or {}
        if r.get('amb') is not None and not a.get('want'): issues.append(('音', '環境音が決まっていない', 'turn'))
        mic = r.get('mic') or []
        if any(m.get('w') and m.get('d') is False for m in mic): issues.append(('音', 'マイクが開いたとき環境音が下がっていない(%d回中%d回)' % (len(mic), sum(1 for m in mic if m.get('w') and m.get('d') is False)), 'cue'))
        if r.get('errs'): issues.append(('進行', 'JSエラー: %s' % str(r['errs'][0])[:80], 'turn'))
        seen = set(); iss = []
        for x in issues:
            if (x[0], x[1]) not in seen: seen.add((x[0], x[1])); iss.append(x)
        rows.append(dict(vid=v, place=r.get('place'), done=r['done'], turns=r.get('turns'), nturns=r.get('nturns'), art=r.get('art'), dr=list(dr.keys())[:6], amb=a.get('want'), issues=iss, shots=r.get('shots', {}), dir=[d for d in P['dirs'] if os.path.exists(os.path.join(d, (r.get('shots') or {}).get('turn') or (r.get('shots') or {}).get('intro') or 'x'))][:1]))
    out[pg] = dict(rows=rows, map=P['map'], cut=P.get('cut'))
    # 写真: 問題の場面
    for x in rows:
        if not x['issues'] or not x['dir']: continue
        for kind in set(i[2] for i in x['issues']) | {'turn'}:
            f = x['shots'].get(kind) or x['shots'].get('turn') or x['shots'].get('intro')
            if f:
                p = os.path.join(x['dir'][0], f)
                if os.path.exists(p):
                    q = os.path.join(DST, 'problems', pg); os.makedirs(q, exist_ok=True); shutil.copy(p, os.path.join(q, os.path.basename(p)))
    # コンタクトシート(会話中の1枚。なければ入口)
    W, H, C = 300, 628, 8
    lst = [x for x in rows if x['dir'] and (x['shots'].get('turn') or x['shots'].get('intro'))]
    for k0 in range(0, len(lst), C * 2):
        part = lst[k0:k0 + C * 2]
        im = Image.new('RGB', (C * W, 2 * (H + 22)), 'white'); dd = ImageDraw.Draw(im)
        for k, x in enumerate(part):
            p = os.path.join(x['dir'][0], x['shots'].get('turn') or x['shots'].get('intro'))
            try: t = Image.open(p).convert('RGB').resize((W, H))
            except Exception: continue
            X, Y = (k % C) * W, (k // C) * (H + 22)
            im.paste(t, (X, Y + 22)); dd.text((X + 2, Y + 2), '%d %s' % (k0 + k, x['vid'][:30]), fill='red' if x['issues'] else 'black', font=FONT)
        im.save(os.path.join(DST, '%s-sheet-%02d.jpg' % (pg, k0 // (C * 2))), quality=70)
json.dump(out, open(os.path.join(DST, 'summary.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
for pg, o in out.items():
    c = collections.Counter(i[0] for x in o['rows'] for i in x['issues'])
    print(pg, len(o['rows']), 'scenes', 'stuck', sum(1 for x in o['rows'] if not x['done']), dict(c))
