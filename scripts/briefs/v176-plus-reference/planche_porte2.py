import math, sys, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = sys.argv[1]
OUT = sys.argv[2]
src = open(HERE + "/icones_modernes10.py", encoding="utf-8").read()
src = src.split("ICONS = {")[0].replace("OUT = sys.argv[1]", "OUT = None")
exec(src)
OUT = sys.argv[2]

def dot(p, x, y, r, col=PLUM):
    p.d.ellipse([*p.p(x - r, y - r), *p.p(x + r, y + r)], fill=col)

def mise_en_route(p):
    for x, y, c in ((28, 60, TURQ), (50, 36, None), (72, 54, None)):
        p.line([(x, 16), (x, 86)])
    p.d.rounded_rectangle([*p.p(20, 52), *p.p(36, 68)], radius=5 * p.k, fill=TURQ)
    p.rrect(42, 28, 58, 44, 5, fill=(255, 252, 248)); p.rrect(64, 46, 80, 62, 5, fill=(255, 252, 248))
    p.d.rounded_rectangle([*p.p(20, 52), *p.p(36, 68)], radius=5 * p.k, outline=PLUM, width=int(p.w))

def travail(p):
    p.rrect(14, 34, 86, 84, 9)
    p.rrect(36, 20, 64, 34, 5)
    p.line([(14, 54), (86, 54)])
    p.d.rounded_rectangle([*p.p(44, 48), *p.p(56, 60)], radius=3 * p.k, fill=APRI)

def moments(p):
    p.line([(26, 14), (74, 14)]); p.line([(26, 88), (74, 88)])
    p.line([(30, 14), (30, 26), (50, 50), (30, 76), (30, 88)])
    p.line([(70, 14), (70, 26), (50, 50), (70, 76), (70, 88)])
    p.d.polygon([p.p(36, 80), p.p(64, 80), p.p(64, 84), p.p(36, 84)], fill=CORAL)
    p.d.polygon([p.p(50, 62), p.p(60, 80), p.p(40, 80)], fill=CORAL)

def heart(cx, cy, s):
    pts = []
    for k in range(60):
        t = 2 * math.pi * k / 60
        x = 16 * math.sin(t) ** 3
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((cx + x * s, cy + y * s))
    return pts

def proches(p):
    p.d.polygon([p.p(*q) for q in heart(62, 54, 1.6)], fill=CORAL)
    p.line(heart(40, 48, 1.7) + [heart(40, 48, 1.7)[0]])

def cycle(p):
    p.d.polygon([p.p(*q) for q in [(40, 16), (58, 44), (60, 56), (56, 66), (48, 72), (36, 72), (26, 64), (22, 54), (24, 44)]], fill=None)
    p.line([(40, 16), (58, 44), (60, 56), (56, 66), (48, 72), (36, 72), (26, 64), (22, 54), (24, 44), (40, 16)])
    p.d.ellipse([*p.p(56, 56), *p.p(88, 88)], fill=CORAL)
    p.d.ellipse([*p.p(66, 56), *p.p(94, 84)], fill=(255, 252, 248))
    p.circle(72, 72, 16)

def reperes(p):
    p.rrect(14, 16, 86, 86, 9)
    p.line([(24, 70), (40, 52), (54, 60), (74, 32)])
    dot(p, 74, 32, 6, TURQ)
    p.line([(24, 78), (76, 78)], w=p.w * 0.7)

def connexion(p):
    p.rrect(26, 46, 74, 88, 9)
    p.d.arc([*p.p(34, 16), *p.p(66, 48)], 180, 360, fill=PLUM, width=int(p.w))
    p.line([(34, 32), (34, 46)])
    dot(p, 50, 64, 6, TURQ); p.line([(50, 64), (50, 76)])

def profil(p):
    p.rrect(12, 24, 88, 78, 9)
    p.d.ellipse([*p.p(20, 36), *p.p(44, 60)], fill=APRI)
    p.line([(54, 40), (78, 40)]); p.line([(54, 52), (78, 52)]); p.line([(54, 64), (70, 64)])

def abonnement(p):
    pts = []
    for k in range(10):
        r = 38 if k % 2 == 0 else 17
        a = -math.pi / 2 + math.pi * k / 5
        pts.append((50 + r * math.cos(a), 52 + r * math.sin(a)))
    p.d.polygon([p.p(*q) for q in pts], fill=APRI)
    p.line(pts + [pts[0]])

