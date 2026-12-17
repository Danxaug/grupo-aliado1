
# generar-og.py
from PIL import Image, ImageDraw, ImageFont
import os

# Crear og-cover.jpg (1200x630 para OpenGraph)
og = Image.new("RGB", (1200, 630), (11, 13, 16))  # fondo obsidiana
d = ImageDraw.Draw(og)

# Línea dorada superior
d.rectangle([0, 0, 1200, 6], fill=(197, 160, 89))

# Logo centrado
try:
    logo = Image.open("assets/logo/logo-horizontal.png").convert("RGBA")
    logo = logo.crop(logo.getbbox())
    logo.thumbnail((820, 360), Image.LANCZOS)
    og.paste(logo, ((1200-logo.width)//2, (630-logo.height)//2 - 30), logo)
except:
    # Si falla, dibujar texto
    pass

# Texto inferior
try:
    font = ImageFont.truetype("arial.ttf", 30)
except:
    font = ImageFont.load_default()

txt = "Tu aliado integral: Inmobiliario · Financiero · Legal"
tw = d.textlength(txt, font=font)
d.text(((1200-tw)//2, 540), txt, fill=(197, 160, 89), font=font)

og.save("assets/icons/og-cover.jpg", quality=90)
print("✅ og-cover.jpg creado")

# Crear site.webmanifest
manifest = {
    "name": "Grupo Aliado",
    "short_name": "Grupo Aliado",
    "description": "Servicios Financieros e Inmobiliarios",
    "start_url": "/",
    "display": "standalone",
    "background_color": "#0B0D10",
    "theme_color": "#0B0D10",
    "icons": [
        {"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"}
    ]
}

import json
with open("assets/icons/site.webmanifest", "w") as f:
    json.dump(manifest, f, indent=2)
print("✅ site.webmanifest creado")