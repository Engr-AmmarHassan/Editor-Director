# Editor Director Skill

> An agent skill that turns a **topic, voice note, or raw footage** into a finished, beat-synced video or **3D motion graphics Reel** — now upgraded with an **idempotent auto-setup script** and a clean router across the top open-source AI video and 3D engines.

![License](https://img.shields.io/badge/license-MIT-blue)
![Tools](https://img.shields.io/badge/stack-10%2B_Open_Source_Tools-10b981)
![Export](https://img.shields.io/badge/export-1080p%20%7C%2060fps%20%7C%20BT.709-f59e0b)
![Compatible](https://img.shields.io/badge/agents-Antigravity%20%7C%20Claude%20Code%20%7C%20Codex%20%7C%20Gemini-6366f1)

![Demo](docs/demo.gif)

---

## Quick Start (Local PC / Antigravity / Claude Code)

```bash
git clone https://github.com/Engr-AmmarHassan/Editor-Director-Skill.git
cd Editor-Director-Skill

# 1. Check what is already installed
bash scripts/setup.sh --check-only

# 2. Auto-install missing skills & optional Python video/3D libraries
bash scripts/setup.sh
```

Inside a locked cloud sandbox (without internet/installs), the skill automatically skips setup and uses pre-installed **FFmpeg + Python (`OpenCV`, `Pillow`, `NumPy`)**.

---

## Integrated Open-Source 3D & Video Stack

| Engine / Skill | Best For | License | Repo / Install |
| :--- | :--- | :--- | :--- |
| **FFmpeg** | Trims, border-protected chroma key, H.264/HEVC conversion, loudness | LGPL / GPL | System package |
| **HyperFrames** | HTML/GSAP/Canvas → MP4, 450+ blocks, captions, remaking videos | Apache-2.0 | `npx skills add heygen-com/hyperframes` |
| **HyperFrames Motion Reel** | Beat-synced 60 fps showreels (120 BPM, zero license fee) | MIT | [`Sunwood-ai-labs/hyperframes-motion-reel-skill`](https://github.com/Sunwood-ai-labs/hyperframes-motion-reel-skill) |
| **OpenMotion** | 300+ `Motion.md` shot guides to remake reference videos | Open Source | [`nexu-io/openmotion`](https://github.com/nexu-io/openmotion) |
| **OpenFilm** | Collaborative timeline editor + `.cube` LUT color grading | Open Source | `npx skills add openfilm/openfilm` |
| **OpenCut / OpenCut-AI** | CapCut-style timeline, local Whisper, smart cuts, `rembg` | Open Source | [`OpenCut-app/OpenCut`](https://github.com/opencut-app/opencut) · [`Ekaanth/OpenCut-AI`](https://github.com/Ekaanth/OpenCut-AI) |
| **Blender MCP + Skills** | True 3D camera moves (`turntable`, `dolly-rotate`, `crane-shot`, alpha) | Open Source | [`kevinbadi/blender-skills`](https://github.com/kevinbadi/blender-skills) · [`skyiron/blender-mcp-claude`](https://github.com/skyiron/blender-mcp-claude) |
| **Remotion + Claude Skill** | Deterministic React + TypeScript motion graphics | MIT (skill)* | [`haidrrrry/claude-remotion-skill`](https://github.com/haidrrrry/claude-remotion-skill) |
| **Revideo** | Headless TypeScript engine with 3D projection & parallel renders | MIT | [`midrender/revideo`](https://github.com/midrender/revideo) |
| **Motion Canvas** | Voiceover-synced vector animations with live preview editor | MIT | [`motion-canvas/motion-canvas`](https://github.com/motion-canvas/motion-canvas) |
| **Manim Community** | 3D mathematical, physics & explainer animations | MIT | [`ManimCommunity/manim`](https://github.com/ManimCommunity/manim) |

*\*Remotion requires a paid Company License for for-profit companies with 4+ employees. For zero-fee commercial teams, prefer **HyperFrames** (Apache-2.0) or **Revideo** (MIT).*

---

## Key Features

- **Thin Modular Router** — Picks the single best tool per task instead of mixing overlapping editors.
- **First-Run Auto-Setup (`scripts/setup.sh`)** — Safely checks installed binaries/skills and installs missing ones only when allowed.
- **35 `/slash` Style Shortcuts** — `/reel`, `/ember`, `/paper`, `/glass-ui-graphics`, `/dark-spotlight-text`, and more.
- **Pro-Grade Chroma Keying & Exports** — Border-protected alpha unmixing (keeps matching green/blue objects inside photos solid), magenta/green spill suppression, **H.264 High `yuv420p` BT.709 `+faststart`**, and **48 kHz AAC** audio.
- **Mandatory Visual QA** — Runs `ffprobe` + 3×3 contact sheet inspection before delivery.

## Repository Layout

```text
Editor-Director-Skill/
├── SKILL.md                      # Main router skill & production rules
├── README.md                     # Overview, tool stack table & quick start
├── CREDITS.md                    # Full attributions & licenses
├── scripts/
│   ├── setup.sh                  # Safe, idempotent environment checker & installer
│   ├── pro_reel_compositor.py    # 3D CGI plate & motion compositor
│   ├── pro_audio_mix.py          # Stereo SFX + ducked music master (-14 LUFS)
│   ├── render.py / footage.py    # Storyboard engine & footage editor
│   └── inspect.sh                # Contact sheet QA generator
├── references/
│   ├── 3d-motion-stack.md        # Playbook for choosing 3D & editing engines
│   ├── one-shot-reel.md          # One-shot pro reel blueprint
│   └── craft/                    # Grading, captions, beat-sync, QA & sound guides
└── licenses/                     # Bundled upstream MIT license texts
```

## Credits & Licenses

See [`CREDITS.md`](CREDITS.md) and [`licenses/`](licenses/) for full attributions to every upstream project and contributor.
