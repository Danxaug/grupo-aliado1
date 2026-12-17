# og-pro.py  →  OG con foto del equipo, caras libres, logo arriba-izq, texto abajo-izq
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import os

W, H = 1200, 630
OUT = "assets/icons/og-cover.jpg"

# 1. Cargar foto del equipo
try:
    bg = Image.open("assets/equipo/equipo.webp").convert("RGB")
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

# 3. Oscurecer MUY poco (las caras deben verse bien)
enh = ImageEnhance.Brightness(bg)
bg = enh.enhance(0.88)

# 4. Gradiente oscuro SOLO en el tercio inferior (caras quedan arriba libres)
overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(overlay)
for y in range(H):
    if y < H * 0.55:
        alpha = 0
    else:
        alpha = int(240 * ((y - H * 0.55) / (H * 0.45)) ** 1.8)
    od.line([(0, y), (W, y)], fill=(11, 13, 16, alpha))
bg = Image.alpha_composite(bg.convert("RGBA"), overlay)

# 5. Línea dorada superior delgada
d = ImageDraw.Draw(bg)
d.rectangle([0, 0, W, 4], fill=(197, 160, 89))

# 6. Logo PEQUEÑO arriba-izquierda (en el cielo/pared, NO sobre las caras)
try:
    logo = Image.open("assets/logo/logo-horizontal.png").convert("RGBA")
    logo = logo.crop(logo.getbbox())
    logo.thumbnail((200, 70), Image.LANCZOS)
    # Posición: margen 30px arriba, 30px izquierda (zona vacía de la foto)
    bg.paste(logo, (30, 25), logo)
except Exception as e:
    print("Logo no cargado:", e)

# 7. Textos abajo-izquierda (sobre el gradiente oscuro, sin tapar caras)
try:
    font_big = ImageFont.truetype("arialbd.ttf", 54)
    font_med = ImageFont.truetype("arial.ttf", 26)
except:
    font_big = font_med = ImageFont.load_default()

title = "Grupo Aliado"
subtitle = "Inmobiliaria · Financiera · Jurídica"

x, y = 40, H - 115

# Sombra sutil
d.text((x + 2, y + 2), title, fill=(0, 0, 0, 220), font=font_big)
d.text((x, y), title, fill=(250, 249, 246), font=font_big)

d.text((x + 1, y + 62 + 1), subtitle, fill=(0, 0, 0, 200), font=font_med)
d.text((x, y + 62), subtitle, fill=(197, 160, 89), font=font_med)

# 8. Guardar JPG optimizado < 300 KB (para que WhatsApp lo muestre GRANDE)
bg.convert("RGB").save(OUT, quality=88, optimize=True, progressive=True)
size_kb = os.path.getsize(OUT) // 1024
print(f"✅ {OUT} creado ({size_kb} KB)")
if size_kb > 300:
    print(f"⚠️  Pesa {size_kb} KB (>300). WhatsApp puede mostrarlo pequeño. Reintentando con quality=75...")
    bg.convert("RGB").save(OUT, quality=75, optimize=True, progressive=True)
    print(f"✅ Re-guardado ({os.path.getsize(OUT)//1024} KB)")