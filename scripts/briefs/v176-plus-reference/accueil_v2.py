import math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE, OUT = sys.argv[1], sys.argv[2]
src = open(HERE + "/accueil_maquette.py", encoding="utf-8").read().split("# ---------- téléphone")[0]
exec(src)
OUT = sys.argv[2]

def etincelle(p):  # idées : grande étoile à 4 branches + petite
    def st(cx, cy, r, col, fill):
        pts = [(cx + (r if k % 2 == 0 else r * 0.32) * math.cos(math.pi * k / 4 - math.pi / 2), cy + (r if k % 2 == 0 else r * 0.32) * math.sin(math.pi * k / 4 - math.pi / 2)) for k in range(8)]
        if fill:
            p.d.polygon([p.p(*q) for q in pts], fill=col)
        p.line(pts + [pts[0]])
    st(44, 54, 30, APRI, True)
    st(76, 26, 13, APRI, False)

def plus_points(p):
    for x in (26, 50, 74):
        p.d.ellipse([*p.p(x - 7, 43), *p.p(x + 7, 57)], fill=PLUM)

def profil_perso(p):  # profil sans visage : fiche avec pastille
    profil(p)

ALL.update(etincelle=etincelle, plus_points=plus_points)

def mini_door(key, acc, size_px):
    # même porte C et même icône que les cartes ; traits renforcés pour rester lisibles en petit
    bold = 1.0  # style validé, sans épaississement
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
    dr = ImageDraw.Draw(im)
    pts = door_pts(cx, ysp, w2, bot)
    dr.polygon(pts, fill=(255, 253, 250))
    dr.line(pts + [pts[0]], fill=acc, width=int(5.5 * S * bold), joint="curve")
    off = 9 * S * min(bold, 1.6)
    inn = door_pts(cx, ysp + off, w2 - off, bot)
    dr.line(inn[1:-1], fill=acc, width=int(2 * S * min(bold, 1.8)), joint="curve")
    isz = 2 * (w2 - off - 1 * S)
    cy = 16 * S + 0.62 * Hd
    lay = Image.new("RGBA", (W, bh), (0, 0, 0, 0))
    pen = Pen(ImageDraw.Draw(lay), (W - isz) / 2, cy - isz / 2, isz / 100, 5.0 * S * bold)
    ALL[key](pen)
    a = np.array(lay).astype(np.int32)
    rgb, al = a[..., :3], a[..., 3]
    m = (al > 0) & ~(np.abs(rgb - np.array(PLUM)).sum(-1) < 60) & ~(rgb.min(-1) > 235)
    a[m, 0], a[m, 1], a[m, 2] = acc
    im.alpha_composite(Image.fromarray(a.astype(np.uint8), "RGBA"))
    pad = int(3 * S * bold)
    im = im.crop((int(cx - w2 - pad), 4 * S - pad, int(cx + w2 + pad), bot + pad))
    return im.resize((int(im.width * size_px / im.height), size_px), Image.LANCZOS)

K = 3
PW, PH = 390 * K, 844 * K
phone = Image.open(HERE + "/theme_mer.png").convert("RGBA")
r = max(PW / phone.width, PH / phone.height)
phone = phone.resize((int(phone.width * r), int(phone.height * r)), Image.LANCZOS).crop((0, 0, PW, PH))
phone.alpha_composite(Image.new("RGBA", (PW, PH), (251, 242, 234, 90)))
d = ImageDraw.Draw(phone)
f = lambda n, b=True: ImageFont.truetype(NUN if b else NUNB, n * K)
INK2 = (88, 65, 95)
BORDER = (233, 218, 213)

def overlay(draw_fn):
    lay = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(lay))
    phone.alpha_composite(lay)

