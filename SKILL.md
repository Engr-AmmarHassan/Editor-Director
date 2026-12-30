---
name: editor-director-skill
description: Direct any video edit - motion graphics or photorealistic 3D CGI Reels/Shorts from a topic or voice file, or editing real footage (silence cuts, vertical reframe, captions, colour, beat sync, layered stereo SFX, safe-zone layout, stabilising, export) and matching a reference style. Use whenever someone asks to make, edit, cut, caption, grade or add sound to a video, reel, short, ad or demo, even without saying "edit".
compatibility: Needs a shell, Python 3 (numpy, opencv-python, pillow, playwright + Chromium) and ffmpeg. faster-whisper for voice input. Without a shell, deliver the storyboard JSON and commands instead.
---
# Editor Director Skill

## Route first
Read only the files the job needs. Run `--help` on a script before first use.

| Job | Read | Run |
|---|---|---|
| **One-shot Pro 3D Reel / Short (DEFAULT for reels/shorts/ads)** | `references/one-shot-reel.md`, `references/public-assets.md` | `scripts/pro_audio_mix.py`, `scripts/pro_reel_compositor.py` |
| **3-Hook scripting, blueprints, 10 Reel styles & anti-slop AI video rules** | `references/creative-direction-suite.md` | blueprint + prompt/edit workflow |
| **3D explainer archetypes, kinetic type, seamless transitions & SFX cue matrix** | `references/3d-explainer-templates.md` | `scripts/pro_reel_compositor.py`, `scripts/render.py` |
| Motion graphics from topic/voice | `references/styles.md`, `references/one-shot-reel.md` | `scripts/render.py` |
| Public/free 3D, SFX, motion & font assets | `references/public-assets.md` | download verified CC0/free assets |
| Cut silences, vertical, loudness | `references/craft/editing-foundations.md` | `scripts/footage.py` |
| Talking head | `craft/style-talking-head.md`, `craft/captions-typography.md` | `footage.py`, `transcribe.py`, `vendor/captions.py` |
| Captions & Safe Zones | `craft/captions-typography.md`, `references/one-shot-reel.md` | `transcribe.py`, `vendor/captions.py` |
| Colour | `craft/color-grading.md` | `vendor/grade.py` |
| Music edit / velocity | `craft/beat-sync.md`, `craft/style-velocity-edit.md` | `vendor/beats.py` (give it wav or mp3, not mp4) |
| Sound design (stereo layered SFX) | `references/sound.md`, `craft/sound-design.md`, `references/one-shot-reel.md` | `scripts/pro_audio_mix.py`, `scripts/sfx.py`, `vendor/mix.py` |
| Copy a reference style | `craft/reference-matching.md` | `vendor/analyze_reference.py` |
| Shaky / tracked footage | `craft/motion-tracking.md` | `vendor/stabilize.py` |
| Cinematic / ad / explainer | `craft/style-cinematic.md`, `style-commercial-promo.md`, `style-explainer.md` | |
| Final check (always) | `craft/critique-loop.md`, `craft/video-qa.md`, `references/one-shot-reel.md` | `scripts/inspect.sh` |

The craft files come from other projects (see `CREDITS.md`). Use their editing knowledge. Where they name scripts or skills, use the paths in this table; ignore mentions of ones not included here. This file wins on conflicts.

