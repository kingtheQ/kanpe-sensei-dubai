/* 選び方の試験。node tools/test_pick.js */
var P=require('../pick.js'),fs=require('fs'),path=require('path'),g=fs.readFileSync(path.join(__dirname,'../../../dubai/index.html'),'utf8');
var IP=JSON.parse(/var IPAC=(\{.*?\});/.exec(g)[1]);Object.assign(IP,{them:'/ðem/',there:'/ðer/',then:'/ðen/',dare:'/der/',den:'/den/',zen:'/zen/',damn:'/dæm/',dam:'/dæm/',led:'/led/',red:'/red/',light:'/laɪt/',right:'/raɪt/',very:'/ˈveri/',berry:'/ˈberi/',sink:'/sɪŋk/',think:'/θɪŋk/',card:'/kɑːrd/',car:'/kɑːr/',road:'/roʊd/',load:'/loʊd/',food:'/fuːd/',hood:'/hʊd/',cat:'/kæt/',cut:'/kʌt/',work:'/wɜːrk/',walk:'/wɔːk/',live:'/lɪv/',leave:'/liːv/',bag:'/bæg/',back:'/bæk/'});
var ipa=function(w){return IP[w]||''},n=0,bad=0;function ok(name,c,v){n++;if(!c)bad++;console.log((c?'OK ':'NG ')+name,c?'':JSON.stringify(v))}
var day=JSON.parse(fs.readFileSync(path.join(__dirname,'../day.json'),'utf8')),names={lapland:1,msheireb:1,nairobi:1,souq:1,waqif:1};
var r=P.choose(day,{ipa:ipa,names:names});
ok('見本の日は 声を出す th',r.snd==='dh',r);ok('3つは there・them・then',r.words.map(function(x){return x.w}).sort().join()==='them,then,there',r.words);
ok('地名(Msheireb)は数えない',r.skip.name>=1,r.skip);ok('ほとんど違う文は数えない',r.skip.noise>=1,r.skip);
ok('同じ文を2回言っても1回',r.words.filter(function(x){return x.w==='them'})[0].n===1,r.words);
[['them','dam','dh'],['there','dare','dh'],['then','zen','dh'],['think','sink','th'],['right','light','rl'],['road','load','rl'],['very','berry','vb'],['food','hood','fh'],['card','car','end'],['cat','cut','ae'],['work','walk','er'],['live','leave','ii']].forEach(function(x){var s=P.sound(x[0],x[1],ipa);ok(x[0]+'→'+x[1]+' は '+x[2],s===x[2],s)});
var one=function(tg,hd,t,h,o){return Object.assign({ts:1,v:'x'+tg,tg:tg,hd:hd,ok:5,n:6,miss:[{t:t,h:h}]},o||{})};
ok('1つの文だけなら 今日の音にしない',P.choose([one('go right here please now ok','go light here please now ok','right','light')],{ipa:ipa}).words.length===0);
ok('ほかの候補に入っていたら数えない',P.choose([one('a right b','x','right','light',{alt:['a right b']}),one('c right d','x','right','light',{alt:['c right d']})],{ipa:ipa}).words.length===0);
ok('文の終わりが無いのは数えない',P.choose([one('is it here for them','is it here','them',null),one('i like all of them','i like all','them',null)],{ipa:ipa}).words.length===0);
ok('同じ音の言葉は数えない',P.choose([one('over there ok','x','there','their'),one('is there one','x','there','their')],{ipa:ipa}).words.length===0);
ok('何も届かなかった日は 何も出さない',P.choose([{ts:1,v:'a',tg:'hello there',hd:'',ok:0,n:2,miss:[{t:'there',h:null}]}],{ipa:ipa}).words.length===0);
var two=[one('a right b','x','right','light'),one('c road d','x','road','load'),one('e them f','x','them','dam'),one('g then h','x','then','zen')];
ok('同じ回数なら 意味を取りちがえやすい r/l が先',P.choose(two,{ipa:ipa}).snd==='rl');ok('きのうと同じ音は 後ろに回す',P.choose(two,{ipa:ipa,last:'rl'}).snd==='dh');
ok('全部で3つまで',P.choose(['them','then','there','they','this','that'].reduce(function(a,w){IP[w]=IP[w]||'/ðæ/';IP['d'+w]='/dæ/';return a.concat([one(w+' a b','x',w,'d'+w),one('c '+w+' d','x',w,'d'+w)])},[]),{ipa:ipa}).words.length===3);
/* 記録の大きさ */
var sz=day.map(function(x){return JSON.stringify(x).length}),avg=sz.reduce(function(a,b){return a+b})/sz.length;console.log('記録1件',Math.round(avg),'文字 / 600件',Math.round(avg*600/1024),'KB');
var old=day.map(function(x){x=Object.assign({},x);['i','c','d','a','p'].forEach(function(k){delete x[k]});return JSON.stringify(x).length});console.log('今の形',Math.round(old.reduce(function(a,b){return a+b})/old.length),'文字');
console.log('合計',n,'不合格',bad);process.exit(bad?1:0);
