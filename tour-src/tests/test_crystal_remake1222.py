# -*- coding: utf-8 -*-
"""直しパック 2026-12-22(キング新設計): 声の水晶を、聞いたあとに作り直せる。恒常テスト(ヘッドレスのブラウザ)。
確かめること:
  1 聞いたあと、ルルが「キングの声に聞こえる？」と聞き、▶で「うん」と作り直しの理由4つを選べる
  2 理由を選ぶと「変わるところ」を見せてから作り直す。作り直しのたびに作り方(速さ・手本ののばし方・声のもと)が変わる
  3 水晶は合計3こまで(最初の1こ＋作り直し2回)。3こめは、わたす前に賢者が「This is the last crystal ball gift.／これが最後の水晶玉のプレゼントだ。」と言う
  4 3こめを聞いたあとは、もう作り直しを聞かない
  5 前の水晶は新しいのができるまで残る。作り直しに失敗しても前の水晶は聞けて、数は増えない
  6 「水晶を消す」で、数・作り直しの印・作り方も消える。賢者の声での代用はしない。画面に「復習」「テスト」「測定」を出さない
声を作る部品は作り物に差しかえる(CRYS._imp)。声の出来・実機のマイク・作る時間は見ない(実機で確認)。
写した画面: ci-results/crystal1222/。手元: python3 -I -B tour-src/tests/test_crystal_remake1222.py"""
import os, sys, re
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zurfra1217_lib import serve, INIT, ROOT
from playwright.sync_api import sync_playwright
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'ci-results', 'crystal1222')
os.makedirs(OUT, exist_ok=True)
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(n)
SETUP = """async()=>{
 function wav(sec){var sr=16000,n=Math.floor(sr*sec),b=new ArrayBuffer(44+n*2),v=new DataView(b),i;function w(o,s){for(i=0;i<s.length;i++)v.setUint8(o+i,s.charCodeAt(i))}
  w(0,'RIFF');v.setUint32(4,36+n*2,true);w(8,'WAVEfmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,sr,true);v.setUint32(28,sr*2,true);v.setUint16(32,2,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,n*2,true);
  for(i=0;i<n;i++)v.setInt16(44+i*2,Math.round(9000*Math.sin(i*.09)*(1+Math.sin(i*.0007))/2),true);return b}
 window.__gen=[];
 CRYS._imp(function(){return Promise.resolve({PocketTTS:function(){this.sampleRate=24000;this.load=function(cb){return Promise.resolve()};
   this.cloneVoice=function(ref,o){window.__gen.push({ref:ref.length,rate:o&&o.inputSampleRate});return window.__failNext?Promise.reject(new Error('boom')):Promise.resolve({})};
   this.generate=function(t,o){var a=new Float32Array(12000);for(var i=0;i<a.length;i++)a[i]=.3*Math.sin(i*.2);o.onChunk(a);return Promise.resolve({audioDuration:.5,rtfx:1})};this.destroy=function(){}},
  chunksToWavBlob:function(ch,sr){return new Blob([wav(.4)],{type:'audio/wav'})}})});
 await new Promise(function(ok){var q=indexedDB.open('kanpe-crystal-v1',1);q.onupgradeneeded=function(){try{q.result.createObjectStore('c')}catch(e){}};
  q.onsuccess=function(){var tx=q.result.transaction('c','readwrite');tx.objectStore('c').put({buf:wav(4),type:'audio/wav',ms:4000},'ja');tx.objectStore('c').put({buf:wav(.4),type:'audio/wav',ms:400,gen:'pocket',pace:1},'fut');tx.oncomplete=function(){q.result.close();ok()}}});
 await new Promise(function(ok){CRYS._refresh(ok)});
 var s=CRYS.state().save;s.got=1;s.age='y';s.bag=1;s.ok=1;s.gt=Date.now();return CRYS.state().has}"""
TXT = "(function(){var o=document.querySelector('.crysov');return o?o.innerText:''})()"
def click(pg, label):
    return pg.evaluate("(t)=>{var b=[].filter.call(document.querySelectorAll('.crysov button'),function(b){return b.innerText.replace(/^▶/,'').trim().indexOf(t)===0&&!b.disabled});if(!b.length)return false;b[0].click();return true}", label)
