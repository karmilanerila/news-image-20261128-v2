#!/usr/bin/env python3
"""THE WORLD IN ONE PAGE -- news-image-20261128 V2.

A clean, legible broadsheet front page summing up Saturday 28 November 2026.
Draws everything with the Python standard library only (zlib + struct for PNG).
Deterministic: two runs write byte-identical files.
Writes to MAKEFUN_OUTPUT_DIR/entry.png (default ./out/entry.png).
"""

import os
import struct
import zlib

W, H = 1024, 1024

# --- palette ---
PAPER = (250, 246, 236)
INK = (18, 18, 18)
RED = (178, 34, 28)
BLUE = (24, 62, 110)
GREY = (110, 108, 100)
LIGHT = (232, 226, 212)
SKY = (173, 205, 228)
SKY2 = (214, 230, 242)
SAND = (226, 203, 150)
GREEN = (46, 110, 62)
ORANGE = (230, 120, 30)
YELLOW = (245, 196, 66)
DARK = (40, 40, 44)
WHITE = (255, 255, 255)
TEAL = (18, 110, 105)

# --- 5x7 bitmap font, uppercase only (7 rows of 5 bits) ---
FONT = {
    'A': (0x0E, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    'B': (0x1E, 0x11, 0x11, 0x1E, 0x11, 0x11, 0x1E),
    'C': (0x0E, 0x11, 0x10, 0x10, 0x10, 0x11, 0x0E),
    'D': (0x1E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x1E),
    'E': (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x1F),
    'F': (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x10),
    'G': (0x0E, 0x11, 0x10, 0x17, 0x11, 0x11, 0x0F),
    'H': (0x11, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    'I': (0x0E, 0x04, 0x04, 0x04, 0x04, 0x04, 0x0E),
    'J': (0x07, 0x02, 0x02, 0x02, 0x02, 0x12, 0x0C),
    'K': (0x11, 0x12, 0x14, 0x18, 0x14, 0x12, 0x11),
    'L': (0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x1F),
    'M': (0x11, 0x1B, 0x15, 0x15, 0x11, 0x11, 0x11),
    'N': (0x11, 0x19, 0x15, 0x13, 0x11, 0x11, 0x11),
    'O': (0x0E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    'P': (0x1E, 0x11, 0x11, 0x1E, 0x10, 0x10, 0x10),
    'Q': (0x0E, 0x11, 0x11, 0x11, 0x15, 0x12, 0x0D),
    'R': (0x1E, 0x11, 0x11, 0x1E, 0x14, 0x12, 0x11),
    'S': (0x0F, 0x10, 0x10, 0x0E, 0x01, 0x01, 0x1E),
    'T': (0x1F, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04),
    'U': (0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    'V': (0x11, 0x11, 0x11, 0x11, 0x11, 0x0A, 0x04),
    'W': (0x11, 0x11, 0x11, 0x15, 0x15, 0x1B, 0x11),
    'X': (0x11, 0x11, 0x0A, 0x04, 0x0A, 0x11, 0x11),
    'Y': (0x11, 0x11, 0x0A, 0x04, 0x04, 0x04, 0x04),
    'Z': (0x1F, 0x01, 0x02, 0x04, 0x08, 0x10, 0x1F),
    '0': (0x0E, 0x11, 0x13, 0x15, 0x19, 0x11, 0x0E),
    '1': (0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E),
    '2': (0x0E, 0x11, 0x01, 0x02, 0x04, 0x08, 0x1F),
    '3': (0x1F, 0x02, 0x04, 0x02, 0x01, 0x11, 0x0E),
    '4': (0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02),
    '5': (0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E),
    '6': (0x06, 0x08, 0x10, 0x1E, 0x11, 0x11, 0x0E),
    '7': (0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08),
    '8': (0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E),
    '9': (0x0E, 0x11, 0x11, 0x0F, 0x01, 0x02, 0x0C),
    ' ': (0, 0, 0, 0, 0, 0, 0),
    '.': (0, 0, 0, 0, 0, 0x0C, 0x0C),
    ',': (0, 0, 0, 0, 0x0C, 0x04, 0x08),
    ':': (0, 0x0C, 0x0C, 0, 0x0C, 0x0C, 0),
    ';': (0, 0x0C, 0x0C, 0, 0x0C, 0x04, 0x08),
    '!': (0x04, 0x04, 0x04, 0x04, 0x04, 0, 0x04),
    '?': (0x0E, 0x11, 0x01, 0x02, 0x04, 0, 0x04),
    '-': (0, 0, 0, 0x1F, 0, 0, 0),
    "'": (0x04, 0x04, 0x08, 0, 0, 0, 0),
    '(': (0x02, 0x04, 0x08, 0x08, 0x08, 0x04, 0x02),
    ')': (0x08, 0x04, 0x02, 0x02, 0x02, 0x04, 0x08),
    '/': (0x01, 0x01, 0x02, 0x04, 0x08, 0x10, 0x10),
    '%': (0x19, 0x19, 0x02, 0x04, 0x08, 0x13, 0x13),
    '&': (0x0C, 0x12, 0x14, 0x08, 0x15, 0x12, 0x0D),
    '+': (0, 0x04, 0x04, 0x1F, 0x04, 0x04, 0),
    '=': (0, 0, 0x1F, 0, 0x1F, 0, 0),
    '$': (0x04, 0x0F, 0x14, 0x0E, 0x05, 0x1E, 0x04),
    '"': (0x0A, 0x0A, 0x0A, 0, 0, 0, 0),
    '*': (0, 0x04, 0x15, 0x0E, 0x15, 0x04, 0),
    '#': (0x0A, 0x0A, 0x1F, 0x0A, 0x1F, 0x0A, 0x0A),
}


class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bg * (w * h))

    def put(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(c)

    def rect(self, x, y, w, h, c):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.put(xx, yy, c)

    def hline(self, x, y, w, c, t=1):
        self.rect(x, y, w, t, c)

    def vline(self, x, y, h, c, t=1):
        self.rect(x, y, t, h, c)

    def border(self, x, y, w, h, c, t=2):
        self.rect(x, y, w, t, c)
        self.rect(x, y + h - t, w, t, c)
        self.rect(x, y, t, h, c)
        self.rect(x + w - t, y, t, h, c)

    def line(self, x0, y0, x1, y1, c):
        dx, dy = abs(x1 - x0), -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.put(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def circle(self, cx, cy, r, c):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.put(xx, yy, c)

    def triangle(self, x0, y0, x1, y1, x2, y2, c):
        minx, maxx = min(x0, x1, x2), max(x0, x1, x2)
        miny, maxy = min(y0, y1, y2), max(y0, y1, y2)
        d = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
        if d == 0:
            return
        for yy in range(miny, maxy + 1):
            for xx in range(minx, maxx + 1):
                a = ((y1 - y2) * (xx - x2) + (x2 - x1) * (yy - y2)) / d
                b = ((y2 - y0) * (xx - x2) + (x0 - x2) * (yy - y2)) / d
                cc = 1 - a - b
                if a >= 0 and b >= 0 and cc >= 0:
                    self.put(xx, yy, c)

    def star(self, cx, cy, r, c):
        # 8-point burst: triangles radiating from centre
        for k in range(8):
            import math
            a0 = k * math.pi / 4
            a1 = a0 + math.pi / 8
            x0 = int(cx + r * 0.25 * math.cos(a0))
            y0 = int(cy + r * 0.25 * math.sin(a0))
            x1 = int(cx + r * math.cos(a1))
            y1 = int(cy + r * math.sin(a1))
            x2 = int(cx + r * 0.25 * math.cos(a0 + math.pi / 4))
            y2 = int(cy + r * 0.25 * math.sin(a0 + math.pi / 4))
            self.triangle(x0, y0, x1, y1, x2, y2, c)
        self.circle(cx, cy, int(r * 0.3), c)

    def text(self, x, y, s, scale, c):
        s = s.upper()
        cx = x
        for ch in s:
            g = FONT.get(ch, FONT[' '])
            for row in range(7):
                bits = g[row]
                for col in range(5):
                    if bits & (1 << (4 - col)):
                        self.rect(cx + col * scale, y + row * scale,
                                  scale, scale, c)
            cx += 6 * scale
        return cx

    def text_w(self, s, scale):
        return len(s.upper()) * 6 * scale - scale

    def text_c(self, cx, y, s, scale, c):
        self.text(cx - self.text_w(s, scale) // 2, y, s, scale, c)

    def wrap(self, s, scale, maxw):
        words = s.upper().split(' ')
        lines, cur = [], ''
        for wd in words:
            trial = (cur + ' ' + wd).strip()
            if self.text_w(trial, scale) <= maxw:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = wd
        if cur:
            lines.append(cur)
        return lines


def png_bytes(cv):
    raw = bytearray()
    stride = cv.w * 3
    for y in range(cv.h):
        raw.append(0)
        raw += cv.px[y * stride:(y + 1) * stride]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(tag, data):
        out = struct.pack('>I', len(data)) + tag + data
        out += struct.pack('>I', zlib.crc32(tag + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack('>IIBBBBB', cv.w, cv.h, 8, 2, 0, 0, 0)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr)
            + chunk(b'IDAT', comp) + chunk(b'IEND', b''))


# --- drawn scenes -------------------------------------------------------

def scene_kunar(cv, x, y, w, h):
    cv.rect(x, y, w, h, SKY2)
    cv.rect(x, y + h - 46, w, 46, (196, 176, 138))
    # mountains
    cv.triangle(x, y + h - 46, x + 90, y + 22, x + 180, y + h - 46, (120, 138, 158))
    cv.triangle(x + 130, y + h - 46, x + 250, y + 40, x + 370, y + h - 46, (96, 116, 140))
    cv.triangle(x + 320, y + h - 46, x + 430, y + 30, x + 540, y + h - 46, (120, 138, 158))
    # school building, left
    bx, by, bw, bh = x + 30, y + h - 46 - 88, 210, 88
    cv.rect(bx, by, bw, bh, (238, 226, 200))
    cv.triangle(bx - 8, by, bx + bw // 2, by - 26, bx + bw + 8, by, RED)
    cv.rect(bx, by, bw, 6, DARK)
    for i in range(4):
        cv.rect(bx + 18 + i * 50, by + 18, 30, 34, BLUE)
        cv.hline(bx + 18 + i * 50, by + 34, 30, WHITE, 2)
        cv.vline(bx + 32 + i * 50, by + 18, 34, WHITE, 2)
    cv.rect(bx + bw // 2 - 16, by + bh - 40, 32, 40, DARK)
    # depot shed, right, damaged
    dx, dy = x + w - 190, y + h - 46 - 58
    cv.rect(dx, dy, 150, 58, (150, 138, 120))
    cv.triangle(dx - 6, dy, dx + 75, dy - 22, dx + 156, dy, DARK)
    cv.rect(dx + 20, dy + 24, 34, 34, DARK)
    # explosion burst between school and depot
    ex, ey = x + w - 260, y + 78
    cv.star(ex, ey, 62, ORANGE)
    cv.star(ex, ey, 42, YELLOW)
    cv.star(ex, ey, 24, (255, 236, 160))
    # smoke puffs
    for sx, sy, r in ((ex - 66, ey - 44, 22), (ex + 58, ey - 52, 26),
                      (ex - 40, ey + 52, 18), (ex + 70, ey + 40, 20)):
        cv.circle(sx, sy, r, (120, 116, 108))
        cv.circle(sx, sy, r - 7, (150, 146, 138))
    # rubble dots on ground
    for rx, ry in ((x + 300, y + h - 30), (x + 330, y + h - 22),
                   (x + 420, y + h - 34), (x + 470, y + h - 24)):
        cv.rect(rx, ry, 12, 8, DARK)


def scene_drones(cv, x, y, w, h):
    cv.rect(x, y, w, h, (28, 34, 52))
    # city skyline, heights scaled to fit the panel
    top = h - 26 - 4
    for i, f in enumerate((0.55, 0.8, 0.65, 1.0, 0.7, 0.9, 0.6)):
        bh = int(top * f)
        bx = x + 12 + i * 44
        cv.rect(bx, y + h - 26 - bh, 34, bh + 26, (52, 58, 74))
        for wy in range(0, bh, 16):
            cv.rect(bx + 6, y + h - 26 - bh + 6 + wy, 5, 5, YELLOW)
    cv.rect(x, y + h - 26, w, 26, DARK)
    # drones with trails
    for dx, dy in ((x + 60, y + 26), (x + 150, y + 44), (x + 250, y + 20),
                   (x + 300, y + 58)):
        cv.line(dx - 26, dy + 8, dx, dy, (200, 90, 60))
        cv.rect(dx - 9, dy - 3, 18, 6, (220, 220, 220))
        cv.rect(dx - 3, dy - 9, 6, 18, (220, 220, 220))
        cv.circle(dx, dy, 3, RED)
    # moon
    cv.circle(x + w - 34, y + 24, 14, (240, 236, 210))


def scene_riyadh(cv, x, y, w, h):
    cv.rect(x, y, w, h, (246, 214, 160))
    # desert ground + towers, heights scaled to fit the panel
    gh = h // 3
    cv.rect(x, y + h - gh, w, gh, (214, 178, 120))
    top = h - gh - 4
    for i, f in enumerate((0.7, 1.0, 0.85, 0.6)):
        th = int(top * f)
        tx = x + 16 + i * 72
        cv.rect(tx, y + h - gh - th, 52, th + gh, (120, 96, 70))
        cv.rect(tx + 8, y + h - gh - th - 10, 36, 10, (120, 96, 70))
    # missile streak + intercept burst, all inside the panel
    bx, by = x + int(w * 0.66), y + int(h * 0.55)
    cv.line(x + 40, y + 14, bx, by, (140, 40, 30))
    cv.line(x + 44, y + 22, bx, by + 4, (140, 40, 30))
    cv.star(bx, by, 26, ORANGE)
    cv.star(bx, by, 15, YELLOW)
    cv.circle(x + 46, y + 16, 6, RED)
    # sun
    cv.circle(x + w - 40, y + 30, 18, YELLOW)


def scene_gaza(cv, x, y, w, h):
    cv.rect(x, y, w, h, SKY2)
    cv.rect(x, y + h - 30, w, 30, (190, 172, 140))
    # clinic building, height scaled to fit the panel
    cx, cy, cw, chh = x + 24, y + h - 30 - (h - 36), 170, h - 36
    cv.rect(cx, cy, cw, chh, WHITE)
    cv.rect(cx, cy, cw, 8, TEAL)
    cv.rect(cx + cw // 2 - 16, cy + 16, 32, 32, TEAL)
    cv.rect(cx + cw // 2 - 16, cy + 28, 32, 8, WHITE)
    cv.rect(cx + cw // 2 - 4, cy + 16, 8, 32, WHITE)
    for i in range(3):
        cv.rect(cx + 14 + i * 52, cy + 56, 30, 22, BLUE)
    # ambulance
    ax, ay = x + w - 110, y + h - 30 - 34
    cv.rect(ax, ay, 92, 30, WHITE)
    cv.rect(ax, ay, 92, 8, RED)
    cv.circle(ax + 22, ay + 30, 8, DARK)
    cv.circle(ax + 70, ay + 30, 8, DARK)
    # rubble
    for rx, ry in ((x + 210, y + h - 40), (x + 240, y + h - 34),
                   (x + 268, y + h - 42)):
        cv.rect(rx, ry, 14, 9, DARK)


def scene_ballot(cv, x, y, w, h, box_c, flag_c):
    cv.rect(x, y, w, h, SKY2)
    cv.rect(x, y + h - 30, w, 30, (196, 176, 138))
    # ballot box, height scaled to fit the panel
    box_h = h - 60
    bx, by = x + w // 2 - 70, y + h - 30 - box_h
    cv.rect(bx, by, 140, box_h, box_c)
    cv.rect(bx - 8, by - 14, 156, 16, DARK)
    cv.rect(bx + 56, by - 26, 28, 14, WHITE)
    # flag pole + flag
    cv.vline(x + 30, y + 16, h - 60, DARK, 3)
    cv.rect(x + 33, y + 16, 66, 40, flag_c)
    cv.rect(x + 33, y + 16, 66, 12, WHITE)
    # tick on box
    cv.line(bx + 46, by + box_h - 34, bx + 62, by + box_h - 18, WHITE)
    cv.line(bx + 62, by + box_h - 18, bx + 96, by + box_h - 56, WHITE)


def scene_taiwan(cv, x, y, w, h):
    cv.rect(x, y, w, h, (168, 200, 226))
    # island shape, scaled to fit the panel
    iw, ih = 84, h - 30
    ix, iy = x + 50, y + 12
    pts = [(ix, iy + ih // 6), (ix + iw // 2, iy),
           (ix + iw, iy + ih // 3), (ix + iw - 14, iy + ih),
           (ix + 16, iy + ih), (ix - 6, iy + ih // 2)]
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        cv.line(a[0], a[1], b[0], b[1], GREEN)
    cv.rect(ix + 10, iy + 8, iw - 20, ih - 16, (60, 130, 80))
    # jets, kept inside the panel
    for jx, jy in ((x + w - 120, y + 16), (x + w - 80, y + h // 2)):
        cv.triangle(jx, jy, jx + 34, jy + 8, jx, jy + 16, DARK)
        cv.line(jx - 22, jy + 8, jx, jy + 8, (200, 200, 200))
    # ballot slip
    cv.rect(x + 210, y + h - 46, 70, 34, WHITE)
    cv.rect(x + 218, y + h - 38, 54, 4, INK)
    cv.rect(x + 218, y + h - 28, 40, 4, INK)


# --- page ---------------------------------------------------------------

def build():
    cv = Canvas(W, H, PAPER)
    cv.border(8, 8, W - 16, H - 16, INK, 3)

    # masthead
    cv.text_c(W // 2, 26, 'THE WORLD', 8, INK)
    cv.text_c(W // 2, 92, 'IN ONE PAGE', 4, RED)
    cv.hline(60, 138, W - 120, INK, 2)
    cv.text_c(W // 2, 148, 'SATURDAY 28 NOVEMBER 2026', 3, INK)
    cv.hline(60, 178, W - 120, INK, 3)

    # ---- lead story: Kunar school blast ----
    lx, ly, lw = 24, 196, 640
    cv.text(lx, ly, 'LEAD STORY', 2, RED)
    cv.text(lx, ly + 26, 'SCHOOL BLAST', 5, INK)
    cv.text(lx, ly + 62, 'KILLS 7 PUPILS', 5, INK)
    cv.text(lx, ly + 100, 'IN AFGHANISTAN', 5, RED)
    sub = cv.wrap('EXPLOSION AT A MINE DEPOT BESIDE A SCHOOL IN '
                  'ASADABAD, KUNAR. ABOUT 100 PEOPLE HURT.',
                  2, lw)
    yy = ly + 148
    for ln in sub:
        cv.text(lx, yy, ln, 2, INK)
        yy += 20
    scene_kunar(cv, lx, yy + 4, lw, 168)

    # ---- right column: Ukraine + Riyadh ----
    rx, rw = 688, 312
    ry = 196
    cv.text(rx, ry, 'UKRAINE', 2, RED)
    hh = ry + 20
    for ln in cv.wrap('RUSSIA CLAIMS 1,246 DRONES DOWNED IN ONE NIGHT',
                      2, rw):
        cv.text(rx, hh, ln, 2, INK)
        hh += 15
    scene_drones(cv, rx, hh + 4, rw, 76)
    hh += 88
    for ln in cv.wrap('KYIV SEEKS A BLACK SEA CEASEFIRE FOR GRAIN SHIPS.',
                      2, rw):
        cv.text(rx, hh, ln, 2, INK)
        hh += 15
    hh += 8
    cv.hline(rx, hh, rw, GREY, 1)
    hh += 8
    cv.text(rx, hh, 'RIYADH', 2, RED)
    hh += 20
    for ln in cv.wrap('SAUDI AIR DEFENCE DOWNS HOUTHI MISSILE', 2, rw):
        cv.text(rx, hh, ln, 2, INK)
        hh += 15
    scene_riyadh(cv, rx, hh + 4, rw, 76)
    hh += 88
    for ln in cv.wrap('THIRD SUCH WEAPON AIMED AT THE KINGDOM IN '
                      '72 HOURS.', 2, rw):
        cv.text(rx, hh, ln, 2, INK)
        hh += 15

    # ---- middle row: three stories ----
    my = 578
    cv.hline(24, my - 12, W - 48, INK, 2)
    cols = [
        ('GAZA', 'STRIKE KILLS 2 MSF STAFF', 'ISRAEL ADMITS THE HIT OUTSIDE A CLINIC. 17 MSF STAFF NOW DEAD.', scene_gaza),
        ('VICTORIA', 'CONSERVATIVES WIN BIG', 'LABOR OUT AFTER 12 YEARS. JESS WILSON, FIRST WOMAN ELECTED PREMIER.', None),
        ('TAIWAN', 'LOCAL VOTE, JETS NEARBY', 'KMT HOLDS TAIPEI AS CHINA SENDS 33 JETS AND 8 WARSHIPS.', None),
    ]
    cw = 312
    for i, (kicker, head, body, scene) in enumerate(cols):
        cx = 24 + i * (cw + 16)
        cv.text(cx, my, kicker, 2, RED)
        hh = my + 24
        for ln in cv.wrap(head, 3, cw):
            cv.text(cx, hh, ln, 3, INK)
            hh += 30
        if scene is not None:
            scene(cv, cx, hh + 4, cw, 90)
        elif kicker == 'VICTORIA':
            scene_ballot(cv, cx, hh + 4, cw, 90, BLUE, (0, 60, 120))
        else:
            scene_taiwan(cv, cx, hh + 4, cw, 90)
        by = hh + 102
        for ln in cv.wrap(body, 2, cw):
            cv.text(cx, by, ln, 2, INK)
            by += 16

    # ---- digest strip ----
    dy = 826
    cv.hline(24, dy - 10, W - 48, INK, 2)
    cv.text(24, dy, 'THE DAY IN BRIEF', 3, INK)
    dy += 34
    left = [
        'KUWAIT: IRAN DRONE KILLS 2 ITALIANS',
        'US SEIZES SHIP IN GULF OF OMAN',
        'HORMUZ: IRAN HITS SHIPPING',
        'SPAIN VOTES SUNDAY, RIGHT AHEAD',
        'GERMANY PASSES RECORD 556BN BUDGET',
        'KENYA: CULT LEADER GUILTY, 123 DEAD',
        'PERU: ARMY HELICOPTER CRASH, 8 DEAD',
        'MYANMAR: WEDDING STRIKE KILLS 20',
    ]
    right = [
        'UGANDA: FIRST AFRICA EBOLA MRNA TRIAL',
        'MARKETS REBOUND, S AND P UP 1.6 PCT',
        'N KOREA HACKERS LAUNDER 6.3BN CRYPTO',
        'UN: HUNGER TO DEEPEN IN 16 NATIONS',
        'ZELENSKY HITS TRUMP-PUTIN FRIENDSHIP',
        'BEPICOLOMBO REACHES MERCURY',
        'PERU AND ECUADOR FLOODS, EL NINO',
        'CANADA UPHOLDS QUEBEC FAITH LAW',
    ]
    for i, item in enumerate(left):
        cv.text(24, dy + i * 15, '* ' + item, 2, INK)
    for i, item in enumerate(right):
        cv.text(512, dy + i * 15, '* ' + item, 2, INK)

    # ---- footer ----
    fy = 996
    cv.hline(24, fy - 8, W - 48, INK, 2)
    cv.text_c(W // 2, fy + 2, 'ALL STORIES REPORTED ON SATURDAY 28 NOVEMBER 2026',
              2, GREY)
    return cv


def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', 'out')
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, 'entry.png')
    data = png_bytes(build())
    with open(path, 'wb') as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == '__main__':
    main()
