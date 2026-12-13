import math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE, OUT = sys.argv[1], sys.argv[2]
src = open(HERE + "/planche_porte12.py", encoding="utf-8").read()
src = src.split("font = ImageFont.truetype(HERE")[0]
sys.argv = [sys.argv[0], HERE, OUT]
exec(src)
OUT = sys.argv[2]
S = 4
NUN = HERE + "/Nunito-ExtraBold.ttf"
NUNB = HERE + "/Nunito-Bold.ttf"

# nouvelles icônes de l'Accueil
def energie(p):
    p.rrect(14, 30, 80, 74, 9)
    p.rrect(80, 44, 88, 60, 3)
    p.d.polygon([p.p(50, 34), p.p(36, 54), p.p(48, 54), p.p(44, 70), p.p(60, 48), p.p(48, 48)], fill=APRI)

def faits(p):
    p.circle(50, 50, 36)
    p.line([(32, 52), (45, 64), (70, 38)], col=CORAL)

def reportees(p):
    p.arc(50, 52, 34, 200, 520)
    p.line([(50, 32), (50, 52), (64, 60)])
    p.d.polygon([p.p(10, 40), p.p(26, 36), p.p(20, 52)], fill=CORAL)

def repas2(p):  # assiette et couverts, tout dans le cadre 14..86
    p.circle(50, 52, 22)
    p.d.ellipse([*p.p(37, 39), *p.p(63, 65)], fill=APRI)
    p.line([(18, 26), (18, 80)]); p.line([(14, 26), (14, 38)]); p.line([(22, 26), (22, 38)]); p.line([(14, 38), (22, 38)])
    p.line([(84, 26), (84, 80)])
    p.d.polygon([p.p(84, 26), p.p(88, 34), p.p(88, 50), p.p(84, 52)], fill=PLUM)

def semaine2(p):
    for i, h in enumerate([28, 46, 36, 58, 22]):
        x = 20 + i * 13
        p.rrect(x, 80 - h, x + 8, 80, 3)
    p.d.rounded_rectangle([*p.p(59, 22), *p.p(67, 80)], radius=3 * p.k, fill=TURQ)
    p.line([(16, 84), (84, 84)])

ALL.update(energie=energie, faits=faits, reportees=reportees, repas=repas2, semaine=semaine2)

def mini_door(key, acc, size_px):
    # exactement la même porte (C) et la même icône que les cartes, sans le fond de carte
    W, H = 270 * S, 312 * S
    bh = H - 64 * S
    Hd = bh - 32 * S
    w2 = 0.42 * Hd
    bot = 16 * S + Hd
    ysp = bot - 0.41 * Hd
    cx = W / 2
    def door_pts(cxx, ysp_, w2_, bot_):
        e, R = 0.5 * w2_, 1.5 * w2_
        left = [(cxx + e + R * math.cos(math.radians(t)), ysp_ + R * math.sin(math.radians(t))) for t in [180 + i * (250.53 - 180) / 40 for i in range(41)]]
        right = [(2 * cxx - x, y) for (x, y) in reversed(left)]
        return [(left[0][0], bot_)] + left + right + [(right[-1][0], bot_)]
    im = Image.new("RGBA", (W, bh), (0, 0, 0, 0))
    sh = Image.new("RGBA", (W, bh), (0, 0, 0, 0))
    ImageDraw.Draw(sh).polygon(door_pts(cx, ysp + 5 * S, w2 + 3 * S, bot + 5 * S), fill=(58, 27, 86, 55))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8 * S)))
    dr = ImageDraw.Draw(im)
    pts = door_pts(cx, ysp, w2, bot)
    dr.polygon(pts, fill=(255, 253, 250))
    dr.line(pts + [pts[0]], fill=acc, width=int(5.5 * S), joint="curve")
    inn = door_pts(cx, ysp + 9 * S, w2 - 9 * S, bot)
    dr.line(inn[1:-1], fill=acc, width=int(2 * S), joint="curve")
    isz = min(2 * (w2 - 18 * S), 0.66 * Hd)
    cy = 16 * S + 0.60 * Hd
    lay = Image.new("RGBA", (W, bh), (0, 0, 0, 0))
    pen = Pen(ImageDraw.Draw(lay), (W - isz) / 2, cy - isz / 2, isz / 100, 5.0 * S)
    ALL[key](pen)
    a = np.array(lay).astype(np.int32)
    rgb, al = a[..., :3], a[..., 3]
    m = (al > 0) & ~(np.abs(rgb - np.array(PLUM)).sum(-1) < 60) & ~(rgb.min(-1) > 235)
    a[m, 0], a[m, 1], a[m, 2] = acc
    im.alpha_composite(Image.fromarray(a.astype(np.uint8), "RGBA"))
    x0, x1 = int(cx - w2 - 14 * S), int(cx + w2 + 14 * S)
    im = im.crop((x0, 4 * S, x1, bh))
    hh = size_px
    return im.resize((int(im.width * hh / im.height), hh), Image.LANCZOS)

