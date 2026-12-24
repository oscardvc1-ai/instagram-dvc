"""Reel paseo por el césped de una urbanización (vídeo de Oscar, 24-12-2026)."""
import sys; sys.path.insert(0, "tools")
from reel import video_reel
video_reel(sys.argv[1], "2026-12/reel-comunidad.mp4", "ZONAS COMUNES · JÁVEA", "Césped de comunidad",
           "verde en diciembre", dur=6.5, speed=0.8)  # se corta antes de que la piscina llene el plano
