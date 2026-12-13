import math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ICONS = sys.argv[1]
OUT = sys.argv[2]
S = 2  # supersampling

TONES = {
    "apricot":  {"bg": (253, 232, 214), "a": (232, 168, 120), "b": (210, 120, 90)},
    "lilac":    {"bg": (236, 229, 248), "a": (176, 150, 214), "b": (120, 95, 170)},
    "turquoise":{"bg": (222, 242, 240), "a": (120, 196, 190), "b": (60, 140, 140)},
}

def star(cx, cy, r):
    pts = []
    for k in range(16):
        ang = math.pi / 8 * k + math.pi / 8
        rr = r if k % 2 == 0 else r * 0.62
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    return pts

ZC=[(38,110,160),(40,140,100),(214,160,60),(196,92,62),(70,160,170)]
def zellige(w, h, tone, alpha):
    t = TONES[tone]
    img = Image.new("RGBA", (w, h), t["bg"] + (255,))
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    step = 46 * S
    r = 17 * S
    for j in range(-1, h // step + 2):
        for i in range(-1, w // step + 2):
            cx, cy = i * step, j * step
            c=ZC[(i+2*j)%len(ZC)]; d.polygon(star(cx, cy, r), fill=c + (alpha,), outline=(250,246,238,alpha))
            d.ellipse([cx - 4 * S, cy - 4 * S, cx + 4 * S, cy + 4 * S], fill=(250,246,238,alpha+40))
            # petites croix entre les étoiles
            mx, my = cx + step / 2, cy + step / 2
            q = 7 * S
            d.polygon([(mx, my - q), (mx + q, my), (mx, my + q), (mx - q, my)], fill=ZC[(i+2*j+2)%len(ZC)] + (int(alpha * 0.9),))
            # liens (lignes de la grille)
            d.line([(cx + r, cy), (cx + step - r, cy)], fill=t["b"] + (int(alpha * 0.6),), width=2 * S)
            d.line([(cx, cy + r), (cx, cy + step - r)], fill=t["b"] + (int(alpha * 0.6),), width=2 * S)
    img.alpha_composite(lay)
    # voile doux au centre pour laisser l'icône lisible
    veil = Image.new("L", (w, h), 0)
    vd = ImageDraw.Draw(veil)
    vd.ellipse([w * 0.18, h * 0.02, w * 0.82, h * 1.05], fill=150)
    veil = veil.filter(ImageFilter.GaussianBlur(18 * S))
    img.paste(Image.new("RGBA", (w, h), t["bg"] + (255,)), (0, 0), veil)
    return img

def tile(name, label, tone, alpha, font):
    W, H = 300 * S, 330 * S
    band = int(H * 0.62)
    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, H - 1], radius=34 * S, fill=255)
    body = Image.new("RGBA", (W, H), (255, 252, 248, 255))
    body.paste(zellige(W, band, tone, alpha), (0, 0))
    ic = Image.open(f"{ICONS}/plus_icone_{name}.png").convert("RGBA")
    size = int(band * 0.86)
    ic = ic.resize((size, size), Image.LANCZOS)
    body.alpha_composite(ic, ((W - size) // 2, band - size + 6 * S))
    d = ImageDraw.Draw(body)
    tw = d.textlength(label, font=font)
    d.text(((W - tw) / 2, band + (H - band) / 2 - 22 * S), label, font=font, fill=(58, 34, 82))
    card.paste(body, (0, 0), mask)
    ImageDraw.Draw(card).rounded_rectangle([0, 0, W - 1, H - 1], radius=34 * S, outline=(230, 220, 214), width=2 * S)
    return card

font = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 38 * S)
tfont = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 34 * S)
sfont = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 26 * S)
rows = [
    ("Ma vie", "apricot", [("quotidien", "Quotidien"), ("courses", "Courses"), ("rendez_vous", "Rendez-vous")]),
    ("Mon plan et mes repères", "lilac", [("modeles", "Modèles"), ("bilan", "Bilan"), ("journal", "Journal")]),
    ("Réglages", "turquoise", [("ambiance", "Ambiance"), ("rappels", "Rappels"), ("voix", "Voix")]),
]
variants = [("C — couleurs douces", 95), ("D — couleurs vives", 170)]
pad, gap = 40 * S, 24 * S
colw = 3 * 300 * S + 2 * gap
W = pad * 3 + colw * 2
H = pad + 60 * S + len(rows) * (330 * S + 70 * S) + pad
page = Image.new("RGBA", (W, H), (250, 244, 238, 255))
d = ImageDraw.Draw(page)
for vi, (vname, alpha) in enumerate(variants):
    x0 = pad + vi * (colw + pad)
    d.text((x0, pad - 10 * S), vname, font=tfont, fill=(58, 34, 82))
    y = pad + 60 * S
    for title, tone, items in rows:
        d.text((x0, y), title, font=sfont, fill=(58, 34, 82))
        y += 44 * S
        for k, (n, lab) in enumerate(items):
            page.alpha_composite(tile(n, lab, tone, alpha, font), (x0 + k * (300 * S + gap), y))
        y += 330 * S + 26 * S
page = page.resize((W // S, H // S), Image.LANCZOS).convert("RGB")
if page.width > 1600:
    page = page.resize((1600, int(page.height * 1600 / page.width)), Image.LANCZOS)
page.save(OUT, optimize=True)
print(OUT, page.size)
