# og-pro.py  →  genera una imagen OpenGraph profesional (1200x630)
# Usa la foto del equipo como fondo + overlay oscuro + logo + tagline
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import os

W, H = 1200, 630
OUT = "assets/icons/og-cover.jpg"

# 1. Cargar foto del equipo como base
try:
    bg = Image.open("assets/equipo/equipo.webp").convert("RGB")
except:
    bg = Image.new("RGB", (W, H), (11, 13, 16))

# 2. Redimensionar a cubrir 1200x630 (crop central)
bw, bh = bg.size
scale = max(W / bw, H / bh)
nw, nh = int(bw * scale), int(bh * scale)
bg = bg.resize((nw, nh), Image.LANCZOS)
left = (nw - W) // 2
top = (nh - H) // 2
bg = bg.crop((left, top, left + W, top + H))

# 3. Oscurecer un poco para que el texto resalte
enh = ImageEnhance.Brightness(bg)
bg = enh.enhance(0.55)

# 4. Crear overlay gradiente oscuro (de abajo a arriba)
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
for y in range(H):
    alpha = int(255 * (y / H) ** 1.5)
    od.line([(0, y), (W, y)], fill=(11, 13, 16, alpha))
bg = Image.alpha_composite(bg.convert("RGBA"), overlay)

# 5. Dibujar línea dorada superior
d = ImageDraw.Draw(bg)
d.rectangle([0, 0, W, 6], fill=(197, 160, 89))

# 6. Pegar logo horizontal arriba a la izquierda
try:
    logo = Image.open("assets/logo/logo-horizontal.png").convert("RGBA")
    logo = logo.crop(logo.getbbox())
    logo.thumbnail((420, 140), Image.LANCZOS)
    bg.paste(logo, (60, 60), logo)
except Exception as e:
    print("Logo no cargado:", e)

# 7. Textos
try:
    font_big = ImageFont.truetype("arialbd.ttf", 56)
    font_med = ImageFont.truetype("arial.ttf", 32)
    font_small = ImageFont.truetype("arial.ttf", 24)
except:
    font_big = font_med = font_small = ImageFont.load_default()

# Título principal (abajo izquierdo)
title1 = "Grupo Aliado"
title2 = "Inmobiliaria · Financiera · Jurídica"
subtitle = "Cali · Jamundí · Valle del Cauca"

# Sombra sutil para legibilidad
d.text((62, H - 200), title1, fill=(0, 0, 0, 180), font=font_big)
d.text((60, H - 202), title1, fill=(250, 249, 246), font=font_big)

d.text((62, H - 130), title2, fill=(0, 0, 0, 180), font=font_med)
d.text((60, H - 132), title2, fill=(197, 160, 89), font=font_med)

d.text((62, H - 70), subtitle, fill=(250, 249, 246, 180), font=font_small)

# 8. Guardar como JPG (WhatsApp no siempre lee WebP)
bg.convert("RGB").save(OUT, quality=88, optimize=True)
print(f"✅ {OUT} creado ({os.path.getsize(OUT)//1024} KB)")