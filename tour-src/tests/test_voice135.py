# -*- coding: utf-8 -*-
"""タスク135「声の割り当てルールv2」の検証。使い方: python3 tour-src/tests/test_voice135.py
 A. 性別: 全話者の声の性別が、登録された絵の性別と一致する。登録が実際の絵(ブラウザで実行したときの ART/npcS)と食い違っていない。同じ絵は同じ性別。
 B. プロ役: CA・入国審査・検疫・保安検査・空港係員・ホテル・案内・駅員は、標準ロケール(en-US/GB/AU/CA)の声＋通常の速さ(rate 1.0)。地元の人の役はゆっくり(.95)のまま。ページの rate の置きかえも確認。
 C. 声の重なり: 同じ場面の中と、前後の場面(場面の登場順)で、異なる話者に同じ声が続かない。検査のしくみ自体が重なりを見つけられることも確かめる。
 D. 友達: 13人の声が1人1声で固定され(出身国のロケール・絵の性別・友達どうしで別の声)、全場面とスマホチャットで同じ声で読まれる。困りごとの相手(12人)も性別一致。
 E. 禁止・専用の声(Maisie/Ava・ルル=Ana・先生=Thomas・賢者=Alfie)・声名の形。ページに差しこまれた対応表が、計算結果と同じ。
Azure(トークン・Speech SDK・<audio>)は全部にせもの。実際の Azure の声の聞こえ方・端末の音は確認できない(未確認)。"""
import os, sys, re, json, subprocess, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'flow025'))
sys.path.insert(0, os.path.dirname(HERE))
from play import serve, ROOT
from playwright.sync_api import sync_playwright
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)

