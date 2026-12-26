# -*- coding: utf-8 -*-
"""固定の台詞の音声を、事前に作る(タスク127)。使い方:
  python3 tour-src/voice_pregen.py --dry-run     # 作る数・文字数・無料枠に対する割合だけ出す(通信しない)
  SPEECH_KEY=... SPEECH_REGION=eastus python3 tour-src/voice_pregen.py   # 実際に作る(キーは環境変数だけ。リポジトリ・ページには置かない)
作ったファイルは tour/assets/voice/<キー>.mp3 と tour/assets/voice/manifest.json({キー: ファイル名})。キーは azvoice.js と同じ式:
  sha256("声|ピッチ|rate(小数2桁)|文")の先頭20文字。NPCの台詞(場面の話者の声)・ルルの決まり文句(Ana, -6%)が対象。キングの台詞は作らない。
中継(relay/worker.js)の変更は要らない。"""
import os, sys, json, hashlib, re, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data, voice_data
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.join(ROOT, 'tour', 'assets', 'voice')
RATE_NPC = .95      # ゲームの NPC の台詞の rate(build の say 呼び出しと同じ)
FREE_CHARS = 500000  # Azure Speech 無料枠(Neural・月あたり)。目安。最新の値は公式で確認する
def key(vo, pitch, rate, text): return hashlib.sha256(('%s|%s|%.2f|%s' % (vo, pitch, rate, text)).encode('utf-8')).hexdigest()[:20]
def items():
    payload, _ = voice_data.azv_payload(data.D); sp = payload['sp']; rt = payload.get('rate', {}); out = {}
    for d in data.D:
        for p in d.get('pairs', []):
            if isinstance(p, tuple): npc, s = p[0], d.get('sp')
            elif isinstance(p, dict): npc, s = p.get('n') or p.get('npc'), (p.get('cx') or {}).get('sp') or d.get('sp')
            else: continue
            kk = voice_data.spkey(voice_data.scene_country(d['id']), s)
            vo = sp.get(kk)
            if not npc or not vo or not isinstance(npc, str): continue
            k = key(vo, '', rt.get(kk, RATE_NPC), npc); out[k] = (vo, '', npc, rt.get(kk, RATE_NPC))   # タスク135: プロ役は rate 1.0(azvoice.js の A.rate と同じ)
    # 2026-12-26: 放送の声(館内放送・機長)。paSay が pa_ann / pa_cap の声と速さで読む(放送の音は再生のときに付けるので、ファイルはふつうの声のまま)
    def _pa(who, t):
        x = payload['pa'].get({'Announcement': 'ann', 'Captain': 'cap'}.get(who))
        if x and t: out[key(x['v'], '', x['r'], t)] = (x['v'], '', t, x['r'])
    for d in data.D:
        if d.get('fx') != 'pa': continue
        for p in d.get('pairs', []):
            if not isinstance(p, dict): continue
            _pa(d.get('who'), p.get('n'))
            for o in p.get('opts', []):
                r = o.get('rep') if isinstance(o, dict) else None
                if r and len(r) > 2: _pa(r[2], r[0])   # あとの一言(rep)
    # タスク196: 滞在日・到着日の出発を断る場面のスタッフの台詞(stayref_data.py)。trip.js の srSay が sayAs(話者キー, 文, 1, pitch) で読む=NPCの標準の速さ(rate は話者の決まり)
    import stayref_data
    for code, c in stayref_data.payload()['c'].items():
        vo = sp.get(c['sp'])
        if not vo: continue
        for kd in ('arr', 'tom', 'later', 'again'):
            k = key(vo, '', rt.get(c['sp'], RATE_NPC), c[kd]); out[k] = (vo, '', c[kd], rt.get(c['sp'], RATE_NPC))
    return out
def ssml(vo, pitch, rate, text):
    rp = int(round((rate - 1) * 100)); pr = (' rate="%+d%%"' % rp if rp else '') + (' pitch="%s"' % pitch if pitch else '')
    t = text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    return '<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="%s"><voice name="%s">%s</voice></speak>' % (vo[:5], vo, ('<prosody%s>%s</prosody>' % (pr, t)) if pr else t)
def main():
    its = items(); chars = sum(len(v[2]) for v in its.values())
    print('固定のNPC台詞: %d 本・%d 文字(無料枠の目安 %d 文字/月の %.1f%%)' % (len(its), chars, FREE_CHARS, 100. * chars / FREE_CHARS))
    if '--dry-run' in sys.argv: return
    k, r = os.environ.get('SPEECH_KEY'), os.environ.get('SPEECH_REGION', 'eastus')
    if not k: raise SystemExit('SPEECH_KEY がありません(環境変数で渡す。ファイルには書かない)')
    os.makedirs(OUT, exist_ok=True); mf = os.path.join(OUT, 'manifest.json')
    man = json.load(open(mf)) if os.path.exists(mf) else {}
    for h, (vo, pitch, text, rate) in its.items():
        if h in man and os.path.exists(os.path.join(OUT, man[h])): continue
        rq = urllib.request.Request('https://%s.tts.speech.microsoft.com/cognitiveservices/v1' % r, data=ssml(vo, pitch, rate, text).encode('utf-8'),
            headers={'Ocp-Apim-Subscription-Key': k, 'Content-Type': 'application/ssml+xml', 'X-Microsoft-OutputFormat': 'audio-24khz-48kbitrate-mono-mp3', 'User-Agent': 'kanpe-pregen'})
        open(os.path.join(OUT, h + '.mp3'), 'wb').write(urllib.request.urlopen(rq, timeout=30).read()); man[h] = h + '.mp3'
    json.dump(man, open(mf, 'w'), ensure_ascii=False, indent=0); print('manifest:', len(man))
if __name__ == '__main__': main()
