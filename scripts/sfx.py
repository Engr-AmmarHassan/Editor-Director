#!/usr/bin/env python3
"""Synthesize SFX + a music bed from a storyboard (no downloads, no licences). Usage: sfx.py storyboard.json out.wav [--library DIR]"""
import json,sys,wave,subprocess,os,argparse
import numpy as np
R=48000
def t(d): return np.arange(int(R*d))/R
def noise(d,seed): return np.random.default_rng(seed).uniform(-1,1,int(R*d))
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
def sweep(f0,f1,d): f=np.geomspace(f0,f1,int(R*d)); return np.sin(2*np.pi*np.cumsum(f)/R)
def whoosh(): d=.45; x=noise(d,1); m=np.linspace(0,1,len(x)); return (lp(x,40)*(1-m)+lp(x,4)*m)*np.sin(np.pi*m)**2*.9
def impact(): d=.7; return sweep(140,38,d)*np.exp(-5*t(d))+lp(noise(d,2),6)*np.exp(-30*t(d))*.5
def pop(): d=.12; return sweep(380,900,d)*np.exp(-30*t(d))
def click(): d=.04; return (noise(d,3)*.4+np.sin(2*np.pi*2200*t(d)))*np.exp(-160*t(d))*.6
def key(i): d=.035; return lp(noise(d,10+i%7),3)*np.exp(-150*t(d))
def tick(): d=.05; return np.sin(2*np.pi*1600*t(d))*np.exp(-90*t(d))*.5
def riser(d=1.0): m=t(d)/d; return (sweep(200,1600,d)*.35+lp(noise(d,4),8))*m**3*.7
def shimmer(): d=1.4; return sum(np.sin(2*np.pi*f*t(d)) for f in (880,1318.5,1760,2637))/4*np.exp(-3*t(d))*np.minimum(1,t(d)*40)
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('storyboard'); ap.add_argument('out'); ap.add_argument('--library'); a=ap.parse_args()
    sb=json.load(open(a.storyboard)); total=sum(s['dur'] for s in sb['scenes']); n=int(R*total)
    fx=np.zeros(n); mu=np.zeros(n); cues=[]
    def lib(name):
        for e in ('wav','mp3','ogg'):
            p=os.path.join(a.library or '',f'{name}.{e}')
            if a.library and os.path.exists(p):
                raw=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(R),'-'],capture_output=True,check=True).stdout
                return np.frombuffer(raw,np.float32)
    def put(buf,x,at,g):
        i=max(0,int(at*R)); j=min(n,i+len(x))
        if j>i: buf[i:j]+=x[:j-i]*g
    def cue(name,x,at,g):
        y=lib(name); put(fx,x if y is None else y,at,g); cues.append((round(max(0,at),3),name))
    at=0
    for k,s in enumerate(sb['scenes']):
        d,ty=s['dur'],s['type']
        if k: cue('whoosh',whoosh(),at-.22,.5)
        if ty in ('logo','title','end'): cue('impact',impact(),at+.02,.6)
        if ty=='logo': cue('shimmer',shimmer(),at+.55,.25)
        if ty=='words':
            w=s.get('words') or s['text'].split()
            for i in range(len(w)): cue('impact',impact(),at+i*d/len(w),.45)
        if ty=='prompt':
            for i in range(len(s['text'])):
                if s['text'][i]!=' ': cue('key',key(i),at+.6+i*d*.55/len(s['text']),.35)
            cue('click',click(),at+d-.4,.8)
        if ty=='stats':
            for i in range(len(s['items'])): cue('pop',pop(),at+i*.14,.45)
            for i in range(10): cue('tick',tick(),at+.3+i*.09,.2)
        if ty=='process':
            cue('pop',pop(),at,.5); cue('riser',riser(min(d,1.5)),at+d-min(d,1.5),.4)
        if ty in ('pattern','particles'): cue('shimmer',shimmer(),at+.1,.35)
        at+=d
    bpm=sb.get('bpm',120 if sb.get('theme')=='reel' else 90); beat=60/bpm
    if sb.get('music',True):
        roots=[55,43.65,65.41,49]
        for i in range(int(total/beat)+1):
            r=roots[(i//8)%4]; put(mu,sweep(110,45,.25)*np.exp(-14*t(.25)),i*beat,.5)
            put(mu,noise(.05,7)*np.exp(-90*t(.05)),(i+.5)*beat,.06)
            L=t(beat); pad=sum(np.sin(2*np.pi*r*m*L) for m in (4,6,8))/3
            put(mu,pad*np.minimum(1,np.minimum(L,beat-L)*30),i*beat,.12)
    with wave.open(a.out,'wb') as w:
        mix=np.tanh(fx*.8+mu*.6); mix*=np.minimum(1,np.minimum(np.arange(n),n-np.arange(n))/(R*.05))
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((mix*.9*32767).astype(np.int16).tobytes())
    json.dump(cues,open(os.path.splitext(a.out)[0]+'.cues.json','w'))
    print(a.out,f'{total:.2f}s',len(cues),'cues')
main()
