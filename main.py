import os
from PIL import Image, ImageDraw

W = H = 1024
img = Image.new("RGB", (W, H), (148, 175, 190))
d = ImageDraw.Draw(img, "RGBA")
INK = (28, 42, 52)

# cold backdrop: wall panels + warm spotlight behind robot
for x in range(0, W, 128):
    d.line([(x, 0), (x, 820)], fill=(120, 150, 168, 120), width=4)
d.rectangle([0, 820, W, H], fill=(96, 122, 138))
d.ellipse([90, 40, 934, 940], fill=(214, 230, 238, 90))

# floor shadow
d.ellipse([150, 905, 880, 985], fill=(0, 0, 0, 55))

# legs and feet (subject fills ~80% of frame)
for x in (395, 565):
    d.rounded_rectangle([x, 790, x + 65, 925], 28, fill=(92, 116, 130), outline=INK, width=7)
    d.rounded_rectangle([x - 35, 910, x + 115, 965], 26, fill=(52, 72, 86), outline=INK, width=7)

# body
d.rounded_rectangle([250, 455, 775, 840], 105, fill=(232, 238, 240), outline=INK, width=11)
d.rounded_rectangle([375, 545, 650, 730], 55, fill=(245, 197, 66), outline=INK, width=8)
d.ellipse([478, 590, 548, 660], fill=(232, 92, 52), outline=INK, width=6)

# arms holding tray out front
d.line([(270, 560), (150, 720), (235, 790)], fill=INK, width=76, joint="curve")
d.line([(270, 560), (150, 720), (235, 790)], fill=(120, 144, 156), width=58, joint="curve")
d.line([(755, 560), (875, 720), (790, 790)], fill=INK, width=76, joint="curve")
d.line([(755, 560), (875, 720), (790, 790)], fill=(120, 144, 156), width=58, joint="curve")

# lopsided burnt loaf: tall left, slumped right, dark crust
d.polygon([(300, 760), (310, 650), (390, 585), (520, 565), (640, 600),
           (725, 670), (735, 760)], fill=(196, 118, 58), outline=INK, width=10)
d.polygon([(330, 735), (345, 660), (420, 610), (530, 598), (630, 628),
           (695, 680), (700, 735)], fill=(226, 158, 86))
# burnt patches
for cx, cy, rx, ry in [(430, 625, 85, 38), (620, 650, 70, 32), (520, 600, 60, 26)]:
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(92, 52, 30, 190))
# cracks
for pts in [[(400, 620), (440, 650), (425, 690), (465, 720)],
            [(545, 605), (575, 640), (555, 675), (590, 710)],
            [(650, 640), (625, 670), (650, 705)]]:
    d.line(pts, fill=(62, 34, 20), width=9, joint="curve")

# baking tray under loaf
d.polygon([(215, 760), (810, 760), (770, 825), (255, 825)], fill=(70, 88, 102), outline=INK, width=9)
d.line([(235, 782), (790, 782)], fill=(170, 190, 200), width=7)

# hands gripping tray edges
for cx in (225, 800):
    d.ellipse([cx - 48, 740, cx + 48, 836], fill=(176, 190, 197), outline=INK, width=8)

# neck and big head
d.rectangle([465, 410, 560, 480], fill=(92, 116, 130), outline=INK, width=7)
d.rounded_rectangle([195, 130, 830, 465], 125, fill=(248, 250, 250), outline=INK, width=12)
for x in (140, 830):
    d.rounded_rectangle([x, 260, x + 55, 385], 22, fill=(255, 122, 84), outline=INK, width=8)
# chef hat, slightly crooked
for cx, cy, r in [(360, 115, 72), (465, 78, 88), (575, 108, 68)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255), outline=INK, width=8)
d.polygon([(320, 150), (625, 128), (630, 198), (325, 220)], fill=(255, 255, 255), outline=INK, width=8)

# face screen
d.rounded_rectangle([265, 205, 760, 420], 90, fill=(30, 44, 54), outline=INK, width=8)
# proud-but-sheepish eyes: raised inner brows, glancing at bread
d.line([(350, 245), (445, 272)], fill=(255, 213, 79), width=14)
d.line([(675, 245), (580, 272)], fill=(255, 213, 79), width=14)
for cx in (405, 620):
    d.ellipse([cx - 46, 278, cx + 46, 368], fill=(128, 222, 234))
    d.ellipse([cx - 16, 318, cx + 20, 358], fill=(20, 34, 44))
    d.ellipse([cx - 8, 288, cx + 14, 312], fill=(255, 255, 255))
# wobbly proud smile
d.arc([455, 330, 575, 425], 20, 160, fill=(255, 213, 79), width=14)
d.line([(560, 392), (592, 378)], fill=(255, 213, 79), width=12)
# embarrassed cheeks + sweat drop
for cx in (320, 705):
    d.ellipse([cx - 40, 360, cx + 40, 405], fill=(255, 120, 110, 200))
d.polygon([(735, 225), (712, 275), (758, 275)], fill=(128, 222, 234), outline=INK, width=5)

# smoke wisps from burnt loaf
for x in (420, 520, 620):
    d.arc([x - 30, 490, x + 30, 570], 270, 90, fill=(70, 82, 92, 210), width=11)
    d.arc([x - 24, 435, x + 24, 505], 90, 270, fill=(70, 82, 92, 160), width=10)

# flour dust puffs
for cx, cy, r in [(150, 600, 36), (885, 590, 42), (185, 480, 25), (850, 465, 28)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, 180))

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
img.save(os.path.join(out_dir, "entry.png"))
