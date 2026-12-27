# 確認用(mainに入れない): ブラウザの時計を「ページを開いてから SEC 秒後に、その都市の真夜中をまたぐ」に動かして、指定のテストをそのまま実行する
import sys, os, runpy
SEC = int(os.environ.get('SEC', '40'))
JS = r"""(function(){try{
 if(location.protocol!=='http:'&&location.protocol!=='https:')return;
 var TZ={kenya:'Africa/Nairobi',nairobi:'Africa/Nairobi',doha:'Asia/Qatar',rovaniemi:'Europe/Helsinki',athens:'Europe/Athens',rome:'Europe/Rome',zurich:'Europe/Zurich',frankfurt:'Europe/Berlin',london:'Europe/London',lisbon:'Europe/Lisbon',newyork:'America/New_York','new-york':'America/New_York',nyc:'America/New_York',honolulu:'Pacific/Honolulu',hawaii:'Pacific/Honolulu',sydney:'Australia/Sydney',singapore:'Asia/Singapore',bangkok:'Asia/Bangkok'};
 var D=Date,off=null,m=/^mid:(-?\d+)$/.exec(window.name||'');if(m)off=+m[1];
 if(off===null){var p=location.pathname.split('/').filter(Boolean),z=(p[0]==='tour')?'Africa/Nairobi':'Asia/Tokyo';p.forEach(function(x){if(TZ[x])z=TZ[x]});
  var o={};new Intl.DateTimeFormat('en-GB',{timeZone:z,hour:'2-digit',minute:'2-digit',second:'2-digit',hourCycle:'h23'}).formatToParts(new D()).forEach(function(x){o[x.type]=+x.value});
  off=(86400-__SEC__-(o.hour*3600+o.minute*60+o.second))*1000;window.name='mid:'+off}
 class S extends D{constructor(...a){if(a.length===0)super(D.now()+off);else super(...a)}static now(){return D.now()+off}}
 window.Date=S}catch(e){console.log('midboot',e)}})();""".replace('__SEC__', str(SEC))
import playwright.sync_api as P
_nc = P.Browser.new_context
def nc(self, *a, **k):
    c = _nc(self, *a, **k); c.add_init_script(JS); return c
P.Browser.new_context = nc
_np = P.Browser.new_page
def np(self, *a, **k):
    p = _np(self, *a, **k); p.add_init_script(JS); return p
P.Browser.new_page = np
f = sys.argv[1]; sys.argv = [f]
sys.path.insert(0, os.path.dirname(os.path.abspath(f)))
runpy.run_path(f, run_name='__main__')
