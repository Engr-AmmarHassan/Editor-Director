#!/usr/bin/env python3
"""
Reusable building blocks for One-Shot Pro 9:16 Reels (1080x1920 @ 30fps).
Provides:
  - Smooth Ken Burns dolly sampling with zero black edges
  - Beat-reactive subtle breathing & whip-zoom radial cut blur
  - RGB chromatic aberration glitch bursts (deterministic seed)
  - Glassmorphic rounded cards with animated diagonal specular sheen sweeps
  - Crisp vector icons (checkmark, X, arrow) - zero missing-glyph tofu boxes
  - Word-by-word highlighted captions locked to IG Reels & YT Shorts safe zones
"""
import math
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1080, 1920

# Universal IG Reels + YT Shorts Safe-Zone constants (1080x1920)
SAFE_CAPTION_CY = 1405      # 465+ px clear of bottom UI (y >= 1530)
SAFE_TOP_BAR_Y = 118        # Clear of top status bar & Reels header (y <= 115)
SAFE_RIGHT_RAIL_X = 930     # Avoid like/comment/share rail (x >= 930, y >= 1000)

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def ease_out_cubic(x):
    x = clamp(x)
    return 1.0 - (1.0 - x) ** 3

def ease_out_expo(x):
    x = clamp(x)
    return 1.0 if x >= 1.0 else 1.0 - (2.0 ** (-10.0 * x))

def ease_in_out_cubic(x):
    x = clamp(x)
    return 4 * x * x * x if x < 0.5 else 1 - ((-2 * x + 2) ** 3) / 2

def ease_out_back(x, s=1.55):
    x = clamp(x)
    return 1.0 + (s + 1.0) * ((x - 1.0) ** 3) + s * ((x - 1.0) ** 2)

def sample_dolly(img_pre, zoom=1.06, pan_x=0.0, pan_y=0.0, shake_x=0.0, shake_y=0.0):
    ph, pw = img_pre.shape[:2]
    cw, ch = int(W / zoom), int(H / zoom)
    x0 = max(0, min(pw - cw, int(round(pw * 0.5 + pan_x + shake_x - cw * 0.5))))
    y0 = max(0, min(ph - ch, int(round(ph * 0.5 + pan_y + shake_y - ch * 0.5))))
    return cv2.resize(img_pre[y0:y0 + ch, x0:x0 + cw], (W, H), interpolation=cv2.INTER_LINEAR)

def apply_chroma_glitch(frame, intensity=1.0, seed=0):
    if intensity <= 0.02:
        return frame
    shift = int(round(16 * intensity))
    out = frame.copy()
    if shift > 0:
        out[:, shift:, 2] = frame[:, :-shift, 2]
        out[:, :-shift, 0] = frame[:, shift:, 0]
    rng = np.random.default_rng(seed)
    for _ in range(int(2 + 3 * intensity)):
        y0 = int(rng.integers(80, H - 140))
        bh = int(rng.integers(12, 46))
        dx = int(rng.integers(-28, 29) * intensity)
        if dx != 0:
            out[y0:y0 + bh] = np.roll(out[y0:y0 + bh], dx, axis=1)
    if intensity > 0.35:
        out[::6] = (out[::6].astype(np.float32) * (1.0 - 0.18 * intensity)).astype(np.uint8)
    return out

def apply_radial_zoom_blur(frame, strength=0.0):
    if strength <= 0.02:
        return frame
    acc = frame.astype(np.float32) * 0.52
    for idx, wgt in enumerate((0.28, 0.20)):
        s = 1.0 + strength * (0.045 * (idx + 1))
        nh, nw = int(H * s), int(W * s)
        z = cv2.resize(frame, (nw, nh), interpolation=cv2.INTER_LINEAR)
        y0, x0 = (nh - H) // 2, (nw - W) // 2
        acc += z[y0:y0 + H, x0:x0 + W].astype(np.float32) * wgt
    return np.clip(acc, 0, 255).astype(np.uint8)

