#!/usr/bin/env python3
"""Deny Everything: The Golden Retriever Sofa Cushion Contest.

Program-drawn editorial cartoon (Pillow, supersampled 2x): a golden
retriever sits dead-centre on a green sofa, smugly denying the cushion
that has exploded into white fluff all around it. No text.
Writes entry.png (1024x1024, <=1 MiB) to $MAKEFUN_OUTPUT_DIR or /output.
"""
import math
import os
import random

from PIL import Image, ImageDraw

S = 2  # supersample factor
W = H = 1024
rng = random.Random(20261215)

WALL = (243, 226, 199)
WALL_D = (232, 210, 175)
FLOOR = (198, 139, 89)
FLOOR_D = (172, 114, 68)
RUG = (176, 74, 62)
RUG_D = (150, 58, 48)
SOFA = (46, 125, 91)
SOFA_L = (58, 154, 112)
SOFA_D = (30, 77, 56)
SEAM = (18, 46, 34)
DOG = (232, 169, 76)
DOG_D = (201, 127, 46)
DOG_DD = (168, 100, 34)
CREAM = (247, 220, 168)
NOSE = (52, 36, 30)
FLUFF = (255, 255, 255)
FLUFF_O = (216, 207, 192)
INK = (43, 32, 24)

img = Image.new("RGB", (W * S, H * S), WALL)
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ell(x0, y0, x1, y1, fill, outline=None, width=3):
    d.ellipse(box(x0, y0, x1, y1), fill=fill,
              outline=outline, width=sc(width) if outline else 1)


def rrect(x0, y0, x1, y1, r, fill, outline=None, width=3):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), fill=fill,
                        outline=outline, width=sc(width) if outline else 1)


def poly(pts, fill, outline=None, width=3):
    p = [(sc(x), sc(y)) for x, y in pts]
    d.polygon(p, fill=fill)
    if outline:
        d.line(p + [p[0]], fill=outline, width=sc(width), joint="curve")


def line(pts, fill, width=4):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill,
           width=sc(width), joint="curve")


def arc(x0, y0, x1, y1, a0, a1, fill, width=5):
    d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=sc(width))


def cloud(cx, cy, r, n=7):
    """A puff of cushion fluff: overlapping white lobes, soft outline."""
    lobes = [(cx, cy, r)]
    for i in range(n):
        a = rng.uniform(0, math.tau)
        dist = rng.uniform(0.35, 0.75) * r
        lobes.append((cx + dist * math.cos(a), cy + dist * math.sin(a) * 0.8,
                      r * rng.uniform(0.45, 0.7)))
    for x, y, rr in lobes:
        ell(x - rr, y - rr * 0.85, x + rr, y + rr * 0.85, FLUFF, FLUFF_O, 2)
    for x, y, rr in lobes:  # repaint cores so outlines stay only on rim
        ell(x - rr * 0.82, y - rr * 0.68, x + rr * 0.82, y + rr * 0.68, FLUFF)


def room():
    d.rectangle(box(0, 0, W, 760), fill=WALL)
    d.rectangle(box(0, 700, W, 760), fill=WALL_D)          # skirting shadow
    d.rectangle(box(0, 760, W, H), fill=FLOOR)
    for x in range(-200, W + 200, 170):                    # floor planks
        line([(x, 760), (x - 90, H)], FLOOR_D, 3)
    line([(0, 760), (W, 760)], FLOOR_D, 4)
    ell(90, 830, 934, 1010, RUG, RUG_D, 4)                 # rug
    ell(150, 855, 874, 985, RUG_D)
    ell(190, 872, 834, 968, RUG)
    # tilted picture frame (the blast knocked it crooked)
    cx, cy, ang = 168, 215, math.radians(-11)
    def rot(x, y):
        return (cx + x * math.cos(ang) - y * math.sin(ang),
                cy + x * math.sin(ang) + y * math.cos(ang))
    poly([rot(-95, -75), rot(95, -75), rot(95, 75), rot(-95, 75)],
         (122, 82, 48), INK, 3)
    poly([rot(-78, -58), rot(78, -58), rot(78, 58), rot(-78, 58)],
         (190, 220, 232))
    sun = rot(38, -28)
    ell(sun[0] - 20, sun[1] - 20, sun[0] + 20, sun[1] + 20, (246, 196, 84))
    poly([rot(-78, 58), rot(-20, -5), rot(25, 58)], (90, 150, 105))
    poly([rot(0, 58), rot(48, 8), rot(78, 58)], (70, 128, 88))
    # hanging plant, top-right, trailing vines knocked askew
    line([(896, 0), (896, 74)], INK, 3)
    poly([(852, 74), (940, 74), (922, 138), (870, 138)], (178, 92, 60), INK, 3)
    rrect(846, 62, 946, 86, 8, (196, 106, 70), INK, 3)
    for vx, vlen, ph in [(862, 150, 0.0), (896, 205, 2.1), (928, 132, 4.0)]:
        pts = [(vx + 16 * math.sin(t / 38 + ph), 84 + t)
               for t in range(0, vlen, 14)]
        line(pts, (52, 112, 66), 5)
        for i, (px, py) in enumerate(pts[1:]):
            side = 1 if i % 2 else -1
            w = 15 + (i * 7) % 11
            ell(px + side * 8 - w, py - 10, px + side * 8 + w, py + 12,
                (74, 156, 92), (52, 112, 66), 2)


