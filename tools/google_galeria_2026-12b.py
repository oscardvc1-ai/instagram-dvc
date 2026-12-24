"""Fotos limpias para la galería de Google (fotos de Oscar, 24-12-2026).
Uso: python3 tools/google_galeria_2026-12b.py <carpeta_limpias de prep_2026-12_urbanizacion.py> <carpeta_subidas>"""
import sys; sys.path.insert(0, "tools")
import brand
from PIL import Image
L, U = sys.argv[1].rstrip("/") + "/", sys.argv[2].rstrip("/") + "/"
for src, name, crop in (
    (L + "c955f407.jpg", "cesped-urbanizacion-javea", None),
    (L + "0a927d57.jpg", "cesped-comunidad-farolas-javea", None),
    (U + "bb7c8a54-image.jpg", "palmeral-junto-al-mar-javea", (0, 0, 1560, 2212)),  # fuera el sol del borde derecho
):
    im = Image.open(src)
    if crop:
        im = im.crop(crop)
    im = brand.enhance(im, strength=0.85, vignette=0)
    im.thumbnail((2000, 2000), Image.LANCZOS)
    im.save(f"google/{name}.jpg", quality=92)
    print(name, im.size)
# versión apaisada del césped para la novedad de Google
im = Image.open("google/cesped-urbanizacion-javea.jpg"); w, h = im.size
im.crop((0, int(h * 0.12), w, int(h * 0.12) + int(w * 0.8))).save("google/novedad-cesped-comunidad-javea.jpg", quality=92)
