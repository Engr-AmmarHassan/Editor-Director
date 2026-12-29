#!/usr/bin/env python3
"""voice.mp3 -> words.json with timestamps and suggested scene cuts. Usage: transcribe.py voice.mp3 words.json [--model small]"""
import json,argparse
ap=argparse.ArgumentParser(); ap.add_argument('audio'); ap.add_argument('out'); ap.add_argument('--model',default='small'); a=ap.parse_args()
try: from faster_whisper import WhisperModel
except ImportError: raise SystemExit('pip install faster-whisper')
segs,info=WhisperModel(a.model,compute_type='int8').transcribe(a.audio,word_timestamps=True,vad_filter=True)
words=[{'word':w.word.strip(),'start':round(w.start,2),'end':round(w.end,2)} for s in segs for w in s.words]
scenes=[];cur=[]
for i,w in enumerate(words):
    cur.append(w); nxt=words[i+1] if i+1<len(words) else None; d=w['end']-cur[0]['start']
    if not nxt or (d>1.2 and (w['word'][-1:] in '.?!,۔؟' or nxt['start']-w['end']>.35)) or d>3.5:
        scenes.append({'start':cur[0]['start'],'text':' '.join(x['word'] for x in cur)}); cur=[]
for i,s in enumerate(scenes):
    st=0 if i==0 else s['start']; en=scenes[i+1]['start'] if i+1<len(scenes) else info.duration
    s['dur']=round(en-st,3)
json.dump({'language':info.language,'duration':info.duration,'scenes':scenes,'words':words},open(a.out,'w'),ensure_ascii=False,indent=1)
print(info.language,len(scenes),'suggested scenes')
