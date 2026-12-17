#!/usr/bin/env python3
"""Brewed to Perfection: a sleepy owl barista's first latte art.

Deterministic flat illustration drawn with PIL. The comedy is in the
payoff: a careful, half-asleep pour that produces one gloriously
crooked heart.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024

# Palette: warm morning cafe
WALL = (250, 226, 190)
WALL_D = (243, 205, 160)
ARCH = (255, 240, 214)
WOOD = (146, 92, 58)
WOOD_D = (116, 68, 42)
OWL = (146, 96, 62)
OWL_D = (110, 68, 42)
OWL_L = (184, 132, 88)
CREAM = (255, 241, 214)
APRON = (74, 128, 118)
APRON_D = (52, 98, 90)
INK = (62, 40, 30)
COFFEE = (96, 54, 34)
MILK = (255, 252, 244)
MUG = (205, 84, 66)
MUG_D = (170, 60, 48)
STEEL = (196, 205, 212)
STEEL_D = (140, 152, 162)
PINK = (244, 164, 150)


def font(size, bold=True):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def heart_points(cx, cy, scale, tilt_deg, squash=0.62, lopsided=1.0):
    """Parametric heart, squashed for the coffee-surface perspective,
    rotated, and made lopsided (one lobe bigger) for the crooked payoff."""
    pts = []
    tilt = math.radians(tilt_deg)
    for i in range(90):
        t = 2 * math.pi * i / 90
        x = 16 * math.sin(t) ** 3
        y = (13 * math.cos(t) - 5 * math.cos(2 * t)
             - 2 * math.cos(3 * t) - math.cos(4 * t))
        if x > 0:
            x *= lopsided  # right lobe swells: charmingly wrong
        x, y = x * scale, -y * scale * squash
        rx = x * math.cos(tilt) - y * math.sin(tilt)
        ry = x * math.sin(tilt) + y * math.cos(tilt)
        pts.append((cx + rx, cy + ry))
    return pts



def main():
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- cafe background -------------------------------------------------
    d.rectangle([0, 560, W, H], fill=WALL_D)
    # big arched window behind the owl, morning light
    d.rounded_rectangle([252, 60, 772, 640], radius=260, fill=ARCH)
    d.rounded_rectangle([252, 60, 772, 640], radius=260, outline=(222, 178, 128), width=14)
    d.line([512, 70, 512, 640], fill=(222, 178, 128), width=10)
    d.line([262, 360, 762, 360], fill=(222, 178, 128), width=10)
    d.ellipse([668, 92, 740, 164], fill=(255, 205, 110))  # low sun
    # hanging lamps
    for lx in (150, 874):
        d.line([lx, 0, lx, 120], fill=INK, width=7)
        d.polygon([(lx - 62, 196), (lx + 62, 196), (lx + 30, 118), (lx - 30, 118)], fill=APRON)
        d.ellipse([lx - 26, 188, lx + 26, 232], fill=(255, 214, 130))
    # menu board, left
    d.rounded_rectangle([56, 300, 216, 520], radius=16, fill=(74, 58, 48))
    d.text((136, 332), "MENU", font=font(34), fill=CREAM, anchor="mm")
    for i, wline in enumerate((110, 84, 98)):
        y = 392 + i * 44
        d.line([86, y, 86 + wline, y], fill=(232, 214, 186), width=9)
        d.ellipse([196, y - 6, 208, y + 6], fill=(255, 205, 110))
    # shelf with cups, right
    d.rectangle([806, 452, 972, 470], fill=WOOD)
    for i, c in enumerate((MUG, APRON, (240, 178, 84))):
        x = 824 + i * 52
        d.rounded_rectangle([x, 404, x + 40, 452], radius=8, fill=c)
        d.arc([x + 30, 412, x + 56, 444], -70, 70, fill=c, width=8)

    # ---- owl body ---------------------------------------------------------
    # ear tufts (one flops: he just woke up)
    d.polygon([(338, 252), (322, 158), (424, 200)], fill=OWL_D)
    d.polygon([(686, 252), (720, 182), (600, 200)], fill=OWL_D)
    # body
    d.ellipse([286, 176, 738, 830], fill=OWL)
    # messy head feathers: little strokes sticking out
    for (x, y, dx, dy) in [(470, 182, -14, -44), (512, 176, 4, -52),
                           (552, 184, 26, -40), (430, 196, -34, -30),
                           (596, 198, 40, -24)]:
        d.line([x, y, x + dx, y + dy], fill=OWL_D, width=13)
    # belly
    d.ellipse([378, 470, 646, 812], fill=CREAM)
    # face discs
    d.ellipse([340, 238, 512, 470], fill=CREAM)
    d.ellipse([512, 238, 684, 470], fill=CREAM)
    # speckles on the brow
    for (x, y) in [(410, 262), (452, 248), (580, 250), (622, 266)]:
        d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=OWL_L)

    # droopy brows, sagging at the outer ends: barely awake
    d.line([(390, 306), (430, 292), (470, 300)], fill=OWL_D, width=11, joint="curve")
    d.line([(554, 300), (598, 290), (642, 308)], fill=OWL_D, width=11, joint="curve")
    # left eye: shut, a sleepy downward curve with lashes
    d.arc([382, 316, 478, 396], 15, 165, fill=INK, width=13)
    for (x, y, dx) in [(398, 372, -14), (430, 384, 0), (462, 372, 14)]:
        d.line([x, y, x + dx, y + 24], fill=INK, width=9)
    # right eye: half-mast, pupil dragged down-right toward the mug
    d.ellipse([548, 316, 648, 416], fill=(255, 255, 255))
    d.ellipse([590, 366, 634, 410], fill=INK)
    d.ellipse([600, 372, 614, 386], fill=(255, 255, 255))
    # heavy eyelid sagging past the halfway line, lashes drooping off it
    d.pieslice([544, 308, 652, 434], 180, 360, fill=OWL_L)
    d.arc([544, 308, 652, 434], 180, 360, fill=INK, width=9)
    d.line([544, 371, 652, 371], fill=INK, width=9)
    for (x, y, dx) in [(618, 374, 10), (642, 368, 16)]:
        d.line([x, y, x + dx, y + 18], fill=INK, width=8)
    # under-eye bags: the night shift wrote these
    d.arc([400, 380, 460, 412], 25, 155, fill=(196, 150, 110), width=6)
    d.arc([568, 390, 630, 422], 25, 155, fill=(196, 150, 110), width=6)
    # beak, small and slightly open in concentration
    d.polygon([(486, 408), (538, 408), (512, 452)], fill=(240, 164, 60))
    d.polygon([(496, 436), (528, 436), (512, 458)], fill=(196, 110, 44))
    # blush
    d.ellipse([352, 410, 424, 452], fill=PINK + (170,))
    d.ellipse([604, 410, 676, 452], fill=PINK + (170,))
    # sleepy Zzz drifting up-left
    for (x, y, s) in [(300, 210, 44), (252, 150, 60), (196, 78, 80)]:
        d.text((x, y), "z", font=font(s), fill=(120, 96, 130), anchor="mm")

    # ---- apron -------------------------------------------------------------
    d.polygon([(408, 520), (616, 520), (664, 820), (360, 820)], fill=APRON)
    d.polygon([(408, 520), (616, 520), (628, 596), (396, 596)], fill=APRON_D)
    # neck straps
    d.line([428, 524, 462, 452], fill=APRON_D, width=22)
    d.line([596, 524, 562, 452], fill=APRON_D, width=22)
    # waist ties
    d.line([372, 640, 300, 686], fill=APRON_D, width=18)
    d.line([652, 640, 724, 686], fill=APRON_D, width=18)
    # pocket with a tiny spoon
    d.rounded_rectangle([404, 690, 508, 796], radius=18, fill=APRON_D)
    d.line([472, 700, 494, 642], fill=STEEL_D, width=12)
    d.ellipse([480, 618, 512, 652], fill=STEEL)
    # heart patch on the chest: straight, unlike the latte
    d.polygon(heart_points(512, 548, 1.7, 0, squash=1.0), fill=(255, 205, 110))

    # left wing resting on the counter
    d.ellipse([262, 536, 398, 792], fill=OWL_D)
    for i in range(3):
        d.arc([288 + i * 8, 592 + i * 52, 384 - i * 8, 706 + i * 52],
              300, 80, fill=OWL, width=9)

    # ---- counter -----------------------------------------------------------
    d.rectangle([0, 806, W, H], fill=WOOD)
    d.rectangle([0, 806, W, 836], fill=WOOD_D)
    for x in range(60, W, 170):
        d.line([x, 852, x + 90, 852], fill=WOOD_D, width=7)

    # ---- mug with the crooked heart ---------------------------------------
    mug_x, mug_y = 640, 700  # centre of the coffee surface
    # saucer
    d.ellipse([mug_x - 196, 902, mug_x + 196, 962], fill=(255, 241, 214))
    d.ellipse([mug_x - 196, 902, mug_x + 196, 962], outline=(222, 190, 150), width=6)
    # mug body
    d.rounded_rectangle([mug_x - 150, mug_y, mug_x + 150, 928], radius=42, fill=MUG)
    d.rectangle([mug_x - 150, mug_y, mug_x + 150, mug_y + 60], fill=MUG)
    d.rounded_rectangle([mug_x - 150, 856, mug_x + 150, 928], radius=42, fill=MUG_D)
    d.rectangle([mug_x - 150, 856, mug_x + 150, 892], fill=MUG)
    # handle
    d.arc([mug_x + 68, mug_y + 42, mug_x + 222, mug_y + 202], -82, 82, fill=MUG, width=38)
    # coffee surface
    d.ellipse([mug_x - 150, mug_y - 62, mug_x + 150, mug_y + 62], fill=COFFEE)
    d.ellipse([mug_x - 150, mug_y - 62, mug_x + 150, mug_y + 62],
              outline=(255, 241, 214), width=10)
    # crema ring
    d.ellipse([mug_x - 128, mug_y - 50, mug_x + 128, mug_y + 50],
              outline=(196, 138, 92), width=12)
    # THE heart, the payoff: clearly a heart, gloriously crooked. Tilted
    # 17 degrees with the right lobe swollen and the tail swung off-centre,
    # but notch and tail stay readable at thumbnail size. A thin caramel
    # outline keeps the milk edge crisp against the crema ring.
    heart = heart_points(mug_x - 2, mug_y + 2, 3.95, 17, squash=0.70,
                         lopsided=1.18)
    d.polygon(heart, fill=MILK)
    d.line(heart + [heart[0]], fill=(214, 164, 116), width=4, joint="curve")
    # stray milk that missed the heart, for honesty: one blob, one dot
    d.ellipse([mug_x - 126, mug_y + 20, mug_x - 100, mug_y + 37], fill=MILK)
    d.ellipse([mug_x - 96, mug_y + 38, mug_x - 82, mug_y + 48], fill=MILK)

    # ---- pitcher + pour -----------------------------------------------------
    # right wing reaching out to hold the pitcher
    d.polygon([(640, 548), (768, 462), (812, 536), (684, 636)], fill=OWL_D)
    for i in range(3):
        d.line([692 + i * 38, 596 - i * 24, 728 + i * 38, 626 - i * 24],
               fill=OWL, width=9)
    # milk stream: a thin careful ribbon from spout to the heart's notch
    stream = [(664, 548), (656, 606), (652, 660)]
    d.line(stream, fill=MILK, width=13, joint="curve")
    d.ellipse([642, 654, 664, 670], fill=MILK)  # tiny landing ripple
    # pitcher: classic milk jug tipped toward the mug, spout low-left.
    # handle first so the body overlaps its roots
    d.arc([764, 474, 892, 620], -82, 82, fill=STEEL_D, width=24)
    # body: narrow base, swelling belly, slanted mouth
    d.polygon([(648, 534), (706, 448), (842, 478), (828, 590),
               (776, 642), (700, 634), (664, 584)], fill=STEEL)
    # milk surface visible in the slanted mouth
    d.polygon([(706, 448), (842, 478), (830, 512), (700, 486)], fill=MILK)
    d.line([706, 448, 842, 478], fill=STEEL_D, width=8)
    # belly shading + highlight
    d.polygon([(664, 584), (700, 634), (776, 642), (760, 586), (700, 578)],
              fill=(172, 184, 194))
    d.line([716, 506, 706, 596], fill=(238, 243, 246), width=16)
    # spout: pointed lip reaching down-left toward the stream
    d.polygon([(700, 486), (648, 534), (640, 556), (688, 540)], fill=STEEL)
    d.polygon([(648, 534), (640, 556), (672, 548)], fill=STEEL_D)
    # wing tip gripping the pitcher's shoulder: small enough to leave the
    # milk surface visible, feather fingers curling over the front edge
    d.ellipse([744, 440, 850, 514], fill=OWL_D)
    for i in range(3):
        d.arc([762 + i * 26, 458, 804 + i * 26, 518], 20, 160, fill=OWL, width=7)

    # steam: two lazy S-curves off the coffee's left rim, drifting left
    # and away from the apron so they read as steam, not apron strings
    for sx in (mug_x - 134, mug_x - 102):
        pts = [(sx + 13 * math.sin(t * 4.6) - t * 16, 652 - t * 66)
               for t in [i / 40 for i in range(41)]]
        d.line(pts, fill=(255, 250, 238, 145), width=9, joint="curve")

    # a croissant on a plate beside the mug: breakfast, slightly burnt
    d.ellipse([246, 900, 434, 948], fill=CREAM)
    d.ellipse([246, 900, 434, 948], outline=(222, 190, 150), width=5)
    for (cx, cy, rx, ry) in [(290, 890, 30, 24), (324, 876, 38, 31),
                              (360, 876, 38, 31), (392, 890, 28, 22)]:
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(226, 168, 94),
                  outline=(190, 124, 62), width=4)
    for x in (308, 342, 376):
        d.arc([x - 12, 852, x + 12, 908], 300, 60, fill=(190, 124, 62), width=5)

    # scattered coffee beans on the counter
    for (x, y, a) in [(150, 900, 20), (206, 940, -30), (902, 918, 40)]:
        d.ellipse([x - 26, y - 17, x + 26, y + 17], fill=(110, 66, 40))
        d.arc([x - 20, y - 12, x + 20, y + 12], 100 + a, 260 + a,
              fill=(74, 42, 26), width=6)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path)
    print(path)


if __name__ == "__main__":
    main()