# ---------- téléphone 390 x 844, rendu x3 ----------
K = 3
PW, PH = 390 * K, 844 * K
phone = Image.open(HERE + "/theme_mer.png").convert("RGBA")
r = max(PW / phone.width, PH / phone.height)
phone = phone.resize((int(phone.width * r), int(phone.height * r)), Image.LANCZOS).crop((0, 0, PW, PH))
veil = Image.new("RGBA", (PW, PH), (251, 242, 234, 120))
phone.alpha_composite(veil)
d = ImageDraw.Draw(phone)
f = lambda n, b=True: ImageFont.truetype(NUN if b else NUNB, n * K)

# barre d'état
d.text((26 * K, 14 * K), "9:41", font=f(16), fill=PLUM)

# barre du haut : 4 portes + logo
for i, (key, x) in enumerate([("sortie", 8), ("profil_haut", 74)]):
    phone.alpha_composite(mini_door(key, TURQ, 66 * K), (x * K, 40 * K))
for key, x in [("cadeau", 250), ("notif", 316)]:
    phone.alpha_composite(mini_door(key, TURQ, 66 * K), (x * K, 40 * K))
logo = Image.open(HERE + "/logo_header.png").convert("RGBA")
lh = 88 * K
logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
phone.alpha_composite(logo, ((PW - logo.width) // 2, 32 * K))
# pastille cadeau
d.ellipse([298 * K, 38 * K, 320 * K, 60 * K], fill=(255, 255, 255))
d.text((305 * K, 38 * K), "1", font=f(15), fill=PLUM)

# plus de « Bonjour » ici : la salutation ne s'affiche qu'à l'ouverture de l'appli

# rangée de portes du plan (défilement horizontal, 3e coupée)
y = 128
d.text((20 * K, (y + 6) * K), "Ma journée", font=f(20), fill=PLUM)
# pas de date sur l'Accueil : elle est dans la vue calendrier du plan ; à la place, le choix d'ambiance
chip = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
ImageDraw.Draw(chip).rounded_rectangle([206 * K, (y - 2) * K, 370 * K, (y + 40) * K], radius=21 * K, fill=(255, 253, 250, 240), outline=TURQ, width=2 * K)
phone.alpha_composite(chip)
phone.alpha_composite(mini_door("ambiance", TURQ, 34 * K), (212 * K, (y + 2) * K))
d.text((246 * K, (y + 2) * K), "Ambiance", font=f(11), fill=(88, 65, 95))
d.text((246 * K, (y + 16) * K), "Mer calme", font=f(15), fill=PLUM)
# petite note de musique : le son de l'ambiance
d.ellipse([344 * K, (y + 22) * K, 352 * K, (y + 29) * K], fill=TURQ)
d.line([(351 * K, (y + 25) * K), (351 * K, (y + 9) * K), (360 * K, (y + 12) * K)], fill=TURQ, width=2 * K)

cards = [("energie", "État du jour"), ("bilan", "Bilan"), ("faits", "Faits"), ("reportees", "Reportées")]
cw = 128
for i, (key, lab) in enumerate(cards):
    c = cell(key, lab, "apricot", APRI, ImageFont.truetype(NUN, 38 * S))
    c = c.resize((cw * K, int(c.height * cw * K / c.width)), Image.LANCZOS)
    x = 20 + i * (cw + 10)
    if x * K < PW:
        phone.alpha_composite(c, (x * K, (y + 44) * K))
# pastille sur Reportées / Faits
d.ellipse([(20 + 2 * (cw + 10) + cw - 30) * K, (y + 50) * K, (20 + 2 * (cw + 10) + cw - 8) * K, (y + 72) * K], fill=CORAL)
d.text(((20 + 2 * (cw + 10) + cw - 23) * K, (y + 50) * K), "3", font=f(14), fill=(255, 255, 255))

# carte Maintenant
y = 336
card = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
cd = ImageDraw.Draw(card)
cd.rounded_rectangle([20 * K, y * K, 370 * K, (y + 150) * K], radius=22 * K, fill=(255, 252, 248, 245), outline=(233, 218, 213), width=K)
phone.alpha_composite(card)
d.text((40 * K, (y + 16) * K), "MAINTENANT", font=f(12), fill=(88, 65, 95))
d.text((40 * K, (y + 36) * K), "Marche douce", font=f(22), fill=PLUM)
d.text((40 * K, (y + 68) * K), "10:30 – 11:00 · 30 min", font=f(15, False), fill=(88, 65, 95))
d.rounded_rectangle([40 * K, (y + 100) * K, 210 * K, (y + 136) * K], radius=18 * K, fill=(199, 71, 55))
d.text((70 * K, (y + 106) * K), "C'est fait", font=f(16), fill=(255, 255, 255))
d.rounded_rectangle([222 * K, (y + 100) * K, 350 * K, (y + 136) * K], radius=18 * K, outline=PLUM, width=2 * K)
d.text((246 * K, (y + 106) * K), "Plus tard", font=f(16), fill=PLUM)

# ensuite
y = 506
card = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
cd = ImageDraw.Draw(card)
cd.rounded_rectangle([20 * K, y * K, 370 * K, (y + 112) * K], radius=22 * K, fill=(255, 252, 248, 235), outline=(233, 218, 213), width=K)
phone.alpha_composite(card)
for j, (h, t) in enumerate([("13:00", "Déjeuner"), ("14:30", "Appel de Leïla")]):
    yy = y + 16 + j * 46
    d.text((40 * K, yy * K), h, font=f(15), fill=(88, 65, 95))
    d.text((104 * K, yy * K), t, font=f(17), fill=PLUM)
    for q in range(3):
        d.ellipse([(338 + q * 8) * K, (yy + 11) * K, (342 + q * 8) * K, (yy + 15) * K], fill=(88, 65, 95))

# ZenIA flottant
d.rounded_rectangle([250 * K, 682 * K, 372 * K, 730 * K], radius=24 * K, fill=(47, 122, 122))
d.text((286 * K, 692 * K), "ZenIA", font=f(20), fill=(255, 255, 255))
phone.alpha_composite(mini_door("voix", (255, 255, 255), 34 * K), (254 * K, 689 * K))

# barre du bas
bar = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
ImageDraw.Draw(bar).rectangle([0, 744 * K, PW, PH], fill=(255, 252, 248, 250))
phone.alpha_composite(bar)
keys = [("accueil", "Accueil"), ("plan_jour", "Plan"), ("repas", "Repas"), ("semaine", "Semaine"), ("plus", "Plus")]
for i, (key, lab) in enumerate(keys):
    x = 12 + i * 74
    if i == 0:
        d.rounded_rectangle([(x + 2) * K, 748 * K, (x + 72) * K, 838 * K], radius=18 * K, fill=(254, 232, 214))
    phone.alpha_composite(mini_door(key, CORAL, 64 * K), ((x + 5) * K, 748 * K))
    tw = d.textlength(lab, font=f(13))
    d.text(((x + 37) * K - tw / 2, 814 * K), lab, font=f(13), fill=PLUM)

# mise en page : téléphone arrondi sur fond clair
mask = Image.new("L", (PW, PH), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, PW - 1, PH - 1], radius=44 * K, fill=255)
page = Image.new("RGBA", (PW + 80 * K, PH + 80 * K), (240, 233, 226, 255))
page.paste(phone, (40 * K, 40 * K), mask)
page = page.resize((page.width // K * 2, page.height // K * 2), Image.LANCZOS).convert("RGB")
page.save(OUT, optimize=True)
print(OUT, page.size)
