#!/usr/bin/env python3
"""storyboard.json -> MP4. Usage: render.py sb.json out.mp4 [--voice v.mp3] [--fps 30] [--sfx-library DIR]"""
import json,sys,subprocess,argparse,base64,os,tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
ap=argparse.ArgumentParser(); ap.add_argument('sb'); ap.add_argument('out'); ap.add_argument('--voice'); ap.add_argument('--fps',type=int,default=30); ap.add_argument('--sfx-library'); a=ap.parse_args()
root=Path(__file__).resolve().parent.parent; sb=json.load(open(a.sb)); tmp=tempfile.mkdtemp()
total=sum(s['dur'] for s in sb['scenes'])
if a.voice:
    vd=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',a.voice]))
    if vd>total: sb['scenes'][-1]['dur']+=vd-total+.3; total=vd+.3
    json.dump(sb,open(f'{tmp}/sb.json','w')); a.sb=f'{tmp}/sb.json'
cmd=[sys.executable,str(root/'scripts/sfx.py'),a.sb,f'{tmp}/fx.wav']
if a.sfx_library: cmd+=['--library',a.sfx_library]
subprocess.run(cmd,check=True)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto((root/'assets/engine.html').as_uri()); pg.evaluate('s=>window.load(s)',sb)
    ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate',str(a.fps),'-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',f'{tmp}/v.mp4'],stdin=subprocess.PIPE)
    for i in range(round(total*a.fps)):
        url=pg.evaluate("t=>{seek(t);return document.getElementById('c').toDataURL('image/jpeg',.94)}",i/a.fps)
        ff.stdin.write(base64.b64decode(url.split(',')[1]))
    ff.stdin.close(); assert ff.wait()==0; b.close()
if a.voice:   # voice on top, bed+SFX ducked under it
    af='[1:a]aresample=48000,asplit=2[v][key];[2:a]volume=0.55[f];[f][key]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[d];[v][d]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5[a]'
    ins=['-i',a.voice,'-i',f'{tmp}/fx.wav']
else:
    af='[1:a]loudnorm=I=-14:TP=-1.5[a]'; ins=['-i',f'{tmp}/fx.wav']
subprocess.run(['ffmpeg','-y','-v','error','-i',f'{tmp}/v.mp4',*ins,'-filter_complex',af,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',str(total),a.out],check=True)
print('done',a.out)
