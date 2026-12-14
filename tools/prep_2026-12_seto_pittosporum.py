"""Copias limpias de las fotos del seto de pittosporum (14-12-2026): difumina carteles, matrículas y buzones."""
import sys; sys.path.insert(0, "tools")
import brand
from PIL import Image, ImageFilter
U = sys.argv[1]; OUT = sys.argv[2]
# (archivo, nombre, zonas a difuminar en px de la foto ya girada 3000x4000)
fotos = [
    ("310ad62a-image.jpg", "a-antes", [(2440, 1600, 3000, 1960), (2880, 960, 3000, 1260)]),
    ("be8fcc7d-image.jpg", "a-despues", [(2860, 1740, 3000, 2060)]),
    ("7acd2483-image.jpg", "b-antes", [(0, 1700, 860, 2200)]),
    ("9209099e-image.jpg", "b-despues", [(0, 1680, 880, 2240)]),
    ("48afb51f-image.jpg", "c-antes", [(0, 1160, 460, 1600), (0, 1700, 120, 1900)]),
    ("39d6afca-image.jpg", "c-despues", [(0, 930, 600, 1400), (0, 1520, 160, 1760)]),
]
for src, name, zonas in fotos:
    im = brand._open(U + src).convert("RGB")
    for z in zonas:
        im.paste(im.crop(z).filter(ImageFilter.GaussianBlur(40)), z[:2])
    im.save(f"{OUT}/{name}.jpg", quality=95)
    print(name, im.size)
