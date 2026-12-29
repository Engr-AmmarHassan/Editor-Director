# One-Shot Pro Reel Blueprint

Deliver cinema-grade **9:16 vertical Reels / YouTube Shorts** in a **single prompt** — no multi-round hand-holding required.

## 1. Visual Quality Bar (3D CGI First)
- **Never** fake 3D with flat low-poly OpenCV/Matplotlib polygon boxes.
- Generate **cohesive photorealistic 3D CGI studio plates** (Octane / Cinema 4D / Unreal Engine 5 aesthetic) matching the exact script beats and aspect ratio (`9:16`), leaving clean dark negative space for typography and cards.
- Alternatively, pull verified CC0 3D models, HDRIs, and PBR textures from `references/public-assets.md` (e.g., Poly Haven, ambientCG, Kenney, Quaternius).
- Apply subtle Lanczos upscale + gentle unsharp pass (`1.24 / -0.24`) and smooth `1.04–1.12×` Ken Burns dolly motion so every plate feels alive and trims any edge borders automatically.

## 2. Voiceover Cleanup & Pacing
- Always inspect waveform/RMS energy before scoring scenes.
- Cut false starts, stumbles, repeated intros, and long pauses (`> 250 ms` tightened to `~90 ms` natural breaths).
- Lock visual scene transitions and SFX hits **to the exact word timestamps** of the tightened voice track.

## 3. Stereo Layered SFX Architecture (`-14 LUFS` / `-1.5 dBTP`)
Never ship a dry voiceover or thin mono beeps. Build a **true stereo** mix (`48 kHz`, equal-power L/R panning):
1. **Driving Music Bed (120 BPM):** Moody sidechain-pumped synth bass + stereo 16th-note airy arp + tight kick + off-beat crisp hi-hats. Duck aggressively (`~0.24×`) under active speech.
2. **Pre-Cut Reverse Suction Swells:** `0.30–0.38 s` rising filtered noise/tone leading directly into every major cut.
3. **Stereo Panning Whooshes:** Sweep left-to-right or right-to-left across headphones right across cut points.
4. **Impact & Tension Hits:** Sub-bass boom (`140→30 Hz` pitch drop + click transient) paired with bit-crushed digital **glitch bursts** on alert/error stamps.
5. **Micro-Foley & UI Feedback:** Camera-click latches on badge snaps, stereo rising **power-up sweeps** synced to before/after split wipes, and harmonic **chime chords** on positive payoffs and CTAs.
6. **Master Chain:** High-pass `65 Hz` → gentle compressor (`-16 dB`, `2.8:1`) → `loudnorm=I=-14:TP=-1.5:LRA=8`.

## 4. Pro-Edit Visual Polish Stack
- **Beat-reactive breathing:** Subtle exponential zoom pulse (`~1.4%`) on every kick beat (`0.50 s` at 120 BPM).
- **Whip-zoom cut transitions:** Short `0.07–0.11 s` radial zoom-blur punch out/in + subtle exposure flash on cuts.
- **RGB Chromatic Aberration Glitch Bursts:** `3–6` frames of horizontal R/B channel shift, slice tears, and faint scanlines synced strictly to alert/error glitch SFX.
- **Glassmorphic Cards with Diagonal Sheen:** Dark frosted rounded cards with glowing borders and an animated diagonal specular highlight sweeping across after landing.
- **Real Before/After Comparisons:** When comparing quality/resolution/settings, show the actual difference visually (e.g., downscaled blurry `720p` vs sharp `1080p` with an animated glowing divider beam and live rolling counter).
- **Vector Icons Only:** Draw crisp geometric checkmarks, `X` marks, and arrows directly with Pillow/SVG — never rely on Unicode symbols (`✕`) that may render as tofu boxes.

## 5. Universal Instagram Reels & YouTube Shorts Safe Zone (`1080×1920`)
Always keep critical elements strictly inside the unobstructed area across both apps:
- **Bottom UI Danger Zone (`y >= 1530`):** Avoid! Covered by username, caption description, audio ticker, and progress bar.
- **Right Action Button Rail (`x >= 930`, `y >= 1000`):** Avoid! Covered by Like, Comment, Share, Remix icons.
- **Top Header Danger Zone (`y <= 115`):** Avoid! Covered by status bar, Reels/Shorts title, and back/camera icons.
- **Safe Caption Placement:** Centered horizontally at `x = 540`, `cy ≈ 1405` (`y ≈ 1365–1450`, **465+ px clear** of the bottom edge), compact total width `<= 780 px`.
- **Top Progress Bar & Chapter Pill:** Start at `y = 118` and `y = 148`, horizontal margin `>= 72 px`.
- **QA Check:** Render a contact sheet with translucent red/orange overlay guides over those exact danger zones and inspect every frame before exporting.

## 6. Word-by-Word Highlighted Captions
- Display short readable phrases (3–6 words per chunk) synced to voice timing.
- Pop the **currently spoken word** inside a rounded highlight pill color-matched to the active scene's accent palette (choose dark ink on bright pills, white ink on dark pills for max contrast).
- Back every phrase with a dark frosted rounded pill (`alpha ≈ 212`) so captions remain crisp over bright highlights or motion.

## 7. Delivery Spec
- Container: MP4 (`+faststart`)
- Video: H.264 High, `1080×1920`, `30 fps` CFR, `yuv420p`, CRF `18`
- Audio: AAC-LC, `48 kHz`, stereo, `192 kbps`
- Loudness: `-14 LUFS` integrated, true peak `≤ -1.5 dBTP`
- Zero black frames, zero missing glyphs, zero edge watermarks.
