# ============================================================
# GERADOR DAS IMAGENS DA ASSINATURA DE E-MAIL
# ------------------------------------------------------------
# Recria sig-esquerda.png, sig-direita.png e sig-icones.png.
# Edite as cores ou o logo abaixo e rode (com duplo clique ou):
#     python gerar-imagens.py
# Requer Python com Pillow (pip install pillow). Os ícones usam a
# fonte Segoe MDL2 do Windows; em outros sistemas o sig-icones.png
# atual é mantido.
# ============================================================
import math, os
from PIL import Image, ImageDraw, ImageFont

PASTA = os.path.dirname(os.path.abspath(__file__))
OUT = PASTA
LOGO = os.path.join(PASTA, "logo.png")   # >>> EDITE AQUI: arquivo do logo

def hexrgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

# >>> EDITE AQUI: cores
RED = hexrgb("#CC0000")
DGRAY = hexrgb("#5C5C5C")
LGRAY = hexrgb("#B2B0B0")
WHITE = hexrgb("#FFFFFF")
BLACK = hexrgb("#000000")

S, SS = 2, 4          # 2x = nítido em telas de alta resolução
K = S * SS
H = 140               # altura da assinatura (px)
def canvas(w, h):
    return Image.new("RGB", (w * K, h * K), WHITE)

def P(pts):
    return [(x * K, y * K) for x, y in pts]

def fin(im, w, h):
    return im.resize((w * S, h * S), Image.LANCZOS)

# ---------- ESQUERDA: painel preto diagonal + logo ----------
W = 160
im = canvas(W, H)
d = ImageDraw.Draw(im)
d.polygon(P([(0, 0), (128, 0), (98, H), (0, H)]), fill=BLACK)
d.polygon(P([(128, 0), (138, 0), (108, H), (98, H)]), fill=RED)
d.polygon(P([(142, 0), (146, 0), (116, H), (112, H)]), fill=LGRAY)
cx, cy, r = 70, 70, 50
d.ellipse(P([(cx - r, cy - r), (cx + r, cy + r)]), fill=RED)
d.ellipse(P([(cx - r + 4, cy - r + 4), (cx + r - 4, cy + r - 4)]), fill=WHITE)
im = fin(im, W, H)
logo = Image.open(LOGO).convert("RGB")
lw = 80 * S
logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
im.paste(logo, (cx * S - lw // 2, cy * S - logo.height // 2))
im.save(f"{OUT}/sig-esquerda.png", optimize=True)

# ---------- DIREITA: painel preto + velocímetro ----------
W = 70
im = canvas(W, H)
d = ImageDraw.Draw(im)
d.polygon(P([(34, 0), (W, 0), (W, H), (4, H)]), fill=BLACK)
d.polygon(P([(24, 0), (30, 0), (0, H), (-6, H)]), fill=RED)
cx, cy, r = 46, 70, 16
box = P([(cx - r, cy - r), (cx + r, cy + r)])
d.arc(box, start=150, end=390, fill=DGRAY, width=3 * K)
d.arc(box, start=340, end=390, fill=RED, width=3 * K)
t = math.radians(350)
d.line(P([(cx, cy), (cx + (r - 4) * math.cos(t), cy + (r - 4) * math.sin(t))]), fill=WHITE, width=2 * K)
d.ellipse(P([(cx - 2.5, cy - 2.5), (cx + 2.5, cy + 2.5)]), fill=RED)
fin(im, W, H).save(f"{OUT}/sig-direita.png", optimize=True)

# ---------- ÍCONES ----------
ICW, ROW = 22, 24
glyphs = ["\uE717", "\uE774", "\uE722"]
FONTE_ICONES = "C:/Windows/Fonts/segmdl2.ttf"   # Segoe MDL2 (vem com o Windows)
if not os.path.exists(FONTE_ICONES):
    print("Fonte de ícones não encontrada (" + FONTE_ICONES + ").")
    print("Mantendo o sig-icones.png atual. As demais imagens foram geradas.")
    raise SystemExit(0)
font = ImageFont.truetype(FONTE_ICONES, 10 * SS)
im = Image.new("RGB", (ICW * SS, ROW * 3 * SS), WHITE)
d = ImageDraw.Draw(im)
c = ICW * SS // 2
for i, g in enumerate(glyphs):
    y = ROW * SS * i + ROW * SS // 2
    rr = 9 * SS
    d.ellipse([c - rr, y - rr, c + rr, y + rr], fill=RED if i == 0 else BLACK)
    d.text((c, y), g, font=font, fill=WHITE, anchor="mm")
im.resize((ICW * S, ROW * 3 * S), Image.LANCZOS).save(f"{OUT}/sig-icones.png", optimize=True)
print("Imagens geradas em", OUT)
