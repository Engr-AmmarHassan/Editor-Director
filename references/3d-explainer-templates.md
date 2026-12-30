# 3D Explainer Scenes, Kinetic Type & Transition Playbook

Modular templates for building high-craft 3D motion explainers, promos, and hybrid CGI Reels using Python/OpenCV/Pillow, HTML/Canvas, or AI-generated studio plates — without relying on crude low-poly software boxes.

---

## 1. Reusable 3D Scene Archetypes

| Archetype | Camera Motion | Visual Layers | Best Use |
|---|---|---|---|
| **Orbiting Hero Plate** | Slow `yaw`/`pitch`/`roll` 3D homography tilt on overscanned canvas (`BORDER_REFLECT_101`) | Subject plate + depth-parallax particles + tilted orbital energy rings with glowing comet nodes | Opening hook, product/console/hardware showcase |
| **Glassmorphic Verdict Stack** | Perspective card flip-in + gentle float | Translucent frosted card + crisp vector checkmark / `X` + diagonal specular sheen sweep | Pros/cons, myth vs. fact, spec verdicts |
| **Before / After Split Wipe** | Locked camera with animated vertical divider | Left raw/low-res state vs. right enhanced/sharp state + label pills + rising sweep SFX | Upscaling, grading, redesign proofs |
| **Macro Detail Reveal** | Slow optical push-in with shallow DOF vignette | High-res macro render + floating callout line + subtle highlight pulse | Chips, sensors, textures, UI micro-interactions |
| **Layered Depth Stage** | Multi-plane parallax drift (`bg 0.3x`, `mid 0.7x`, `fg 1.2x`) | Separated sky/background, hero silhouette, drifting dust/sparks foreground | Storytelling, VFX climaxes, cinematic Reels |
| **Horizon CTA End Card** | Gentle upward tilt / scale settle | Warm rising glow gradient + crisp headline + handle/action badge | Closing frame (`2–3s`) |

---

## 2. Kinetic Typography & Layout Safety

- **Hierarchy:** Keep headlines `<= 7 words`. Pair one bold display face (e.g., Space Grotesk, Bebas Neue, Inter Display) with one clean secondary caption weight.
- **Motion discipline:** Reveal text with directional masks or spring ease-out (`t * t * (3 - 2 * t)`), never sluggish linear fades. Highlight the active spoken word with a high-contrast accent pill.
- **Universal safe zones (`1080×1920` Reels / Shorts / TikTok):**
  - Captions center: **`cy ≈ 1405`** (`465+ px` clear of bottom UI).
  - Compact width: **`<= 800 px`** (clear of right action-button rail `x >= 930, y >= 1000`).
  - Top chrome: progress bar **`y = 118`**, chapter pill **`y = 148`** (clear of top header `y <= 115`).
- **Vector icons over Unicode:** Draw checkmarks, `X` marks, arrows, and badges as crisp vector shapes — never trust Unicode symbols (like `✕`) that render as missing-glyph tofu boxes on some Linux fonts.

---

## 3. Seamless Transition Playbook

- **Ignition / Energy Bridge:** When cutting from a calm/dusty shot to a fiery/bright shot, screen-blend the incoming glow softly in the background for `0.6–1.0s` before the cut so the energy feels physically motivated.
- **Flare-Masked Impact Slam (`0.20–0.25s`):** Peak a brief warm/white flash right at the midpoint of a fast cut to hide frame differences cleanly without ghostly translucency.
- **Directional Whip-Zoom Blur:** Scale push (`1.0 → 1.18`) paired with radial/directional blur across `4–6 frames` on fast beat transitions.
- **RGB Chromatic Glitch Hit:** Brief horizontal R/B channel offset (`8–14 px`, exponential decay `e^-7t`) strictly on tension beats or explosion impacts.
- **Hard Beat Cut:** When camera angle and lighting shift intentionally, cut cleanly on the exact kick/snare transient.

---

## 4. Sound-to-Action Cue Matrix

| Visual Event | Layered Stereo SFX | Placement |
|---|---|---|
| Cut / whip-zoom | Equal-power L→R or R→L air whoosh | Peak right on cut frame |
| Pre-climax buildup | Reverse suction riser + low tectonic rumble | `0.8–3.5s` leading into impact |
| Title / badge stamp | Crisp click latch + subtle soft sub thud | Exact frame card locks |
| Error / warning verdict | Short bit-crushed glitch burst | Synced to red `X` / chromatic hit |
| Before/after split wipe | Stereo rising power-up synth sweep | Full duration of wipe travel |
| Explosion / drop climax | Sub-bass sine drop (`100Hz → 26Hz`) + transient crack + roaring stereo air rush | Exact impact frame, decaying naturally |

---

## 5. Mandatory Pre-Delivery QA Check

Before delivering any rendered video:
1. Verify with `ffprobe`: resolution, constant fps, `yuv420p`, stereo `48kHz` AAC, `+faststart`, and exact duration.
2. Render a multi-frame QA contact sheet sampling **every shot and every transition midpoint**.
3. Inspect visually for: black borders/overscan slips, tofu glyphs, safe-zone overlaps, double-exposed/ghostly crossfades, and clipped highlights. Fix and re-inspect before handing off.
