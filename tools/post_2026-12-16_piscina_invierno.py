import sys; sys.path.insert(0, "tools")
from brand import carousel, contact_sheet
from PIL import Image
import os, tempfile
im = Image.open("google/piscina-limpia-javea.jpg"); w, h = im.size
COVER = os.path.join(tempfile.mkdtemp(), "cover.jpg")
ch = int(w * 0.6); y0 = int(h * 0.08)
im.crop((0, y0, w, y0 + ch)).save(COVER, quality=95)
slides = [
 {"type": "cover", "kicker": "PISCINA EN INVIERNO", "title": "Piscina", "accent": "en invierno: 4 claves",
  "sub": "Cuídala ahora y ahorra en primavera.", "photo": COVER},
 {"type": "tip", "title": "Menos horas de filtro", "body": "Con el agua fría bastan menos horas de depuradora: más o menos la mitad de la temperatura del agua.",
  "tip": "Agua a 14 °C: unas 7 horas al día."},
 {"type": "tip", "title": "pH y cloro", "body": "Mide cada 15 días: pH entre 7,2 y 7,6. La lluvia y los temporales los desajustan.",
  "tip": "Después de cada temporal, mide y corrige."},
 {"type": "tip", "title": "Hojas fuera", "body": "Las hojas en el fondo manchan el vaso y gastan cloro. Skimmer y prefiltro siempre limpios.",
  "tip": "Una cubierta de invierno ahorra mucho trabajo."},
 {"type": "tip", "title": "Invernador", "body": "Un producto invernador al cerrar la temporada frena algas y cal hasta la primavera.",
  "tip": "Y nunca vacíes la piscina del todo."},
 {"type": "cta", "title": "Jardín y piscina", "accent": "un solo equipo", "body": "Mantenimiento de jardines y piscinas en Jávea todo el año, con visitas fijas.",
  "button": "Visita y presupuesto gratis", "note": "English spoken · WhatsApp en la bio"},
]
p = carousel(slides, "2026-12/piscina-invierno")
contact_sheet(p, sys.argv[1])
