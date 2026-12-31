# 3D Motion Graphics & Video Editing Stack Playbook

Use this quick selector so the agent picks the **one best tool** instead of mixing overlapping editors.

## 1. Pick the Right 3D / Motion Graphics Engine

| Goal | Choose | Why |
| :--- | :--- | :--- |
| **Beat-synced Reels, product promos, kinetic typography** | **HyperFrames** + **HyperFrames Motion Reel** | Apache-2.0, HTML/GSAP/SVG/Canvas, ~450 ready-made blocks, renders crisp 60 fps MP4s with zero commercial license fees. |
| **Recreate a viral reference video with your own brand** | **OpenMotion** (`Motion.md`) | 300+ shot-by-shot Markdown templates; breaks down timing, pacing, and transitions automatically. |
| **Real photorealistic 3D product orbits, glass/metal lighting** | **Blender MCP + blender-skills** | Executes Python inside Blender for `turntable`, `dolly-rotate`, `crane-shot`, and Poly Haven HDRIs — exports ProRes 4444 with alpha. |
| **Code-driven 3D objects, cubes, UI cards, parallel cloud renders** | **Revideo** | MIT-licensed TypeScript engine with zero-dep core, custom orthographic 3D projection, and headless worker rendering. |
| **React/TypeScript SaaS launch trailers & dynamic data** | **Remotion** (`claude-remotion-skill`) | Mature React ecosystem + built-in frame-check QA loop. *(Check license if for-profit with 4+ staff.)* |
| **Math, science, diagrams, voiceover-synced explainers** | **Manim Community** or **Motion Canvas** | Manim excels at 3D math/geometry in Python; Motion Canvas gives a real-time TypeScript editor synced to audio waveforms. |

## 2. Pick the Right Video Editor / Compositor

| Goal | Choose | Why |
| :--- | :--- | :--- |
| **Collaborative edits, pointing at a frame, `.cube` LUT color grading** | **OpenFilm** | Human + agent share one live project file; overrides survive agent rewrites. |
| **CapCut-style timeline, text-based cutting, local AI dubbing / `rembg`** | **OpenCut / OpenCut-AI** | Runs completely locally on your machine with Whisper word timestamps and smart filler cuts. |
| **Batch trims, chroma keying, codec fixes (HEVC 10-bit → H.264), audio loudness** | **FFmpeg + Python (`cv2`)** | Fastest, lossless/low-loss, deterministic, works even with zero internet. |

## 3. Recommended Multi-Tool Pipeline (Best Results)

1. **Generate 3D / hero plates** → Blender MCP (ProRes alpha) or AI image/video generator.
2. **Animate kinetic type, cards & transitions** → HyperFrames or OpenMotion (60 fps).
3. **Assemble, grade, caption & cut** → OpenFilm or OpenCut.
4. **Master & verify** → FFmpeg (`ebur128`, H.264 High `yuv420p`, BT.709, `+faststart`) + 3×3 contact sheet visual inspection.