TONE_OF = {TURQ: "turquoise", APRI: "apricot", CORAL: "apricot", LILAC: "lilac"}
_cache = {}
def tile(x, y, w, h, key, acc, door_h, active=False, radius=16):
    # EXACTEMENT la carte validée (planche « porte C ») sans la bande du nom : fond pâle + zellige 10 %, porte C, icône
    ck = (key, acc)
    if ck not in _cache:
        c = cell(key, "", TONE_OF.get(acc, "apricot"), acc, ImageFont.truetype(NUN, 38 * S))
        bh = c.height - 64 * S
        _cache[ck] = c.crop((0, 0, c.width, bh))
    band = _cache[ck]
    # garder la proportion de la porte : on recadre la bande au format du carreau
    tw, th = w * K, h * K
    r_ = max(tw / band.width, th / band.height)
    im = band.resize((int(band.width * r_), int(band.height * r_)), Image.LANCZOS)
    left = (im.width - tw) // 2
    im = im.crop((left, 0, left + tw, th))
    def dr(g):
        g.rounded_rectangle([(x + 1) * K, (y + 2) * K, (x + w + 1) * K, (y + h + 2) * K], radius=radius * K, fill=(58, 27, 86, 30))
    overlay(dr)
    mask = Image.new("L", (tw, th), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, tw - 1, th - 1], radius=radius * K, fill=255)
    phone.paste(im, (int(x * K), int(y * K)), mask)
    overlay(lambda g: g.rounded_rectangle([x * K, y * K, (x + w) * K, (y + h) * K], radius=radius * K,
                                          outline=(PLUM if active else BORDER), width=(2 * K if active else K)))