## One-Shot Pro Reel Standard (Deliver Quality on Turn 1)
When a user asks for a **Reel, Short, vertical ad, tech explainer, or voiceover video**, deliver the full finished production on the **very first pass** — do NOT wait for the user to ask for better 3D, more SFX, tighter cuts, or safe-zone captions:
1. **Photorealistic 3D CGI visuals (never crude software polygons):** Generate cohesive studio-lit 3D CGI stills/plates via your image generation tool (or pull CC0 assets from `references/public-assets.md`). Never ship blocky OpenCV/Matplotlib low-poly meshes as "3D rendering".
2. **Tight voiceover editing:** Cut false starts, stumbles, and long dead air (`> 250 ms` trimmed to `~90 ms` natural breaths) before scoring scenes.
3. **True stereo layered SFX + driving bed (`-14 LUFS` / `-1.5 dBTP`):** Use equal-power stereo panning whooshes, reverse suction swells leading into cuts, sub-bass impacts, glitch bursts on alert/error stamps, camera-click latches on badges, rising power-up sweeps across before/after wipes, and a sidechain-ducked 120 BPM synth bed (see `scripts/pro_audio_mix.py`).
4. **Pro-edit motion polish:** Smooth Ken Burns dolly/zoom, beat-reactive subtle zoom breathing, directional whip-zoom blur transitions, RGB chromatic aberration glitch hits on tension beats, glossy diagonal sheen sweeps on glassmorphic cards, animated vector icons (never tofu-prone Unicode glyphs like `✕` — draw crisp vector `X` / checkmarks), and real before/after visual comparisons when discussing upgrades (e.g., blurry `720p` vs sharp `1080p` split wipe).
5. **Universal IG Reels & YT Shorts safe zone (`1080×1920`):** Keep captions at `cy ≈ 1405` (`465+ px` clear of the bottom UI), compact width (`<= 800 px`, clear of the right-side action button rail `x >= 930`), and top progress/chapter chrome at `y >= 118` (clear of the top header). Always inspect a QA contact sheet with translucent UI danger-zone guides before delivering.
6. **Creative direction & anti-slop discipline:** For ideation/blueprints, 3-hook scripting, 10 modular Reel styles, one-sentence quick clips, and Start-Frame-Only / flare-masked AI video transitions (zero morph snaps or ghostly double-exposures), follow `references/creative-direction-suite.md` and `references/3d-explainer-templates.md`.

## Motion graphics (JSON storyboard engine)
You write a storyboard (JSON). `scripts/render.py` turns it into an MP4 with SFX. Use `scripts/pro_reel_compositor.py` for photorealistic 3D CGI plate compositing.

## Pick the mode
| Input | Do this |
|---|---|
| Voice file | Cut false starts/dead air, transcribe (`scripts/transcribe.py voice.mp3 words.json`), then one scene per segment keeping exact timing. Render with `--voice` or `scripts/pro_audio_mix.py`. |
| Topic only | Write a tight hook-driven script first (structure below), generate 3D CGI plates, build stereo SFX mix + pro-edit Reel. |
| Script text | Split at sentence ends; `dur = max(1.4, words / 2.5)` seconds. |
| Reference video | `sh scripts/inspect.sh ref.mp4`, view `sheet.jpg`, note palette, type, pacing, transitions, sound. Borrow grammar, never logos/footage/music. |
| Existing footage to edit | Read `references/tools.md` (footage section). |

Ask at most one question, and only if the topic is missing. Otherwise state assumptions (length 15–16 s, 9:16 for Reels/Shorts or 16:9 for landscape, pro stereo SFX) and build end-to-end.

## Workflow
1. Read `references/one-shot-reel.md` (for Reels/Shorts) or `references/styles.md`.
2. Script: hook (first 2 s) → problem/verdict → proof (3D visual, split wipe, numbers) → payoff → CTA / end card.
3. Gather/generate photorealistic 3D plates or CC0 public assets (`references/public-assets.md`).
4. Build stereo SFX + ducked music master (`-14 LUFS`, `-1.5 dBTP`).
5. Composite with beat-reactive motion, whip-zoom transitions, glitch hits, sheen sweeps, vector icons, and word-by-word safe-zone captions.
6. `sh scripts/inspect.sh out.mp4`, draw translucent IG/YT UI overlay guides on the QA sheet, and LOOK at every frame. Fix any overlap, tofu glyph, crop, or clipping issue before delivering.
7. Deliver the MP4 (H.264 `yuv420p`, `30 fps` CFR, AAC `192k`, `+faststart`) and a concise summary of assumptions/edits.

## Storyboard schema
```json
{"theme":"ember|reel|paper","size":[1920,1080],"brand":"Name","bpm":120,"music":true,
 "scenes":[{"type":"logo","text":"Name","dur":2.2,"caption":"optional"}]}
```
Sizes: 16:9 `[1920,1080]`, 9:16 `[1080,1920]`, 1:1 `[1080,1080]`.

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
- With a voice: the voice leads, visuals land on the word, music ducks harder than SFX. Captions repeat what is said in short phrases with active-word highlight pills.
- Non-Latin captions (Urdu, Arabic, Hindi): set a font that supports the script and visually verify frames.
- Only real numbers and claims the user gave or you verified. Placeholders must be labelled.
- Use only CC0/public/user-owned assets with verified licenses (`references/public-assets.md`). Never present fan work as official.
- Deterministic output: fixed seeds for particles/glitch/noise so re-renders are reproducible.
