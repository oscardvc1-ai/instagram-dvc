"""Reel de felicitación (25-12-2026) con fotos limpias ya publicadas en google/."""
import os, sys, tempfile; sys.path.insert(0, "tools")
import brand
import cv2
import numpy as np
from PIL import Image
from reel import slideshow_reel
# Las fotos de google/ ya están retocadas: retoque suave para no exagerar colores.
_enh = brand.enhance
brand.enhance = lambda src, strength=1.0, **k: _enh(src, strength=0.2, vignette=0)
# palmeral: se recorta el borde izquierdo (poste naranja)
TMP = os.path.join(tempfile.mkdtemp(), "palmeral.jpg")
im = Image.open("google/palmeral-cesped-javea.jpg"); w, h = im.size
im.crop((int(w*0.09), int(h*0.03), int(w*0.93), int(h*0.87))).save(TMP, quality=95)
# objeto blanco caído en el césped: se tapa con césped contiguo
c = cv2.imread(TMP); x, y, s = 375, 1030, 110
c = cv2.seamlessClone(c[y+10:y+10+60, x+120:x+120+s].copy(), c, np.full((60, s, 3), 255, np.uint8), (x + s // 2, y + 28), cv2.NORMAL_CLONE)
cv2.imwrite(TMP, c, [cv2.IMWRITE_JPEG_QUALITY, 95])
# versión apaisada limpia para la novedad de Google
Image.open(TMP).crop((0, 90, 1222, 1110)).save("google/palmeral-jardin-invierno-javea.jpg", quality=93)
slideshow_reel([
    ("google/ciclamenes-jardineras-javea.jpg", "feliz Navidad"),
    ("google/jardin-piscina-javea.jpg", "gracias por este año"),
    (TMP, "merry Christmas"),
    ("google/cesped-hasta-la-playa-javea.jpg", "y feliz 2027"),
], "2026-12/reel-felices-fiestas.mp4", "DESDE JÁVEA, CON CARIÑO", "Felices fiestas", secs=3.2)
