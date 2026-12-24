"""Reel paseo por un jardín de palmeras junto al mar (vídeo de Oscar, 24-12-2026).
Se corta antes de que entre el sol de frente (destello a partir de ~5,8 s)."""
import sys; sys.path.insert(0, "tools")
from reel import video_reel
video_reel(sys.argv[1], "2027-01/reel-palmeral.mp4", "JARDINES QUE CUIDAMOS · JÁVEA", "Empezamos 2027",
           "feliz año nuevo", dur=5.6, speed=0.78,
           look="eq=contrast=1.04:saturation=1.0:brightness=0.0,colorbalance=rm=0.02:bm=-0.02,unsharp=5:5:0.4")
