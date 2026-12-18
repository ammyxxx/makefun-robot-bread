import os
from PIL import Image, ImageDraw

W = H = 1024
img = Image.new("RGB", (W, H), (255, 243, 224))
d = ImageDraw.Draw(img, "RGBA")

# soft background circles
for cx, cy, r, c in [(180, 180, 150, (255, 224, 178, 120)),
                     (850, 220, 190, (255, 205, 210, 110)),
                     (820, 850, 170, (200, 230, 201, 110)),
                     (150, 840, 130, (187, 222, 251, 110))]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)

# floor shadow
d.ellipse([240, 880, 790, 960], fill=(0, 0, 0, 35))

# legs and feet
for x in (420, 560):
    d.rounded_rectangle([x, 760, x + 55, 900], 25, fill=(120, 144, 156))
    d.rounded_rectangle([x - 25, 885, x + 95, 935], 25, fill=(84, 110, 122))

# body
d.rounded_rectangle([330, 470, 695, 800], 90, fill=(236, 239, 241),
                    outline=(120, 144, 156), width=8)
d.rounded_rectangle([420, 560, 605, 720], 50, fill=(255, 213, 79))
d.ellipse([485, 600, 540, 655], fill=(255, 112, 67))

# arms reaching to bread
d.line([(345, 560), (270, 700), (390, 760)], fill=(120, 144, 156), width=58, joint="curve")
d.line([(680, 560), (760, 700), (640, 760)], fill=(120, 144, 156), width=58, joint="curve")

# bread loaf held in front
d.rounded_rectangle([360, 650, 665, 830], 85, fill=(222, 164, 94),
                    outline=(160, 102, 48), width=7)
d.rounded_rectangle([385, 675, 640, 760], 60, fill=(240, 193, 122))
for x in (450, 520, 590):
    d.arc([x - 35, 680, x + 35, 740], 200, 340, fill=(160, 102, 48), width=9)

# hands over bread
for cx in (375, 650):
    d.ellipse([cx - 42, 720, cx + 42, 804], fill=(176, 190, 197),
              outline=(120, 144, 156), width=6)

# neck and head
d.rectangle([475, 430, 550, 490], fill=(120, 144, 156))
d.rounded_rectangle([300, 170, 725, 470], 110, fill=(250, 250, 250),
                    outline=(120, 144, 156), width=9)
# ears
for x in (255, 725):
    d.rounded_rectangle([x, 285, x + 45, 385], 20, fill=(255, 138, 101))
# chef hat tilted on head
for cx, cy, r in [(390, 150, 62), (470, 115, 75), (555, 140, 60)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255),
              outline=(176, 190, 197), width=6)
d.rounded_rectangle([360, 150, 590, 215], 28, fill=(255, 255, 255),
                    outline=(176, 190, 197), width=6)

# face screen
d.rounded_rectangle([355, 225, 670, 420], 80, fill=(38, 50, 56))
# eyes
for cx in (445, 580):
    d.ellipse([cx - 38, 275, cx + 38, 355], fill=(128, 222, 234))
    d.ellipse([cx - 14, 290, cx + 16, 330], fill=(255, 255, 255))
# smile
d.arc([465, 320, 560, 405], 15, 165, fill=(255, 213, 79), width=12)
# cheeks
for cx in (395, 630):
    d.ellipse([cx - 32, 355, cx + 32, 395], fill=(255, 138, 128, 180))

# steam curls rising from warm bread
for x in (455, 512, 570):
    d.arc([x - 28, 565, x + 28, 640], 270, 90, fill=(176, 190, 197, 200), width=10)
    d.arc([x - 22, 505, x + 22, 570], 90, 270, fill=(176, 190, 197, 160), width=9)

# flour dust puffs
for cx, cy, r in [(250, 620, 34), (790, 610, 40), (300, 520, 24), (740, 500, 26)]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, 170))

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
img.save(os.path.join(out_dir, "entry.png"))
