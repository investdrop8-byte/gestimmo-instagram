import numpy as np
from PIL import Image
from scipy import ndimage
BG = np.array([241, 234, 252], float)
SRC = "/home/claude/gestimmo-instagram/edlya/v3/images/"

def coin(fichier, box, graine, exclure=None, sortie=None):
    im = np.asarray(Image.open(SRC + fichier).convert("RGB")).astype(float)
    x0, y0, x1, y1 = box
    c = im[y0:y1, x0:x1]
    d = np.sqrt(((c - BG) ** 2).sum(-1))
    dur = d > 12
    lab, n = ndimage.label(dur)
    gx, gy = graine[0] - x0, graine[1] - y0
    garde = lab == lab[gy, gx]
    garde = ndimage.binary_dilation(garde, iterations=2)
    a = np.clip((d - 4) / 18, 0, 1) * garde
    if exclure:
        ex0, ey0, ex1, ey1 = [v - o for v, o in zip(exclure, (x0, y0, x0, y0))]
        zone = np.zeros_like(a, bool); zone[max(ey0,0):ey1, max(ex0,0):ex1] = True
        btn = np.sqrt(((c - np.array([107, 63, 160])) ** 2).sum(-1)) < 60
        blanc = (c.min(-1) > 225)
        a[zone & (btn | blanc)] = 0
    # couleur « dé-mélangée » du fond pour les bords
    al = np.maximum(a, 1e-3)[..., None]
    rgb = np.clip((c - BG * (1 - al)) / al, 0, 255)
    out = np.dstack([rgb, a * 255]).astype(np.uint8)
    Image.fromarray(out, "RGBA").save(sortie)
    print(sortie, out.shape)

coin("2026-12-25-post-1.jpg", (600, 860, 1080, 1350), (1075, 1345), sortie="coin-post.png")
coin("2026-12-27-story.jpg", (500, 1240, 1080, 1920), (1075, 1915), exclure=(500, 1410, 600, 1545), sortie="coin-story.png")
