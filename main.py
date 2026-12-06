
import os, struct, zlib

W, H = 512, 512

def _chunk(typ, data):
    c = struct.pack(">I", len(data)) + typ + data
    return c + struct.pack(">I", zlib.crc32(typ + data) & 0xffffffff)

def save_png(path, px):
    raw = b"".join(b"\x00" + b"".join(bytes(p) for p in row) for row in px)
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    data = (b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr) +
            _chunk(b"IDAT", zlib.compress(raw, 9)) + _chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(data)

def disc(px, cx, cy, r, col):
    for y in range(max(0, cy - r), min(H, cy + r + 1)):
        for x in range(max(0, cx - r), min(W, cx + r + 1)):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                px[y][x] = col

def ell(px, cx, cy, rx, ry, col):
    for y in range(max(0, cy - ry), min(H, cy + ry + 1)):
        for x in range(max(0, cx - rx), min(W, cx + rx + 1)):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                px[y][x] = col

def tri(px, p1, p2, p3, col):
    xs = [p1[0], p2[0], p3[0]]
    ys = [p1[1], p2[1], p3[1]]
    for y in range(max(0, min(ys)), min(H, max(ys) + 1)):
        for x in range(max(0, min(xs)), min(W, max(xs) + 1)):
            d1 = (x - p2[0]) * (p1[1] - p2[1]) - (p1[0] - p2[0]) * (y - p2[1])
            d2 = (x - p3[0]) * (p2[1] - p3[1]) - (p2[0] - p3[0]) * (y - p3[1])
            d3 = (x - p1[0]) * (p3[1] - p1[1]) - (p3[0] - p1[0]) * (y - p1[1])
            neg = (d1 < 0) or (d2 < 0) or (d3 < 0)
            pos = (d1 > 0) or (d2 > 0) or (d3 > 0)
            if not (neg and pos):
                px[y][x] = col

def line(px, x1, y1, x2, y2, col, w=2):
    steps = max(abs(x2 - x1), abs(y2 - y1), 1) * 2
    for i in range(steps + 1):
        t = i / steps
        x = round(x1 + (x2 - x1) * t)
        y = round(y1 + (y2 - y1) * t)
        for dy in range(-w // 2, w // 2 + 1):
            for dx in range(-w // 2, w // 2 + 1):
                if 0 <= x + dx < W and 0 <= y + dy < H:
                    px[y + dy][x + dx] = col

# Cute ginger cat, drawn with code: triangle ears, green eyes, whiskers.
px = [[(198, 226, 245) for _ in range(W)] for _ in range(H)]
ell(px, 256, 470, 140, 65, (245, 180, 100))  # body
tri(px, (150, 190), (190, 90), (225, 185), (230, 150, 70))   # left ear
tri(px, (362, 190), (322, 90), (287, 185), (230, 150, 70))   # right ear
tri(px, (168, 175), (190, 115), (212, 172), (245, 150, 150)) # left inner ear
tri(px, (344, 175), (322, 115), (300, 172), (245, 150, 150)) # right inner ear
disc(px, 256, 270, 142, (200, 130, 60))      # head outline
disc(px, 256, 270, 135, (245, 180, 100))     # face
line(px, 230, 140, 226, 168, (220, 140, 60), 4)  # forehead stripes
line(px, 256, 135, 256, 165, (220, 140, 60), 4)
line(px, 282, 140, 286, 168, (220, 140, 60), 4)
disc(px, 205, 255, 20, (90, 170, 95))        # left eye
disc(px, 307, 255, 20, (90, 170, 95))        # right eye
disc(px, 205, 255, 9, (30, 30, 30))          # pupils
disc(px, 307, 255, 9, (30, 30, 30))
disc(px, 208, 250, 4, (255, 255, 255))       # eye highlights
disc(px, 310, 250, 4, (255, 255, 255))
tri(px, (246, 292), (266, 292), (256, 306), (240, 130, 140))  # nose
line(px, 256, 306, 244, 318, (120, 80, 50), 2)  # mouth
line(px, 256, 306, 268, 318, (120, 80, 50), 2)
line(px, 130, 290, 195, 298, (90, 70, 50), 2)  # whiskers
line(px, 130, 310, 195, 306, (90, 70, 50), 2)
line(px, 382, 290, 317, 298, (90, 70, 50), 2)
line(px, 382, 310, 317, 306, (90, 70, 50), 2)
disc(px, 175, 305, 12, (245, 170, 160))      # blush
disc(px, 337, 305, 12, (245, 170, 160))
ell(px, 195, 470, 40, 22, (245, 180, 100))   # paws
ell(px, 317, 470, 40, 22, (245, 180, 100))

os.makedirs("/output", exist_ok=True)
save_png("/output/entry.png", px)
