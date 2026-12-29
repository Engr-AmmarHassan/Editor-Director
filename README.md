# Editor-Director Skill

An agent skill that turns a **topic, voice note, script, or raw footage** into a polished, cinema-grade video — complete with **photorealistic 3D CGI visuals, layered stereo SFX, pro-edit motion polish, word-by-word highlighted captions, and Instagram Reels / YouTube Shorts safe-zone layouts** — in a single prompt.

## What's Inside
- `SKILL.md` — Routing table, **One-Shot Pro Reel Standard**, storyboard schema, and workflow rules.
- `references/one-shot-reel.md` — Complete blueprint for delivering finished vertical Reels/Shorts on Turn 1 (3D CGI first, stereo SFX stack, RGB glitch hits, whip-zoom transitions, glassmorphic sheen cards, before/after split wipes, safe-zone specs, and visual QA guides).
- `references/public-assets.md` — Curated, license-checked directory of free/CC0 **3D models & HDRIs** (Poly Haven, ambientCG, Kenney, Quaternius), **SFX libraries** (Mixkit, Sonniss GDC, ZapSplat CC0, Freesound), **motion overlays & light leaks** (LottieFiles, Pexels, StudioBinder), and **open-source fonts** (Space Grotesk, Bebas Neue, Inter).
- `references/styles.md`, `references/sound.md`, `references/craft/*` — Core editing, color grading, beat sync, sound design, captions, motion tracking, reference matching, and QA guides.
- `scripts/` — Ready-to-run automation tools (`render.py`, `footage.py`, `sfx.py`, `transcribe.py`, `inspect.sh`, plus `scripts/vendor/*`).

## Quick Start
1. Install dependencies from `requirements.txt` (`numpy`, `opencv-python`, `pillow`, `playwright` + Chromium, `ffmpeg`, optional `faster-whisper`).
2. Load `SKILL.md` in your AI agent environment (or clone this repo into your skills directory).
3. Ask for a Reel/Short/video with a topic, script, or voice note — the skill enforces the full **One-Shot Pro Reel Standard** automatically:
   - Photorealistic 3D CGI visuals (never crude low-poly placeholder boxes)
   - Tightened voiceover + true stereo SFX & ducked music (`-14 LUFS` / `-1.5 dBTP`)
   - Word-by-word color-matched captions positioned safely inside Instagram Reels & YouTube Shorts UI bounds
   - Verified visual QA contact sheet before delivery

## License
MIT (see `LICENSE` and `CREDITS.md` for third-party craft document credits).
