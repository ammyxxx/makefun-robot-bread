import os, struct, zlib, math

W = H = 1024
px = bytearray(W * H * 3)

def setp(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        row = bytes(c) * (min(W, x1) - max(0, x0))
        i = (y * W + max(0, x0)) * 3
        px[i:i+len(row)] = row

def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        t = (y - cy) / ry
        if abs(t) > 1:
            continue
        dx = int(rx * math.sqrt(1 - t * t))
        rect(cx - dx, y, cx + dx, y + 1, c)

def rrect(x0, y0, x1, y1, r, c):
    rect(x0 + r, y0, x1 - r, y1, c)
    rect(x0, y0 + r, x1, y1 - r, c)
    for cx, cy in ((x0+r, y0+r), (x1-r, y0+r), (x0+r, y1-r), (x1-r, y1-r)):
        ellipse(cx, cy, r, r, c)

def line(x0, y0, x1, y1, w, c):
    n = max(abs(x1-x0), abs(y1-y0), 1)
    for i in range(n + 1):
        ellipse(int(x0 + (x1-x0)*i/n), int(y0 + (y1-y0)*i/n), w, w, c)

def ring(cx, cy, r, w, c):
    for a in range(0, 360, 2):
        ellipse(int(cx + r*math.cos(math.radians(a))), int(cy + r*math.sin(math.radians(a))), w, w, c)

# background gradient + floor
for y in range(H):
    t = y / H
    rect(0, y, W, y + 1, (int(203-30*t), int(213-25*t), int(225-15*t)))
rect(0, 880, W, H, (148, 163, 184))
line(0, 880, W, 880, 3, (100, 116, 139))

INK = (30, 36, 43)
WHITE = (248, 250, 252)
GREY = (203, 213, 225)

# antenna
line(512, 105, 512, 160, 7, INK)
ellipse(512, 92, 26, 26, (244, 114, 182))
ring(512, 92, 26, 3, INK)

# arms behind tray
line(330, 620, 235, 700, 34, GREY)
line(694, 620, 789, 700, 34, GREY)
line(330, 620, 235, 700, 4, INK)
line(694, 620, 789, 700, 4, INK)

# body
rrect(322, 470, 702, 930, 70, INK)
rrect(330, 478, 694, 922, 64, WHITE)
ellipse(512, 820, 90, 60, (224, 242, 254))
ring(512, 820, 55, 5, (56, 189, 248))

# head
rrect(292, 150, 732, 470, 90, INK)
rrect(300, 158, 724, 462, 84, WHITE)
ellipse(285, 310, 34, 60, (148, 163, 184))
ellipse(739, 310, 34, 60, (148, 163, 184))

# face screen
rrect(360, 215, 664, 420, 60, (15, 23, 42))
# eyes: happy arcs
for cx in (450, 574):
    for a in range(200, 341, 3):
        ellipse(int(cx + 34*math.cos(math.radians(a))), int(320 + 30*math.sin(math.radians(a))), 8, 8, (34, 211, 238))
# raised brow + sweat
line(420, 255, 480, 240, 6, (34, 211, 238))
ellipse(640, 255, 13, 20, (125, 211, 252))
# crooked proud mouth
for a in range(15, 166, 3):
    ellipse(int(512 + 52*math.cos(math.radians(a))), int(345 + 34*math.sin(math.radians(a))), 7, 7, (251, 191, 36))
# blush
ellipse(400, 365, 30, 15, (251, 113, 133))
ellipse(624, 365, 30, 15, (251, 113, 133))

# tray
rrect(212, 688, 812, 730, 20, INK)
rrect(220, 694, 804, 724, 16, (71, 85, 105))
ellipse(235, 705, 42, 34, WHITE)
ellipse(789, 705, 42, 34, WHITE)
ring(235, 705, 40, 3, INK)
ring(789, 705, 40, 3, INK)

# lopsided burnt bread on tray
ellipse(512, 640, 205, 92, INK)
ellipse(512, 632, 196, 84, (180, 83, 9))
ellipse(450, 600, 130, 55, (217, 119, 6))
ellipse(600, 650, 90, 42, (146, 64, 14))
for cx, cy, r in ((430, 615, 34), (545, 590, 26), (625, 640, 30)):
    ellipse(cx, cy, r, int(r*0.6), (41, 23, 14))
for x0, y0, x1, y1 in ((400, 600, 470, 625), (500, 585, 570, 610), (580, 625, 650, 645)):
    line(x0, y0, x1, y1, 6, (253, 230, 138))

# smoke curls rising beside the head
for cx, cy in ((255, 520), (769, 520), (512, 505)):
    ring(cx, cy, 24, 5, (100, 116, 139))
    ring(cx, cy - 44, 16, 4, (148, 163, 184))

def chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xffffffff)

raw = b"".join(b"\x00" + bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 9))
       + chunk(b"IEND", b""))

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.png"), "wb") as f:
    f.write(png)
