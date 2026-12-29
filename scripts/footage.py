#!/usr/bin/env python3
"""Basic footage edit: cut silences, reframe, normalise loudness. Never overwrites input.
Usage: footage.py in.mp4 out.mp4 [--cut-silence] [--noise -35] [--min-silence 0.5] [--vertical] [--focus 0.5]"""
import argparse,subprocess,re,json,os
ap=argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out'); ap.add_argument('--cut-silence',action='store_true'); ap.add_argument('--noise',type=float,default=-35); ap.add_argument('--min-silence',type=float,default=.5); ap.add_argument('--vertical',action='store_true'); ap.add_argument('--focus',type=float,default=.5); a=ap.parse_args()
if os.path.abspath(a.src)==os.path.abspath(a.out): raise SystemExit('output must differ from input')
info=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration:stream=codec_type','-of','json',a.src]))
dur=float(info['format']['duration']); audio=any(s['codec_type']=='audio' for s in info['streams'])
keep=[(0,dur)]
if a.cut_silence and audio:
    log=subprocess.run(['ffmpeg','-i',a.src,'-vn','-af',f'silencedetect=n={a.noise}dB:d={a.min_silence}','-f','null','-'],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r'silence_start: (-?[\d.]+)',log)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',log)]
    en+= [dur]*(len(st)-len(en)); keep=[]; pos=0
    for s,e in zip(st,en):
        if s+.08>pos: keep.append((pos,min(s+.08,dur)))
        pos=max(pos,e-.08)
    if pos<dur: keep.append((pos,dur))
    keep=[(s,e) for s,e in keep if e-s>.15]
    if not keep: raise SystemExit('everything is below the threshold; lower --noise')
fc=[];lab=''
for i,(s,e) in enumerate(keep):
    fc.append(f'[0:v]trim={s}:{e},setpts=PTS-STARTPTS[v{i}]'); lab+=f'[v{i}]'
    if audio: fc.append(f'[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0,e-s-.01):.3f}:d=0.01[a{i}]'); lab+=f'[a{i}]'
fc.append(f'{lab}concat=n={len(keep)}:v=1:a={int(audio)}[vc]'+('[ac]' if audio else ''))
vf=f"crop='min(iw,ih*9/16)':ih:(iw-ow)*{a.focus}:0,scale=1080:1920,setsar=1" if a.vertical else 'scale=trunc(iw/2)*2:trunc(ih/2)*2'
fc.append(f'[vc]{vf}[v]')
if audio: fc.append('[ac]loudnorm=I=-14:TP=-1.5,aresample=48000[a]')
cmd=['ffmpeg','-y','-v','error','-i',a.src,'-filter_complex',';'.join(fc),'-map','[v]']+(['-map','[a]','-c:a','aac','-b:a','192k'] if audio else [])+['-c:v','libx264','-crf','18','-pix_fmt','yuv420p',a.out]
subprocess.run(cmd,check=True); print(f'kept {len(keep)} parts, {sum(e-s for s,e in keep):.2f}s of {dur:.2f}s')
