# -*- coding: utf-8 -*-
"""プライバシーポリシーのページ(/privacy/index.html)を作る。文の正本は policy.md の1か所(キングが全文を読んでOKした v6・2026-12-26)。
文を変えるときは、先にキングに全文を見せる。使い方: python3 tour-src/privacy1226/gen.py"""
import html, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
def inline(t):
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', html.escape(t, quote=False))
    return re.sub(r'([\w.]+@[\w.]+\w)', r'<a href="mailto:\1">\1</a>', t)
def body(md):
    o, ul = [], False
    for ln in md.split('\n'):
        ln = ln.rstrip(); li = ln.startswith('- ')
        if ul and not li: o.append('</ul>'); ul = False
        if not ln: continue
        if ln.startswith('## '): o.append('<h2>%s</h2>' % inline(ln[3:]))
        elif li:
            if not ul: o.append('<ul>'); ul = True
            o.append('<li>%s</li>' % inline(ln[2:]))
        else: o.append('<p>%s</p>' % inline(ln))
    if ul: o.append('</ul>')
    return '\n'.join(o)
PAGE = """<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>空港えいご物語 プライバシーポリシー</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#fff;color:#1b2140;font-family:"Hiragino Sans","Noto Sans JP",system-ui,sans-serif;font-size:16px;line-height:1.8;overflow-wrap:anywhere}
main{max-width:720px;margin:0 auto;padding:calc(20px + env(safe-area-inset-top,0px)) 20px calc(28px + env(safe-area-inset-bottom,0px))}
h1{margin:0 0 12px;font-size:22px;line-height:1.4}h2{margin:32px 0 8px;padding-top:14px;border-top:2px solid #d9deef;font-size:18px;line-height:1.5}
p{margin:0 0 12px}ul{margin:0 0 12px;padding-left:1.3em}li{margin-bottom:8px}a{color:#1f46c8}
button{display:block;width:100%;min-height:54px;margin-top:32px;border:3px solid #2a1a10;border-radius:12px;background:#ffc72c;color:#10131f;font-family:inherit;font-size:17px;font-weight:800;line-height:1.3;touch-action:manipulation}
</style>
</head>
<body><main>
<h1>空港えいご物語 プライバシーポリシー</h1>
/*BODY*/
<button type="button" id="back">ゲームに もどる</button>
</main>
<script>
/* 記録は読まない・書かない。別のタブで開いたときは閉じる。閉じられないときは、さいしょの画面へ */
document.getElementById('back').addEventListener('click',function(){
 if(history.length>1&&document.referrer.indexOf(location.origin+'/')===0){history.back();return}
 window.close();setTimeout(function(){location.href='../world/'},300)});
</script>
</body>
</html>
"""
if __name__ == '__main__':
    md = open(os.path.join(HERE, 'policy.md'), encoding='utf-8').read()
    os.makedirs(os.path.join(ROOT, 'privacy'), exist_ok=True)
    open(os.path.join(ROOT, 'privacy', 'index.html'), 'w', encoding='utf-8').write(PAGE.replace('/*BODY*/', body(md)))