def signaler(p):
    p.line([(26, 12), (26, 90)])
    p.d.polygon([p.p(26, 16), p.p(78, 16), p.p(66, 32), p.p(78, 48), p.p(26, 48)], fill=CORAL)
    p.line([(26, 16), (78, 16), (66, 32), (78, 48), (26, 48)])

def diagnostic(p):
    p.rrect(14, 12, 62, 78, 7)
    p.line([(22, 28), (50, 28)]); p.line([(22, 40), (44, 40)])
    p.circle(62, 62, 17, fill=(255, 252, 248))
    p.line([(54, 62), (60, 56), (64, 66), (70, 60)], col=TURQ)
    p.circle(62, 62, 17)
    p.line([(74, 74), (88, 88)])

def donnees(p):
    pts = [(50, 10), (84, 22), (82, 54), (50, 90), (18, 54), (16, 22)]
    p.line(pts + [pts[0]])
    p.d.rounded_rectangle([*p.p(36, 46), *p.p(64, 68)], radius=4 * p.k, fill=TURQ)
    p.d.arc([*p.p(40, 30), *p.p(60, 52)], 180, 360, fill=PLUM, width=int(p.w))
    p.line([(40, 41), (40, 46)]); p.line([(60, 41), (60, 46)])

def avis(p):
    p.rrect(12, 16, 88, 70, 12)
    p.line([(30, 70), (24, 88), (46, 70)])
    pts = []
    for k in range(10):
        r = 16 if k % 2 == 0 else 7
        a = -math.pi / 2 + math.pi * k / 5
        pts.append((50 + r * math.cos(a), 44 + r * math.sin(a)))
    p.d.polygon([p.p(*q) for q in pts], fill=APRI)

def a_propos(p):
    p.circle(50, 50, 38)
    dot(p, 50, 30, 5, TURQ)
    p.line([(50, 44), (50, 72)])

def guides(p):
    p.circle(50, 50, 38)
    p.d.polygon([p.p(50, 20), p.p(58, 50), p.p(42, 50)], fill=CORAL)
    p.line([(50, 20), (58, 50), (50, 80), (42, 50), (50, 20)])
    dot(p, 50, 50, 4)

# barre du bas
def accueil(p):
    p.line([(12, 48), (50, 16), (88, 48)])
    p.line([(22, 40), (22, 86), (78, 86), (78, 40)])
    p.d.rounded_rectangle([*p.p(40, 58), *p.p(60, 86)], radius=8 * p.k, fill=TURQ)

def plan_jour(p):
    p.rrect(18, 18, 82, 90, 9)
    p.rrect(36, 10, 64, 24, 5, fill=(255, 252, 248))
    p.line([(30, 48), (36, 54), (46, 42)], col=PLUM); p.line([(54, 48), (72, 48)])
    p.line([(30, 70), (36, 76), (46, 64)], col=CORAL); p.line([(54, 70), (72, 70)])

def repas(p):
    p.circle(50, 54, 30)
    p.d.ellipse([*p.p(32, 36), *p.p(68, 72)], fill=APRI)
    p.line([(8, 20), (8, 86)]); p.line([(4, 20), (4, 36)]); p.line([(12, 20), (12, 36)])
    p.line([(92, 20), (92, 86)])
    p.d.polygon([p.p(92, 20), p.p(98, 30), p.p(98, 50), p.p(92, 52)], fill=PLUM)

def semaine(p):
    for i, (h, c) in enumerate([(30, None), (52, None), (40, None), (66, TURQ), (24, None)]):
        x = 16 + i * 16
        if c:
            p.d.rounded_rectangle([*p.p(x, 86 - h), *p.p(x + 10, 86)], radius=4 * p.k, fill=c)
        p.rrect(x, 86 - h, x + 10, 86, 4)
    p.line([(10, 90), (90, 90)])

def plus(p):
    for x in (24, 50, 76):
        dot(p, x, 50, 8)
    p.d.ellipse([*p.p(42, 42), *p.p(58, 58)], fill=CORAL)

# barre du haut
def sortie(p):
    p.line([(56, 20), (56, 14), (20, 14), (20, 86), (56, 86), (56, 80)])
    p.line([(40, 50), (86, 50)]); p.line([(72, 36), (86, 50), (72, 64)], col=CORAL)

