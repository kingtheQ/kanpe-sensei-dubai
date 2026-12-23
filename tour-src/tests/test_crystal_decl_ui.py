# -*- coding: utf-8 -*-
"""日本語の宣言を残す画面(crystal.js の paper)の見た目・文言の恒常テスト(2026-12-16 キング指摘)。使い方: python3 -I tour-src/tests/test_crystal_decl_ui.py
確かめること:
  A. ルールの文が「押す → 上の5文を読む → 25秒で自動で止まる」を、初めての人にも分かる言い方で書いてある。旧文「押してから、上の5文を読んでね(25秒まで)。」は無い。
  B. ルルの説明(LU_PAPER)が「文章を、伝わるようにゆっくり声に出して読んでね。（声はこのスマホの中だけに記録されます）」で、夢の中も外も同じ文を使う。旧文(いきなり「声は、このスマホの中だけに残るよ」)は画面に出ない。
  C. 宣言の5文は大きい字(18px以上)・太字で、360px幅の画面でもはみ出さない(ヘッドレス Chrome で実測。無ければ A〜C のうち実測だけ飛ばす)。
  D. 25秒の自動停止(CAP=25000)と文言の25秒が食い違わない。
  E. 生成ページ(tour/index.html)にも同じ文言・大きさが入っている。
実マイクは見ない(実機で確認)。"""
import os, re, sys, shutil, subprocess, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
bad = []
def chk(c, m, v=''):
    print(('OK  ' if c else 'NG  ') + m + ((' ' + str(v)) if v != '' else ''))
    if not c: bad.append(m)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

src = rd('tour-src/crystal.js'); page = rd('tour/index.html')
m = re.search(r"var RULE_JP='([^']*)'", src)
rule = m.group(1) if m else ''
chk(bool(rule), 'A ルールの文がある', rule)
chk('押してから、上の5文を読んでね(25秒まで)' not in src + page, 'A 旧い言い方が残っていない')
chk('押' in rule and '上の5文を読んで' in rule and '25秒' in rule and '自動' not in rule.replace('じどう', ''), 'A 押す→読む→25秒で止まる、が入っている')
chk('「● 声を のこす」' in rule, 'A 押すボタンの名前を、画面のボタンと同じ字で書いている')
chk("btn(clip?'● もういちど':'● 声を のこす'" in src, 'A ボタンの文字が rule と一致', '')
LU = '文章を、伝わるようにゆっくり声に出して読んでね。（声はこのスマホの中だけに記録されます）'
chk("var LU_PAPER='" + LU + "'" in src, 'B ルルの説明が指定どおりの文')
chk("lu(LU_PAPER)" in src and src.count('lu(LU_PAPER)') == 1 and 'lu(D?' not in src.split('function paper(){')[1].split('\n')[0], 'B paper() は夢の中も外も LU_PAPER を使う(場合分けなし)')
chk('声は、このスマホの中だけに残るよ。ゆっくりでいいよ' not in src + page, 'B 旧文が生成ページにも残っていない')
chk('水晶にあずける声(日本語)' in src and 'つぎは英語' not in src, 'F 見出しは「水晶にあずける声(日本語)」(2026-12-21夜: 水晶の場面は日本語の録音だけ。英語は旅立ちの誓いの声)')
chk('日本語と英語で1回ずつ' not in src and src.count('日本語で1回読むよ') >= 2, 'F ルルの最初の説明は「日本語で1回読むよ」(夢の中・外とも。英語の宣言はもうしない)')
chk("c.className+=' cdecl'" in src and '.crys.cdecl .bs{position:sticky;bottom:0' in src, 'G 宣言の枠は、中でスクロールでき、ボタンの行は下に貼りつく')
chk('max-height:calc(100% - 12px);overflow-y:auto' in src, 'G 枠の高さは画面(パネル)に収める')
cap = re.search(r'CAP=(\d+)', src)
chk(bool(cap) and int(cap.group(1)) == 25000 and '25秒' in rule, 'D 自動停止25000ms と文言の25秒が一致')
chk('RULE_JP' in page and rule in page, 'E 生成ページに同じ文言が入っている')
# 2026-12-23 キング「おすすめどおり」: 水晶の日本語の文は差しかえ口(window_data.CRYS_JP_TEXT・CRYS_LU)の文。画面のルールは「上の文」、ルルの説明は CRYS_LU
import json, sys as _s; _s.path.insert(0, os.path.join(ROOT, 'tour-src')); _s.dont_write_bytecode = True
import window_data as WD
if WD.CRYS_JP_TEXT:
    m2 = re.search(r"if\(JPT&&JPT.length\)RULE_JP='([^']*)'", src); rule2 = m2.group(1) if m2 else ''
    chk('上の文を読んで' in rule2 and '25秒' in rule2 and '「● 声を のこす」' in rule2, 'H 差しかえ口の文のときのルールは「上の文を読んでね」(5文と言わない)', rule2)
    chk('var JPT=' + json.dumps(WD.CRYS_JP_TEXT, ensure_ascii=False) + ',LUT=' + json.dumps(WD.CRYS_LU, ensure_ascii=False) + ';' in page, 'H 生成ページに確定の文とルルの合いの手が入っている')
    rule = rule2
