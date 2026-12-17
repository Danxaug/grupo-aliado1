# favicon-iso.py  →  genera el favicon del isotipo (solo el símbolo, sin texto)
# Ejecutar:  python favicon-iso.py
import os
from PIL import Image

SRC = "assets/logo/logo-cuadrado.png"
OUT = "assets/icons"
os.makedirs(OUT, exist_ok=True)

# Abrir logo y recortar solo la parte superior (isotipo, sin texto)
im = Image.open(SRC).convert("RGBA")
w, h = im.size
iso = im.crop((0, 0, w, int(h * 0.60)))  # solo el símbolo (arriba)
iso = iso.crop(iso.getbbox())

# Generar iconos en varios tamaños
for s in [16, 32, 48, 180, 192, 512]:
    c = iso.copy()
    c.thumbnail((s, s), Image.LANCZOS)
    cv = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    cv.paste(c, ((s - c.width) // 2, (s - c.height) // 2), c)
    cv.save(os.path.join(OUT, f"icon-{s}.png"))

# Generar .ico multi-tamaño
big = iso.copy()
big.thumbnail((48, 48), Image.LANCZOS)
big.save(os.path.join(OUT, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])

print("✅ Favicon del isotipo listo en", OUT)