subprocess.check_call([sys.executable, '-B', os.path.join(ROOT, 'tour-src', 'build.py')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)   # 登場順(play_order.json)と対応表を作り直す
sys.dont_write_bytecode = True
import data, voice_data as V, speaker_gender as SG, fr_data as F
table = V.parse_table()
order = V.load_order()
payload, rep = V.azv_payload(data.D, order)
out = payload['sp']
vg = V.voice_gender_map(table)
R = dict((r['key'], r) for r in rep)

# ======================= A. 性別 =======================
voiced = [r for r in rep if r['voice']]
chk('A1 声のある話者は全員、絵の性別が登録されている', not [r['key'] for r in voiced if SG.gender_of(r['key']) is None], [r['key'] for r in voiced if SG.gender_of(r['key']) is None])
mis = [(k, SG.gender_of(k)[0], v, vg.get(v)) for k, v in out.items() if SG.gender_of(k) and SG.gender_of(k)[0] != vg.get(v)]   # タスク156: 据え置き(VOICE_HOLD)は無くなった。除外なしで全員を見る
print('    (参考) 絵の性別に合わせて声を付け替えた話者(VOICE_PASS1): %s' % [(k, SG.gender_of(k)[0], out[k], vg.get(out[k])) for k in V.VOICE_PASS1 if k in out])
chk('A2b 据え置き(VOICE_HOLD)は空・絵に合わせて声を付け替えた話者(VOICE_PASS1。タスク150・156と2026-12-15のキング指摘の11人)は、絵の性別と声の性別が一致する。h_bagst=en-US-AmberNeural・b_guide=en-US-NancyNeural は従来のまま', V.VOICE_HOLD == {} and sorted(V.VOICE_PASS1) == sorted(['bkk:b_guide', 'hnl:h_bagst', 'rvn:r_ck1', 'rvn:r_ck2', 'rvn:r_wifi', 'rvn:r_stop', 'rvn:r_hfront', 'lon:l_front', 'lon:l_info', 'lon:l_cafe', 'lon:l_ck']) and all(SG.gender_of(k)[0] == vg.get(out[k]) for k in V.VOICE_PASS1) and out['hnl:h_bagst'] == 'en-US-AmberNeural' and out['bkk:b_guide'] == 'en-US-NancyNeural', (V.VOICE_HOLD, [(k, out[k]) for k in V.VOICE_PASS1]))
chk('A2 全話者(%d人)の声の性別が、登録された絵の性別と一致する' % len(out), not mis, mis[:5])
chk('A3 声の性別が分かる(表にある or Ana/Thomas)', all(v in vg for v in out.values()), [v for v in out.values() if v not in vg][:3])
chk('A4 同じ絵は同じ性別(絵ごとの表が正本)', all(SG.gender_of(k)[0] == SG.SPRITE_GENDER[png][0] for k, png in SG.SPEAKER_ART.items()))
chk('A5 髪型・pitch の推測で決めた話者は、登録の根拠が g/p として残っている(報告の一覧)', all(SG.gender_of(r['key'])[1] in SG.BASIS for r in voiced))
guess = [(r['key'], r['gender'], SG.gender_of(r['key'])[1], SG.gender_of(r['key'])[2][:40]) for r in voiced if SG.gender_of(r['key'])[1] in SG.GUESS]
print('    (参考) 推測で性別を決めた話者: %d人' % len(guess))

# ---- A6: 登録が、実際の絵(ブラウザで実行した ART / npcS)と合っている ----
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,PREF:PREF,DLG:DLG,ART:ART,SP:SP,artIdFor:artIdFor,say:say,sayAs:sayAs,AZV:AZV,startVid:startVid,evGate:evGate,evFinish:evFinish,PBY:PBY};")
INIT = """
window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});
window.__spoken=[];window.__ssml=[];window.__played=[];
try{speechSynthesis.speak=function(u){window.__spoken.push(u.text);setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}
window.SpeechSDK={SpeechConfig:{fromAuthorizationToken:function(){return {}}},SpeechSynthesisOutputFormat:{Audio24Khz48KBitRateMonoMp3:1},ResultReason:{SynthesizingAudioCompleted:9,Canceled:1},
 SpeechSynthesizer:function(){this.speakSsmlAsync=function(ssml,ok,err){window.__ssml.push(ssml);setTimeout(function(){ok({reason:9,audioData:new ArrayBuffer(64)})},5)};this.close=function(){}}};
window.Audio=function(){var me=this;me.src='';me.volume=1;me.playbackRate=1;me.pause=function(){};
 me.play=function(){window.__played.push({src:me.src});if(me.src.indexOf('data:')!==0)setTimeout(function(){if(me.onended)me.onended()},15);return Promise.resolve()}};
window.webkitSpeechRecognition=function(){var s=this;s.start=function(){};s.abort=function(){}};
"""
TOKRE = re.compile(r'https://kanpe-speech-relay\..*/token$')
def tok_ok(route, req):
    route.fulfill(status=200, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps({'token': 'MOCK', 'region': 'eastus', 'expiresInSec': 600}))
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, EXPOSE + HOOK, 1))
PAGES = {'hnd': 'tour/index.html'}
PG = dict(doh='doha', rvn='rovaniemi', ath='athens', rom='rome', zur='zurich', fra='frankfurt', lon='london', lis='lisbon', nyc='newyork', hon='honolulu', syd='sydney', sin='singapore', bkk='bangkok')
for c, d in PG.items(): PAGES[c] = 'tour/%s/index.html' % d
SPRJS = """()=>{var T=window.__T,o=[];Object.keys(T.DLG).forEach(function(vid){var d=T.DLG[vid],k=null,A=null;try{k=T.artIdFor({vid:vid,d:d,hub:null,ctx:null})}catch(e){}A=k&&T.ART[k];
 var m={};if(A){var s=(A.dep&&A.dep.npcS)||A.npcS||{};Object.keys(s).forEach(function(q){var v=s[q];m[q]=(v&&typeof v==='object')?v.n:v})}
 ((A&&A.booths)||[]).forEach(function(b){if(b.reg)m[d.sp]=b.n});
 var sps=[];function add(x){if(x&&sps.indexOf(x)<0)sps.push(x)}add(d.sp);(function w(o,n){if(!o||typeof o!=='object'||n>8)return;if(o.cx&&o.cx.sp)add(o.cx.sp);Object.keys(o).forEach(function(k){if(k!=='cx')w(o[k],n+1)})})(d,0);
 o.push({vid:vid,sps:sps,npcS:m})});return o}"""