css = re.search(r"\.crys ol\.decl li\{[^}]*\}", src)
chk(bool(css), 'C 宣言の5文用の大きい字のCSSがある')
if css:
    fs = re.search(r'font-size:clamp\((\d+)px', css.group(0))
    chk(bool(fs) and int(fs.group(1)) >= 18, 'C 最小でも18px以上', fs.group(1) if fs else '')
    chk('font-weight:700' in css.group(0), 'C 太字')
chk("el('ol','decl')" in src, 'C 宣言の ol に decl が付いている')

chrome = shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chromium-browser')
if not chrome:
    print('SKIP C 実測(Chrome が無い)')
else:
    cs = re.search(r"s\.textContent='(\.crys\{.*?)';", src, re.S)
    sty = re.sub(r"'\+\s*\n\s*'", '', cs.group(1)) if cs else ''
    jp = re.search(r'DECL_SENT_JP = (\[.*?\])', rd('tour-src/window_data.py'), re.S)
    import ast
    allj = ast.literal_eval(jp.group(1)); five = [allj[i] for i in (0, 1, 6, 7, 8)]
    if WD.CRYS_JP_TEXT: five = list(WD.CRYS_JP_TEXT)   # 2026-12-23: 画面に並ぶのは差しかえ口の文
    html = ('<meta charset=utf-8><meta name=viewport content="width=360"><style>body{margin:0;width:360px;font-family:sans-serif}' + sty + '</style>'
            '<div class=crys><ol class=decl>' + ''.join('<li>%s</li>' % t for t in five) + '</ol><p class=rule>' + rule + '</p></div>'
            '<script>var l=document.querySelector(".crys ol.decl li"),c=document.querySelector(".crys");'
            'document.title=JSON.stringify({fs:parseFloat(getComputedStyle(l).fontSize),sw:Math.max(c.scrollWidth,l.scrollWidth),cw:c.clientWidth,bw:c.getBoundingClientRect().width})</script>')
    d = tempfile.mkdtemp(); f = os.path.join(d, 'a.html'); open(f, 'w', encoding='utf-8').write(html)
    out = subprocess.run([chrome, '--headless=new', '--no-sandbox', '--disable-gpu', '--window-size=360,900', '--dump-dom', 'file://' + f], capture_output=True, text=True, timeout=60).stdout
    t = re.search(r'<title>(.*?)</title>', out, re.S)
    import json
    j = json.loads(t.group(1).replace('&quot;', '"')) if t else {}
    chk(j.get('fs', 0) >= 18, 'C 実測の文字サイズ(360px幅)が18px以上', j)
    chk(j.get('sw', 999) <= j.get('cw', 0) and j.get('bw', 999) <= 360, 'C 360px幅で横にはみ出さない', j)
print('\n結果:', 'ぜんぶ OK' if not bad else 'NG %d件' % len(bad))
sys.exit(1 if bad else 0)