def sofa():
    # backrest
    rrect(120, 392, 904, 726, 70, SOFA, SOFA_D, 5)
    rrect(150, 420, 874, 700, 56, SOFA_L)
    # back cushions seams
    for x in (384, 640):
        line([(x, 438), (x, 668)], SOFA_D, 4)
    for x in (257, 512, 767):                              # buttons
        ell(x - 9, 520, x + 9, 538, SOFA_D)
    # seat base
    rrect(108, 656, 916, 856, 46, SOFA, SOFA_D, 5)
    # intact side seat cushions
    rrect(158, 648, 392, 756, 34, SOFA_L, SOFA_D, 4)
    rrect(632, 648, 866, 756, 34, SOFA_L, SOFA_D, 4)
    # centre cushion: burst open, dark jagged seam
    rrect(386, 648, 638, 756, 34, SOFA_L, SOFA_D, 4)
    jag = [(400, 724), (448, 682), (486, 716), (524, 676), (560, 714),
           (596, 684), (628, 720), (600, 748), (540, 736), (478, 750),
           (424, 742)]
    poly(jag, SEAM)
    # torn fabric flaps curling back from the rip
    poly([(400, 724), (448, 682), (430, 742), (398, 748)], SOFA_D)
    poly([(628, 720), (596, 684), (606, 746), (632, 744)], SOFA_D)
    # arms
    rrect(66, 540, 196, 856, 58, SOFA, SOFA_D, 5)
    rrect(828, 540, 958, 856, 58, SOFA, SOFA_D, 5)
    ell(84, 548, 178, 624, SOFA_L)
    ell(846, 548, 940, 624, SOFA_L)
    # feet
    rrect(150, 846, 190, 892, 8, (96, 62, 38), INK, 3)
    rrect(834, 846, 874, 892, 8, (96, 62, 38), INK, 3)


def dog():
    # (tail is drawn last, over the fluff, so it stays readable)
    # haunches spread either side of the burst cushion
    ell(330, 600, 512, 790, DOG, DOG_DD, 4)
    ell(512, 600, 694, 790, DOG, DOG_DD, 4)
    # torso, upright and proud
    poly([(408, 470), (616, 470), (652, 740), (372, 740)], DOG)
    ell(372, 430, 652, 760, DOG)
    ell(372, 430, 652, 760, None, DOG_DD, 4)
    # cream chest bib
    poly([(452, 500), (572, 500), (596, 720), (428, 720)], CREAM)
    ell(440, 470, 584, 640, CREAM)
    # front legs planted straight, paws on the wreckage
    for x in (446, 546):
        rrect(x, 610, x + 52, 772, 24, DOG, DOG_DD, 4)
        ell(x - 8, 748, x + 62, 796, DOG, DOG_DD, 4)
        for tx in (x + 14, x + 32):
            line([(tx, 766), (tx, 786)], DOG_DD, 3)
    # hind paws poking out sideways
    ell(300, 736, 402, 792, DOG, DOG_DD, 4)
    ell(622, 736, 724, 792, DOG, DOG_DD, 4)
    # ears: long floppy retriever ears, darker gold
    poly([(402, 268), (330, 300), (322, 470), (372, 540), (424, 500),
          (430, 350)], DOG_D, DOG_DD, 4)
    poly([(622, 268), (694, 300), (702, 470), (652, 540), (600, 500),
          (594, 350)], DOG_D, DOG_DD, 4)
    # head
    ell(378, 196, 646, 508, DOG, DOG_DD, 5)
    ell(412, 214, 612, 330, (240, 188, 102))               # forehead light
    # muzzle
    ell(438, 372, 586, 502, CREAM, DOG_DD, 3)
    ell(478, 382, 546, 432, NOSE)                          # nose
    ell(492, 390, 518, 406, (110, 88, 80))                 # nose shine
    line([(512, 430), (512, 452)], INK, 4)
    # THE DENIAL MOUTH: closed, flat, tilted, utterly unbothered
    line([(462, 464), (512, 458), (560, 450)], INK, 6)
    line([(560, 450), (568, 442)], INK, 5)                 # tiny smirk lift
    # eyes: hard side-eye to frame-left, lids half lowered
    for cx in (456, 568):
        ell(cx - 34, 316, cx + 34, 366, (255, 255, 255), INK, 4)
        ell(cx - 30, 322, cx + 2, 362, INK)               # pupil hard left
        ell(cx - 24, 328, cx - 12, 340, (255, 255, 255))   # glint
        arc(cx - 36, 306, cx + 36, 356, 180, 360, DOG_DD, 7)  # heavy lid
    # brows raised high: "who, me?"
    arc(414, 252, 500, 312, 195, 340, DOG_DD, 8)
    arc(524, 246, 610, 306, 200, 345, DOG_DD, 8)
    # cheek blush of innocence
    ell(404, 392, 452, 424, (240, 170, 120, 160))
    ell(574, 386, 622, 418, (240, 170, 120, 160))


