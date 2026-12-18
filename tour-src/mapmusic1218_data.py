# -*- coding: utf-8 -*-
"""タスク1218: 国ごとのオリジナル曲(録音した音のファイル)を本編のマップで鳴らす。
  キングの依頼 2026-12-18: 「キングがOKした曲だけ設置し、直しと言われた都市は作り直して再度チェックリストで確認」
  - 曲は lab/mapmusic-check で聞いてもらったものと同じファイル(tour/assets/mapmusic/<key>.mp3)。
  - INSTALLED に入っている都市だけ、タスク231のコードで鳴らす音(mm231K)の代わりに、この曲(mm1218K)を鳴らす。
    入っていない都市は今までどおり mm231K のまま(キングが「直し」とした都市は作り直してから入れる)。
  - 曲は都市の地図を開いたときに初めて読みこむ(最初のページの読みこみは重くならない)。同じ曲は1回だけ読みこむ。
  - 音量は今のマップ音楽(タスク231のコードの音)にそろえる: ファイルは約 -20.4 LUFS、今の音は約 -39.8 LUFS 相当(15都市のまんなか)。
    lv = 10^((-39.8 - そのファイルの LUFS)/20) / 0.85(master の .85 で割る)。夜は今までどおり 0.7 倍。
  - マイクの前のフェード(Snd.duck)は master にかかるので、この曲にもそのまま効く。"""
import json, os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CHECK = os.path.join(ROOT, 'lab', 'mapmusic-check')
DEST = os.path.join(ROOT, 'tour', 'assets', 'mapmusic')
TARGET_LUFS = -39.8            # 今のマップ音楽(タスク231)の大きさ。15都市を40秒ずつ鳴らして測ったまんなか(モノラル -42.8 → 左右 -39.8)
MASTER = .85                   # Snd の master の大きさ(設定の音量 70 のとき)
# キングがチェックリストでOKした曲(2026-12-18 11:22 UTC の判定)。キー: チェックリストの曲のキー
INSTALLED = ['hnd', 'nbo', 'doh', 'rvn', 'ath', 'rom', 'zur', 'fra', 'lon', 'lis', 'nyc', 'hnl', 'syd', 'sin', 'bkk']   # 2026-12-18 1回目OK8・2回目OK7
CITY2TRACK = {'hon': 'hnl'}     # タスク231の都市キー → チェックリストの曲のキー(ちがうものだけ)


def track_of(city):
    return CITY2TRACK.get(city, city)


def tracks():
    with open(os.path.join(DEST, 'tracks.json'), encoding='utf-8') as f:
        return dict((t['key'], t) for t in json.load(f)['tracks'])


def level(t):
    return round(10 ** ((TARGET_LUFS - t['lufs']) / 20.0) / MASTER, 4)


def install():
    """チェックリストのファイルから、OKの曲だけ tour/assets/mapmusic/ に写す(ビルドのたびに同じ中身になる)"""
    with open(os.path.join(CHECK, 'tracks.json'), encoding='utf-8') as f:
        src = json.load(f)
    by = dict((t['key'], t) for t in src['tracks'])
    os.makedirs(DEST, exist_ok=True)
    out = []
    for key in INSTALLED:
        t = by[key]
        shutil.copyfile(os.path.join(CHECK, t['file']), os.path.join(DEST, key + '.mp3'))
        out.append(dict(key=key, name=t['name'], file=key + '.mp3', a=t['a'], b=t['b'], loop_s=t['loop_s'],
                        bytes=t['bytes'], lufs=t['lufs'], level=level(t)))
    keep = set(k + '.mp3' for k in INSTALLED) | {'tracks.json'}
    for fn in os.listdir(DEST):
        if fn not in keep:
            os.remove(os.path.join(DEST, fn))
    with open(os.path.join(DEST, 'tracks.json'), 'w', encoding='utf-8') as f:
        json.dump({'task': 1218, 'target_lufs': TARGET_LUFS, 'master': MASTER, 'tracks': out}, f, ensure_ascii=False, indent=1)
        f.write('\n')


JS = r"""
 /* タスク1218: キングがOKした都市は、国ごとのオリジナル曲(録音した音のファイル)を地図で鳴らす。
    地図を開いたときに初めて読みこむ(最初の読みこみを重くしない)。同じ曲は1回だけ読みこむ。読めなかったら音なし */
 var MM1218B={},MM1218W={};
 function mm1218Base(){try{if(typeof ARTBASE==='string'&&ARTBASE)return ARTBASE.replace(/art\/$/,'mapmusic/')}catch(e){}return 'assets/mapmusic/'}
 function mm1218Load(f,cb){
  if(MM1218B[f]){cb(MM1218B[f]);return}
  if(MM1218W[f]){MM1218W[f].push(cb);return}
  MM1218W[f]=[cb];
  function done(b){var w=MM1218W[f]||[];delete MM1218W[f];if(b)MM1218B[f]=b;w.forEach(function(c){try{c(b)}catch(e){}})}
  try{fetch(mm1218Base()+f).then(function(r){if(!r.ok)throw 0;return r.arrayBuffer()}).then(function(ab){
   var p=AC.decodeAudioData(ab,done,function(){done(null)});if(p&&p.catch)p.catch(function(){done(null)})}).catch(function(){done(null)})}catch(e){done(null)}}
 function mm1218K(city,f,a,b,lv){return {city:city,mm1218:1,bpm:function(){return 120},st:function(){},
  amb:function(){var my=kg;if(!my||!AC)return;mm1218Load(f,function(buf){
   if(!buf||kg!==my||!AC)return;
   var s=AC.createBufferSource(),g=AC.createGain(),t=AC.currentTime,v=lv*(ngt?.7:1);
   s.buffer=buf;s.loop=true;s.loopStart=a;s.loopEnd=Math.min(b,buf.duration);
   g.gain.setValueAtTime(.0001,t);g.gain.linearRampToValueAtTime(v,t+1.2);s.connect(g);g.connect(master);s.start(t,a);
   nodes.push({stop:function(){try{var u=AC.currentTime;g.gain.cancelScheduledValues(u);g.gain.setValueAtTime(Math.max(.0001,g.gain.value),u);g.gain.linearRampToValueAtTime(.0001,u+.3);s.stop(u+.4)}catch(e){}}})})}}}
"""


def js():
    return JS


def k(snd_key, city):
    """INSTALLED の都市なら K.<snd_key> をこの曲に。ほかは None(呼ぶ側がタスク231のまま作る)"""
    key = track_of(city)
    if key not in INSTALLED:
        return None
    t = tracks()[key]
    return "K.%s=mm1218K('%s','%s',%s,%s,%s);" % (snd_key, city, t['file'], t['a'], t['b'], t['level'])


def wrap(k231):
    def k_(snd_key, city):
        return k(snd_key, city) or k231(snd_key, city)
    return k_
