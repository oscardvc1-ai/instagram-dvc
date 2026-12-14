"""Reel antes/después del seto de pittosporum (fotos de Oscar, 14-12-2026).
Uso: python3 tools/post_2026-12-16_reel_seto_pittosporum.py <carpeta con las copias limpias de prep_2026-12_seto_pittosporum.py>"""
import sys; sys.path.insert(0, "tools")
from reel import slideshow_reel
S = sys.argv[1].rstrip("/") + "/"
slideshow_reel([
    (S + "b-antes.jpg", "antes"), (S + "b-despues.jpg", "después"),
    (S + "c-antes.jpg", "antes"), (S + "c-despues.jpg", "después"),
    (S + "a-antes.jpg", "antes"), (S + "a-despues.jpg", "después"),
], "2026-12/reel-seto-pittosporum.mp4", "ANTES Y DESPUÉS · JÁVEA", "Seto de pittosporum", secs=2.4)