def newctx(br, init=INIT):
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(init)
    ctx.add_init_script("localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
    return ctx
def newpage(ctx, errs):
    q = ctx.new_page(); q.on('pageerror', lambda e: errs.append(str(e)[:160]))
    q.route('**/tour/**/index.html*', hooked); q.route('**/tour/index.html*', hooked); q.route(TOKRE, tok_ok)
    q.route('**/tour/assets/voice/manifest.json', lambda r, x: r.fulfill(status=404, body=''))
    return q
ERR = []
def trace(q, sp=None):
    return q.evaluate("(sp)=>__T.AZV.trace.filter(function(t){return !sp||t.sp===sp}).map(function(t){return {sp:t.sp,v:t.v,src:t.src,t:t.t}})", sp)
def settle(q, ms=600): q.wait_for_timeout(ms)

seen = collections.defaultdict(lambda: {'png': set(), 'code': False})
ns_all = {}
scn_art = {}
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    for c, pg in PAGES.items():
        ctx = newctx(br); q = newpage(ctx, ERR); q.goto(base + '/' + pg + '?check=1&fr=quiet&mr=0'); settle(q, 900)
        for x in q.evaluate(SPRJS):
            cc = V.scene_country(x['vid'])
            for sp in x['sps']:
                key = V.spkey(cc, sp)
                if key not in out: continue
                png = x['npcS'].get(sp)
                if x['vid'] in SG.SCENE_ART and SG.SCENE_ART[x['vid']][0] == key: scn_art[x['vid']] = (png, out[key]); continue   # この場面だけ絵がちがう人(2026-12-24)。登録した絵がその場面に出ることを A6b で見る
                if png: seen[key]['png'].add(png)
                else: seen[key]['code'] = True
        ctx.close()
    bad_a = []
    for key in out:
        if key in ('lulu', 'eikai_teacher', 'sage'): continue
        s = seen.get(key)
        if s is None: bad_a.append((key, '場面が見つからない')); continue
        if key.startswith('fr_n_'):
            host = key[5:]; f = [x for x in F.FRIENDS if x['tr'] and x['host'] == host][0]
            if SG.SPEAKER_ART.get(key) != f['tr']['png']: bad_a.append((key, '困りごとの相手の絵が登録と違う', f['tr']['png'], SG.SPEAKER_ART.get(key)))
            continue
        if s['png']:
            if len(s['png']) != 1 or SG.SPEAKER_ART.get(key) not in s['png']: bad_a.append((key, '実際の絵 %s / 登録 %s' % (sorted(s['png']), SG.SPEAKER_ART.get(key))))
        elif key not in SG.SPEAKER_CODE: bad_a.append((key, 'コード描画なのに登録が無い'))
    chk('A6 登録した絵(%d話者)が、実際に画面に出る絵(npcS)と一致する' % len(out), not bad_a, bad_a[:6])
    chk('A6b この場面だけの絵(SCENE_ART %d場面)が、その場面に出る・絵の性別と声の性別が同じ' % len(SG.SCENE_ART), all(v in scn_art and scn_art[v][0] == png and SG.SPRITE_GENDER[png][0] == vg.get(scn_art[v][1]) == SG.gender_of(k)[0] for v, (k, png) in SG.SCENE_ART.items()), scn_art)
    pngs_used = set(p for s in seen.values() for p in s['png'])
    chk('A7 話者が使う絵(%d種)は全部、絵ごとの性別表にある' % len(pngs_used), not [p for p in pngs_used if p not in SG.SPRITE_GENDER], [p for p in pngs_used if p not in SG.SPRITE_GENDER])

    # ======================= B. プロ役 =======================
    pro = [r for r in voiced if r['pro']]
    loc = [r for r in voiced if (not r['pro']) and r['role'] not in ('', 'FRIEND') and r['key'] not in ('lulu', 'eikai_teacher', 'sage')]
    chk('B1 プロ役(%d人)は標準ロケール(en-US/GB/AU/CA)の声' % len(pro), all(r['voice'][:5] in V.STD_LOCALES for r in pro), [(r['key'], r['voice']) for r in pro if r['voice'][:5] not in V.STD_LOCALES][:5])
    chk('B2 プロ役は通常の速さ(rate 1.0)・地元の人の役(%d人)には rate の指定が無い(ゆっくり .95 のまま)' % len(loc),
        all(payload['rate'].get(r['key']) == 1.0 for r in pro) and not [r['key'] for r in loc if r['key'] in payload['rate'] and r['key'] != 'rvn:r_santa'])   # 2026-12-15 キング指摘: サンタだけは専用の速さ(.78。おじさんの声でゆっくりまったり。voice_data.SANTA)
    crew = [r for r in voiced if r['role'] == 'CREW']
    chk('B3 CA(客室乗務員 %d人)は全員、標準の声・通常の速さ(ナイロビ発の便でも、現地ロケールの声にならない)' % len(crew), len(crew) >= 4 and all(r['voice'][:5] in V.STD_LOCALES and payload['rate'][r['key']] == 1.0 for r in crew), [(r['key'], r['voice']) for r in crew])
    imm = [r for r in voiced if r['role'] in ('IMMIG', 'QUAR', 'SECURITY')]
    chk('B4 入国審査・検疫・保安検査(%d人)は標準の声' % len(imm), all(r['voice'][:5] in V.STD_LOCALES for r in imm))
    chk('B5 地元の人の役は、その国のロケールの声を優先して使う(旅行者・店員など。国の表の声の割合)',
        sum(1 for r in loc if r['country'] and r['voice'] in [x['voice'] for x in table.get(r['country'], [])]) >= len(loc) * .5,
        '%d/%d' % (sum(1 for r in loc if r['country'] and r['voice'] in [x['voice'] for x in table.get(r['country'], [])]), len(loc)))
    # ページ側: rate の置きかえ
    ctx = newctx(br); q = newpage(ctx, ERR); q.goto(base + '/tour/index.html?check=1'); settle(q, 1500)
    q.evaluate("()=>{__T.PREF.voice=100;__T.PREF.silent=0}")
    pk, lk = 'nbo:qr_crew', [r['key'] for r in loc if r['country'] == 'nbo'][0]
    info = q.evaluate("(a)=>({p:__T.AZV.voiceOf(a[0]),l:__T.AZV.voiceOf(a[1])})", [pk, lk])
    chk('B6 ページ: プロ役の話者には r=1・地元の人の役には r が無い', info['p'] and info['p']['r'] == 1 and info['l'] and not info['l']['r'], info)
    chk('B7 ページ: NPC標準の .95 はプロ役だけ 1.0 になる。わざとゆっくり(.8)はそのまま', q.evaluate("(a)=>[__T.AZV.rate(__T.AZV.voiceOf(a[0]),.95),__T.AZV.rate(__T.AZV.voiceOf(a[0]),.8),__T.AZV.rate(__T.AZV.voiceOf(a[1]),.95)]", [pk, lk]) == [1, .8, .95])
    for k in (pk, lk):
        q.evaluate("(k)=>new Promise(function(res){__T.say('Please take your time.',.95,1,function(){setTimeout(res,80)},k)})", k)
    ss = q.evaluate("()=>window.__ssml.slice(-2)")
    chk('B8 実際の合成の文(SSML): プロ役は rate 指定なし(通常)・地元の人の役は rate=-5%', len(ss) == 2 and 'rate=' not in ss[0] and 'rate="-5%"' in ss[1], [re.sub(r'<speak[^>]*>', '', s)[:90] for s in ss])
    ctx.close()

    # ======================= C. 声の重なり =======================
    chain, isolated = order
    scn = {}
    for d in data.D:   # 検査は voice_data とは別に、場面データから自分で作り直す
        c = V.scene_country(d['id']); ks = []
        for s_ in [d.get('sp')] + [p['cx']['sp'] for p in d.get('pairs', []) if isinstance(p, dict) and isinstance(p.get('cx'), dict) and p['cx'].get('sp')]:
            if not s_: continue
            k = s_ if s_ in ('lulu', 'eikai_teacher', 'sage') else ('%s:%s' % (c, s_) if c else s_)
            if k not in ks: ks.append(k)
        scn[d['id']] = ks
    def overlaps(outmap):
        res = []
        seq = [v for v, _ in chain]
        for v, ks in scn.items():   # 同じ場面の中
            for i, a in enumerate(ks):
                for b in ks[i + 1:]:
                    if a in outmap and b in outmap and outmap[a] == outmap[b] and outmap[a] != 'en-US-AnaNeural': res.append((v, a, b, outmap[a]))
        for i in range(len(seq) - 1):   # 前後の場面
            for a in scn.get(seq[i], []):
                for b in scn.get(seq[i + 1], []):
                    if a != b and a in outmap and b in outmap and outmap[a] == outmap[b] and outmap[a] != 'en-US-AnaNeural': res.append((seq[i], a, seq[i + 1], b, outmap[a]))
        return res
    ov = overlaps(out)
    seqv = [v for v, _ in chain]
    chk('C1 登場順の列に、友達の場面・割りこみの場面が入っている(%d場面。単独扱い %d)' % (len(seqv), len(isolated)),
        all(any(v == 'fr_%s_%s' % (f['code'], k) for v in seqv) for f in F.FRIENDS for k in ('meet',)) and any(v.startswith('nbo_ev_') for v in seqv) and any(v.startswith('fr_') and v.endswith('_trouble') for v in seqv) and len(seqv) > 300)
    chk('C2 同じ場面の中・前後の場面で、異なる話者に同じ声が続かない', not ov, ov[:5])
    # 検査のしくみの自己確認: わざと重ねたら見つかる
    a2 = None
    for i in range(len(seqv) - 1):
        A = [k for k in scn.get(seqv[i], []) if k in out and k not in ('lulu',)]; B = [k for k in scn.get(seqv[i + 1], []) if k in out and k not in ('lulu',)]
        if A and B and A[0] != B[0]: a2 = (A[0], B[0]); break
    t = dict(out); t[a2[1]] = t[a2[0]]
    chk('C3 検査のしくみ: わざと重ねた(隣の場面の別話者に同じ声)と、重なりとして見つかる', len(overlaps(t)) >= 1 and not overlaps(out), a2)
    same_scene = [(v, ks) for v, ks in scn.items() if len(set(out.get(k) for k in ks if k in out and k != 'lulu')) < len([k for k in ks if k in out and k != 'lulu'])]
    chk('C4 同じ場面に出る話者(2人以上の場面)は、全員ちがう声', not same_scene, same_scene[:3])
    grp = collections.defaultdict(list)
    for v, g in chain: grp[g].append(v)
    soft = 0
    for g, vs in grp.items():
        ks = set(k for v in vs for k in scn.get(v, []) if k in out and k != 'lulu')
        c_ = collections.Counter(out[k] for k in ks)
        soft += sum(n - 1 for n in c_.values() if n > 1)
    print('    (参考) 同じ区画(到着・街・出発など)で別話者が同じ声になっている組: %d(順番がプレイヤーの自由な場所どうしは、前後の検査の対象外)' % soft)

    # ======================= D. 友達 =======================
    fr = [f for f in F.FRIENDS]
    fv = [out.get('fr_' + f['code']) for f in fr]
    chk('D1 友達13人それぞれに声が割り当てられている', len(fr) == 13 and all(fv), fv)
    chk('D2 友達13人の声は、友達どうしで全部ちがう(1人1声)', len(set(fv)) == 13, collections.Counter(fv).most_common(2))
    ok_loc = []
    for f in fr:
        tc = V.FR_TABLE.get(f['code'], f['code']); locs = set(x['locale'] for x in table[tc])
        v = out['fr_' + f['code']]
        if v[:5] not in locs: ok_loc.append((f['code'], v))
    chk('D3 友達の声は、出身国のロケール(代替を含む)', not ok_loc, ok_loc)
    chk('D4 友達の声の性別が、絵(fr-<code>.png)の性別と一致', all(vg[out['fr_' + f['code']]] == SG.SPRITE_GENDER['fr-' + f['code']][0] for f in fr))
    chk('D5 友達は全場面で、同じ話者キー(fr_<code>)・同じ声(場面の定義)', all(V.spkey(V.scene_country(d['id']), d['sp']) == d['sp'] and d['sp'] in out for d in data.D if d['id'].startswith('fr_') and not d['id'].endswith('_trouble')))
    nfr = [f for f in F.FRIENDS if f['tr']]
    nv = [out.get('fr_n_' + f['host']) for f in nfr]
    chk('D6 困りごとの相手12人に声があり、性別が絵と一致', len(nfr) == 12 and all(nv) and all(vg[out['fr_n_' + f['host']]] == SG.SPRITE_GENDER[f['tr']['png']][0] for f in nfr), nv)
    prof = [r for k, r in R.items() if k.startswith('fr_n_') and r['pro']]
    chk('D7 困りごとの相手のうちプロ役(駅員・検札: %d人)は標準の声・通常の速さ' % len(prof), prof and all(r['voice'][:5] in V.STD_LOCALES and payload['rate'].get(r['key']) == 1.0 for r in prof), [(r['key'], r['who'], r['voice']) for r in prof])
    chk('D8 友達の声を、ほかの話者(友達以外)が使わない…同じ区画で隣り合うときは必ず別(C2)。使い回し自体は少ない', sum(1 for k, v in out.items() if not k.startswith('fr_') and v in fv) < 40, sum(1 for k, v in out.items() if not k.startswith('fr_') and v in fv))
    # ---- D9: ブラウザで全場面・チャットを通して、友達の声が同じ ----
    fail = []
    for f in fr:
        c = f['code']; fk = 'fr_' + c; expv = out[fk]
        # (1) 友達になる場面(A国のページ)
        ctx = newctx(br); ctx.add_init_script("try{localStorage.setItem('kanpe-friends-v1',JSON.stringify({met:{},read:{},rep:{},fu:[]}))}catch(e){}")
        q = newpage(ctx, ERR); q.goto(base + '/' + PAGES[c] + '?fr=quiet&mr=0'); settle(q, 1800)
        q.evaluate("()=>{__T.PREF.voice=100;__T.PREF.silent=0}")
        r = q.evaluate("(k)=>{var ok=__T.evGate('after',k,function(){});return [ok,__T.G.scene&&__T.G.scene.vid]}", f['meet']['key'])
        settle(q, 2600)
        tr_ = [t for t in trace(q, fk)]
        if not (r[0] and tr_ and all(t['v'] == expv for t in tr_)): fail.append((c, 'meet', r, tr_[:2]))
        ctx.close()
        if not f['tr']: continue
        # (2) 次の国: チャットの🔊 → 困りごと(相手 fr_n_) → イベント(友達)
        h = f['host']
        ctx = newctx(br); ctx.add_init_script("try{localStorage.setItem('kanpe-friends-v1',JSON.stringify({met:{%s:1},read:{},rep:{},fu:[]}))}catch(e){}" % c)
        q = newpage(ctx, ERR); q.goto(base + '/' + PAGES[h] + '?fr=quiet&mr=0'); settle(q, 1800)
        q.evaluate("()=>{__T.PREF.voice=100;__T.PREF.silent=0}")
        q.evaluate("()=>{FR.onMap()}")
        q.evaluate("()=>{var p=document.querySelector('.frp');if(!p||p.hidden){FR.btn(1);document.querySelector('.frb').click()}}"); settle(q, 300)
        q.wait_for_function("()=>document.querySelectorAll('.frm.f:not(.t)').length>=3", timeout=15000)
        q.evaluate("()=>{document.querySelector('.frm.f .frsp').click()}"); settle(q, 700)
        tc_ = trace(q, fk)
        if not (tc_ and all(t['v'] == expv for t in tc_)): fail.append((c, 'chat', tc_[:2]))
        q.evaluate("()=>{document.querySelector('.frx').click()}"); settle(q, 300)
        r = q.evaluate("(k)=>{var ok=__T.evGate('enter',k,function(){});return [ok,__T.G.scene&&__T.G.scene.vid]}", f['tr']['keys'][-1]); settle(q, 2600)
        tn = trace(q, 'fr_n_' + h)
        if not (r[0] and tn and all(t['v'] == out['fr_n_' + h] for t in tn) and not [t for t in trace(q, fk) if t['src'] != 'x' and t['t'] and t['sp'] != fk]): fail.append((c, 'trouble', r, tn[:2]))
        q.evaluate("()=>{__T.evFinish(__T.G.scene)}"); settle(q, 300)
        r2 = q.evaluate("(k)=>{var ok=__T.evGate('enter',k,function(){});return [ok,__T.G.scene&&__T.G.scene.vid]}", f['evt']['keys'][0]); settle(q, 2600)
        te = [t for t in trace(q, fk)]
        if not (r2[0] and te and all(t['v'] == expv for t in te)): fail.append((c, 'event', r2, te[-2:]))
        ctx.close()
    chk('D9 友達13人の声が、友達になる場面・スマホチャット・イベントの全登場場面で同一(Azure合成の声名で確認)', not fail, fail[:4])

    # ======================= E. 決まりごと・ページの対応表 =======================
    vals = set(out.values())
    chk('E1 Maisie/Ava が使われない', not any(('Maisie' in v or 'Ava' in v) for v in vals))
    chk('E2 Ana はルルだけ・Thomas は先生だけ・ルル ピッチ -6%', [k for k, v in out.items() if v == 'en-US-AnaNeural'] == ['lulu'] and [k for k, v in out.items() if v == 'en-GB-ThomasNeural'] == ['eikai_teacher'] and payload['pitch'].get('lulu') == '-6%')
    chk('E3 賢者は Alfie(変更なし)', out.get('sage') == 'en-GB-AlfieNeural' and out['sage'] != out['eikai_teacher'])
    chk('E4 声名は実在の標準Neural声の形(HD・MAIは使わない)・全部が割り当て表(正本)にある', all(V.VOICE_RE.match(v) for v in vals) and all(v in open(os.path.join(ROOT, 'docs', 'voice-assignment.md'), encoding='utf-8').read() for v in vals))
    ctx = newctx(br); q = newpage(ctx, ERR); q.goto(base + '/tour/index.html?check=1'); settle(q, 1200)
    emb = q.evaluate("()=>__T.AZV.map")
    chk('E5 ページに差しこまれた対応表(声・rate)が、計算結果と同じ', emb['sp'] == out and emb.get('rate') == payload['rate'], (len(emb['sp']), len(out)))
    ctx.close()
    chk('E6 ページエラーなし', not ERR, ERR[:3])
    br.close()
print()
print('全部OK' if not bad else 'NG あり: %d 件\n  ' % len(bad) + '\n  '.join(bad))
sys.exit(1 if bad else 0)
