# Editor-Director Skill

**35 video editing & motion-graphics styles** for AI agents — turn a **topic, voice note, script, or raw footage** into a finished, cinema-grade Reel, Short, ad, podcast clip, or YouTube edit with **photorealistic 3D CGI visuals, layered stereo SFX, safe-zone captions, and visual QA verification**.

Combines the **One-Shot Pro 3D Reel Pipeline** (`Python`, `OpenCV`, `Pillow`, `FFmpeg`, `-14 LUFS` stereo audio mastering) with the curated **32-style `/slash-command` catalog** from [`ryansimmpson/reels-edit`](https://github.com/ryansimmpson/reels-edit) (MIT).

## Quick Start
1. Install dependencies from `requirements.txt` (`numpy`, `opencv-python`, `pillow`, `playwright` + Chromium, `ffmpeg`, optional `faster-whisper`).
2. Load `SKILL.md` in your AI agent environment (or clone this repo into your skills directory).
3. Name a `/style` shortcut + your input file, voice note, or topic.

## Prompt Examples
```text
/reel 35s 9:16 video about how AI chips work, with my voice note voice.m4a
/ember product launch film for MyApp; show a prompt being typed and 3 stats
/paper-cutout-explainer how coffee got to Europe
/dark-spotlight-text edit me.mp4 — tighten pauses and keep captions subtle
/podcast-clip-styles turn podcast.mp4 from 12:30 to 13:15 into a clip, warm serif look
/museum-poster-reel You don't need more leads
```

See [`references/commands.md`](references/commands.md) for the **Master Prompt Formula** and revision shortcuts, and [`references/style-catalog.md`](references/style-catalog.md) for every style's visual rules and prompt template.

## All 35 `/slash` Style Shortcuts

### Core Editor-Director Themes (3 — Cross-Platform, Python/FFmpeg)
| Shortcut | What it looks like |
|---|---|
| `/reel` | Dark showreel: `#0d0d10` + orange `#ff4f1f`, HUD timecode, fast beat-synced cuts, word slams, particles |
| `/ember` | Warm product film: near-black ember glow, serif headlines, smooth camera push, typing prompt bar, horizon CTA |
| `/paper` | Light-to-dark SaaS morph: cream-white opener, continuous object morphs, cursor interactions, amber payoff |

### On-Camera, Vertical — Reels, TikTok, Shorts (16)
| Shortcut | What it looks like |
|---|---|
| `/split-screen-whiteboard` | You on bottom half, paper whiteboard on top drawing what you say |
| `/black-stage-pop-out` | Graphics on a textured black stage, you in a window below with head breaking out |
| `/numbered-list-overlay` | Numbered list builds above your head, one example card per item |
| `/gradient-backdrop-explainer` | Cutout on a dark gradient, simple diagrams and words behind you *(Mac cutout)* |
| `/giant-text-behind-head` | Huge solid + outlined headline layered behind your head *(Mac cutout)* |
| `/stacked-word-captions` | Tight stacks of bold white words above your head with slow zoom |
| `/video-on-top-reaction` | Reference/source clips on top half while you talk underneath |
| `/dark-spotlight-text` | Soft overhead spotlight in a dark room with big quiet type |
| `/glass-ui-graphics` | Glass phones, tiles, and glowing orbs; one color world per sentence |
| `/big-word-app-cards` | One big word at a time paired with floating app cards |
| `/scrapbook-collage` | Paper cutouts, tape, and torn edges layered around you |
| `/glowing-keywords` | Glowing keywords above your head with light trails dropping cards |
| `/chrome-serif-text` | Large metallic chrome serif words over a dark filmic frame |
| `/paper-pop-out` | Warm paper strip layout with your head breaking out of the top *(Mac cutout)* |
| `/demo-board-shorts` | You below, clean step-by-step board above explaining each move |
| `/long-video-to-reels` | Finds best moments in a long video and cuts them into captioned Reels |

### Podcast Clips (1 multi-look skill)
| Shortcut | What it looks like |
|---|---|
| `/podcast-clip-styles` | Five looks: warm serif, amber caps, cyan glow (wide), gold script, yellow caps (vertical) |

### Faceless Explainers & Demos (9)
| Shortcut | What it looks like |
|---|---|
| `/dreamy-landscape-explainer` | Soft dream landscapes with glass cards and peach headline |
| `/museum-poster-reel` | Archival prints and museum objects animated through poster layouts |
| `/paper-cutout-explainer` | Cut-paper illustrations on textured paper narrated in Vox style |
| `/clean-grey-explainer` | Light grey, calm minimal shapes and crisp hierarchy |
| `/product-launch-promo` | Fast, punchy launch film for an app or product |
| `/feature-news-reel` | Explains a new feature with a rebuilt UI screen |
| `/faceless-broll-reel` | B-roll sequences with bold list typography on top |
| `/narrated-motion-graphics` | Full narrated motion-graphics film built from a single idea |
| `/saas-product-demo` | Rebuilt software interface walkthrough with smooth cursor motion |

### YouTube, Wide 16:9 (6)
| Shortcut | What it looks like |
|---|---|
| `/youtube-split-captions` | Keywords split beside your head, chapter cards, screens in a window |
| `/youtube-hook-intro` | Fast 20–40 s hook opening assembled from the best lines |
| `/flower-collage-intro` | Collage opener with flowers, paper textures, and film burns |
| `/youtube-full-edit` | Complete edit: cuts, clean audio, animated figures over footage |
| `/youtube-broll-edit` | Full video with clean cuts and B-roll cards |
| `/youtube-simple-cuts` | Full video with tight clean cuts and minimal overlays |

> **Compatibility note:** All 3 core themes (`/reel`, `/ember`, `/paper`) plus most faceless/caption/window layouts run cross-platform in this repo's Python/FFmpeg pipeline. The cutout-specific styles originally in `reels-edit` use Apple Vision on macOS if installed directly from upstream.

## What's Inside
- `SKILL.md` — Routing table, **One-Shot Pro Reel Standard**, storyboard schema, and workflow rules.
- `skills.json` — Machine-readable manifest of all 35 style shortcuts.
- `references/style-catalog.md` — Complete guide to every `/slash` style shortcut, category, and platform notes.
- `references/commands.md` — Master Prompt Formula, copy-paste examples, and revision shortcuts.
- `references/one-shot-reel.md` — Blueprint for delivering finished vertical Reels/Shorts on Turn 1 (3D CGI plates, stereo SFX, RGB glitch hits, whip-zoom transitions, glassmorphic cards, safe-zone QA).
- `references/public-assets.md` — Verified free/CC0 3D models, HDRIs, SFX, overlays, and open-source fonts.
- `references/styles.md`, `references/sound.md`, `references/craft/*` — Color grading, beat sync, sound design, captions, motion tracking, reference matching, and QA guides.
- `scripts/` — Automation tools (`render.py`, `footage.py`, `sfx.py`, `transcribe.py`, `inspect.sh`, `pro_audio_mix.py`, `pro_reel_compositor.py`, plus `scripts/vendor/*`).

## License
MIT (see `LICENSE` and `CREDITS.md`).