def draw_glass_card(overlay, box, radius=34, fill=(14, 16, 24, 192), border=(255, 255, 255, 48), border_w=3, sheen_pos=None):
    x0, y0, x1, y1 = [int(v) for v in box]
    ImageDraw.Draw(overlay, "RGBA").rounded_rectangle((x0, y0, x1, y1), radius=radius, fill=fill, outline=border, width=border_w)
    if sheen_pos is not None and -0.3 < sheen_pos < 1.3:
        cw, ch = x1 - x0, y1 - y0
        if cw > 20 and ch > 20:
            sheen = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
            sx = int(cw * sheen_pos)
            ImageDraw.Draw(sheen, "RGBA").polygon([(sx - 70, 0), (sx + 35, 0), (sx - 85, ch), (sx - 190, ch)], fill=(255, 255, 255, 42))
            mask = Image.new("L", (cw, ch), 0)
            ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw, ch), radius=radius, fill=255)
            out = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
            out.paste(sheen, (0, 0), mask)
            overlay.alpha_composite(out, (x0, y0))

def draw_vector_check(draw, cx, cy, size, color_rgba, width=10):
    draw.line([(cx - size * 0.42, cy + size * 0.02), (cx - size * 0.12, cy + size * 0.34), (cx + size * 0.44, cy - size * 0.32)],
              fill=color_rgba, width=width, joint="curve")

def draw_vector_x(draw, cx, cy, size, color_rgba, width=10):
    d = size * 0.36
    draw.line([(cx - d, cy - d), (cx + d, cy + d)], fill=color_rgba, width=width)
    draw.line([(cx + d, cy - d), (cx - d, cy + d)], fill=color_rgba, width=width)

def draw_safezone_caption(overlay, phrase, progress, font, accent_rgb, alpha=1.0, cy=SAFE_CAPTION_CY):
    words = phrase.split()
    if not words or alpha <= 0.01:
        return
    active_idx = min(len(words) - 1, int(clamp(progress, 0.0, 0.999) * len(words)))
    d = ImageDraw.Draw(overlay, "RGBA")
    space_w = 14
    widths = [d.textbbox((0, 0), w, font=font)[2] - d.textbbox((0, 0), w, font=font)[0] for w in words]
    total_w = sum(widths) + space_w * (len(words) - 1)
    d.rounded_rectangle(
        (int(W * 0.5 - total_w * 0.5 - 28), int(cy - 38), int(W * 0.5 + total_w * 0.5 + 28), int(cy + 42)),
        radius=26, fill=(8, 10, 16, int(212 * alpha)), outline=(255, 255, 255, int(46 * alpha)), width=2,
    )
    cx = W * 0.5 - total_w * 0.5
    lum = 0.299 * accent_rgb[0] + 0.587 * accent_rgb[1] + 0.114 * accent_rgb[2]
    for idx, w in enumerate(words):
        bb = d.textbbox((0, 0), w, font=font)
        wy = int(cy - (bb[3] - bb[1]) * 0.5 - bb[1])
        if idx == active_idx:
            d.rounded_rectangle((int(cx - 9), int(cy - 28), int(cx + widths[idx] + 9), int(cy + 28)),
                                radius=14, fill=(*accent_rgb, int(215 * alpha)))
            tcol = (10, 12, 18, int(255 * alpha)) if lum > 155 else (255, 255, 255, int(255 * alpha))
            d.text((int(cx - bb[0]), wy), w, font=font, fill=tcol)
        else:
            d.text((int(cx - bb[0]), wy), w, font=font, fill=(240, 244, 255, int(225 * alpha)))
        cx += widths[idx] + space_w

def overlay_safezone_qa_guides(pil_img):
    """Draw translucent IG Reels / YT Shorts UI danger-zone guides for visual QA only."""
    tw, th = pil_img.size
    sx, sy = tw / W, th / H
    guide = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    gd = ImageDraw.Draw(guide, "RGBA")
    gd.rectangle((0, int(1530 * sy), tw, th), fill=(255, 40, 60, 72))
    gd.rectangle((int(SAFE_RIGHT_RAIL_X * sx), int(1000 * sy), tw, int(1530 * sy)), fill=(255, 160, 40, 62))
    gd.rectangle((0, 0, tw, int(115 * sy)), fill=(255, 40, 60, 58))
    return Image.alpha_composite(pil_img.convert("RGBA"), guide).convert("RGB")
