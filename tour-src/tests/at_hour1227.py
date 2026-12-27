# 確認用(mainに入れない): 時計を日本時間の h 時 23 分にずらしたつもりで test_deppins1225_ui.py を動かす
import sys, time, os
h = int(sys.argv[1]); real = time.time; n = real(); S = int(((h * 3600 + 23 * 60) - (n + 9 * 3600) % 86400) % 86400)
time.time = lambda: real() + S
import playwright.sync_api as P
o = P.Browser.new_context
JS = "(()=>{const S=%d,D=Date;window.Date=new Proxy(D,{construct(t,a){return a.length?Reflect.construct(t,a):new t(t.now()+S)},apply(t){return new t(t.now()+S).toString()},get(t,k){return k==='now'?()=>t.now()+S:Reflect.get(t,k)}})})()" % (S * 1000)
def nc(self, *a, **k):
    c = o(self, *a, **k); c.add_init_script(JS); return c
P.Browser.new_context = nc
f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_deppins1225_ui.py'); sys.argv = [f]
print('日本時間', time.strftime('%m-%d %H:%M', time.gmtime(time.time() + 32400)))
exec(compile(open(f, encoding='utf-8').read(), f, 'exec'), {'__name__': '__main__', '__file__': f})
