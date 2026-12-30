# Creative Direction Suite (Blueprint, Hooks, 10 Reel Styles & Anti-Slop Rules)

An original creative-direction layer that plugs into the existing Editor Director production pipeline. It adds structured ideation, 3-hook scripting, frame-by-frame production blueprints, 10 modular Reel styles, one-sentence quick-clip recipes, and strict anti-slop rules for AI video tools.

---

## 1. Director Intake & 3-Hook Scripting

When starting from a topic or raw brief (no finished script yet), run a compact intake before scripting:
- **Niche & audience:** Who is watching and what problem/curiosity stops their scroll?
- **Core payoff:** One concrete takeaway, reveal, or transformation by the final frame.
- **Format & tools:** Aspect ratio (`9:16` default for Reels/Shorts, `16:9` landscape, `4:3` cinema), length (`15–30s`), voiceover vs. music-only, and available footage/image/video generators.

Always write **3 distinct hook options** (first `1.5–2.0s`) and pick the strongest:
1. **Curiosity gap:** Raise an open question the viewer has to watch to close.
2. **Contrarian / verdict:** Lead with a sharp claim or comparison badge immediately.
3. **Visual payoff first:** Show the climax frame or dramatic before/after split on beat 1, then rewind or explain.

---

## 2. Frame-by-Frame Production Blueprint

Before rendering or prompting external video generators, lock a concise blueprint table covering:
- **Timecode / Beat:** Aligned to music BPM (e.g., `0.50s` grid at `120 BPM`).
- **Camera Path & Lens:** Focal feel (`24mm` wide, `35mm` story, `85mm` close-up), movement (dolly push-in, orbit, whip-zoom, locked symmetrical), and parallax notes.
- **Visual Event & Lighting:** Subject action, color temperature (cool shadows vs. warm key/rim light), material cues (glass, brushed metal, concrete, embers), and depth layers.
- **Typography & Graphics:** Exact on-screen phrase (`<= 7 words`), placement inside safe zone (`cy ≈ 1405` on `1080×1920`), and motion cue (mask reveal, beat pop, active-word highlight).
- **Audio & Foley Cue:** Voiceover emphasis, riser, whoosh, impact sub, glitch hit, click latch, or ambience.
- **Transition Out:** Cut type into the next shot (hard beat cut, flare-masked slam, match-position cut, directional whip blur).

---

## 3. 10 Modular Reel Editing Styles

Pick one style per project (or blend 1 primary + 1 proof beat):

1. **High-Retention Tech Explainer:** 3D CGI studio plates, rotating orbital rings, verdict badges, before/after split wipe, fast `120 BPM` bed, word-by-word accent pills.
2. **Cinematic Story Reel:** `24 fps` filmic pacing, subtle 35mm grain, teal/amber twilight grading, handheld push-ins, atmospheric particles, deep sub-bass swells.
3. **Kinetic Typography Promo:** Bold display type interacting with depth/camera motion, tight rhythmic cuts, high-contrast color flips on power words.
4. **Talking-Head Punch-In:** Silence cuts (`>250ms` trimmed to `~90ms`), subtle `1.0x ↔ 1.08x` punch-ins on emphasis, hook title card, Whisper word-level captions, CTA end card.
5. **Split-Screen Proof / Comparison:** Side-by-side or animated split wipe comparing raw vs. upgraded (`720p` vs. `1080p`, old vs. new), paired with a rising power-up sweep.
6. **Data-Story Chart Reveal:** One metric per beat, animated bar/line count-ups with **on-screen source label**, clean gridlines, subtle tick SFX on increments.
7. **3D Product Hero Showcase:** Studio rim-lit hero renders, slow yaw/pitch/roll parallax orbits, diagonal sheen sweeps, clean spec callouts.
8. **Minimalist Editorial Paper:** Calm negative space, serif/sans pairing, gentle mask reveals, warm paper texture, restrained tactile Foley.
9. **Fast Velocity Beat-Cut:** Speed-ramped action matched to kick/snare transients, directional motion blur, short RGB glitch accents strictly on drops.
10. **Documentary / Case-Study Breakdown:** Chapter pill chrome (`y >= 148`), timeline progression bar (`y = 118`), archival/B-roll zoom pans, restrained lower-third labels.

---

## 4. One-Sentence Quick-Clip Recipes

When the user asks for a single short motion-graphics clip from one sentence:
- **Kinetic Title Card (`2.5–3.5s`):** Mask reveal headline + subtle scale settle + accent underline sweep + soft whoosh/hit.
- **Counting Bar / Line Chart (`3.5–5.0s`):** Staggered ease-out bar growth or path draw + live number counter + source citation footer + light tick cadence.
- **Hero Stat Callout (`2.5–3.5s`):** Glassmorphic KPI card + diagonal sheen + vector icon + camera click latch.
- **CTA End Card (`2.0–3.0s`):** Horizon glow rise + clean button/handle + harmonic resolve chord.

---

## 5. Anti-Slop Rules for AI Video & Hybrid Compositing

When combining AI video generators (e.g., Flow/Veo) with local Python/FFmpeg compositing:
- **Start-Frame-Only beats Start+End morphing:** Never force Start + End Frame interpolation when two images have different head angles, framing, or lens focal lengths — models cheat halfway with jump-morphs where buildings shift or duplicate. Animate from **Start Frame ONLY**, then cut cleanly in your editor.
- **Match aspect ratio up front:** Generate in the exact target ratio (`9:16` vertical or `4:3`/`16:9` landscape). Avoid tight post-crops that slice off subjects or background context.
- **Lock rigid geometry in prompts:** Explicitly specify solid, architecturally rigid backgrounds, zero warping/melting/duplicating structures, consistent clothing/face identity, and natural lens parallax.
- **No ghostly double-exposures on climaxes:** Avoid long linear `addWeighted` crossfades between contrasting scenes (e.g., grey dust → orange fireball). Bridge with a **real ignition buildup** (screen-blended upper-sky glow) followed by a **fast flare-masked impact crossover (`~0.20–0.25s`)**.
- **Master audio & bitrate:** Normalize stereo mix to `-14 LUFS` / `-1.5 dBTP`, blend subtle original clip ambience under the music bed, and export crisp H.264 High Profile (`CRF 14–16`, `yuv420p`, AAC `192–256 kbps` `48kHz`, `+faststart`).
