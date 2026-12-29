# Tools
| Need | Tool | Notes |
|---|---|---|
| Built-in render | Playwright + ffmpeg | this skill |
| Richer HTML video | HyperFrames | Apache 2.0, HTML/CSS/GSAP |
| React video | Remotion | free for individuals and companies up to 3 people; larger need a licence |
| 3D | Three.js, Blender | chrome blobs, laptops |
| Transcribe | faster-whisper / WhisperX | word timestamps |
| Voice (optional, paid) | ElevenLabs | ask before spending |

## Editing real footage
- Probe first: `ffprobe -v error -show_streams -show_format in.mp4`
- Find silence: `ffmpeg -i in.mp4 -af silencedetect=n=-35dB:d=0.5 -f null -`, then cut keep-ranges with trim/atrim + concat.
- Vertical: `-vf "crop=ih*9/16:ih,scale=1080:1920"` (check the subject stays in frame)
- Captions: build .ass from words.json, `-vf ass=cap.ass`
- Loudness: `-af loudnorm=I=-14:TP=-1.5`
- Never overwrite the original.

## Related open-source skills worth reading
- github.com/hculap/skill-motion-graphic (seek(t) engine, critique loop)
- github.com/haidrrrry/claude-remotion-skill (Remotion motion rules)
- github.com/iamaanahmad/agents-video-editing-skills (FFmpeg, captions, many agents)
- github.com/Prateekiiitg56/video-editing-skills (named editing styles, beat sync)
- github.com/imMamdouhaboammar/motion-graphics-skills (HyperFrames, SFX picker, review loop)
- github.com/zhuyansen/awesome-claude-video-skills (directory)
These are third-party: read their scripts before running them.
