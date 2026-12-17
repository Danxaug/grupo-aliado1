# og-pro.py  →  OG con foto de la dueña, logo en esquina inferior-derecha (no tapa cara)
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps
import os

W, H = 1200, 630
OUT = "assets/icons/og-cover.jpg"

# 1. Cargar foto de la dueña
try:
    bg = Image.open("assets/equipo/duena.webp").convert("RGB")
except:
    bg = Image.new("RGB", (W, H), (11, 13, 16))

# 2. Crop centrado para cubrir 1200x630
bw, bh = bg.size
scale = max(W / bw, H / bh)
nw, nh = int(bw * scale), int(bh * scale)
bg = bg.resize((nw, nh), Image.LANCZOS)
left = (nw - W) // 2
top = (nh - H) // 2
bg = bg.crop((left, top, left + W, top + H))

# 3. Oscurecer ligeramente (la cara debe verse pero el texto debe leerse)
enh = ImageEnhance.Brightness(bg)
bg = enh.enhance(0.75)

# 4. Gradiente oscuro SOLO abajo (la cara arriba queda libre)
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
for y in range(H):
    if y < H * 0.45:
        alpha = 0
    else:
        alpha = int(220 * ((y - H * 0.45) / (H * 0.55)) ** 1.6)
    od.line([(0, y), (W, y)], fill=(11, 13, 16, alpha))
bg = Image.alpha_composite(bg.convert("RGBA"), overlay)

# 5. Línea dorada superior delgada
d = ImageDraw.Draw(bg)
d.rectangle([0, 0, W, 4], fill=(197, 160, 89))

# 6. Logo pequeño en esquina INFERIOR DERECHA (no tapa la cara que está centrada)
try:
    logo = Image.open("assets/logo/logo-horizontal.png").convert("RGBA")
    logo = logo.crop(logo.getbbox())
    logo.thumbnail((220, 75), Image.LANCZOS)
    bg.paste(logo, (W - logo.width - 40, H - logo.height - 90), logo)
except Exception as e:
    print("Logo no cargado:", e)

# 7. Textos abajo a la IZQUIERDA (sobre el gradiente oscuro, sin tapar cara)
try:
    font_big = ImageFont.truetype("arialbd.ttf", 56)
    font_med = ImageFont.truetype("arial.ttf", 28)
except:
    font_big = font_med = ImageFont.load_default()

title = "Grupo Aliado"
subtitle = "Inmobiliaria · Financiera · Jurídica"

x, y = 50, H - 130

# Sombra sutil para legibilidad
d.text((x + 2, y + 2), title, fill=(0, 0, 0, 200), font=font_big)
d.text((x, y), title, fill=(250, 249, 246), font=font_big)

d.text((x + 1, y + 65 + 1), subtitle, fill=(0, 0, 0, 180), font=font_med)
d.text((x, y + 65), subtitle, fill=(197, 160, 89), font=font_med)

# 8. Guardar como JPG optimizado (peso < 300 KB para que WhatsApp lo muestre grande)
bg.convert("RGB").save(OUT, quality=90, optimize=True, progressive=True)
size_kb = os.path.getsize(OUT) // 1024
print(f"✅ {OUT} creado ({size_kb} KB)")
if size_kb > 300:
    print(f"⚠️  Pesa {size_kb} KB (>300). WhatsApp puede mostrarlo pequeño. Reintentando con quality=80...")
    bg.convert("RGB").save(OUT, quality=80, optimize=True, progressive=True)
    print(f"✅ Re-guardado ({os.path.getsize(OUT)//1024} KB)")