def st(pg): return pg.evaluate("(function(){var s=CRYS.state();return {n:s.save.n||0,rm:s.save.rm||null,tune:s.save.tune||null,ph:s.st.ph,fut:s.has.fut,bag:s.save.bag||0}})()")
def wait(pg, js, ms=15000):
    try: pg.wait_for_function(js, timeout=ms); return True
    except Exception: return False
def listen(pg):
    click(pg, '水晶をなでる') or click(pg, '水晶をきく')
    return wait(pg, "(function(){var o=document.querySelector('.crysov');return !!o&&/聞こえる？|最後の水晶だね|英語で約束/.test(o.innerText)})()")
srv, base = serve(); n = [0]
sys.path.insert(0, os.path.join(ROOT, "tour-src")); sys.dont_write_bytecode = True
import window_data as _WD   # 2026-12-23: 水晶の日本語の文は差しかえ口(CRYS_JP_TEXT)。null なら宣言Aの5文
NJP = len(_WD.CRYS_JP_TEXT) if _WD.CRYS_JP_TEXT else 5
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 390, 'height': 844}, permissions=['microphone']); ctx.add_init_script(INIT)
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    def shot(name): n[0] += 1; pg.screenshot(path=os.path.join(OUT, '%02d-%s.png' % (n[0], name)))
    pg.goto(base + '/tour/index.html?check=1'); pg.wait_for_timeout(1200)
    has = pg.evaluate(SETUP); chk('0 準備: 日本語の声と1こめの水晶がある', has.get('ja') and has.get('fut'), has)
    # ---- 1こめ: 聞く → ルルの質問 ----
    pg.evaluate("CRYS._bag()"); pg.wait_for_timeout(300); click(pg, 'とり出す'); pg.wait_for_timeout(300)
    chk('1 聞いたあと、ルルが「キングの声に聞こえる？」と聞く', listen(pg) and 'キングの声に聞こえる？' in pg.evaluate(TXT), pg.evaluate(TXT)[-200:])
    opts = pg.evaluate("[].map.call(document.querySelectorAll('.crysov .copt .nm'),function(b){return b.textContent})")
    chk('1 ▶の選択は「うん」＋理由4つ(にてない・抑揚がない・はやすぎる・おそすぎる)', opts == ['うん、キングの声だ', '声が にてない', '抑揚がない', 'はやすぎる', 'おそすぎる'], opts); shot('question')
    # ---- 2こめ: はやすぎる → 速さの目安が変わる ----
    click(pg, 'はやすぎる'); pg.wait_for_timeout(300); t = pg.evaluate(TXT)
    chk('2 作り直しの説明に、何こめか(2こめ／3こまで)と、変わるところ(毎分150語→130語)が出る', '2こめ／3こまで' in t and '変わるところ' in t and '150語 → 130語' in t, t); shot('remake-fast')
    click(pg, '作り直しを たのむ')
    chk('2 作り直しができる(水晶は2こ・速さの目安130)', wait(pg, "(function(){var s=CRYS.state().save;return s.n===2&&s.rm&&s.rm.ok})()") and st(pg)['tune'] == {'pace': 130}, st(pg))
    chk('2 たのんだあと、ルルが「できたら、またポケットが光る」と言う', 'またポケットが光る' in pg.evaluate(TXT)); click(pg, 'とじる')
    pg.evaluate("CRYS._bag()"); pg.wait_for_timeout(300); t = pg.evaluate(TXT)
    chk('2 2こめは賢者の一言なしで、ルル「作り直した水晶だよ」', '作り直した水晶だよ' in t and 'last crystal' not in t, t)
    click(pg, 'とり出す'); pg.wait_for_timeout(300); t = pg.evaluate(TXT)
    chk('2 とり出すと「前とちがうところ」が出る', '前とちがうところ' in t and '話す速さ' in t, t); shot('second-crystal')
    # ---- 失敗しても前の水晶は残り、数は増えない ----
    listen(pg); click(pg, 'おそすぎる'); pg.wait_for_timeout(300); pg.evaluate("window.__failNext=1"); click(pg, '作り直しを たのむ')
    wait(pg, "CRYS.state().st.ph==='fail'"); s1 = st(pg)
    chk('5 作り直しに失敗しても、前の水晶は残り、数は2こ のまま', s1['fut'] and s1['n'] == 2 and s1['rm'] and not s1['rm'].get('ok'), s1)
    pg.evaluate("window.__failNext=0;document.querySelector('.crysov')&&document.querySelector('.crysov').remove()")
    pg.evaluate("(function(){var s=CRYS.state().save;delete s.rm;s.bag=1;s.tune={pace:130}})()")   # 失敗の知らせ(地図でルルが言う)のあとと同じ状態
    # ---- 3こめ: 抑揚がない → 読み直し → 賢者の一言 ----
    pg.evaluate("CRYS.pocket()"); pg.wait_for_timeout(400); listen(pg); click(pg, '抑揚がない'); pg.wait_for_timeout(300); t = pg.evaluate(TXT)
    chk('3 3こめの説明: 「3こめ／3こまで」「つぎが最後の1こ」・日本語の文の読み直し・手本ののばし方(1.3倍→1.15倍)', '3こめ／3こまで' in t and 'つぎが最後の1こ' in t and '1.3倍 → 1.15倍' in t and len(pg.evaluate("[].map.call(document.querySelectorAll('.crysov ol.decl li'),function(x){return x.textContent})")) == NJP, t); shot('remake-flat-reread')
    click(pg, '● 声を のこす'); wait(pg, "(function(){var o=document.querySelector('.crysov .rec');return !!o&&/● [3-9]秒/.test(o.textContent)})()", 12000); click(pg, '■ おわり')
    okrec = wait(pg, "(function(){var o=document.querySelector('.crysov');return !!o&&/この声で 作り直す/.test(o.innerText)})()", 8000)
    chk('3 その場で読み直した声が残る(作り直すボタンが出る)', okrec, pg.evaluate(TXT)[-200:])
    g0 = pg.evaluate("window.__gen.length"); click(pg, 'この声で 作り直す')
    chk('3 3こめができる(のばし方1.15・速さ130)', wait(pg, "(function(){var s=CRYS.state().save;return s.n===3&&s.rm&&s.rm.ok})()") and st(pg)['tune'] == {'pace': 130, 'st': 1.15}, st(pg))
    gens = pg.evaluate("window.__gen"); chk('2 作り直しのたびに、声を作る部品へ渡す手本が変わる(同じ声をそのまま返さない)', len(gens) >= 3 and len(set(g['ref'] for g in gens)) >= 2, gens)
    click(pg, 'とじる'); pg.evaluate("CRYS._bag()"); pg.wait_for_timeout(400); t = pg.evaluate(TXT)
    chk('3 3こめは、わたす前に賢者が「これが最後の水晶玉のプレゼントだ。」と言う', 'This is the last crystal ball gift.' in t and 'これが最後の水晶玉のプレゼントだ。' in t and 'とり出す' not in t, t)
    chk('3 特別な見た目(金のふち)', pg.evaluate("!!document.querySelector('.crysov .crys.last')")); shot('sage-last-gift')
    click(pg, 'うけとる'); pg.wait_for_timeout(300); click(pg, 'とり出す'); pg.wait_for_timeout(300); shot('last-crystal')
    listen(pg); t = pg.evaluate(TXT)
    chk('4 3こめを聞いたあとは、作り直しを聞かない(ルル「これが最後の水晶だね」)', 'これが最後の水晶だね' in t and '聞こえる？' not in t and not pg.evaluate("document.querySelectorAll('.crysov .copt').length"), t); shot('last-heard')
    allt = t
    chk('6 画面に「復習」「テスト」「測定」「録音」を出さない', not re.search('復習|テスト|測定|録音', allt), allt)
    pg.evaluate("new Promise(function(ok){CRYS.clearAll(ok)})"); pg.wait_for_timeout(500); s2 = pg.evaluate("CRYS.state().save")
    chk('6 「水晶を消す」で、数・作り直しの印・作り方も消える', not any(k in s2 for k in ('n', 'rm', 'tune', 'got')), s2)
    chk('ページのエラーなし', not errs, errs[:3])
    br.close()
src = open(os.path.join(ROOT, 'tour-src', 'crystal.js'), encoding='utf-8').read()
chk('6 水晶の部分に通信の呼び出しが無い(声を外へ出さない)', not re.search(r'\bfetch\s*\(|XMLHttpRequest\s*\(|sendBeacon\s*\(|new\s+WebSocket', src))
print('\nNG %d件' % len(bad) if bad else '\n全部OK'); sys.exit(1 if bad else 0)