def fluff_storm():
    # eruption behind/around the dog on the seat
    cloud(352, 690, 62)
    cloud(676, 688, 64)
    cloud(300, 742, 48)
    cloud(726, 740, 50)
    cloud(512, 786, 40)
    # drifts on the intact cushions and arms
    cloud(258, 660, 44)
    cloud(772, 656, 46)
    cloud(130, 566, 34)
    cloud(896, 560, 36)
    # airborne puffs, mid-flight
    for cx, cy, r in [(238, 420, 34), (300, 300, 26), (792, 398, 36),
                      (736, 268, 24), (168, 560, 28), (862, 470, 26),
                      (380, 150, 24), (660, 132, 28), (512, 96, 22)]:
        cloud(cx, cy, r, n=5)
    # small stray wisps everywhere
    for _ in range(24):
        x = rng.uniform(90, 934)
        y = rng.uniform(90, 900)
        if 400 < x < 624 and 210 < y < 520:
            continue  # keep the denial face clean
        r = rng.uniform(6, 15)
        ell(x - r, y - r * 0.8, x + r, y + r * 0.8, FLUFF, FLUFF_O, 2)
    # floor drifts in front of the sofa
    cloud(240, 918, 58)
    cloud(512, 946, 66)
    cloud(792, 916, 56)
    cloud(380, 884, 40)
    cloud(656, 882, 42)
    # the incriminating tuft on the head + one on the nose-side cheek
    cloud(512, 196, 40, n=6)
    cloud(618, 420, 20, n=5)
    cloud(428, 756, 26, n=5)   # on a front paw


def burst_seam():
    """The smoking gun, drawn last so it stays readable: the centre
    cushion's front face ripped open along a jagged seam, fabric flaps
    curling back, fluff spilling out of the tear."""
    rip = [(338, 800), (396, 764), (446, 796), (512, 758), (578, 794),
           (628, 766), (686, 800), (640, 840), (566, 826), (500, 844),
           (434, 828), (380, 842)]
    poly(rip, SEAM)
    # torn flaps curling back, pale lining showing
    poly([(338, 800), (396, 764), (386, 846), (330, 848)], (122, 190, 150),
         SEAM, 3)
    poly([(686, 800), (628, 766), (640, 846), (694, 844)], (122, 190, 150),
         SEAM, 3)
    cloud(512, 830, 26, n=6)          # fluff spilling from the tear
    cloud(424, 838, 17, n=5)
    cloud(602, 836, 17, n=5)
    # tail curled up over the wreckage, cream tip, wagging innocently
    arc(612, 552, 848, 788, -48, 195, DOG_DD, 46)
    arc(612, 552, 848, 788, -48, 195, DOG, 34)
    ell(782, 528, 852, 598, CREAM, DOG_DD, 3)


def main():
    room()
    sofa()
    cloud(392, 640, 52)        # fluff bursting up behind the dog
    cloud(636, 638, 54)
    dog()
    fluff_storm()
    burst_seam()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    final = img.resize((W, H), Image.LANCZOS)
    final.save(out, "PNG", optimize=True)
    size = os.path.getsize(out)
    assert final.size == (1024, 1024), final.size
    assert size <= 1024 * 1024, size
    print(f"wrote {out} {final.size[0]}x{final.size[1]} {size} bytes")


if __name__ == "__main__":
    main()
