"""Fotos limpias del seto de pittosporum para la galería de Google (sin texto; recorta las zonas difuminadas)."""
import sys; sys.path.insert(0, "tools")
import brand
from PIL import Image
S = sys.argv[1].rstrip("/") + "/"
for src, name, crop in (
    ("b-despues", "seto-pittosporum-recortado-javea", (900, 0, 3000, 4000)),
    ("c-despues", "seto-pittosporum-comunidad-javea", (620, 0, 3000, 4000)),
    ("a-despues", "seto-pittosporum-esquina-javea", (0, 0, 2840, 4000)),
):
    im = Image.open(S + src + ".jpg").crop(crop)
    im = brand.enhance(im, strength=0.85, vignette=0)
    im.thumbnail((2000, 2000), Image.LANCZOS)
    im.save(f"google/{name}.jpg", quality=92)
    print(name, im.size)