def card(x, y, w, key, acc, label, label_px=11, clip_right=None):
    # carte validée : bande pâle + zellige + porte C + icône ; nom dans une bande crème assez haute, avec marges
    c = cell(key, "", TONE_OF.get(acc, "apricot"), acc, ImageFont.truetype(NUN, 38 * S))
    bh = c.height - 64 * S
    band = c.crop((0, 0, c.width, bh))
    band_h = 60 * bh / c.width          # porte réduite de 25 % : même hauteur que pour une carte de 60
    lab_h = 40
    h = band_h + lab_h
    W_, H_ = int(w * K), int(h * K)
    im = Image.new("RGBA", (W_, H_), (255, 252, 248, 255))
    bg = zellige(c.width, bh, TONE_OF.get(acc, "apricot")).resize((W_, int(band_h * K)), Image.LANCZOS)
    im.paste(bg, (0, 0))
    dh = int(band_h * K * 0.88)
    door = mini_door(key, acc, dh)
    im.alpha_composite(door, ((W_ - door.width) // 2, (int(band_h * K) - dh) // 2 + int(2 * K)))
    g = ImageDraw.Draw(im)
    fnt = ImageFont.truetype(NUN, int(label_px * K))   # même taille pour toutes les cartes
    lines = [label]
    if g.textlength(label, font=fnt) > (w - 10) * K and "-" in label:
        k = label.index("-") + 1
        lines = [label[:k], label[k:]]
    bb = g.textbbox((0, 0), "ace", font=fnt)
    lh_ = (bb[3] - bb[1]) * 1.25
    total = lh_ * len(lines) - (lh_ - (bb[3] - bb[1]))
    ty = band_h * K + (lab_h * K - total) / 2 - bb[1]
    for j, ln in enumerate(lines):
        tw = g.textlength(ln, font=fnt)
        g.text(((W_ - tw) / 2, ty + j * lh_), ln, font=fnt, fill=PLUM)
    mask = Image.new("L", (W_, H_), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, W_ - 1, H_ - 1], radius=10 * K, fill=255)
    out = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    out.paste(im, (0, 0), mask)
    ImageDraw.Draw(out).rounded_rectangle([0, 0, W_ - 1, H_ - 1], radius=10 * K, outline=BORDER, width=K)
    if clip_right is not None:
        out = out.crop((0, 0, max(1, int((clip_right - x) * K)), H_))
    else:
        overlay(lambda gg: gg.rounded_rectangle([(x + 1) * K, (y + 2) * K, (x + w + 1) * K, (y + h + 2) * K], radius=10 * K, fill=(58, 27, 86, 28)))
    phone.alpha_composite(out, (int(x * K), int(y * K)))
    return h

def name(x, y, w, txt, size=11):
    fnt = f(size)
    while d.textlength(txt, font=fnt) > (w + 10) * K and size > 8:
        size -= 0.5
        fnt = ImageFont.truetype(NUN, int(size * K))
    tw = d.textlength(txt, font=fnt)
    d.text(((x + w / 2) * K - tw / 2, y * K), txt, font=fnt, fill=PLUM)

def badge(x, y, txt):
    overlay(lambda g: g.ellipse([(x - 11) * K, (y - 11) * K, (x + 11) * K, (y + 11) * K], fill=(255, 253, 250, 255), outline=BORDER, width=K))
    tw = d.textlength(txt, font=f(12))
    d.text((x * K - tw / 2, (y - 9) * K), txt, font=f(12), fill=PLUM)

# barre d'état
d.text((20 * K, 14 * K), "20:45", font=f(16), fill=PLUM)

# barre du haut : mêmes carreaux qu'aujourd'hui, portes nouvelles
def door_at(cx_, cy_, h_, key, acc):
    im = mini_door(key, acc, int(h_ * K))
    phone.alpha_composite(im, (int(cx_ * K - im.width / 2), int(cy_ * K - im.height / 2)))
    return im.width / K
for cx_, key, acc in [(38, "sortie", CORAL), (104, "profil_haut", APRI), (286, "cadeau", CORAL), (352, "notif", CORAL)]:
    door_at(cx_, 70, 48, key, acc)
badge(306, 46, "1")

logo = Image.open(HERE + "/logo_header.png").convert("RGBA")
lh = 56 * K
logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
phone.alpha_composite(logo, ((PW - logo.width) // 2, 40 * K))

# grande carte « Plan du jour » : dessinée sur un calque, remontée de SHIFT points (en-tête plus compact)
SHIFT = 32
base_phone = phone
phone = Image.new("RGBA", (PW, PH + 300 * K), (0, 0, 0, 0))
d = ImageDraw.Draw(phone)
overlay(lambda g: g.rounded_rectangle([17 * K, 133 * K, 373 * K, 1100 * K], radius=26 * K, fill=(255, 252, 248, 245), outline=BORDER, width=K))
phone.alpha_composite(mini_door("plan_jour", TURQ, 30 * K), (34 * K, 155 * K))
d.text((68 * K, 157 * K), "Plan du jour", font=f(21), fill=PLUM)
overlay(lambda g: g.ellipse([226 * K, 158 * K, 252 * K, 184 * K], outline=(47, 122, 122), width=2 * K))
d.text((236 * K, 157 * K), "i", font=f(18), fill=(47, 122, 122))
overlay(lambda g: (g.rounded_rectangle([269 * K, 149 * K, 312 * K, 192 * K], radius=12 * K, fill=(226, 240, 240), outline=PLUM, width=2 * K),
                   g.rounded_rectangle([317 * K, 149 * K, 360 * K, 192 * K], radius=12 * K, fill=(255, 253, 250), outline=BORDER, width=K)))
for yy in (161, 170, 179):
    d.line([(282 * K, yy * K), (300 * K, yy * K)], fill=PLUM, width=2 * K)
    d.ellipse([(277 * K), (yy - 1) * K, (279 * K), (yy + 1) * K], fill=PLUM)
d.rounded_rectangle([327 * K, 159 * K, 351 * K, 183 * K], radius=4 * K, outline=PLUM, width=2 * K)
d.line([(327 * K, 166 * K), (351 * K, 166 * K)], fill=PLUM, width=2 * K)
d.line([(333 * K, 155 * K), (333 * K, 162 * K)], fill=PLUM, width=2 * K)
d.line([(345 * K, 155 * K), (345 * K, 162 * K)], fill=PLUM, width=2 * K)

# rangée de portes du plan : mêmes 6 carreaux qu'aujourd'hui
row = [("energie", APRI), ("bilan", LILAC), ("faits", TURQ), ("reportees", APRI), ("rendez_vous", TURQ), ("plus_points", LILAC)]
for i, (key, acc) in enumerate(row):
    x_ = 28 + i * 86
    if i == 0:
        names_ = ["État", "Bilan", "Faits", "Reportées", "Rendez-vous", "Plus"]
        common = 15.0
        while max(d.textlength(t, font=ImageFont.truetype(NUN, int(common * K))) for t in ["État", "Bilan", "Faits", "Reportées", "Rendez-", "vous", "Plus"]) > (80 - 10) * K:
            common -= 0.5
    if x_ < 362:
        card(x_, 202, 80, key, acc, ["État", "Bilan", "Faits", "Reportées", "Rendez-vous", "Plus"][i], common,
             clip_right=(362 if x_ + 80 > 362 else None))
overlay(lambda g: g.ellipse([180 * K, 207 * K, 189 * K, 216 * K], fill=CORAL))
badge(266, 216, "3")


# barre d'avancement
overlay(lambda g: (g.rounded_rectangle([29 * K, 312 * K, 321 * K, 320 * K], radius=4 * K, fill=(229, 221, 216)),
                   g.rounded_rectangle([29 * K, 312 * K, 77 * K, 320 * K], radius=4 * K, fill=(91, 181, 186))))
d.text((329 * K, 306 * K), "3 / 18", font=f(13), fill=INK2)

# section du soir
overlay(lambda g: g.rounded_rectangle([29 * K, 338 * K, 361 * K, 1100 * K], radius=18 * K, fill=(251, 244, 238, 255)))
d.text((35 * K, 348 * K), "Soir · 6 à faire", font=f(16), fill=PLUM)
moments_extra = True
moments = [("Thé", "20:15–20:25", True), ("Jardinage", "20:25–20:55", True), ("Lire quelques pages", "20:55–21:15", True),
           ("Choisir un « non » cette semaine", "21:15–21:20", False), ("Parcourir ma journée en pensée", "21:20–21:25", True), ("Préparer mes affaires", "21:30–21:40", True)]
y = 376
for title, hours, idea in moments:
    h = 54
    lines = [title] if d.textlength(title, font=f(15)) < 190 * K else [title[:title.rfind(" ", 0, 24)], title[title.rfind(" ", 0, 24) + 1:]]
    h += 20 * (len(lines) - 1)
    overlay(lambda g, y=y, h=h: g.rounded_rectangle([36 * K, y * K, 354 * K, (y + h) * K], radius=16 * K, fill=(255, 253, 250), outline=BORDER, width=K))
    overlay(lambda g, y=y, h=h: g.ellipse([47 * K, (y + h / 2 - 10) * K, 67 * K, (y + h / 2 + 10) * K], outline=(184, 92, 70), width=2 * K))
    for j, ln in enumerate(lines):
        d.text((80 * K, (y + 6 + j * 20) * K), ln, font=f(15), fill=PLUM)
    d.text((80 * K, (y + 28 + 20 * (len(lines) - 1)) * K), hours, font=f(14, False), fill=INK2)
    bx = 309
    door_at(bx + 20, y + h / 2, 33, "plus_points", LILAC)
    if idea:
        door_at(bx - 14, y + h / 2, 33, "etincelle", APRI)
    y += h + 18

# ZenIA rond flottant
overlay(lambda g: (g.ellipse([331 * K, 714 * K, 379 * K, 762 * K], fill=(58, 27, 86, 40)), g.ellipse([330 * K, 711 * K, 378 * K, 759 * K], fill=(47, 122, 122))))
zen = mini_door("voix", (255, 255, 255), 26 * K)
phone.alpha_composite(zen, (int(354 * K - zen.width / 2), int(735 * K - zen.height / 2)))

mid = phone
phone = base_phone
d = ImageDraw.Draw(phone)
phone.alpha_composite(mid.crop((0, SHIFT * K, PW, SHIFT * K + PH)), (0, 0))
# barre du bas, plus compacte
overlay(lambda g: g.rectangle([0, 766 * K, PW, PH], fill=(255, 252, 248, 252)))
bottom = [("accueil", TURQ), ("plan_jour", TURQ), ("repas", CORAL), ("semaine", TURQ), ("plus_points", LILAC)]
for i, (key, acc) in enumerate(bottom):
    x = 12 + i * 74
    door_at(x + 33, 798, 50, key, acc)
    if i == 0:
        overlay(lambda g, x=x: g.rounded_rectangle([(x + 23) * K, 827 * K, (x + 43) * K, 831 * K], radius=2 * K, fill=PLUM))

mask = Image.new("L", (PW, PH), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, PW - 1, PH - 1], radius=44 * K, fill=255)
page = Image.new("RGBA", (PW + 16 * K, PH + 16 * K), (240, 233, 226, 255))
page.paste(phone, (8 * K, 8 * K), mask)
page = page.convert("RGB")
page.save(OUT, optimize=True)
print(OUT, page.size)
