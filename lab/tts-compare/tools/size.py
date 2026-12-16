import json, os, subprocess
tot_chars = 91121
rows = []
for e in ['kokoro1','kokoro019','piper_vctk','piper_libritts','supertonic','kitten','pocket']:
    r = json.load(open(f'/tmp/out/{e}/result.json')); sec = sum(x['sec'] for x in r); ch = sum(x['chars'] for x in r); mp3 = opus = 0
    for x in r:
        w = f"/tmp/out/{e}/{x['file']}"; m = w[:-4] + '.mp3'; o = w[:-4] + '.opus'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-ar','24000','-ac','1','-b:a','48k','-c:a','libmp3lame',m], check=True)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-ar','24000','-ac','1','-b:a','24k','-c:a','libopus',o], check=True)
        x['mp3_bytes'] = os.path.getsize(m); mp3 += x['mp3_bytes']; opus += os.path.getsize(o)
    json.dump(r, open(f'/tmp/out/{e}/result.json','w'), ensure_ascii=False, indent=1)
    rtf = sorted(x['rtf'] for x in r)[len(r)//2]; cps = ch / sec; tsec = tot_chars / cps
    rows.append({'engine': e, 'n': len(r), 'chars_per_sec': round(cps,1), 'total_hours': round(tsec/3600,2), 'mp3_Bps': round(mp3/sec), 'opus_Bps': round(opus/sec),
                 'total_mp3_MB': round(tsec*mp3/sec/1e6), 'total_opus_MB': round(tsec*opus/sec/1e6), 'rtf_median': rtf})
json.dump(rows, open('/home/claude/work/size_rows.json','w'), ensure_ascii=False, indent=1)
for r in rows: print(r)
