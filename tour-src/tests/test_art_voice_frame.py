# -*- coding: utf-8 -*-
"""絵と声と会話枠の恒常テスト(2026-12-15 キング指摘。声の性別・年齢と、会話枠の一重)。使い方: python3 -I -B tour-src/tests/test_art_voice_frame.py   (絵の見直しをやり直したときだけ: --make-audit)
 1. 絵と声: 全話者(絵のある234人)について、絵の性別＝声の性別。絵は実物をキングの指摘どおり目で見て確かめた結果を audit_art_voice.json に固定してある
    (絵ファイルのsha1・性別・年配か)。絵が差し替わった・新しい絵が足された・登録の性別が変わったときは、このテストが落ちる＝目で見て audit を作り直す(--make-audit)。
    年配の絵(白髪・白ひげ・しわ)の話者は、声の年齢感が「落ち着いた」(docs/voice-assignment.md の表)。
 2. ロヴァニエミのチェックイン2人: ck1=制服の男性=男声、ck2=長い金髪の女性=女声(指摘の本件。取り違え防止)。
 3. 会話枠: 全ページ(グアム・ドバイ・世界マップ・世界一周編15ページ)で、会話の枠が一重。外側の青っぽい枠(影の輪 #5b6690)が無い。カールおじさんの枠も(CSS)。
    実際の画面(ヘッドレス)で、枠線は3pxの1本だけ・box-shadowなし。
実機の声の聞こえ方・端末の見え方は確認できない(未確認)。"""
import os, sys, json, glob, hashlib, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'flow025'))
sys.path.insert(0, os.path.dirname(HERE))
sys.dont_write_bytecode = True
from play import serve, ROOT
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)

