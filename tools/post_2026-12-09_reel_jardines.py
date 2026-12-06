import sys; sys.path.insert(0, "tools")
import brand
from reel import slideshow_reel
# Las fotos de google/ ya están retocadas: retoque suave para no exagerar colores.
_enh = brand.enhance
brand.enhance = lambda src, strength=1.0, **k: _enh(src, strength=0.25, vignette=0)
slideshow_reel([
    ("google/seto-cipres-recortado-javea.jpg", "setos a punto"),
    ("google/urbanizacion-cesped-javea.jpg", "césped segado"),
    ("google/zonas-comunes-comunidad-javea.jpg", "zonas comunes"),
    ("google/jardin-frente-al-mar-javea.jpg", "junto al mar"),
], "2026-12/reel-jardines.mp4", "MANTENIMIENTO TODO EL AÑO · JÁVEA", "Jardines que cuidamos", secs=3.2)
