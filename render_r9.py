# render_r9.py — fresh renderer for news-image-20261127 round 9.
# Written from the brief + stories_r9.py, no prior implementation read.
# Deterministic: fixed fonts, no randomness, no timestamps in the image.
# Fails loudly on any text overflow or layout breach.
import hashlib
from PIL import Image, ImageDraw, ImageFont
from stories_r9 import BIG, MID, LISTED, TIMELINE, PINS, DATE_CHECK, NOT_THIS_DAY, check_counts

W, H = 1024, 1024
INK = (26, 26, 26)
NAVY = (20, 38, 74)
RED = (179, 32, 44)
GOLD = (138, 109, 27)
CREAM = (247, 243, 234)
PANEL = (255, 255, 255)
GREY = (90, 90, 90)
RULE = (179, 32, 44)
SEA = (223, 233, 240)
LAND = (125, 148, 168)
LAND_LINE = (90, 115, 135)
TILE_LINE = (201, 194, 180)
FIELD_COLORS = {
    "Politics": (20, 38, 74), "Conflict": (179, 32, 44), "Markets": (22, 110, 60),
    "Economy": (138, 109, 27), "Elections": (90, 60, 140), "Diplomacy": (20, 90, 120),
    "Business": (120, 70, 20), "Migration": (30, 120, 130), "Sport": (150, 60, 90),
    "Tech": (70, 70, 90), "Health": (20, 130, 90), "Courts": (100, 80, 60),
    "Energy": (180, 120, 20), "Monetary": (40, 80, 160), "Trade": (0, 110, 110),
    "Labour": (160, 40, 120), "Disaster": (120, 30, 30),
}

F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
F_SANSB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
F_SANSI = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"
F_DEJA_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Greedy wrap; raises if a single word exceeds max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if not cur:
                raise ValueError(f"word too wide: {w!r}")
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, f, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


# ---------------- simplified world coastline (lon, lat), equirectangular ----
N_AMERICA = [(-168, 66), (-158, 58), (-148, 60), (-137, 58), (-130, 54), (-125, 49),
             (-124, 40), (-120, 34), (-113, 29), (-106, 23), (-97, 26), (-91, 19),
             (-86, 15), (-83, 9), (-79, 9), (-81, 13), (-86, 16), (-89, 14),
             (-92, 15), (-96, 16), (-94, 19), (-90, 21), (-87, 21), (-91, 19),
             (-97, 22), (-97, 26), (-94, 29), (-89, 30), (-84, 30), (-81, 26),
             (-80, 32), (-76, 35), (-74, 39), (-70, 42), (-67, 45), (-61, 46),
             (-56, 50), (-60, 55), (-65, 59), (-70, 60), (-77, 62), (-83, 65),
             (-90, 66), (-95, 69), (-105, 69), (-118, 70), (-130, 70), (-142, 70),
             (-153, 71), (-162, 70), (-166, 68)]
S_AMERICA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
             (-70, -24), (-70, -31), (-72, -38), (-73, -45), (-74, -51), (-69, -54),
             (-66, -55), (-65, -50), (-62, -44), (-58, -38), (-52, -33), (-48, -28),
             (-41, -23), (-39, -17), (-35, -9), (-35, -6), (-40, -3), (-44, -2),
             (-50, 0), (-53, 4), (-58, 6), (-62, 9), (-68, 11), (-72, 12), (-76, 10)]
AFRICA = [(-6, 35), (-10, 31), (-16, 27), (-17, 21), (-17, 15), (-15, 11), (-12, 8),
          (-8, 5), (-4, 5), (0, 6), (6, 4), (9, 4), (9, 0), (12, -2), (13, -6),
          (12, -12), (13, -18), (12, -26), (16, -29), (19, -34), (26, -34),
          (32, -29), (35, -24), (36, -18), (40, -15), (40, -10), (42, -4),
          (46, 0), (51, 2), (51, 11), (47, 11), (43, 12), (40, 15), (38, 18),
          (37, 22), (35, 28), (33, 31), (30, 31), (25, 32), (20, 32), (15, 32),
          (11, 34), (10, 37), (5, 37), (0, 36)]