def cadeau(p):
    p.rrect(16, 40, 84, 88, 6)
    p.rrect(12, 28, 88, 42, 5, fill=(255, 252, 248))
    p.d.rectangle([*p.p(45, 28), *p.p(55, 88)], fill=CORAL)
    p.d.arc([*p.p(28, 10), *p.p(52, 34)], 200, 360, fill=PLUM, width=int(p.w))
    p.d.arc([*p.p(48, 10), *p.p(72, 34)], 180, 340, fill=PLUM, width=int(p.w))

def notif(p):
    rappels(p)
    p.d.ellipse([*p.p(70, 8), *p.p(92, 30)], fill=CORAL)

ALL = dict(quotidien=quotidien, mise_en_route=mise_en_route, courses=courses, rendez_vous=rendezvous, travail=travail, moments=moments,
           proches=proches, cycle=cycle, modeles=modeles, bilan=bilan, journal=journal, reperes=reperes, connexion=connexion, profil=profil,
           ambiance=ambiance, rappels=rappels, abonnement=abonnement, voix=voix, signaler=signaler, diagnostic=diagnostic, donnees=donnees,
           avis=avis, a_propos=a_propos, guides=guides, accueil=accueil, plan_jour=plan_jour, repas=repas, semaine=semaine, plus=plus,
           sortie=sortie, profil_haut=profil, cadeau=cadeau, notif=notif)
ACC = [TURQ, APRI, CORAL]
LILAC = (142, 108, 200)
SEC_ACC = {"Plus — Ma vie": APRI, "Plus — Mon plan et mes repères": LILAC, "Plus — Réglages": TURQ,
           "Plus — Aide et confidentialité": LILAC, "Barre du bas": CORAL, "Barre du haut": TURQ}

SECTIONS = [
    ("Plus — Ma vie", "apricot", [("quotidien", "Quotidien"), ("mise_en_route", "Mise en route"), ("courses", "Courses"), ("rendez_vous", "Rendez-vous"),
                                   ("travail", "Travail"), ("moments", "Moments"), ("proches", "Proches"), ("cycle", "Cycle")]),
    ("Plus — Mon plan et mes repères", "lilac", [("modeles", "Modèles"), ("bilan", "Bilan"), ("journal", "Journal"), ("reperes", "Repères")]),
    ("Plus — Réglages", "turquoise", [("connexion", "Connexion"), ("profil", "Profil"), ("ambiance", "Ambiance"), ("rappels", "Rappels"),
                                      ("abonnement", "Abonnement"), ("voix", "Voix")]),
    ("Plus — Aide et confidentialité", "lilac", [("signaler", "Signaler"), ("diagnostic", "Diagnostic"), ("donnees", "Données"), ("avis", "Avis"),
                                                 ("a_propos", "À propos"), ("guides", "Guides")]),
    ("Barre du bas", "apricot", [("accueil", "Accueil"), ("plan_jour", "Plan du jour"), ("repas", "Repas"), ("semaine", "Ma semaine"), ("plus", "Plus")]),
    ("Barre du haut", "turquoise", [("sortie", "Sortie"), ("profil_haut", "Profil"), ("cadeau", "Cadeaux"), ("notif", "Notifications")]),
]

