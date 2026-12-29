# -*- coding: utf-8 -*-
"""写しの中の「シドニーの席」(もう新しい町の名前に替わっている)の中身を、町の台本・設定に入れ替える。本編のファイルには触らない。"""
import json, os, re, shutil, subprocess
import nckit

HERE = os.path.dirname(os.path.abspath(__file__))


# 地図の音楽のメロディの楽器(本編の楽器と同じ書き方。音はコードで作る)
LEADS = {
 'nylon': "function(f,t,d,v){var r=Math.max(.9,d*1.5);mmo(f,t,r,{type:'triangle',v:v*1.05,lp:1900,lp2:600});mmo(f*2,t,r*.5,{v:v*.2});mmo(f*.5,t+d*.5,.5,{type:'triangle',v:v*.35,lp:700});noise(t,.018,v*.45,1700,'bandpass',1.4)}",
 'quena': "function(f,t,d,v){mmo(f,t,d*.96,{v:v*.7,att:.06,sus:1,vib:.01,vibHz:5,vibAt:.2,from:.98});mmo(f*2,t,d*.96,{v:v*.16,att:.06,sus:1});noise(t,Math.max(.12,d*.7),v*.16,f*1.5,'bandpass',3)}",
 'charango': "function(f,t,d,v){var i;for(i=0;i<3;i++){mmo(f*2,t+i*.03,.42,{type:'triangle',v:v*(.6-.12*i),det:1+.003*i});}mmo(f,t,.5,{type:'triangle',v:v*.45});noise(t,.014,v*.5,4600,'highpass')}",
 'tres': "function(f,t,d,v){var r=Math.max(.35,d*.7);mmo(f,t,r,{type:'sawtooth',v:v*.4,lp:3000,lp2:900,det:.998});mmo(f*2,t,r,{type:'triangle',v:v*.35,det:1.002});noise(t,.012,v*.5,3800,'bandpass',2)}",
 'banjo': "function(f,t,d,v){mmo(f,t,.34,{type:'sawtooth',v:v*.45,bp:1900,q:1.4});mmo(f*2,t,.18,{type:'square',v:v*.14,lp:4200});mmo(f*1.5,t+d*.5,.22,{type:'sawtooth',v:v*.2,bp:2100,q:1.6});noise(t,.01,v*.7,5200,'highpass')}",
}


def J(x): return json.dumps(x, ensure_ascii=False)


