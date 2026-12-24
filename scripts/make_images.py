#!/usr/bin/env python3
"""Cover image (1600x1200) for the promo portfolio. Poster/storyboard are
extracted from the finished MP4s with ffmpeg (see README)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_promo import get_base, draw_icon, font, GOLD, GOLDL, WHITE, MUTED, NAVY
from PIL import ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
w, h = 1600, 1200
img = get_base(w, h); d = ImageDraw.Draw(img)
d.rounded_rectangle([36, 36, w-36, h-36], radius=28, outline=GOLD+(160,), width=3)
draw_icon(d, "play", w//2, 330, 170, 1.2, 255)
def centre(text, y, f, fill):
    d.text(((w-d.textlength(text, font=f))/2, y), text, font=f, fill=fill)
centre("SAAD SOLUTIONS  •  SELF-PROMO SAMPLE", 585, font(True, 34), GOLDL)
centre("Promo Video for", 650, font(True, 84), WHITE)
centre("Saad Solutions", 752, font(True, 84), WHITE)
centre("AI Video Creation & Video Editing", 885, font(False, 46), MUTED)
centre("Vertical Reel + Horizontal  •  Captions  •  Original Music", 960, font(False, 36), MUTED)
# gold pill
txt = "SAMPLE / CONCEPT PROJECT"; f = font(True, 32)
bw = d.textlength(txt, font=f) + 72
d.rounded_rectangle([(w-bw)/2, 1040, (w+bw)/2, 1122], radius=41, fill=GOLD)
d.text(((w-d.textlength(txt, font=f))/2, 1062), txt, font=f, fill=NAVY)
os.makedirs(os.path.join(ROOT, "images"), exist_ok=True)
img.convert("RGB").save(os.path.join(ROOT, "images", "cover.png"))
print("cover.png written")
