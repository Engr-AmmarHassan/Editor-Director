---
name: editor-director-skill
description: Direct any video edit - motion graphics or photorealistic 3D CGI Reels/Shorts from a topic or voice file, or editing real footage (silence cuts, vertical reframe, captions, colour, beat sync, layered stereo SFX, safe-zone layout, stabilising, export) and matching a reference style. Routes across FFmpeg, HyperFrames, OpenFilm, OpenMotion, OpenCut, Remotion, Revideo, Motion Canvas, Blender MCP, and Manim, auto-checking/installing missing tools on first run when supported. Use whenever someone asks to make, edit, cut, caption, grade or add sound to a video, reel, short, ad or demo, even without saying "edit".
---
# Editor Director Skill

## First-Run Auto-Setup
Before rendering or editing, verify which tools exist:
- **Local PC / Antigravity / Claude Code (internet + installs available):** Run `bash scripts/setup.sh --check-only`. If tools required for the chosen job are missing, run `bash scripts/setup.sh` to install missing agent skills (`HyperFrames`, `OpenFilm`, `HyperFrames Motion Reel`, `Claude Remotion Skill`, `Blender Skills`, `OpenMotion`) and Python packages (`numpy`, `pillow`, `opencv-python`, `manim`).
- **Locked cloud sandbox (no internet / installs disabled):** Skip installs and use pre-installed **FFmpeg** + **Python (`cv2`, `numpy`, `PIL`)** directly.

## Route first
Read only the files the job needs. Run `--help` on a script before first use.

| Job | Read | Run |
|---|---|---|
| **3D Motion Graphics & Open-Source Tool Stack** | `references/3d-motion-stack.md` | `scripts/setup.sh`, HyperFrames / OpenMotion / OpenFilm / OpenCut / Blender MCP / Revideo / Manim |
| **One-shot Pro 3D Reel / Short (DEFAULT for reels/shorts/ads)** | `references/one-shot-reel.md`, `references/public-assets.md` | `scripts/pro_audio_mix.py`, `scripts/pro_reel_compositor.py` |
| **3-Hook scripting, blueprints, 10 Reel styles & anti-slop AI video rules** | `references/creative-direction-suite.md` | blueprint + prompt/edit workflow |
| **3D explainer archetypes, kinetic type, seamless transitions & SFX cue matrix** | `references/3d-explainer-templates.md` | `scripts/pro_reel_compositor.py`, `scripts/render.py` |
| **35 `/slash` style shortcuts** (e.g. `/reel`, `/ember`, `/paper`, `/glass-ui-graphics`, `/dark-spotlight-text`, `/paper-cutout-explainer`, `/podcast-clip-styles`, `/museum-poster-reel`) | `references/style-catalog.md`, `references/commands.md`, `skills.json` | follow style rules + `scripts/pro_reel_compositor.py` / `scripts/render.py` |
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

## External 3D & Video Engine Router
Pick **one** engine per job instead of stacking overlapping tools:

| Goal | Primary Engine | Fallback |
|---|---|---|
| Trims, chroma key, scaling, codec fixes, loudness | **FFmpeg** + **Python (`cv2`)** | — |
| Beat-synced 60 fps HTML/GSAP motion graphics | **HyperFrames** (`+ hyperframes-motion-reel`) | Revideo / Remotion |
| Remake a reference video with shot-by-shot guides | **OpenMotion** (`Motion.md`) | HyperFrames `/reverse-any-video` |
| Collaborative timeline edit & `.cube` LUT grading | **OpenFilm** | OpenCut / FFmpeg |
| CapCut-style timeline, text-based cuts, `rembg` | **OpenCut / OpenCut-AI** | FFmpeg + `faster-whisper` |
| Photorealistic 3D camera moves & ProRes alpha | **Blender MCP + blender-skills** | Revideo 3D / Three.js |
| React + TypeScript deterministic promo videos | **Remotion** (`claude-remotion-skill`)* | Revideo (MIT) |
| Voiceover-synced vector/diagram explainers | **Motion Canvas** | Manim Community |
| Mathematical, physics & 3D explainer animations | **Manim Community** | Motion Canvas |

*\*Remotion requires a paid Company License for for-profit companies with 4+ employees; prefer HyperFrames (Apache-2.0) or Revideo (MIT) for zero-fee commercial work.*

## One-Shot Pro Reel Standard (Deliver Quality on Turn 1)
When a user asks for a **Reel, Short, vertical ad, tech explainer, or voiceover video**, deliver the full finished production on the **very first pass**:
1. **Photorealistic 3D CGI visuals (never crude software polygons):** Generate cohesive studio-lit 3D CGI stills/plates via your image generation tool, Blender MCP, or CC0 assets (`references/public-assets.md`).
2. **Tight voiceover editing:** Cut false starts, stumbles, and long dead air (`> 250 ms` trimmed to `~90 ms` natural breaths) before scoring scenes.
3. **True stereo layered SFX + driving bed (`-14 LUFS` / `-1.5 dBTP`):** Equal-power stereo panning whooshes, reverse swells, sub-bass impacts, glitch bursts, camera clicks, and a sidechain-ducked 120 BPM synth bed (`scripts/pro_audio_mix.py`).
4. **Border-protected chroma keying:** When removing a green/blue screen, flood-fill exterior background pixels from all 4 edges before alpha-unmixing so matching colors inside photos/subjects stay 100% opaque, and neutralize residual magenta/green spill on translucent shadows.
5. **Universal IG Reels & YT Shorts safe zone (`1080×1920`):** Keep captions at `cy ≈ 1405` (`465+ px` clear of the bottom UI), width `<= 800 px`, and top chrome at `y >= 118`.
6. **Creative direction & anti-slop discipline:** Follow `references/creative-direction-suite.md` and `references/3d-explainer-templates.md`.

## Export & QA Standard
- Always verify with `ffprobe` and inspect a 3×3 contact sheet (`sh scripts/inspect.sh out.mp4`) plus key full-resolution frames before delivering.
- Social-ready defaults: **H.264 High Profile, 8-bit `yuv420p`, BT.709 color tags, `+faststart`, AAC LC 48 kHz 192–256 kbps** (avoid 10-bit HEVC for Android Chrome/social playback compatibility).
- Aspect ratios: 9:16 `[1080,1920]`, 16:9 `[1920,1080]`, 4:3 `[1440,1080]`, 1:1 `[1080,1080]`.

## Storyboard schema
```json
{"theme":"ember|reel|paper","size":[1920,1080],"brand":"Name","bpm":120,"music":true,
 "scenes":[{"type":"logo","text":"Name","dur":2.2,"caption":"optional"}]}
```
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
- With a voice: the voice leads, visuals land on the word, music ducks harder than SFX.
- Non-Latin captions (Urdu, Arabic, Hindi): set a font that supports the script and visually verify frames.
- Only real numbers and claims the user gave or you verified. Placeholders must be labelled.
- Deterministic output: fixed seeds for particles/glitch/noise so re-renders are reproducible.
- Keep `CREDITS.md` intact when sharing or updating this repo.