def cell(key, label, tone, acc, font):
    W, H = 240 * S, 250 * S
    bh = int(H * 0.66)
    body = Image.new("RGBA", (W, H), (255, 252, 248, 255))
    body.paste(zellige(W, bh, tone), (0, 0))
    size = bh * 0.78
    # carreau blanc centré avec ombre douce (plus de pastille colorée décalée)
    cx, cy, rr = W / 2, bh / 2 + 8 * S, size * 0.43
    # porte islamique : arc outrepassé brisé (fer à cheval pointu) dans un alfiz (cadre rectangulaire)
    def door_pts(cxx, ysp, w2, bot, grow=0.0):
        w2 = w2 + grow
        e, R = 0.25 * w2, 1.30 * w2
        left = [(cxx + e + R * math.cos(math.radians(t)), ysp + R * math.sin(math.radians(t))) for t in [150 + i * (259 - 150) / 40 for i in range(41)]]
        right = [(2 * cxx - x, y) for (x, y) in reversed(left)]
        xl, yl = left[0]
        return [(xl, bot)] + left + right + [(2 * cxx - xl, bot)]
    w2 = rr * 0.82
    ysp = cy - rr * 0.05
    bot = cy + rr * 1.02
    apex = ysp - 1.30 * w2 * 0.98
    pale = tuple(int(c * 0.22 + 255 * 0.78) for c in acc)
    dr = ImageDraw.Draw(body)
    # alfiz
    ax0, ax1, ay0 = cx - w2 * 1.22, cx + w2 * 1.22, apex - 6 * S
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).polygon(door_pts(cx, ysp + 5 * S, w2, bot + 5 * S, 3 * S), fill=(58, 27, 86, 60))
    body.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(8 * S)))
    dr.rectangle([ax0, ay0, ax1, bot], fill=pale)
    dr.rectangle([ax0, ay0, ax1, bot], outline=acc, width=int(3 * S))
    # écoinçons : petites rosettes à 8 branches
    for sx in (ax0 + w2 * 0.30, ax1 - w2 * 0.30):
        sy = ay0 + w2 * 0.32
        rs = w2 * 0.13
        dr.polygon([(sx + (rs if k % 2 == 0 else rs * 0.5) * math.cos(math.pi * k / 8), sy + (rs if k % 2 == 0 else rs * 0.5) * math.sin(math.pi * k / 8)) for k in range(16)], fill=acc)
    # porte : bord épais couleur de la rubrique, intérieur blanc, filet prune intérieur
    dr.polygon(door_pts(cx, ysp, w2, bot, 4 * S), fill=acc)
    dr.polygon(door_pts(cx, ysp, w2, bot), fill=(255, 253, 250))
    inner = door_pts(cx, ysp + 2 * S, w2 * 0.86, bot)
    dr.line(inner[1:-1], fill=PLUM, width=int(1.6 * S), joint="curve")
    dr.line([(cx - w2 * 1.22, bot), (cx + w2 * 1.22, bot)], fill=acc, width=int(3 * S))
    cy = ysp + rr * 0.10
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    isz = size * 0.58
    pen = Pen(ImageDraw.Draw(lay), (W - isz) / 2, cy - isz / 2, isz / 100, 4.4 * S)
    ALL[key](pen)
    # une seule couleur d'accent par rubrique : tout ce qui n'est pas prune ou blanc prend l'accent de la rubrique
    a = np.array(lay).astype(np.int32)
    rgb, al = a[..., :3], a[..., 3]
    plum = np.abs(rgb - np.array(PLUM)).sum(-1) < 60
    light = rgb.min(-1) > 235
    m = (al > 0) & ~plum & ~light
    a[m, 0], a[m, 1], a[m, 2] = acc
    lay = Image.fromarray(a.astype(np.uint8), "RGBA")
    body.alpha_composite(lay)
    d = ImageDraw.Draw(body)
    f = font
    while d.textlength(label, font=f) > W - 24 * S:
        f = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", f.size - 2 * S)
    tw = d.textlength(label, font=f)
    d.text(((W - tw) / 2, bh + (H - bh) / 2 - f.size * 0.62), label, font=f, fill=PLUM)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, H - 1], radius=28 * S, fill=255)
    c = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    c.paste(body, (0, 0), mask)
    ImageDraw.Draw(c).rounded_rectangle([0, 0, W - 1, H - 1], radius=28 * S, outline=(230, 220, 214), width=2 * S)
    return c

font = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 30 * S)
tfont = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 34 * S)
sfont = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 24 * S)
COLS, pad, gap = 6, 36 * S, 18 * S
cw, ch = 240 * S, 250 * S
rows = sum((len(it) + COLS - 1) // COLS for _, _, it in SECTIONS)
W = pad * 2 + COLS * cw + (COLS - 1) * gap
H = pad + 70 * S + len(SECTIONS) * 50 * S + rows * (ch + gap) + pad
page = Image.new("RGBA", (W, H), (250, 244, 238, 255))
d = ImageDraw.Draw(page)
d.text((pad, pad), "SERZENIA — toutes les icônes — porte islamique en arc outrepassé", font=tfont, fill=PLUM)
y = pad + 70 * S
n = 0
for title, tone, items in SECTIONS:
    d.text((pad, y), title, font=sfont, fill=PLUM)
    y += 50 * S
    for k, (key, lab) in enumerate(items):
        if k and k % COLS == 0:
            y += ch + gap
        page.alpha_composite(cell(key, lab, tone, SEC_ACC[title], font), (pad + (k % COLS) * (cw + gap), y))
        n += 1
    y += ch + gap
page = page.resize((W // S, H // S), Image.LANCZOS).convert("RGB")
if page.width > 1600:
    page = page.resize((1600, int(page.height * 1600 / page.width)), Image.LANCZOS)
page.save(OUT, optimize=True)
print(OUT, page.size)
