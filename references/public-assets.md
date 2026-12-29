# Curated Public & Free Assets Library

Verified public, CC0, and royalty-free sources an AI editor can use for **3D CGI, HDRIs, textures, sound effects, motion overlays, and typography**. Always confirm the exact license on the individual item page before commercial use.

## 1. 3D Models, HDRIs & PBR Textures
| Source | URL | Best For | License |
|---|---|---|---|
| **Poly Haven** | https://polyhaven.com/ | 1K–16K HDRIs, seamless PBR textures, photorealistic 3D models (`.blend`, `glTF`) | CC0 (no attribution, commercial OK) |
| **ambientCG** | https://ambientcg.com/ | 2,000+ procedural & scanned PBR materials, HDRIs, decals | CC0 1.0 |
| **Kenney** | https://kenney.nl/assets | Thousands of stylized low-poly 3D kits & props (GLB) | CC0 |
| **Quaternius** | https://quaternius.com/ | Rigged low-poly characters, environments, props (`glTF`) | Check per-pack license file (typically CC0) |
| **Sketchfab (Poly Haven & CC0 tags)** | https://sketchfab.com/tags/polyhaven | Huge catalog of downloadable 3D models | Mixed — check item license (CC0 / CC BY / never CC BY-NC for commercial) |
| **3DTextures.me** | https://3dtextures.me/ | Stylized 1K PBR materials with displacement maps | CC0 |
| **Meshy Free Texture Library** | https://www.meshy.ai/blog/best-free-texture-sites | Free seamless 4K PBR texture packs comparison & links | CC0 |

> **Rule:** For hero product/tech Reels where exact studio lighting and speed matter, generate cohesive photorealistic 3D CGI stills (`9:16`) first rather than rendering crude geometric boxes in Python/OpenCV.

## 2. Sound Effects (SFX) & Audio Libraries
| Source | URL | Best For | License Notes |
|---|---|---|---|
| **Mixkit Free SFX** | https://mixkit.co/free-sound-effects/ | Whooshes, cinematic impacts, risers, alerts, UI clicks, tech hums | Mixkit free license (no signup required) |
| **Sonniss GameAudioGDC Archive** | https://sonniss.com/gameaudiogdc/ | Huge multi-GB annual pro studio SFX bundles (royalty-free, commercial OK) | Free for media production; no attribution; **no AI/ML training** |
| **ZapSplat (CC0 collection)** | https://www.zapsplat.com/license-type/cc0-1-0-universal/ | Large CC0-filtered catalog of transitions, foley, impacts | CC0 1.0 Universal (no attribution on CC0 items) |
| **RouteNote CC0 SFX** | https://licensing.routenote.com/collection/cc0-free-sound-effects | Curated CC0 SFX clips | CC0 |
| **Freesound** | https://freesound.org/ | Massive community SFX archive with API | Per-sound license (filter strictly for `CC0` or `CC-BY`) |
| **YouTube Audio Library** | Inside YouTube Studio | Categorized SFX + background music | Platform terms apply (check attribution flag) |

> **Rule:** When offline or in a sandbox without downloads, synthesize crisp stereo SFX directly using `scripts/pro_audio_mix.py` (equal-power panning whooshes, reverse suction swells, glitch bursts, sub impacts, power-up sweeps, chord chimes).

## 3. Motion Graphics, Overlays & Light Leaks
| Source | URL | Best For | Format |
|---|---|---|---|
| **LottieFiles Motion Graphics** | https://lottiefiles.com/free-animations/motion-graphics | Animated infographics, title badges, UI elements, loops | Lottie JSON, MP4, GIF, SVG |
| **LottieFiles Transitions** | https://lottiefiles.com/free-animations/transitions | Smooth animated transitions & state changes | Lottie JSON, MP4, GIF |
| **Pexels Light Leaks** | https://www.pexels.com/search/videos/light%20leak/ | Free 4K light leak video overlays (composite with `Screen`/`Add`) | MP4 |
| **RocketStock / StudioBinder Free Light Leaks** | https://www.studiobinder.com/blog/light-leak-overlay-download/ | Round-up of free 4K light leak & film burn overlay packs | MP4 / MOV |

## 4. Open-Source Typography (Google Fonts)
| Font | URL | Best For |
|---|---|---|
| **Space Grotesk** | https://fonts.google.com/specimen/Space+Grotesk | Tech/AI/gaming headlines & crisp geometric captions |
| **Bebas Neue** | https://fonts.google.com/specimen/Bebas+Neue | High-impact condensed vertical Reel titles & hook slams |
| **Inter / InterDisplay** | Installed on many Linux sandboxes (`/usr/share/fonts/opentype/inter/`) | Clean modern UI cards, badges, word-highlight captions |
| **Noto Sans / Noto Nastaliq Urdu** | https://fonts.google.com/ | Multilingual captions (Urdu, Arabic, Hindi, Latin) |

## Quick License Checklist Before Shipping
- [ ] **CC0**: Safe for commercial & personal use, no credit required.
- [ ] **CC BY**: Safe for commercial use — **include creator credit**.
- [ ] **CC BY-NC**: Personal/non-commercial only — **skip for monetized or client videos**.
- [ ] **No redistribution / no AI training**: Check Sonniss / ShareTextures rules before bundling raw assets into repos or training pipelines.
