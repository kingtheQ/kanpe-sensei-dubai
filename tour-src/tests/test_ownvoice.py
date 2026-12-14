# -*- coding: utf-8 -*-
"""自分の声のお手本(試作・恒常テスト・ブラウザ不要)。
  キングの依頼 2026-12-15:
   「目標はキングの声を配ることではなく、プレイヤー全員が自分の声で英語のお手本を聞けることです。…
     最初の20文はナイロビのカフェで試します。ただし、声ファイルや元の録音を公開リポジトリに置かないでください。
     キングのスマホにだけ入れる方式で試作してください。」
  L 文: ナイロビのカフェ3場面(nbo_java1・nbo_java2・nbo_art1)のプレイヤーの文 22 文(場面を途中で切らない)
  P 声パック: 作る(偽の声)→ 読む が一致する。リポジトリの中には作れない(エラーで止まる)
  J ゲーム側: 全ページのお手本(sayD)が、パックにある文だけ自分の声、無い文・失敗・?ownv=off は今までどおり
  N 通信なし: 取り込みページと部品に fetch・送信のコードがない。.gitignore で声パック・埋め込みを入れない
  音の聞こえ方(速さ・音量・iPhone の再生)は実機で確認する。
  実行: python3 -I -B tour-src/tests/test_ownvoice.py(先に python3 tour-src/build.py。ffmpeg が要る)"""
import json, os, re, subprocess, sys, tempfile, shutil, glob
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(ROOT, 'tour-src')
sys.path.insert(0, SRC)
import ownvoice_pack as P

NODE = shutil.which('node') or '/opt/node22/bin/node'
fails = []


def check(name, cond, info=''):
    print(('OK   ' if cond else 'FAIL ') + name + (('  ' + str(info)) if info and not cond else ''))
    if not cond:
        fails.append(name)


# L
L = P.lines_for(P.TRIAL_SCENES)
check('L1 カフェ3場面で22文', len(L) == 22, len(L))
check('L2 重複なし・空なし', len(set(L)) == len(L) and all(L))
check('L3 代表の文', 'Can I pay by card?' in L and "I'll have the passion juice and the bread." in L)
check('L4 キーは cueText と同じ(* なし)', all('*' not in t and t == t.strip() for t in L))

# P
td = tempfile.mkdtemp(prefix='ownv-test-')
try:
    out = os.path.join(td, 'cafe.kvp')
    P.make(None, out, L, engine='fake', name='test')
    head, items = P.read_pack(out)
    check('P1 作った22文が読める', [t for t, _ in items] == L)
    check('P2 中身は MP3', all(b[:3] == b'ID3' or (b[0] == 0xFF and (b[1] & 0xE0) == 0xE0) for _, b in items))
    for bad in (os.path.join(ROOT, 'x.kvp'), os.path.join(ROOT, 'tour', 'x.kvp')):
        try:
            P.make(None, bad, L[:1], engine='fake')
            check('P3 リポジトリの中には作れない', False, bad)
        except SystemExit:
            check('P3 リポジトリの中には作れない ' + os.path.relpath(bad, ROOT), not os.path.exists(bad))

    # J
    pages = sorted(glob.glob(os.path.join(ROOT, 'tour', '*', 'index.html')) + [os.path.join(ROOT, 'tour', 'index.html')])
    game = [p for p in pages if 'function sayD' in open(p, encoding='utf-8').read()]
    check('J1 お手本のある全ページ(14都市＋終わり)', len(game) >= 15, len(game))
    patched = [p for p in game if "OWNV.sayD(text,rate,pitch,done,function(){say(text,rate,pitch,done,'demo')})" in open(p, encoding='utf-8').read()
               and 'var OWNV=(function(){' in open(p, encoding='utf-8').read()]
    check('J2 全ページで sayD が自分の声の入口を通る', len(patched) == len(game), [os.path.relpath(p, ROOT) for p in game if p not in patched])
    r = subprocess.run([NODE, os.path.join(HERE, 'ownvoice_harness.js'), os.path.join(ROOT, 'tour', 'index.html'), out],
                       capture_output=True, text=True, timeout=60)
    j = json.loads((r.stdout.strip().splitlines() or ['{}'])[-1])
    check('J3 node で読めた', j.get('ok') is True, j.get('why') or r.stderr[-300:])
    check('J4 パックの文数・最初の文', j.get('n') == 22 and j.get('first') == L[0], (j.get('n'), j.get('first')))
    check('J5 形の違うファイルは断る', j.get('bad') == ['not_pack', 'bad_head'], j.get('bad'))
    check('J6 パックが無ければ今までどおり', j.get('emptyFalse') is True)
    check('J7 パックの文は自分の声(お手本の音量・同じ再生口)', j.get('ownTrue') is True and j.get('who') == 'demo' and j.get('done') == 1 and j.get('fb') == 0, j)
    check('J8 言い直し前(.8)は約0.89倍', j.get('rate') == 0.889, j.get('rate'))
    check('J9 パックに無い文は今までどおり', j.get('notInPack') is True)
    check('J10 再生の失敗・取り出し失敗は今までどおりの読み上げへ', j.get('fallbackOnErr') == 1 and j.get('fallbackOnMissing') == 1, j)
    check('J11 別の読み上げが始まったら鳴らさない', j.get('staleIgnored') is True)
    check('J12 ?ownv=off で使わない', j.get('offFalse') is True)
finally:
    shutil.rmtree(td, ignore_errors=True)

# N
pg = open(os.path.join(ROOT, 'ownvoice', 'index.html'), encoding='utf-8').read()
js = open(os.path.join(SRC, 'ownvoice.js'), encoding='utf-8').read()
NET = r'fetch\(|XMLHttpRequest|sendBeacon|WebSocket|EventSource|https?://'
check('N1 取り込みページに通信のコードなし', not re.search(NET, pg), re.findall(NET, pg)[:3])
check('N2 部品(ownvoice.js)に通信のコードなし', not re.search(NET, js), re.findall(NET, js)[:3])
check('N0 取り込みページは tour/ の外(都市ページの検査に入らない)', not os.path.exists(os.path.join(ROOT, 'tour', 'ownvoice')))
check('N3 取り込みページは文を textContent で入れる(innerHTML なし)', 'innerHTML' not in pg)
check('N4 ゲームからリンクしない(試作)', not any(re.search(r'href=["\']?[^"\'>]*ownvoice', open(p, encoding='utf-8').read()) for p in glob.glob(os.path.join(ROOT, 'tour', '*', 'index.html')) + [os.path.join(ROOT, 'tour', 'index.html')]))
gi = open(os.path.join(ROOT, '.gitignore'), encoding='utf-8').read() if os.path.exists(os.path.join(ROOT, '.gitignore')) else ''
check('N5 .gitignore で声パック・埋め込みを入れない', '*.kvp' in gi and '*.safetensors' in gi)
tracked = subprocess.run(['git', '-C', ROOT, 'ls-files'], capture_output=True, text=True).stdout.split()
check('N6 リポジトリに声パック・埋め込みがない', not [t for t in tracked if t.endswith(('.kvp', '.safetensors'))])

print('\n%d failed' % len(fails) if fails else '\nall OK')
sys.exit(1 if fails else 0)
