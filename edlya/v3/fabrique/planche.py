import sys
from PIL import Image, ImageDraw, ImageFont
JOURS = {"2026-12-28": "Lun 28/12", "2026-12-29": "Mar 29/12", "2026-12-30": "Mer 30/12", "2026-12-31": "Jeu 31/12",
         "2027-01-01": "Ven 1/01", "2027-01-02": "Sam 2/01", "2027-01-03": "Dim 3/01"}
def planche(kind, heure, w, h, sortie):
    cols, pad, lab = 4, 24, 70
    rows = 2
    W = cols * w + (cols + 1) * pad
    H = rows * (h + lab) + (rows + 1) * pad - pad + pad
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
    for i, (dt, j) in enumerate(JOURS.items()):
        x = pad + (i % cols) * (w + pad); y = pad + (i // cols) * (h + lab + pad)
        d.text((x, y + 12), f"{j} · {heure}", fill=(30, 22, 55), font=f)
        t = Image.open(f"out/{dt}-{kind}.jpg").resize((w, h), Image.LANCZOS)
        im.paste(t, (x, y + lab - 10))
    im.save(sortie, quality=88)
planche("post-1", "12 h 30", 540, 675, "edlya-posts-28dec-3jan.jpg")
planche("story", "8 h 30", 405, 720, "edlya-stories-28dec-3jan.jpg")