class Patch:
    def __init__(self, dst, code):
        self.dst, self.code = dst, code
        self.src = os.path.join(dst, 'tour-src')
        self.C = nckit.City(code)
        self.c = self.C.c

    # ---- 道具 ----
    def rd(self, f): return open(os.path.join(self.src, f), encoding='utf-8').read()

    def wr(self, f, s):
        p = os.path.join(self.src, f)
        if os.path.islink(p): os.remove(p)
        open(p, 'w', encoding='utf-8').write(s)

    def rep(self, f, a, b, n=1):
        s = self.rd(f)
        if s.count(a) != n: raise SystemExit('city_patch: %s に %d 個のはずが %d 個: %s' % (f, n, s.count(a), a[:90]))
        self.wr(f, s.replace(a, b))

    def sub(self, f, pat, b, n=1, flags=re.M | re.S):
        s = self.rd(f); fn = b if callable(b) else (lambda m: b)
        t, k = re.subn(pat, fn, s, flags=flags)
        if (n is not None and k != n) or k == 0: raise SystemExit('city_patch: %s で %s が %d 個(ほしい数 %s)' % (f, pat[:80], k, n))
        self.wr(f, t)

    def app(self, f, code): self.wr(f, self.rd(f) + '\n' + code + '\n')

    def droplines(self, f, pat, ins=''):
        """pat に当たる行を消し、最初の場所に ins を入れる"""
        out, done, k = [], False, 0
        for ln in self.rd(f).split('\n'):
            if re.search(pat, ln):
                k += 1
                if not done and ins: out.append(ins)
                done = True; continue
            out.append(ln)
        if not k: raise SystemExit('city_patch: %s に %s の行がない' % (f, pat))
        self.wr(f, '\n'.join(out)); return k

    # ---- 1. 名前の入れ替えの前(もとからある通過だけの空港の鍵をよける) ----
    @staticmethod
    def before(dst, new):
        x = 'Z' + new['iata'][:2]
        for f in ('tour-src/trip.js', 'tour-src/pocketmap.js', 'world/index.html'):
            p = os.path.join(dst, f)
            if not os.path.exists(p): continue
            s = open(p, encoding='utf-8').read()
            s = re.sub(r"(?<![A-Za-z0-9_])%s(?![A-Za-z0-9_])" % new['iata'], x, s)
            open(p, 'w', encoding='utf-8').write(s)
        # 判定から外す名前の表: 同じ名前が2回にならないように
        p = os.path.join(dst, 'tour-src/names1228_data.py')
        s = open(p, encoding='utf-8').read().replace(' / %s / ' % new['en'], ' / ', 1).replace('/ %s / ' % new['en'], '/ ', 1)
        open(p, 'w', encoding='utf-8').write(s)
        p = os.path.join(dst, 'tour-src/weather.js')
        s = open(p, encoding='utf-8').read()
        s = re.sub(r"\n  %s:\{lat:[^\n]*" % new['page'], '', s)
        open(p, 'w', encoding='utf-8').write(s)

    # ---- 1b. 先生とのフリートーク(試作2)の部品を写しに当てる(本編に入ったら何もしない) ----
    @staticmethod
    def freetalk(dst):
        if os.path.exists(os.path.join(dst, 'tour-src/talk1228.js')): return
        for f in ('tour-src/art.js', 'tour-src/build.py', 'tour-src/cafe242.js', 'tour-src/cards.js', 'tour-src/freetalk.js', 'tour-src/voice.js'):
            p = os.path.join(dst, f)
            if os.path.islink(p): r = os.path.realpath(p); os.remove(p); shutil.copyfile(r, p)
        r = subprocess.run(['git', 'apply', os.path.join(HERE, 'freetalk2.patch')], cwd=dst, capture_output=True, text=True)
        if r.returncode: raise SystemExit('freetalk2.patch: ' + r.stderr[:600])

    def run(self):
        for f in ('nckit.py', 'nc_run.py', 'nc_%s.py' % self.code, 'nc_%s.txt' % self.code): shutil.copyfile(os.path.join(HERE, f), os.path.join(self.src, f))
        open(os.path.join(self.src, 'NC_CODE'), 'w').write(self.code)
        for f in (self.scenes, self.build, self.art, self.speakers, self.voices, self.tables, self.friends, self.teachers, self.cafe, self.stalk, self.meet, self.trip, self.sound, self.assets, self.neighbors, self.talkq, self.vopt): f()

    # ---- 2. 台本 ----
    def scenes(self):
        c = self.code
        self.wr(c + '_data.py', 'from nc_run import T, O, add_base as add\nE = ""\n')
        self.wr(c + '_vol_data.py', 'from nc_run import TODONLY, add_vol as add\n')
        self.wr('apt_%s.py' % c, 'from nc_run import PLACES_APT as PLACES, CARDS, apt_scenes as scenes\n')
        self.wr('rv1223_%s.py' % c, 'from nc_run import REVISITS\n')
        self.sub('event_data.py', r"    ev\(D, '%s_ev_dateline'.*?kind='short'\)\n" % c, "    import nc_run; nc_run.ev_arrive(D, ev)\n")
        q = self.C.by['x_apt_queue']
        self.sub('apt_data.py', r"    '%sapt2': dict\([^\n]*\n" % c, "    '%sapt2': dict(into=%r, main=%r, ev=%r, en=%r),\n" % (c, q['place'], *self.C.m.GATE_MENU))
        self.droplines('cardlabel_data.py', r'^%s_' % c, '\n'.join(r for r in self._rows() if '_x_apt_' not in r))

    def _rows(self):
        r = []
        for s in self.C.of('base', 'vol', 'apt'):
            for i, t in enumerate(s['turns']):
                if t['ch']: r.append('%s:%d %s | %s' % (self.C.vid(s['id']), i, s['kind'], ' | '.join('%s=%s' % (o['k'], o['label']) for o in t['opts'])))
        return r

    def art_id(self, sid): return 'nc_%s_%s' % (sid, self.code)

    # ---- 3. ページの組み立て(場所・話し手の保険の絵・背景の保険) ----
    def build(self):
        c, C, P = self.code, self.C, self.C.places
        s = self.rd('build.py')
        for pid in nckit.SLOT_IDS:
            if pid == 'apt1': continue
            p = P[pid]; vs = [C.vid(x['id']) for x in C.at(pid)]
            pat = r"place\('%s', '[^']*', '(\w+)', (\d+), (\d+), '[^']*', \[[^\]]*\], \[[^\]]*\](, seq=1)?\)" % pid
            m = re.search(pat, s)
            if not m: raise SystemExit('場所がない ' + pid)
            s = s[:m.start()] + "place('%s', '%s', '%s', %s, %s, '%s', ['%s', '%s'], [%s], seq=1)" % (pid, p['name'], m.group(1), m.group(2), m.group(3), p['ico'], p['tip'][0], p['tip'][1], ', '.join("'%s'" % v for v in vs)) + s[m.end():]
        sps = '\n'.join("SP.%s={pitch:%s,m:[[trav({%s}),P(5,{o:'%s',p:'#2b2b33',h:'%s'})]]};" % (k, round(0.92 + (i * 0.031) % 0.27, 3), "hair:'long'" if q['g'] == 'f' else '', ['#2a5a8a', '#3a5a2a', '#8a3a2a', '#5a2a6a', '#2a2a33'][i % 5], ['#241a14', '#5a3a24', '#3b2a1f'][i % 3]) for i, (k, q) in enumerate(C.people.items()))
        s, n = re.subn(r'SPS = r""".*?\n"""', lambda m: 'SPS = r"""\n' + sps + '\n"""', s, 1, re.S); assert n == 1
        bg = "function sFlat(top,floor,txt){R(top,0,0,VW,98);R(floor,0,98,VW,52);T(txt,160,56,9,'#1a4a8a')}\n" + '\n'.join("BGS.nb_%s=function(){sFlat('%s','%s','')};" % (k, b['wall'], b['floor']) for k, b in C.bgs.items())
        CU = c.upper()
        s, n = re.subn(r'BGS_%s = r""".*?\n"""' % CU, lambda m: 'BGS_%s = r"""\n%s\n"""' % (CU, bg), s, 1, re.S); assert n == 1, 'BGS'
        mt = C.m.MODE_TITLES
        for k, a, b in (('arr', 'に到着', mt['arr']), ('city', 'の街', mt['city']), ('dep', 'から出発', mt['dep']), ('opt', 'の寄り道', mt['opt'])):
            s, n = re.subn(r"(%s:\{p:PLACES_S\w+,b:'[^']*',h:')%s%s<small>[^<]*</small>" % (k, self.c['ja'], a), lambda m: m.group(1) + self.c['ja'] + a + '<small>' + b + '</small>', s); assert n == 1, (k, n)
        s = s.replace("opt:{p:PLACES_SXOPT,b:'🦘'", "opt:{p:PLACES_SXOPT,b:'%s'" % self.c['ico'])
        sid = dict((C.vid(x['id']), self.art_id(x['id'])) for x in C.of('base', 'vol', 'ev'))
        s, n = re.subn(r"_SID = \{'%s_immig1'.*?\n(?=_SVIEW)" % c, lambda m: '_SID = ' + J(sid) + '\n', s, 1, re.S); assert n == 1, 'SID'
        s, n = re.subn(r"_SVIEW = \{'%s_x_flags'[^\n]*" % c, '_SVIEW = {}', s, 1); assert n == 1
        s = s.replace("common(src, 'Australia/%s')" % self.c['en'], "common(src, '%s')" % self.c['tz'])
        self.wr('build.py', s)

    # ---- 4. 絵(かりの背景 + 手持ちの人物の絵) ----
    def art(self):
        C, c, P = self.C, self.code, self.c['page']
        s = self.rd('art.js')
        L, F = [], []
        for x in C.of('base', 'vol', 'ev', 'apt'):
            b = C.bgs[x['bg']]
            who = [x['who']] + [t['sp'] for t in x['turns'] if t['sp'] and t['sp'] != 'lulu' and t['sp'] != x['who']]
            who = list(dict.fromkeys(who))
            npc = ','.join("%s:{n:'%s',x:%d,by:845,sw:130}" % (k, C.people[k]['art'], 1000 if i == 0 else 1230) for i, k in enumerate(who))
            L.append("ART.%s={bg:'%s-nc-%s.png',mode:'wide',dep:{lulu:{n:'hall-lulu-back',x:560,by:905},king:{n:'hall-king-back',x:700,by:905},npcS:{%s}}};" % (self.art_id(x['id']), P, x['bg'], npc))
        for k in C.bgs: F.append(" '%s-nc-%s.png':{f:1,w:'かりの背景(2026-12-29 新しい町の試作)'}," % (P, k))
        # この町(もとはシドニー)の絵の行を消す
        s = re.sub(r"^ART\.(sv\w+|%s\w+|cb%s\w+)=[^\n]*\n" % (c, c), '', s, flags=re.M)
        s = re.sub(r"^ '(%s|%s)-[\w.-]+':\{[^\n]*\n" % (c, P), '', s, flags=re.M)
        s = re.sub(r"^ (%s|sv)\w+:(\{k:|function)[^\n]*\n" % c, '', s, flags=re.M)
        s = re.sub(r"'%s-[\w.-]+':(\[[^\]]*\]|\d+),?" % P, '', s)
        s = re.sub(r"(?<=[{,])%s_\w+:'\w+',?" % c, '', s)
        self.droplines('art/gen_citybg1223.py', r"^S\('cb%s" % c)
        i = s.index('/* 2026-12-19 %s' % self.c['ja']) if '/* 2026-12-19 %s' % self.c['ja'] in s else s.index('ART.')
        i = s.rfind('\n', 0, i) + 1
        s = s[:i] + '\n'.join(L) + '\n' + s[i:]
        m = re.search(r"^ '(sin|singapore|zur)-[\w.-]+\.png':\{f:", s, re.M)
        s = s[:m.start()] + '\n'.join(F) + '\n' + s[m.start():]
        self.wr('art.js', s)

    def speakers(self):
        c, C = self.code, self.C
        self.droplines('speaker_gender.py', r"^    '%s:\w+': '" % c, '\n'.join("    '%s:%s': '%s'," % (c, k, q['art']) for k, q in C.people.items()))
        self.droplines('speaker_gender.py', r"^    '%s:(?!st_)\w+': \(" % c, '\n'.join("    '%s:%s': ('%s', 'v')," % (c, k, q['g']) for k, q in C.people.items()))
        s = self.rd('speaker_gender.py')
        s = re.sub(r"('fr19h92-%s': \()'m'" % c, lambda m: m.group(1) + "'%s'" % C.m.FRIEND['g'], s)
        s = re.sub(r"('fr-%s': \()'m'" % c, lambda m: m.group(1) + "'%s'" % C.m.FRIEND['g'], s)
        s = s.replace('fr19h92-' + c, 'fr19h%d-%s' % (C.m.FRIEND['head'], c))
        self.wr('speaker_gender.py', s)
        self.app('who_en.py', "import nc_run as _nc\nfor _p in _nc.C.people.values():\n    WHO_EN.setdefault(_p['ja'], _p['en']); WHO_EN.setdefault(_p['en'], _p['en'])")

    # ---- 声(国ごとの表) ----
    def voices(self):
        c, m = self.code, self.C.m
        p = '../docs/voice-assignment.md'
        s = self.rd(p)
        rows = '\n'.join('| %s | %s | %s |' % r for r in m.VOICE_ROWS)
        s, n = re.subn(r"^### オーストラリア（%s）[^\n]*\n.*?\n\n" % self.c['ja'], lambda o: o.group(0) + '### %s（%s）— %s\n| 役柄 | 声 | 性別・年齢感 |\n|---|---|---|\n%s\n\n' % (self.c['nat'], self.c['ja'], m.VOICE_INTRO, rows), s, 1, re.M | re.S); assert n == 1
        self.wr(p, s)
        s = self.rd('voice_data.py')
        s = s.replace("('オーストラリア', '%s')" % c, "('オーストラリア', 'zau'), ('%s（%s）', '%s')" % (self.c['nat'], self.c['ja'], c))
        s = re.sub(r"'%s:\w+',? ?" % c, '', s)
        s, n = re.subn(r"'%s': \('en-AU', 'en-GB', 'en-US', 'en-CA'\)" % c, "'%s': %r" % (c, m.VOICE_STD), s); assert n == 1
        s, n = re.subn(r"'%s': \('en-AU', 'en-NZ', 'en-GB'\)" % c, "'%s': %r" % (c, m.VOICE_LOCAL), s); assert n == 1
        self.wr('voice_data.py', s)

    # ---- 5. 場面につく小さな表 ----
    def tables(self):
        c, C = self.code, self.C
        self.droplines('fin1222_data.py', r"^    '%s_\w+':" % c)
        self.sub('fin1222_data.py', r"^    '%s': \{'thanks'[^\n]*\n" % c, "    '%s': %r,\n" % (c, C.m.LOCAL_FIN))
        self.sub('fin1222_data.py', r"^EXPLICIT\.update\(CHAR1223\)", "EXPLICIT.update(CHAR1223)\nimport nc_run as _nc\nEXPLICIT.update(_nc.fins())")
        self.droplines('break184_data.py', r"^    C\('%s_" % c, ',\n'.join("    C(%r, %r, nk=%r, note='')" % (C.vid(a), k, nk) for a, k, nk in C.m.BREAK) + ',')
        self.droplines('rule1226.py', r"^ '%s_" % c, '\n'.join(' %r: %r,' % (C.vid(s['id']), s['rule']) for s in C.sc if s['rule']))
        s = self.rd('grow1224_late.py')
        k0 = s.count("dict(sid='%s_" % c)
        s = re.sub(r"^    dict\(sid='(%s_|fr_hon_|fr_%s_).*?^    (\]\)|\s*\}\)),?\n" % (c, c), '', s, flags=re.M | re.S)
        s = re.sub(r"^    dict\(sid='%s_[^\n]*\n" % c, '', s, flags=re.M)
        self.wr('grow1224_late.py', s + '\nimport nc_run as _nc\nFEEL += _nc.feel()\nCLUMSY += _nc.clumsy()\n')
        s = self.rd('names1228_data.py')
        for g, t in C.m.NAMES.items():
            have = set(x.strip().lower() for x in re.findall(r'"([^"]*)"', s) for x in x.split(' / '))
            add = [x.strip() for x in t.split('/') if x.strip() and x.strip().lower() not in have]
            if not add: continue
            m = re.search(r"\('%s', '[^']*',\n  \"" % g, s)
            s = s[:m.end()] + ' / '.join(add) + ' / ' + s[m.end():]
        self.wr('names1228_data.py', s)
        self.app('conv_data.py', 'import nc_run as _nc\nDREAM_TIP1221[%r] = _tip(*_nc.tab("DREAM_TIP"))' % self.c['iata'])
        self.sub('country_facts.py', r"^ '%s': dict\(facts=\[.*?\n  src=\[[^\n]*\n" % c, " '%s': dict(facts=%r, src=%r),\n" % (c, C.m.FACTS, [('A', '新しい町の試作', u) for u in C.m.FACT_SRC]))
        self.sub('stayref_data.py', r"^    '%s': dict\(pg=[^\n]*\n" % self.c['iata'], "    '%s': dict(pg='%s', sp='%s:%s', img='%s', spid='%s', how='flight'),\n" % (self.c['iata'], self.c['page'], c, C.by['dep_checkin1']['who'], C.people[C.by['dep_checkin1']['who']]['art'], C.by['dep_checkin1']['who']))
        self.sub('stayref_data.py', r"^    '%s': dict\(t24=.*?\),\n" % self.c['iata'], "    '%s': dict(**%r),\n" % (self.c['iata'], C.m.STAYREF))
        self.droplines('chk149_data.js', r'^\{"v":"%s_' % c)

    # ---- 6. 友達と手紙 ----
    def friends(self):
        self.sub('fr_data.py', r"^BY = dict\(\(f\['code'\], f\) for f in FRIENDS\)", "BY = dict((f['code'], f) for f in FRIENDS)")
        s = self.rd('fr_data.py')
        i = s.index('# ---- ビルド用: 画面に渡すデータ')
        s = s[:i] + 'import nc_run as _nc\n_nc.fr_over(globals())\n_add0 = add\ndef add(D):\n    _add0(D)\n    _nc.fr_fix(D)\n\n' + s[i:]
        # 絵の横幅は add の前に読むので、ファイル名は後で作る絵と同じにする
        self.wr('fr_data.py', s)
        self.app('letter_data.py', 'import nc_run as _nc\n_nc.letters(globals())')
        self.sub('letter_data.py', r"'%s': \('shotel', '%s_hotel1', '\w+'\)" % (self.code, self.code), "'%s': ('shotel', '%s_hotel1', '%s')" % (self.code, self.code, self.C.by['hotel1']['who']))

    def teachers(self):
        f, m = self.C.m.TEACHERS['f'], self.C.m.TEACHERS['m']
        s = self.rd('teacher_data.py')
        s, n = re.subn(r"^    \(10, 'Natasha'[^\n]*", lambda _: "    (10, %r, %r, 1.0, %r, %r)," % (f['name'], f['voice'], f['trait'], f['from']), s, 1, re.M); assert n == 1
        s, n = re.subn(r"^    \(10, 'William'[^\n]*", lambda _: "    (10, %r, %r, 1.0, %r, %r)," % (m['name'], m['voice'], m['trait'], m['from']), s, 1, re.M); assert n == 1
        for k, t in (('f10', f), ('m10', m)):
            s, n = re.subn(r"^    '%s': \(\"[^\n]*\n[^\n]*\n" % k, lambda _: "    '%s': %r,\n" % (k, tuple(t['line'])), s, 1, re.M); assert n == 1, k
        self.wr('teacher_data.py', s)

    def cafe(self):
        c, m, pg = self.code, self.C.m, self.c['page']
        s = self.rd('cafe242_data.py')
        def one(s, pat, new):
            s, n = re.subn(pat, lambda _: new, s, 1, re.M); assert n == 1, ('cafe', pat); return s
        s = one(s, r"^    '%s': \[\('persimmons'.*?$" % c, "    '%s': %r," % (c, [(w, e, f) for (w, e, f, g, j) in m.WORDS]))
        s = one(s, r"^    '%s': \['telescope'.*?$" % c, "    '%s': %r," % (c, [w for (w, e, f, g, j) in m.WORDS if g in 'CD']))
        s = one(s, r"^    '%s': \{'persimmons'.*?$" % c, "    '%s': %r," % (c, dict((w, g) for (w, e, f, g, j) in m.WORDS)))
        s = one(s, r"^    '%s': \[\('a flat white'.*?$" % c, "    '%s': %r," % (c, m.DRINKS))
        s = one(s, r"^    '%s': \"[^\n]*$" % pg, "    '%s': %r," % (pg, m.MENU_Q))
        s = one(s, r"^    '%s': \[\"No worries[^\n]*$" % pg, "    '%s': %r," % (pg, m.ACK))
        s = one(s, r"^    '%s': \[\"How was the beach[^\n]*\n[^\n]*$" % c, "    '%s': %r," % (c, m.TOPICS))
        self.wr('cafe242_data.py', s)
        self.sub('cafe_say1226.py', r"^ '%s': \[\(.*?\)\],\n" % c, " '%s': %r,\n" % (c, m.CAFE_SAY))
        import wordipa
        have = self.rd('word_ipa_data.py')
        ipa = dict((w, wordipa.ipa(w)) for (w, e, f, g, j) in m.WORDS)
        self.app('word_ipa_data.py', 'WORD_IPA.update(%r)' % ipa)

    def stalk(self):
        c, m = self.code, self.C.m
        s = self.rd('stalk_data.py')
        def one(s, pat, new, fl=re.M):
            s, n = re.subn(pat, lambda _: new, s, 1, fl); assert n == 1, ('stalk', pat); return s
        s = one(s, r"^ '%s': \{\n.*?^      [^\n]*\]\},\n" % c, " '%s': %r,\n" % (c, m.STALK['sets']), re.M | re.S)
        s = one(s, r"'%s': \"Nice chatting. Have a good one!\"" % c, "'%s': %r" % (c, m.STALK['close']))
        s = one(s, r"^ '%s': \[\"Good to meet you[^\n]*$" % c, " '%s': %r," % (c, m.STALK['bye']))
        s = one(s, r"^ '%s': \(\"Hey, mate\. Grab a seat[^\n]*$" % c, " '%s': %r," % (c, m.STALK['first_ft']))
        self.wr('stalk_data.py', s)
        self.app('stalk_join1226.py', "import nc_run as _nc\n_t0 = topics\ndef topics(code, n, rows):\n    if code == _nc.CODE: return [(a, y) for (a, y) in _nc.tab('STALK')['talk'][n]]\n    return _t0(code, n, rows)")
        self.sub('stalk_trouble.py', r"^ '%s': \[\n.*?^ \],\n" % c, " '%s': [dict(d) for d in __import__('nc_run').tab('TROUBLE')],\n" % c)

    def meet(self):
        c, m = self.code, self.C.m
        self.app('enc1223_data.py', "import nc_run as _nc\nREUNION[_nc.CODE] = dict(_nc.F['reunion'])\nif _nc.V.get('reunion'): REUNION['hon'] = dict(_nc.V['reunion'])\nCITY_ASK[%r] = _nc.tab('CITY_ASK')" % self.c['iata'])
        z = dict((self.c['page'] + '-nc-' + k, b) for k, b in self.C.bgs.items())
        t = 'ZONE.update(%r)\n' % dict((k, (b['zone'], b.get('tags', ''))) for k, b in z.items())
        self.nc_zone = t
        s = self.rd('enc1224_data.py')
        def add(s, nm, items):
            i = s.index(nm + ' = ['); j = i + len(nm + ' = ['); return s[:j] + ''.join("'%s.png', " % x for x in items) + s[j:]
        s = re.sub(r" ?'(%s|%s)-[\w.-]+\.png'," % (c, self.c['page']), '', s)
        s = add(s, 'PLACE_OUT', [k for k, b in z.items() if b['out'] and not b.get('tr')])
        s = add(s, 'PLACE_IN', [k for k, b in z.items() if not b['out'] and not b.get('tr')])
        s = add(s, 'PLACE_TR', [k for k, b in z.items() if b.get('tr')])
        s = add(s, 'NIGHT', [k for k, b in z.items() if b.get('night')])
        self.wr('enc1224_data.py', s)
        s = self.rd('enc1227_data.py')
        s = re.sub(r"(?<=[ \"])(%s|%s)-[\w.-]+(:\w+)?" % (c, self.c['page']), '', s)
        for zone in sorted(set(b['zone'] for b in z.values())):
            m2 = re.search(r"'%s': \"\"\"" % zone, s)
            if not m2: raise SystemExit('enc1227 に区分がない: ' + zone)
            ins = ' '.join(k + (':' + b['tags'] if b.get('tags') else '') for k, b in z.items() if b['zone'] == zone)
            s = s[:m2.end()] + ins + ' ' + s[m2.end():]
        self.wr('enc1227_data.py', s)

    # ---- 7. 旅の表・天気 ----
    def trip(self):
        i, c, m, cc = self.c['iata'], self.code, self.C.m, self.c
        s = self.rd('trip.js')
        def one(s, pat, new, fl=re.M):
            s, n = re.subn(pat, lambda _: new, s, 1, fl); assert n == 1, ('trip', pat); return s
        s = one(s, r"lon:151\.18,lat:-33\.94", 'lon:%s,lat:%s' % (cc['lon'], cc['lat']))
        t = m.TRIP
        s = one(s, r"\['AKL','%s','Air New Zealand',25\],\['%s','SIN','Singapore Airlines',26\]" % (i, i), "['AKL','%s','%s',25],['%s','SIN','%s',26]" % (i, t['air_in'], i, t['air_out']))
        s = one(s, r"'%s\. We lost a day over the ocean\.'" % cc['en'], J(t['day_in']))
        s = one(s, r"'%s\. Our flight to Singapore is today\.'" % cc['en'], J(t['day_out']))
        g = dict((k, [[self.C.vid(x['id'])] + [] for p in nckit.SLOTS[k] for x in self.C.at(p)[:1]]) for k in ('arr', 'city', 'dep'))
        for k in ('arr', 'city', 'dep'):
            s, n = re.subn(r"%s_%s:\[(\[[^\]]*\],?)+\]" % (c, k), lambda _: '%s_%s:%s' % (c, k, json.dumps(g[k]).replace('"', "'")), s); assert n >= 1, ('GROUPS', k, n)
        s = one(s, r"^  %s:\['#f2c36a','\.{16}'.*?\]," % i, '  %s:%s,' % (i, J(m.STAMP)))
        s = one(s, r"^  %s:\{c:'Singapore'.*?\},\n" % i, '  %s:%s,\n' % (i, J(m.NEXT_LETTER)), re.M | re.S)
        s = one(s, r"^  %s:\{e:'[^\n]*" % i, '  %s:%s,' % (i, J(dict(e=m.PRAISE[0], j=m.PRAISE[1]))))
        s = s.replace("%s:'Australia/%s'" % (i, cc['en']), "%s:'%s'" % (i, cc['tz']))
        s = re.sub(r"%s:\[310,'AUD'\]" % i, "%s:[%d,'%s']" % (i, *cc['hotel']), s)
        s = one(s, r"%s:'%s\. No worries today\.'" % (i, cc['en']), '%s:%s' % (i, J(t['line'])))
        s, n = re.subn(r"%s:\['We lost a day[^\]]*\]" % i, lambda _: '%s:%s' % (i, J(t['night'])), s); assert n == 1, n
        s, n = re.subn(r"%s:\['We crossed the date line[^\]]*\]" % i, lambda _: '%s:%s' % (i, J(t['album'])), s); assert n == 1, n
        s = re.sub(r"25:'We lost a day\. But we found %s!'" % cc['en'], '25:%s' % J(t['night'][0]), s)
        self.wr('trip.js', s)
        self.sub('carl.js', r"^  %s:\{genre:.*?\},\n(?=  [A-Z_0-9]+:\{|\s*\})" % i, '  %s:%s,\n' % (i, J(m.CARL)))
        w = '{lat:%s,lon:%s,T:%s,H:%s}' % (cc['lat'], cc['lon'], J(cc['T']), J(cc['H']))
        self.sub('weather.js', r"^  %s:\{lat:-33\.94[^\n]*\},$" % cc['page'], '  %s:%s,' % (cc['page'], w), flags=re.M)
        s = self.rd('weather.js'); s = s.replace("'Australia/%s':" % cc['en'], "'%s':" % cc['tz']); self.wr('weather.js', s)

    # ---- 8. 音 ----
    def sound(self):
        c, C = self.code, self.C
        s = self.rd('amb236_data.py')
        for p in nckit.SLOT_IDS:
            if p == 'apt1': continue
            s, n = re.subn(r"'%s': '[\w-]+'" % p, "'%s': '%s'" % (p, C.places[p]['amb']), s, 1); assert n == 1, p
        ap = dict(('nb_' + x['bg'], C.places[x['place']]['amb']) for x in C.of('apt'))
        s, n = re.subn(r'^_apt_amb\(\)$', lambda _: 'PLACE.update(dict((k, v) for k, v in %r.items() if k not in PLACE))\n_apt_amb()' % ap, s, 1, re.M); assert n == 1, 'apt_amb'
        s = re.sub(r"^    '%s-(terminal|harbour)': [^\n]*\n" % c, '', s, flags=re.M)
        s = re.sub(r"'%s-harbour',? ?" % c, '', s)
        self.wr('amb236_data.py', s)
        a = os.path.join(self.dst, 'tour/assets/amb')
        for f in os.listdir(a):
            if f.startswith(c + '-'): os.remove(os.path.join(a, f))
        mm = C.m.MUSIC
        s = self.rd('mapmusic231.js')
        assert s.count('/* 低音の楽器 */') == 1 and '};\n/* 低音の楽器 */' in s
        self.wr('mapmusic231.js', s.replace('\n};\n/* 低音の楽器 */', ',\n' + ',\n'.join(' %s:%s' % (k, v) for k, v in LEADS.items()) + '\n};\n/* 低音の楽器 */'))
        self.sub('mapmusic231_data.py', r"dict\(key='%s',[^\n]*" % c, "dict(key='%s', name='%s', lead='%s', bass='%s', perc='%s', why='%s')," % (c, self.c['ja'], mm[0], mm[1], mm[2], mm[3]))
        self.sub('mapmusic1218_data.py', r"^INSTALLED = \[[^\]]*\]", lambda m: m.group(0).replace("'%s', " % c, ''))

    # ---- 9. かりの絵の置き場 ----
    def assets(self):
        import mkbg
        mkbg.run(self)

    # ---- 10. 前の町・次の町の名前(写しの中では、ホノルルの席=2つ前 / オークランドの席=1つ前 / シンガポールの席=次の町) ----
    def neighbors(self):
        N, i = self.C.m.NEIGHBORS, self.c['iata']
        s = self.rd('trip.js')
        def one(s, a, b):
            if s.count(a) != 1: raise SystemExit('neighbors: %d個 %s' % (s.count(a), a[:80]))
            return s.replace(a, b)
        for key, old, q in (('HNL', "n:'ホノルル',en:'Honolulu',lon:-157.92,lat:21.32", N['prev2']), ('AKL', "n:'オークランド',en:'Auckland',lon:174.79,lat:-37.01", N['prev']), ('SIN', "n:'シンガポール',en:'Singapore',lon:103.99,lat:1.36", N['next'])):
            s = one(s, old, 'n:%s,en:%s,lon:%s,lat:%s' % (J(q[0]), J(q[1]), q[2], q[3]))
        s = one(s, "['HNL','AKL','Air New Zealand',24]", "['HNL','AKL',%s,24]" % J(N['air']))
        nx = N['next'][1]; p2 = N['prev2'][1]
        for a, b in (("'Honolulu. A slow morning.'", p2 + '. A slow morning.'), ("[23,'HNL','city',2,'Honolulu. A day by the sea.'", None), ("'Honolulu. Today the date changes.'", p2 + '. Today we fly to %s.' % self.c['en']),
                     ("'Singapore. Bangkok is next.'", nx + '. A new day.'), ("SIN:'Singapore. Hot, clean, and hungry.'", None), ("24:'Tonight, we cross the date line.'", None), ("24:'We crossed the date line, and a day went missing.'", None),
                     ("26:'Chicken rice, the Merlion, and karaoke!'", None), ("26:'We sang karaoke in Singapore.'", None), ("27:'We left Singapore and landed in Bangkok.'", None),
                     ("SIN:['Hello, Singapore! It is so warm.','Singapore was bright all night.']", None), ("SIN:['We flew north to Singapore.','We had a whole day in Singapore.']", None)):
            if b is None:
                b = {"[23": "[23,'HNL','city',2," + J(p2 + '. A quiet day.'), "SIN:'": 'SIN:' + J(nx + '. A new day.'), "24:'T": "24:" + J('Tonight, we fly to %s.' % self.c['en']), "24:'W": "24:" + J('We said goodbye and flew to %s.' % self.c['en']),
                     "26:'C": '26:' + J(self.c['en'] + ' waved us goodbye.'), "26:'W": '26:' + J('We left %s and landed in %s.' % (self.c['en'], nx)), "27:'": '27:' + J('We woke up in %s.' % nx),
                     "SIN:[": None}.get(a[:5] if a[0] in '2S' and a[:5] in ("24:'T", "24:'W", "26:'C", "26:'W", "SIN:'", "SIN:[") else (a[:4] if a.startswith("27:'") else a[:3]))
                if b is None: b = 'SIN:' + J(['Hello, %s! We are here.' % nx, 'A new window, a new sky.'] if 'Hello' in a else ['We flew to %s.' % nx, 'We had a whole day in %s.' % nx])
            else: b = J(b)
            s = one(s, a, b)
        s, n = re.subn(r"25:\"We lost a day over the ocean, and [^\"]*\"", lambda _: '25:' + J(self.C.m.TRIP['album'][0]), s); assert n == 1, n
        s, n = re.subn(r"^  HNL:\{c:'%s'.*?\},\n" % self.c['en'], lambda _: '  HNL:%s,\n' % J(self.C.m.THIS_LETTER), s, 1, re.M | re.S); assert n == 1, 'HNL letter'
        self.wr('trip.js', s)

    # ---- 11. 先生とのフリートークの質問 ----
    def talkq(self):
        m = self.C.m; s = self.rd('talkq1228_data.py')
        for k, q in (('f10', 'f'), ('m10', 'm')):
            s, n = re.subn(r"^@%s\|.*?(?=^@|^\x27\x27\x27)" % k, lambda _: '@%s|%s\n' % (k, m.TALKQ[q].strip()), s, 1, re.M | re.S); assert n == 1, k
            s, n = re.subn(r"\b%s='\w+'" % k, "%s='%s'" % (k, m.TALK_NOD[q]), s, 1); assert n == 1, ('nod', k)
        s = s.replace("KEEP = sorted(set('''", "KEEP = sorted(set('''" + m.TALK_KEEP + ' ', 1)
        s = s.replace("PAST = dict(p.split(':') for p in '''", "PAST = dict(p.split(':') for p in '''" + m.TALK_PAST + ' ', 1)
        self.wr('talkq1228_data.py', s)

    # ---- 12. 選択肢は声で選ぶ(話せないモードだけ指) ----
    def vopt(self):
        shutil.copyfile(os.path.join(HERE, 'vopt.js'), os.path.join(self.src, 'vopt.js'))
        s = self.rd('build.py'); k = "EVJS += _rd('freetalk.js')"
        assert s.count(k) == 1
        i = s.index('\n', s.index(k)) + 1
        self.wr('build.py', s[:i] + "EVJS += _rd('vopt.js')   # 2026-12-29 新しい町の試作: 選択肢は声で選ぶ\n" + s[i:])