EURASIA = [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 50),
           (0, 51), (3, 53), (8, 55), (8, 57), (10, 59), (5, 60), (5, 62), (11, 64),
           (14, 66), (19, 69), (25, 71), (31, 70), (36, 68), (42, 68), (48, 69),
           (54, 68), (60, 69), (66, 70), (72, 71), (78, 72), (84, 74), (90, 75),
           (96, 76), (102, 76), (108, 77), (113, 74), (118, 73), (124, 72),
           (130, 72), (136, 71), (142, 72), (148, 71), (154, 69), (158, 66),
           (160, 62), (162, 60), (158, 58), (156, 52), (150, 60), (142, 55),
           (142, 50), (140, 45), (138, 40), (135, 35), (132, 33), (129, 33),
           (127, 35), (126, 38), (124, 40), (122, 38), (120, 35), (120, 32),
           (122, 28), (120, 25), (117, 24), (114, 22), (110, 20), (108, 18),
           (106, 10), (104, 9), (101, 7), (100, 6), (99, 10), (98, 14), (97, 16),
           (95, 16), (93, 18), (91, 22), (89, 22), (87, 21), (85, 19), (83, 17),
           (80, 15), (80, 13), (77, 8), (76, 10), (74, 14), (72, 20), (70, 22),
           (68, 23), (66, 25), (64, 25), (62, 25), (60, 25), (58, 26), (56, 26),
           (54, 26), (52, 25), (51, 28), (50, 29), (49, 30), (48, 30), (47, 30),
           (44, 29), (43, 28), (42, 27), (41, 28), (40, 30), (39, 31), (38, 32),
           (36, 36), (35, 36), (33, 35), (31, 36), (30, 36), (28, 37), (27, 37),
           (26, 38), (25, 38), (23, 36), (22, 37), (20, 40), (19, 42), (18, 44),
           (16, 44), (14, 45), (12, 44), (10, 44), (8, 44), (6, 43), (3, 42),
           (0, 40), (-2, 37), (-5, 36), (-9, 37)]
