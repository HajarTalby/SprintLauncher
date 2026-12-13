import math, random, sys
from PIL import Image, ImageDraw, ImageFont

ICONS, OUT = sys.argv[1], sys.argv[2]
SOFT = float(sys.argv[3]) if len(sys.argv) > 3 else 0.45
S = 3
PAGE = (250, 244, 238)
SKY, NAVY, GREEN, OLIVE, BROWN, BLACK, WHITE, TERRA = (110, 160, 186), (40, 52, 112), (44, 100, 70), (172, 152, 78), (112, 86, 70), (30, 30, 36), (244, 240, 228), (184, 92, 70)

def jit(c, r, k=9):
    return tuple(max(0, min(255, v + r.randint(-k, k))) for v in c)

def star8(cx, cy, R):
    ri = R * math.cos(math.pi / 4) / math.cos(math.pi / 8)
    return [(cx + (R if k % 2 == 0 else ri) * math.cos(math.pi * k / 8), cy + (R if k % 2 == 0 else ri) * math.sin(math.pi * k / 8)) for k in range(16)]

def star_and_cross(w, h, a, rnd):
    # pavage traditionnel « étoile et croix » : étoiles à 8 pointes qui se touchent, croix entre elles, joints blancs
    img = Image.new("RGB", (w, h), WHITE)
    d = ImageDraw.Draw(img)
    lw = max(2, int(a * 0.07))
    cross_cols = [(58, 27, 86), (58, 27, 86)]
    star_cols = [(59, 186, 190), (253, 102, 57), (254, 151, 51), (169, 139, 216)]
    # fond = croix
    for j in range(-1, h // a + 3):
        for i in range(-1, w // a + 3):
            cx, cy = i * a + a / 2, j * a + a / 2
            d.rectangle([cx - a / 2, cy - a / 2, cx + a / 2, cy + a / 2], fill=jit(cross_cols[(i + j) % 2], rnd))
    for j in range(-1, h // a + 3):
        for i in range(-1, w // a + 3):
            cx, cy = i * a, j * a
            d.polygon(star8(cx, cy, a / 2), fill=jit(star_cols[(i + 2 * j) % 4], rnd), outline=WHITE, width=lw)
            # petit cœur blanc en étoile, comme les pièces centrales du zellige
            d.polygon(star8(cx, cy, a * 0.16), fill=WHITE)
    return img

def arch_mask(w, h, x0, y0, aw, fill=255):
    m = Image.new("L", (w, h), 0)
    dd = ImageDraw.Draw(m)
    dd.ellipse([x0, y0, x0 + aw, y0 + aw], fill=fill)
    dd.rectangle([x0, y0 + aw / 2, x0 + aw, h], fill=fill)
    return m

def tile(name, label, seed, font):
    rnd = random.Random(seed)
    W, H = 300 * S, 330 * S
    m, t = int(W * 0.02), 50 * S
    x0, y0, aw = m, 4 * S, W - 2 * m
    outer = arch_mask(W, H, x0, y0, aw)
    inner = arch_mask(W, H, x0 + t, y0 + t, aw - 2 * t)
    ring = Image.composite(Image.new("L", (W, H), 0), outer, inner)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pat = Image.blend(Image.new("RGB", (W, H), PAGE), star_and_cross(W, H, 50 * S, rnd), SOFT).convert("RGBA")
    out.paste(pat, (0, 0), ring)
    d = ImageDraw.Draw(out)
    for (xx, yy, ww) in [(x0, y0, aw), (x0 + t, y0 + t, aw - 2 * t)]:
        d.arc([xx, yy, xx + ww, yy + ww], 180, 360, fill=WHITE, width=3 * S)
        d.line([(xx, yy + ww / 2), (xx, H)], fill=WHITE, width=3 * S)
        d.line([(xx + ww, yy + ww / 2), (xx + ww, H)], fill=WHITE, width=3 * S)
    ic = Image.open(f"{ICONS}/plus_icone_{name}.png").convert("RGBA")
    size = int(H * 0.44)
    out.alpha_composite(ic.resize((size, size), Image.LANCZOS), ((W - size) // 2, int(H * 0.25)))
    inner_w = aw - 2 * t - 36 * S
    f = font
    while d.textlength(label, font=f) > inner_w:
        f = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", f.size - 2 * S)
    tw = d.textlength(label, font=f)
    d.text(((W - tw) / 2, H * 0.80), label, font=f, fill=(58, 34, 82))
    return out

font = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 36 * S)
tfont = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 34 * S)
sfont = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 26 * S)
rows = [
    ("Ma vie", [("quotidien", "Quotidien"), ("courses", "Courses"), ("rendez_vous", "Rendez-vous")]),
    ("Mon plan et mes repères", [("modeles", "Modèles"), ("bilan", "Bilan"), ("journal", "Journal")]),
    ("Réglages", [("ambiance", "Ambiance"), ("rappels", "Rappels"), ("voix", "Voix")]),
]
pad, gap = 40 * S, 24 * S
W = pad * 2 + 3 * 300 * S + 2 * gap
H = pad + 60 * S + len(rows) * (330 * S + 70 * S) + pad
page = Image.new("RGBA", (W, H), PAGE + (255,))
d = ImageDraw.Draw(page)
d.text((pad, pad - 10 * S), f"Zellige en arrière-plan — couleurs à {int(SOFT*100)} %", font=tfont, fill=(58, 34, 82))
y, seed = pad + 60 * S, 1
for title, items in rows:
    d.text((pad, y), title, font=sfont, fill=(58, 34, 82))
    y += 44 * S
    for k, (n, lab) in enumerate(items):
        page.alpha_composite(tile(n, lab, seed, font), (pad + k * (300 * S + gap), y))
        seed += 1
    y += 330 * S + 26 * S
page = page.resize((W // S, H // S), Image.LANCZOS).convert("RGB")
page.save(OUT, optimize=True)
print(OUT, page.size)
