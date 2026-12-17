# procesar-logos.py v3 — ultra preciso
from PIL import Image
import os

CARPETA = "assets/logo"

def quitar_fondo(entrada, salida):
    ruta = os.path.join(CARPETA, entrada)
    img = Image.open(ruta).convert("RGBA")
    w, h = img.size
    px = img.load()

    # Detectar color exacto del fondo (esquina superior izquierda)
    color_fondo = px[0, 0]
    print(f"Color de fondo detectado: {color_fondo}")

    # Tolerancia: qué tan similar debe ser para considerarlo fondo
    tolerancia = 40

    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            # Si el pixel es similar al color de fondo → transparente
            if (abs(int(r) - color_fondo[0]) < tolerancia and
                abs(int(g) - color_fondo[1]) < tolerancia and
                abs(int(b) - color_fondo[2]) < tolerancia):
                px[x, y] = (0, 0, 0, 0)

    img.save(os.path.join(CARPETA, salida))
    print(f"✅ {salida} listo")

# Procesar ambos
quitar_fondo("logo-horizontal.png", "logo-horizontal-limpio.png")
quitar_fondo("logo-cuadrado.png", "logo-cuadrado-limpio.png")

print("\n🎉 Logos con fondo transparente")