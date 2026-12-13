import math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = sys.argv[1]
S = 4
PLUM = (58, 27, 86)
TURQ, CORAL, APRI = (59, 186, 190), (253, 102, 57), (254, 151, 51)
TONES = {"apricot": (253, 232, 214), "lilac": (236, 229, 248), "turquoise": (222, 242, 240)}
ZC = [(28, 24, 30)] * 5

# ---------- zellige C (couleurs douces) ----------
def star(cx, cy, r):
    return [(cx + (r if k % 2 == 0 else r * 0.62) * math.cos(math.pi / 8 * k + math.pi / 8), cy + (r if k % 2 == 0 else r * 0.62) * math.sin(math.pi / 8 * k + math.pi / 8)) for k in range(16)]

def zellige(w, h, tone, alpha=26):
    img = Image.new("RGBA", (w, h), TONES[tone] + (255,))
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    step, r = 46 * S, 17 * S
    for j in range(-1, h // step + 2):
        for i in range(-1, w // step + 2):
            cx, cy = i * step, j * step
            d.polygon(star(cx, cy, r), fill=ZC[(i + 2 * j) % 5] + (alpha,), outline=(250, 246, 238, alpha))
            d.ellipse([cx - 4 * S, cy - 4 * S, cx + 4 * S, cy + 4 * S], fill=(250, 246, 238, alpha))
            mx, my, q = cx + step / 2, cy + step / 2, 7 * S
            d.polygon([(mx, my - q), (mx + q, my), (mx, my + q), (mx - q, my)], fill=ZC[(i + 2 * j + 2) % 5] + (int(alpha * 0.9),))
    img.alpha_composite(lay)
    veil = Image.new("L", (w, h), 0)
    ImageDraw.Draw(veil).ellipse([w * 0.2, h * 0.06, w * 0.8, h * 1.02], fill=200)
    veil = veil.filter(ImageFilter.GaussianBlur(18 * S))
    img.paste(Image.new("RGBA", (w, h), TONES[tone] + (255,)), (0, 0), veil)
    return img

# ---------- dessin au trait ----------
class Pen:
    def __init__(self, d, ox, oy, k, w):
        self.d, self.ox, self.oy, self.k, self.w = d, ox, oy, k, w
    def p(self, x, y):
        return (self.ox + x * self.k, self.oy + y * self.k)
    def line(self, pts, col=PLUM, w=None):
        w = w or self.w
        P = [self.p(*q) for q in pts]
        self.d.line(P, fill=col, width=int(w), joint="curve")
        for q in (P[0], P[-1]):
            self.d.ellipse([q[0] - w / 2, q[1] - w / 2, q[0] + w / 2, q[1] + w / 2], fill=col)
    def rrect(self, x0, y0, x1, y1, r, col=PLUM, fill=None, w=None):
        self.d.rounded_rectangle([*self.p(x0, y0), *self.p(x1, y1)], radius=r * self.k, outline=col, fill=fill, width=int(w or self.w))
    def circle(self, cx, cy, r, col=PLUM, fill=None, w=None):
        self.d.ellipse([*self.p(cx - r, cy - r), *self.p(cx + r, cy + r)], outline=col, fill=fill, width=int(w or self.w))
    def arc(self, cx, cy, r, a0, a1, col=PLUM, w=None):
        self.d.arc([*self.p(cx - r, cy - r), *self.p(cx + r, cy + r)], a0, a1, fill=col, width=int(w or self.w))
    def poly(self, pts, fill=None, col=PLUM, w=None):
        self.d.polygon([self.p(*q) for q in pts], fill=fill, outline=None)
        self.line(list(pts) + [pts[0]], col, w)

# chaque icône dans un carré 0..100, trait prune, un seul accent
def quotidien(p):  # verre à thé marocain fumant : le rituel du quotidien
    p.poly([(30, 38), (70, 38), (63, 84), (37, 84)], fill=TURQ + (60,))
    p.d.polygon([p.p(33, 58), p.p(67, 58), p.p(63, 84), p.p(37, 84)], fill=TURQ)
    p.line([(30, 38), (70, 38)])
    p.line([(26, 90), (74, 90)])
    for x in (42, 50, 58):
        p.line([(x, 30), (x - 3, 22), (x + 1, 14)], w=p.w * 0.8)

def courses(p):  # sac de courses avec une feuille
    p.poly([(24, 38), (76, 38), (72, 88), (28, 88)], fill=None)
    p.arc(50, 38, 13, 180, 360)
    p.d.ellipse([*p.p(44, 54), *p.p(64, 74)], fill=APRI)
    p.line([(54, 56), (60, 46)], col=PLUM, w=p.w * 0.8)

def rendezvous(p):  # calendrier avec un jour marqué
    p.rrect(18, 24, 82, 86, 8)
    p.line([(18, 40), (82, 40)])
    p.line([(34, 16), (34, 30)]); p.line([(66, 16), (66, 30)])
    for yy in (54, 70):
        for xx in (32, 50, 68):
            p.d.ellipse([*p.p(xx - 3, yy - 3), *p.p(xx + 3, yy + 3)], fill=PLUM)
    p.d.ellipse([*p.p(60, 62), *p.p(76, 78)], fill=CORAL)

def modeles(p):  # trois journées types empilées
    p.rrect(30, 14, 82, 66, 6, fill=None)
    p.rrect(24, 22, 76, 74, 6, fill=(255, 252, 248))
    p.rrect(18, 30, 70, 84, 6, fill=(255, 252, 248))
    p.d.rounded_rectangle([*p.p(26, 40), *p.p(50, 48)], radius=3 * p.k, fill=TURQ)
    p.line([(26, 58), (62, 58)]); p.line([(26, 70), (54, 70)])

def bilan(p):  # le soir : croissant de lune et deux lignes cochées
    p.d.ellipse([*p.p(54, 10), *p.p(86, 42)], fill=APRI)
    p.d.ellipse([*p.p(62, 6), *p.p(92, 36)], fill=(255, 255, 255, 0))
    p.line([(18, 56), (24, 62), (34, 50)]); p.line([(44, 56), (82, 56)])
    p.line([(18, 80), (24, 86), (34, 74)]); p.line([(44, 80), (72, 80)])

def journal(p):  # carnet ouvert et marque-page
    p.line([(50, 28), (50, 86)])
    p.poly([(14, 24), (50, 30), (50, 86), (14, 80)])
    p.poly([(86, 24), (50, 30), (50, 86), (86, 80)])
    p.d.polygon([p.p(66, 26), p.p(76, 24), p.p(76, 46), p.p(71, 41), p.p(66, 46)], fill=CORAL)
    p.line([(22, 46), (42, 49)], w=p.w * 0.8); p.line([(22, 60), (42, 63)], w=p.w * 0.8)

def ambiance(p):  # ambiance : cercle mi-jour mi-soir
    p.circle(50, 52, 32)
    p.d.pieslice([*p.p(18, 20), *p.p(82, 84)], 90, 270, fill=TURQ)
    p.circle(50, 52, 32)
    p.line([(50, 8), (50, 14)]); p.line([(50, 90), (50, 96)])

def rappels(p):  # cloche sobre
    p.d.arc([*p.p(26, 18), *p.p(74, 66)], 180, 360, fill=PLUM, width=int(p.w))
    p.line([(26, 42), (26, 66), (18, 76), (82, 76), (74, 66), (74, 42)])
    p.d.pieslice([*p.p(42, 72), *p.p(58, 90)], 0, 180, fill=CORAL)
    p.line([(50, 10), (50, 18)])

def voix(p):  # micro et ondes
    p.rrect(38, 12, 62, 60, 12)
    p.d.rounded_rectangle([*p.p(42, 34), *p.p(58, 56)], radius=8 * p.k, fill=TURQ)
    p.arc(50, 44, 24, 20, 160)
    p.line([(50, 68), (50, 84)]); p.line([(38, 86), (62, 86)])

ICONS = {"quotidien": quotidien, "courses": courses, "rendez_vous": rendezvous, "modeles": modeles, "bilan": bilan,
         "journal": journal, "ambiance": ambiance, "rappels": rappels, "voix": voix}

def tile(key, label, tone, font):
    W, H = 300 * S, 330 * S
    bh = int(H * 0.62)
    body = Image.new("RGBA", (W, H), (255, 252, 248, 255))
    body.paste(zellige(W, bh, tone), (0, 0))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    size = bh * 0.84
    pen = Pen(ImageDraw.Draw(lay), (W - size) / 2, (bh - size) / 2 + 4 * S, size / 100, 5.6 * S)
    acc = {"quotidien": TURQ, "courses": APRI, "rendez_vous": CORAL, "modeles": TURQ, "bilan": APRI, "journal": CORAL, "ambiance": TURQ, "rappels": CORAL, "voix": TURQ}[key]
    blob = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(blob)
    cx, cy, rr = W / 2 + size * 0.10, (bh) / 2 + size * 0.08, size * 0.36
    bd.rounded_rectangle([cx - rr, cy - rr, cx + rr, cy + rr], radius=rr * 0.55, fill=tuple(int(c * 0.35 + 255 * 0.65) for c in acc) + (255,))
    body.alpha_composite(blob)
    ICONS[key](pen)
    body.alpha_composite(lay)
    d = ImageDraw.Draw(body)
    tw = d.textlength(label, font=font)
    d.text(((W - tw) / 2, bh + (H - bh) / 2 - 22 * S), label, font=font, fill=PLUM)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, H - 1], radius=34 * S, fill=255)
    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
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
pad, gap = 40 * S, 24 * S
W = pad * 2 + 3 * 300 * S + 2 * gap
H = pad + 60 * S + len(rows) * (330 * S + 70 * S) + pad
page = Image.new("RGBA", (W, H), (250, 244, 238, 255))
d = ImageDraw.Draw(page)
d.text((pad, pad - 10 * S), "Icônes modernes et décontractées — zellige noir à 10 %", font=tfont, fill=PLUM)
y = pad + 60 * S
for title, tone, items in rows:
    d.text((pad, y), title, font=sfont, fill=PLUM)
    y += 44 * S
    for k, (n, lab) in enumerate(items):
        page.alpha_composite(tile(n, lab, tone, font), (pad + k * (300 * S + gap), y))
    y += 330 * S + 26 * S
page = page.resize((W // S, H // S), Image.LANCZOS).convert("RGB")
page.save(OUT, optimize=True)
print(OUT, page.size)
