---
name: universal-editing-director
description: Direct any video edit - motion graphics from a topic or voice file, or editing real footage (silence cuts, vertical reframe, captions, colour, beat sync, sound design, stabilising, export) and matching a reference style. Use whenever someone asks to make, edit, cut, caption, grade or add sound to a video, reel, short, ad or demo, even without saying "edit".
compatibility: Needs a shell, Python 3 (numpy, playwright + Chromium) and ffmpeg. faster-whisper for voice input. Without a shell, deliver the storyboard JSON and these commands instead.
---
# Universal Editing Director

## Route first
Read only the files the job needs. Run `--help` on a script before first use.

| Job | Read | Run |
|---|---|---|
| Motion graphics from topic/voice | references/styles.md, then below | scripts/render.py |
| Cut silences, vertical, loudness | references/craft/editing-foundations.md | scripts/footage.py |
| Talking head | craft/style-talking-head.md, craft/captions-typography.md | footage.py, transcribe.py, vendor/captions.py |
| Captions | craft/captions-typography.md | transcribe.py, vendor/captions.py |
| Colour | craft/color-grading.md | vendor/grade.py |
| Music edit / velocity | craft/beat-sync.md, craft/style-velocity-edit.md | vendor/beats.py (give it wav or mp3, not mp4) |
| Sound design | references/sound.md, craft/sound-design.md | scripts/sfx.py, vendor/mix.py |
| Copy a reference style | craft/reference-matching.md | vendor/analyze_reference.py |
| Shaky / tracked footage | craft/motion-tracking.md | vendor/stabilize.py |
| Cinematic / ad / explainer | craft/style-cinematic.md, style-commercial-promo.md, style-explainer.md | |
| Final check (always) | craft/critique-loop.md, craft/video-qa.md | scripts/inspect.sh |

The craft files come from other projects (see CREDITS.md). Use their editing knowledge. Where they name scripts or skills, use the paths in this table; ignore mentions of ones not included here. This file wins on conflicts.

## Motion graphics

You write a storyboard (JSON). `scripts/render.py` turns it into an MP4 with SFX. Write custom engine code only when a shot can't be expressed with the scene types.

## Pick the mode
| Input | Do this |
|---|---|
| Voice file | `python scripts/transcribe.py voice.mp3 words.json`, then one scene per suggested segment; keep its `dur`. Render with `--voice`. |
| Topic only | Write a script first (structure below), then storyboard. |
| Script text | Split at sentence ends; dur = max(1.4, words / 2.5) seconds. |
| Reference video | `sh scripts/inspect.sh ref.mp4`, view sheet.jpg, note palette, type, pacing, transitions, sound. Borrow the grammar, never the logos, footage or music. |
| Existing footage to edit | Read references/tools.md (footage section). |

Ask at most one question, and only if the topic is missing. Otherwise state assumptions (length 15 s, 16:9, `ember` style) and build.

## Workflow
1. Read `references/styles.md` and choose one style.
2. Script: hook (first 2 s) → problem or promise → proof (UI, numbers, shapes) → payoff → end card (2 s or more).
3. Write `storyboard.json` (schema below).
4. `python scripts/render.py storyboard.json out.mp4 [--voice v.mp3] [--sfx-library sfx/]`
5. `sh scripts/inspect.sh out.mp4`, then LOOK at sheet.jpg. Fix clipped or unreadable text, empty frames, repeated layouts. Re-render. Two rounds is normally enough.
6. Deliver the MP4, the storyboard, and one line on assumptions.

## Storyboard schema
```json
{"theme":"ember|reel|paper","size":[1920,1080],"brand":"Name","bpm":100,"music":true,
 "scenes":[{"type":"logo","text":"Name","dur":2.2,"caption":"optional"}]}
```
Sizes: 16:9 [1920,1080], 9:16 [1080,1920], 1:1 [1080,1080].

| type | fields | use for |
|---|---|---|
| logo | text | opener: burst mark assembles, wordmark slides in |
| title | text, sub | headline with mask reveal |
| words | text or words[] | one word per beat, colour flips |
| prompt | greeting, text | typing into an AI/app input, camera pull-back, send click |
| process | text | "Analyzing…" pill with spinner |
| stats | items[{value,prefix,suffix,label}] (2-3) | counting cards |
| pattern | text | animated shape grid |
| particles | text | particle sphere that forms a word |
| end | text, sub | rising glow horizon and call to action |

## Rules
- One idea per shot. Text on screen ≤ 7 words and held long enough to read twice.
- Cut or hit on the beat. At 120 BPM a beat is 0.5 s; make `dur` a multiple of it.
- Never the same scene type twice in a row. Alternate dense and calm.
- Every visible action has a sound; no sound without an action.
- With a voice: the voice leads, visuals land on the word, music ducks. Captions repeat what is said, one short phrase at a time.
- Non-Latin captions (Urdu, Arabic, Hindi): set a font that supports the script in engine.html and check the frames.
- Only real numbers and claims the user gave or you verified. Placeholders must be labelled.
- Use only logos, music and footage the user has rights to. Don't present fan work as official.
- Same JSON in, same video out: no timers or Math.random in the engine.

## Adding a scene type
Add a function to `SCENES` in `assets/engine.html` taking `(s,l,d,bg,ink,i)` (l = local seconds), then add its SFX cues in `scripts/sfx.py`.