AUSTRALIA = [(114, -22), (114, -30), (115, -35), (119, -35), (124, -33), (129, -32),
             (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
             (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
             (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
             (118, -20)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51), (-3, 50)]
JAPAN = [(130, 31), (132, 33), (134, 34), (137, 35), (139, 36), (140, 38), (141, 40),
         (141, 42), (142, 44), (144, 44), (143, 42), (140, 39), (139, 37), (136, 35),
         (133, 34), (131, 32)]
MADAGASCAR = [(44, -16), (47, -15), (50, -16), (50, -20), (47, -24), (44, -25), (43, -21)]
GREENLAND = [(-45, 60), (-40, 64), (-32, 68), (-22, 70), (-20, 74), (-30, 76),
             (-45, 76), (-55, 74), (-58, 70), (-55, 64), (-52, 60)]
NZ_NORTH = [(173, -35), (176, -38), (178, -38), (176, -40), (174, -41), (173, -39)]
NZ_SOUTH = [(167, -45), (170, -43), (173, -42), (172, -44), (168, -46)]
INDONESIA = [(95, 5), (98, 3), (100, 0), (104, -3), (106, -6), (110, -7), (114, -8),
             (118, -9), (122, -9), (126, -8), (130, -4), (134, -4), (138, -3),
             (141, -3), (141, -1), (136, 0), (131, 1), (127, 2), (122, 1),
             (119, 0), (115, 1), (110, 1), (105, 2), (101, 1), (97, 5)]


def draw_map(d, x0, y0, w, h):
    """Equirectangular world map, lon -170..190, lat 75..-55."""
    def px(lon, lat):
        return (x0 + (lon + 170) / 360.0 * w, y0 + (75 - lat) / 130.0 * h)
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SEA)
    for poly in (N_AMERICA, S_AMERICA, AFRICA, EURASIA, AUSTRALIA, UK, JAPAN,
                 MADAGASCAR, GREENLAND, NZ_NORTH, NZ_SOUTH, INDONESIA):
        pts = [px(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_LINE)
    f_pin = font(F_SANSB, 13)
    for label, lon, lat, dx, dy in PINS:
        cx, cy = px(lon, lat)
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED, outline=(255, 255, 255), width=1)
        lx, ly = cx + dx, cy + dy
        # white halo for legibility
        for ox in (-1, 0, 1):
            for oy in (-1, 0, 1):
                d.text((lx + ox, ly + oy), label, font=f_pin, fill=(255, 255, 255))
        d.text((lx, ly), label, font=f_pin, fill=NAVY)
    d.text((x0 + 6, y0 + 4), "WHERE IT HAPPENED", font=font(F_SANSB, 12), fill=NAVY)


def arrow(d, pts, color, width=5):
    d.line(pts, fill=color, width=width, joint="curve")
    x1, y1 = pts[-2]
    x2, y2 = pts[-1]
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    ah = 12
    for da in (2.6, -2.6):
        d.line([(x2, y2), (x2 - ah * math.cos(ang + da), y2 - ah * math.sin(ang + da))],
               fill=color, width=width)


def draw_scene(d, idx, x, y, w, ph):
    """One pictorial panel. idx 0..5 matches BIG order."""
    ground = [(222, 228, 236), (24, 32, 58), (24, 32, 58), (247, 240, 224),
              (247, 243, 234), (247, 243, 234)][idx]
    d.rectangle([x, y, x + w, y + ph], fill=ground, outline=(180, 175, 165))
    if idx == 0:  # EU summit table + red X
        cx, cy = x + w // 2, y + ph // 2 - 4
        d.ellipse([cx - 118, cy - 26, cx + 118, cy + 26], fill=(210, 180, 130),
                  outline=(120, 90, 50), width=2)
        d.ellipse([cx - 88, cy - 14, cx + 88, cy + 14], fill=(235, 215, 170),
                  outline=(120, 90, 50), width=1)
        for i in range(12):
            import math
            a = math.pi * 2 * i / 12
            sx = cx + 132 * math.cos(a)
            sy = cy + 40 * math.sin(a)
            d.ellipse([sx - 6, sy - 6, sx + 6, sy + 6], fill=(30, 70, 140))
        d.line([(x + 8, y + 8), (x + w - 8, y + ph - 8)], fill=RED, width=7)
        d.line([(x + w - 8, y + 8), (x + 8, y + ph - 8)], fill=RED, width=7)
    elif idx == 1:  # Gaza: night skyline along the bottom + big 19 (the day's deaths)
        import random
        rnd = random.Random(7)
        for i in range(9):
            bx = x + 12 + i * 34
            bh = 18 + rnd.randint(0, 18)
            d.rectangle([bx, y + ph - 4 - bh, bx + 28, y + ph - 4], fill=(8, 12, 30))
            for wy in range(2):
                for wx in range(3):
                    if rnd.random() < 0.6:
                        d.rectangle([bx + 5 + wx * 8, y + ph - 4 - bh + 5 + wy * 10,
                                     bx + 9 + wx * 8, y + ph - 4 - bh + 9 + wy * 10],
                                    fill=(255, 210, 90))
        f_big = font(F_DEJA_B, 56)
        d.text((x + 12, y + 0), "19", font=f_big, fill=(255, 255, 255))
        d.text((x + 112, y + 12), "IN 48H", font=font(F_SANSB, 20), fill=(255, 210, 90))
        d.text((x + 112, y + 38), "total 74,772", font=font(F_SANS, 13), fill=(200, 205, 215))
    elif idx == 2:  # Wall St: exchange pediment + rising arrow
        d.polygon([(x + 30, y + 62), (x + w - 30, y + 62), (x + w // 2, y + 18)],
                  fill=(52, 68, 100))
        for i in range(5):
            cx = x + 48 + i * 52
            d.rectangle([cx, y + 62, cx + 16, y + ph - 6], fill=(52, 68, 100))
        d.rectangle([x + 20, y + ph - 8, x + w - 20, y + ph - 4], fill=(52, 68, 100))
        arrow(d, [(x + 30, y + ph - 22), (x + 120, y + 62), (x + 200, y + 44),
                  (x + w - 40, y + 14)], (40, 180, 80), 6)
        d.text((x + w - 78, y + ph - 26), "+1.2%", font=font(F_SANSB, 18),
               fill=(255, 255, 255))
    elif idx == 3:  # Asia: Shanghai Tower + Oriental Pearl + pagoda + rising chart
        d.polygon([(x + 40, y + ph - 6), (x + 78, y + 8), (x + 96, y + ph - 6)],
                  fill=(30, 60, 120))
        d.rectangle([x + 150, y + 30, x + 156, y + ph - 6], fill=(200, 80, 120))
        d.ellipse([x + 138, y + 18, x + 168, y + 48], fill=(200, 80, 120))
        d.ellipse([x + 142, y + 52, x + 164, y + 74], fill=(200, 80, 120))
        d.polygon([(x + 210, y + 46), (x + 300, y + 46), (x + 288, y + 34), (x + 222, y + 34)],
                  fill=(179, 32, 44))
        d.rectangle([x + 228, y + 46, x + 282, y + ph - 6], fill=(150, 100, 50))
        d.polygon([(x + 244, y + 34), (x + 266, y + 34), (x + 255, y + 22)],
                  fill=(220, 170, 40))
        arrow(d, [(x + 14, y + ph - 26), (x + 110, y + 58), (x + 200, y + 66),
                  (x + w - 30, y + 22)], (40, 180, 80), 6)
        d.text((x + w - 118, y + 8), "+3.7%", font=font(F_SANSB, 20), fill=(22, 110, 60))
    elif idx == 4:  # NZ: tied parliament seats + 65-65 badge
        for r, col in enumerate(((150, 110, 60), (50, 80, 140))):
            for c in range(5):
                sx = x + 22 + c * 40
                sy = y + 12 + r * 30
                d.rectangle([sx, sy, sx + 32, sy + 22], fill=col)
        d.rectangle([x + w - 128, y + 22, x + w - 14, y + 62], fill=(10, 10, 10))
        d.text((x + w - 120, y + 26), "65-65", font=font(F_DEJA_B, 26),
               fill=(255, 255, 255))
        d.text((x + 22, y + 72), "ONE SEAT SHORT", font=font(F_SANSB, 13), fill=INK)
    else:  # Black Friday: shopping bags + $9.7BN ON the middle bag (v2 fix)
        for i, col in enumerate(((179, 32, 44), (30, 70, 140), (220, 170, 40))):
            bx = x + 30 + i * 96
            d.polygon([(bx, y + 34), (bx + 62, y + 34), (bx + 56, y + ph - 8),
                       (bx + 6, y + ph - 8)], fill=col)
            d.arc([bx + 14, y + 12, bx + 48, y + 40], 180, 360, fill=INK, width=3)
        # figure inside the picture: white $9.7BN centred on the blue bag
        f_fig = font(F_SANSB, 14)
        fig = "$9.7BN"
        fw = d.textlength(fig, font=f_fig)
        d.text((x + 126 + 31 - fw / 2, y + 50), fig, font=f_fig, fill=(255, 255, 255))
    tag = BIG[idx][4]
    f_tag = font(F_SANSB, 10)
    tw = d.textlength(tag, font=f_tag)
    d.rectangle([x + w - tw - 14, y + 2, x + w - 2, y + 18], fill=NAVY)
    d.text((x + w - tw - 8, y + 4), tag, font=f_tag, fill=(255, 255, 255))


def render():
    n, nplaces, nfields = check_counts()
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    MX = 14
    CW = W - 2 * MX

    # top bar
    d.text((MX, 5), "THE DAY, IN ONE PICTURE", font=font(F_SANSB, 13), fill=INK)
    rt = "ROUND 9 \u00b7 DARING-FALCON-58"
    d.text((W - MX - d.textlength(rt, font=font(F_SANSB, 11)), 7), rt,
           font=font(F_SANSB, 11), fill=GOLD)
    # masthead
    f_mast = font(F_SERIF, 45)
    title = "FRIDAY 27 NOVEMBER 2026"
    d.text(((W - d.textlength(title, font=f_mast)) / 2, 22), title, font=f_mast, fill=INK)
    d.line([(MX, 72), (W - MX, 72)], fill=RULE, width=3)

    # the day in three stories
    y = 78
    d.text((MX, y), "THE DAY IN THREE STORIES", font=font(F_SANSB, 14), fill=RED)
    y += 20
    col_w = CW // 3
    f_head = font(F_SANSB, 16)
    f_deck = font(F_SANS, 12)
    for i in range(3):
        cx = MX + i * col_w
        head, deck = BIG[i][0], BIG[i][1]
        lines = wrap(d, deck, f_deck, col_w - 12)
        if len(lines) > 2:
            raise ValueError(f"lead deck overflow: {head}")
        d.text((cx, y), head, font=f_head, fill=INK)
        text_block(d, cx, y + 20, lines, f_deck, INK, 15)
    y += 20 + 2 * 15 + 4
    # not this day
    f_ntd = font(F_SANSI, 11)
    if d.textlength(NOT_THIS_DAY, font=f_ntd) > CW:
        raise ValueError("NOT THIS DAY too wide")
    d.text((MX, y), NOT_THIS_DAY, font=f_ntd, fill=RED)
    y += 16
    # counts band
    band = (f"{n} STORIES \u00b7 {nplaces} PLACES \u00b7 {nfields} FIELDS \u00b7 "
            "ALL FIRST REPORTED TODAY \u00b7 AS OF 23:30 UTC")
    f_band = font(F_SANSB, 13)
    d.rectangle([MX, y, W - MX, y + 22], fill=NAVY)
    d.text(((W - d.textlength(band, font=f_band)) / 2, y + 4), band, font=f_band,
           fill=(255, 255, 255))
    y += 26
    # timeline
    f_time = font(F_SANSB, 10)
    f_tlab = font(F_SANS, 9)
    ty = y + 12
    d.line([(MX + 6, ty), (W - MX - 6, ty)], fill=INK, width=2)
    for i, (t, lab) in enumerate(TIMELINE):
        tx = MX + 10 + i * (CW - 20) // 9
        d.ellipse([tx - 3, ty - 3, tx + 3, ty + 3], fill=RED)
        txx = max(MX, min(W - MX - d.textlength(t, font=f_time), tx - d.textlength(t, font=f_time) / 2))
        d.text((txx, y), t, font=f_time, fill=INK)
        ly = ty + 5 + (10 if i % 2 else 0)  # stagger alternate labels to a second row
        lxx = max(MX, min(W - MX - d.textlength(lab, font=f_tlab), tx - d.textlength(lab, font=f_tlab) / 2))
        d.text((lxx, ly), lab, font=f_tlab, fill=INK)
    y = ty + 28
    # map
    map_h = 64
    d.rectangle([MX, y, W - MX, y + map_h], outline=(150, 150, 150), width=1)
    draw_map(d, MX + 1, y + 1, CW - 2, map_h - 2)
    y += map_h + 6
    # big scenes: 2 rows x 3 cols
    scene_w = (CW - 12) // 3
    pic_h = 80
    f_shead = font(F_SANSB, 15)
    f_sdeck = font(F_SANS, 11)
    for row in range(2):
        row_y = y
        for c in range(3):
            idx = row * 3 + c
            sx = MX + c * (scene_w + 6)
            draw_scene(d, idx, sx, row_y, scene_w, pic_h)
            head, deck = BIG[idx][0], BIG[idx][1]
            if d.textlength(head, font=f_shead) > scene_w:
                raise ValueError(f"scene headline too wide: {head}")
            d.text((sx, row_y + pic_h + 4), head, font=f_shead, fill=INK)
            lines = wrap(d, deck, f_sdeck, scene_w)
            if len(lines) > 2:
                raise ValueError(f"scene deck overflow: {head}: {lines}")
            text_block(d, sx, row_y + pic_h + 23, lines, f_sdeck, INK, 13)
        y += pic_h + 50
    y += 2
    # mid grid: 4 cols x 4 rows
    tile_w = (CW - 12) // 4
    tile_h = 50
    f_mhead = font(F_SANSB, 12)
    f_mdeck = font(F_SANS, 10)
    for r in range(4):
        for c in range(4):
            idx = r * 4 + c
            letter, head, deck, _place, field = MID[idx]
            tx = MX + c * (tile_w + 4)
            ty = y + r * (tile_h + 4)
            d.rectangle([tx, ty, tx + tile_w, ty + tile_h], fill=PANEL,
                        outline=TILE_LINE, width=1)
            col = FIELD_COLORS[field]
            d.ellipse([tx + 6, ty + 9, tx + 38, ty + 41], fill=col)
            f_let = font(F_DEJA_B, 17)
            lw = d.textlength(letter, font=f_let)
            d.text((tx + 22 - lw / 2, ty + 13), letter, font=f_let,
                   fill=(255, 255, 255))
            hx = tx + 44
            if d.textlength(head, font=f_mhead) > tile_w - 48:
                raise ValueError(f"mid headline too wide: {head}")
            d.text((hx, ty + 4), head, font=f_mhead, fill=INK)
            lines = wrap(d, deck, f_mdeck, tile_w - 48)
            if len(lines) > 2:
                raise ValueError(f"mid deck overflow: {head}: {lines}")
            text_block(d, hx, ty + 20, lines, f_mdeck, INK, 12)
    y += 4 * tile_h + 3 * 4 + 6
    # also listed
    d.text((MX, y), "ALSO LISTED \u2014 28 MORE STORIES, ALL FIRST REPORTED TODAY",
           font=font(F_SANSB, 13), fill=RED)
    y += 17
    f_list = font(F_SANS, 11)
    col2_w = CW // 2
    for i, (text, _place, _field) in enumerate(LISTED):
        col = i // 14
        row = i % 14
        lx = MX + col * col2_w
        ly = y + row * 12
        item = "\u2022 " + text
        if d.textlength(item, font=f_list) > col2_w - 8:
            raise ValueError(f"listed row too wide: {text}")
        d.text((lx, ly), item, font=f_list, fill=INK)
    y += 14 * 12 + 5
    # date check box
    f_dc = font(F_SANS, 10)
    dc_head = "DATE CHECK \u2014 LEFT OUT AFTER VERIFICATION: "
    dc_lines = wrap(d, dc_head + DATE_CHECK, f_dc, CW - 12)
    if len(dc_lines) > 3:
        raise ValueError(f"date check overflow: {len(dc_lines)} lines")
    box_h = len(dc_lines) * 12 + 8
    d.rectangle([MX, y, W - MX, y + box_h], outline=RED, width=2)
    text_block(d, MX + 6, y + 4, dc_lines, f_dc, RED, 12)
    y += box_h + 4
    # sources
    f_src = font(F_SANS, 9)
    src = ("Sources: Reuters, AP, BBC, Al Jazeera, Consilium, NBS, NZ Herald, EC, FAO/WFP, "
           "Morningstar, INSEE, INE, FIBA, TSN, Bloomberg, EMSC, AFP, TBS News, Jerusalem Post "
           "\u00b7 Round 9 \u00b7 daring-falcon-58")
    if d.textlength(src, font=f_src) > CW:
        raise ValueError("sources line too wide")
    d.text((MX, y), src, font=f_src, fill=GREY)
    y += 12
    if y > H - 2:
        raise ValueError(f"layout overflow: bottom y={y}")
    return img, y


if __name__ == "__main__":
    img, bottom = render()
    img.save("entry.png", quality=88)
    import os
    print("bottom y:", bottom, "bytes:", os.path.getsize("entry.png"))
    h1 = hashlib.sha256(open("entry.png", "rb").read()).hexdigest()
    img2, _ = render()
    img2.save("entry2.png", quality=88)
    h2 = hashlib.sha256(open("entry2.png", "rb").read()).hexdigest()
    os.remove("entry2.png")
    print("deterministic:", h1 == h2, "sha256:", h1)
