"""Draw promo.png (1600x900) for the GoBull.ai waitlist quote post.

Pure PIL: dark green backdrop, faint chart grid, rising candlesticks,
a geometric bull head, and the offer in big type. Run: python3 make_promo.py
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 900
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

BG_TOP = (4, 26, 16)
BG_BOT = (2, 12, 8)
GREEN = (46, 230, 140)
GREEN_D = (18, 120, 74)
WHITE = (245, 250, 247)
MUTED = (168, 205, 185)
GOLD = (255, 199, 64)

img = Image.new("RGB", (W, H), BG_BOT)
d = ImageDraw.Draw(img, "RGBA")

# vertical gradient
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)],
           fill=tuple(int(BG_TOP[i] + (BG_BOT[i] - BG_TOP[i]) * t) for i in range(3)))

# faint chart grid
for x in range(0, W, 100):
    d.line([(x, 0), (x, H)], fill=(46, 230, 140, 22), width=1)
for y in range(0, H, 100):
    d.line([(0, y), (W, y)], fill=(46, 230, 140, 22), width=1)

# rising candlesticks, right half, behind the bull
candles = [(1050, 600, 520), (1150, 560, 465), (1250, 515, 405),
           (1350, 465, 340), (1450, 410, 270)]
for cx, lo, hi in candles:
    d.line([(cx, lo + 40), (cx, hi - 40)], fill=(46, 230, 140, 110), width=6)
    d.rounded_rectangle([cx - 30, hi, cx + 30, lo], radius=8,
                        fill=(24, 160, 96, 150))
# trend line + arrowhead over the candles
pts = [(1000, 650), (1120, 575), (1240, 500), (1360, 410), (1490, 285)]
d.line(pts, fill=GREEN, width=10, joint="curve")
d.polygon([(1490, 285), (1428, 292), (1470, 340)], fill=GREEN)

# geometric bull head, lower right
cx, cy = 1240, 515
# horns: thick arcs sweeping out and up
d.arc([cx - 300, cy - 300, cx - 40, cy - 40], start=95, end=300,
      fill=WHITE, width=34)
d.arc([cx + 40, cy - 300, cx + 300, cy - 40], start=240, end=85,
      fill=WHITE, width=34)
# ears
d.polygon([(cx - 150, cy - 60), (cx - 235, cy - 15), (cx - 140, cy + 15)],
          fill=GREEN_D)
d.polygon([(cx + 150, cy - 60), (cx + 235, cy - 15), (cx + 140, cy + 15)],
          fill=GREEN_D)
# head: tapered polygon, wide brow to narrow muzzle
d.polygon([(cx - 155, cy - 130), (cx + 155, cy - 130), (cx + 105, cy + 90),
           (cx + 62, cy + 190), (cx - 62, cy + 190), (cx - 105, cy + 90)],
          fill=(10, 74, 46))
d.polygon([(cx - 155, cy - 130), (cx + 155, cy - 130), (cx + 128, cy - 30),
           (cx - 128, cy - 30)], fill=(16, 105, 63))
# eyes, angled and determined
d.polygon([(cx - 105, cy - 5), (cx - 48, cy + 12), (cx - 55, cy + 32),
           (cx - 100, cy + 20)], fill=GOLD)
d.polygon([(cx + 105, cy - 5), (cx + 48, cy + 12), (cx + 55, cy + 32),
           (cx + 100, cy + 20)], fill=GOLD)
# muzzle + nostrils + nose ring
d.rounded_rectangle([cx - 66, cy + 118, cx + 66, cy + 196], radius=26,
                    fill=(20, 128, 78))
d.ellipse([cx - 42, cy + 142, cx - 14, cy + 170], fill=(4, 40, 24))
d.ellipse([cx + 14, cy + 142, cx + 42, cy + 170], fill=(4, 40, 24))
d.arc([cx - 34, cy + 168, cx + 34, cy + 238], start=15, end=165,
      fill=GOLD, width=9)

def text(xy, s, size, fill, font=BOLD, anchor="la"):
    d.text(xy, s, font=ImageFont.truetype(font, size), fill=fill, anchor=anchor)

# kicker pill
pill = "GOBULL.AI  ·  WAITLIST OPEN"
pf = ImageFont.truetype(BOLD, 34)
pw = d.textlength(pill, font=pf)
d.rounded_rectangle([72, 64, 72 + pw + 56, 132], radius=34, fill=GREEN)
d.text((72 + 28, 98), pill, font=pf, fill=(3, 30, 18), anchor="lm")

# headline
text((72, 172), "YOUR FEES,", 98, WHITE)
text((72, 288), "BACK IN STOCK.", 98, GREEN)
text((76, 448), "Up to 2% StockBack on every trade", 46, MUTED, font=REG)

# offer chips
chips = [("FREE MYSTERY STOCK BOX", GOLD), ("$300,000 WAITLIST REWARDS", WHITE)]
y = 536
for label, color in chips:
    f = ImageFont.truetype(BOLD, 40)
    w = d.textlength(label, font=f)
    d.rounded_rectangle([72, y, 72 + w + 52, y + 78], radius=18,
                        outline=color, width=4)
    d.text((72 + 26, y + 39), label, font=f, fill=color, anchor="lm")
    y += 104

# bottom bar: where to join
d.rectangle([0, H - 118, W, H], fill=GREEN)
text((72, H - 59), "Join the waitlist:", 44, (3, 30, 18), anchor="lm")
text((500, H - 59), "gobull.ai/waitlist", 58, (3, 30, 18), anchor="lm")
text((W - 56, H - 59), "stocks · crypto · predictions", 30, (3, 30, 18),
     font=REG, anchor="rm")

img.save("promo.png")
print("wrote promo.png", img.size)