subprocess.check_call([sys.executable, '-B', os.path.join(ROOT, 'tour-src', 'build.py')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
import data, voice_data as V, speaker_gender as SG
table = V.parse_table(); order = V.load_order()
out, rep = V.build_map(data.D, table=table, order=order)
vg = V.voice_gender_map(table)
meta = {}
for rows in table.values():
    for x in rows: meta.setdefault(x['voice'], x['meta'])
AUDIT = os.path.join(HERE, 'audit_art_voice.json')

def sprite_path(png):
    g = glob.glob(os.path.join(ROOT, 'tour', '**', png + '.png'), recursive=True)
    return g[0] if g else None
def sha(p): return hashlib.sha1(open(p, 'rb').read()).hexdigest()[:16]

if '--make-audit' in sys.argv:
    a = {}
    for k, png in sorted(list(SG.SPEAKER_ART.items()) + list(SG.SCENE_ART.values())):
        p = sprite_path(png)
        if p: a[png] = {'sha1': sha(p), 'g': SG.SPRITE_GENDER[png][0], 'old': png in SG.SPRITE_ELDER}
    json.dump(a, open(AUDIT, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
    print('audit_art_voice.json を作り直しました(%d枚)。目で見て確かめてから commit すること' % len(a)); sys.exit(0)

audit = json.load(open(AUDIT, encoding='utf-8'))
# ---- 1. 絵と声 ----
spk = [(k, png) for k, png in list(SG.SPEAKER_ART.items()) + list(SG.SCENE_ART.values()) if k in out]   # SCENE_ART=この場面だけの絵(2026-12-24)
chk('1a 声のある話者のうち絵のある人(%d人)が、全員 audit に載っている' % len(spk), all(png in audit for k, png in spk), [png for k, png in spk if png not in audit][:5])
chk('1b 絵ファイルが audit のときのまま(差し替え・新しい絵は目で見直す)', all(sprite_path(png) and sha(sprite_path(png)) == audit[png]['sha1'] for k, png in spk if png in audit), [png for k, png in spk if png in audit and (not sprite_path(png) or sha(sprite_path(png)) != audit[png]['sha1'])][:5])
chk('1c 登録(SPRITE_GENDER)が、目で見て確かめた audit の性別と同じ', all(SG.SPRITE_GENDER[png][0] == audit[png]['g'] for k, png in spk if png in audit), [png for k, png in spk if png in audit and SG.SPRITE_GENDER[png][0] != audit[png]['g']][:5])
mis = [(k, audit[png]['g'], out[k], vg.get(out[k])) for k, png in spk if png in audit and vg.get(out[k]) != audit[png]['g']]
chk('1d 全員の声の性別が、絵の性別と同じ', not mis, mis[:5])
old_keys = [k for k, png in spk if png in audit and audit[png]['old']]
chk('1e 年配の絵の話者(%d人)は、声の年齢感が「落ち着いた」' % len(old_keys), len(old_keys) == 7 and all('落ち着いた' in meta.get(out[k], '') for k in old_keys), [(k, out[k], meta.get(out[k])) for k in old_keys if '落ち着いた' not in meta.get(out[k], '')])
chk('1f 年配の登録(SPRITE_ELDER)が audit と同じ', sorted(SG.SPRITE_ELDER) == sorted(p for p, v in audit.items() if v['old']))
# ---- 2. 指摘の本件: ロヴァニエミのチェックイン ----
chk('2a rvn:r_ck1(制服の男性)は男声・rvn:r_ck2(長い金髪の女性)は女声', vg.get(out['rvn:r_ck1']) == 'm' and vg.get(out['rvn:r_ck2']) == 'f', (out['rvn:r_ck1'], out['rvn:r_ck2']))
fixed = {'rvn:r_ck1': 'm', 'rvn:r_ck2': 'f', 'rvn:r_wifi': 'f', 'rvn:r_stop': 'm', 'rvn:r_hfront': 'm', 'lon:l_front': 'f', 'lon:l_info': 'f', 'lon:l_cafe': 'f', 'lon:l_ck': 'f'}
chk('2b 絵に合わせて直した9人が直ったまま(絵・登録・声が同じ性別)', all(SG.gender_of(k)[0] == g and vg.get(out[k]) == g for k, g in fixed.items()), [(k, SG.gender_of(k)[0], vg.get(out[k])) for k, g in fixed.items() if vg.get(out[k]) != g])
chk('2c 声の割り当ての決まり(性別一致・隣の場面で声が重ならない・禁止の声なし)に違反なし', not V.check(table, out, data.D, order), V.check(table, out, data.D, order)[:3])
# ---- 3. 会話枠(CSSの文字) ----
RING = '0 0 0 4px #5b6690'
files = ['dubai/index.html', 'guam/index.html', 'world/index.html', 'tour/index.html'] + ['tour/%s/index.html' % d for d in sorted(os.listdir(os.path.join(ROOT, 'tour'))) if d != 'maptest' and os.path.exists(os.path.join(ROOT, 'tour', d, 'index.html'))]   # maptest は地図の試験ページ(会話の枠なし)
files = sorted(set(files))
def rules(css, sel):
    return re.findall(r'(?:^|[}\s,;])(' + sel + r')\{([^}]*)\}', css)
badcss = []
for f in files:
    css = open(os.path.join(ROOT, f), encoding='utf-8').read()
    for sel in (r'\.win', r'\.say', r'#carlEnc \.ceSay'):
        for s_, body in rules(css, sel):
            if '5b6690' in body or 'box-shadow' in body and 'border:3px' in body: badcss.append((f, s_))
chk('3a 会話の枠(.win・.say・カールの .ceSay)のCSSに、外側の輪(box-shadow #5b6690)が無い(%dページ)' % len(files), not badcss, badcss[:5])
carl = open(os.path.join(ROOT, 'tour-src', 'carl.css'), encoding='utf-8').read()
chk('3b カールおじさんの枠(tour-src/carl.css)も一重', '#5b6690' not in carl.split('.ceSay{')[1].split('}')[0])
# ---- 3c. 実際の画面で測る ----
from playwright.sync_api import sync_playwright
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
JS = """()=>{var e=document.querySelector('.win')||document.querySelector('#gSay.say')||document.querySelector('.say');if(!e)return null;
 var c=getComputedStyle(e);return {sel:e.className,bs:c.boxShadow,bw:c.borderTopWidth,bst:c.borderTopStyle,outline:c.outlineStyle}}"""
res = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 390, 'height': 780})
    for f in files:
        pg = ctx.new_page(); pg.route('**/*', lambda r: r.abort() if not r.request.url.startswith(base) else r.continue_())
        pg.goto(base + '/' + f.replace('index.html', ''), wait_until='domcontentloaded'); pg.wait_for_timeout(500)
        res[f] = pg.evaluate(JS); pg.close()
    br.close()
none = [f for f, v in res.items() if v is None]
single = [(f, v) for f, v in res.items() if v and not (v['bs'] == 'none' and v['bw'] == '3px' and v['bst'] == 'solid' and v['outline'] in ('none', ''))]
chk('3c 実際の画面: 会話の枠が全ページ(%d)で あり・枠線3pxの1本だけ・影の輪なし' % len(files), not none and not single, (none[:3], single[:3]))
print('\n' + ('ALL OK' if not bad else 'NG: %d件 %s' % (len(bad), bad)))
sys.exit(1 if bad else 0)
