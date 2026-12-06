import sys; sys.path.insert(0, "tools")
from brand import carousel, contact_sheet
from PIL import Image
import os, tempfile
# portada: parte alta de la foto (las flores), panorámica
im = Image.open("google/ciclamenes-jardineras-javea.jpg"); w, h = im.size
COVER = os.path.join(tempfile.mkdtemp(), "cover.jpg")
im.crop((0, int(h*0.02), w, int(h*0.02) + int(w*0.6))).save(COVER, quality=95)
slides = [
 {"type": "cover", "kicker": "COLOR EN DICIEMBRE", "title": "Flor de invierno", "accent": "5 flores para ahora",
  "sub": "Lo que florece en Jávea con el fresco.",
  "photo": COVER},
 {"type": "tip", "title": "Ciclamen", "body": "Rosa, blanco o rojo de noviembre a marzo. Perfecto en jardineras a media sombra.",
  "tip": "Riega por abajo, sin mojar el centro."},
 {"type": "tip", "title": "Pensamiento", "body": "Aguanta el frío y florece sin parar todo el invierno en bordes y macetas.",
  "tip": "Quita las flores pasadas y sale más flor."},
 {"type": "tip", "title": "Prímula", "body": "Colores vivos y planta compacta. Ideal para dar alegría a la entrada de casa.",
  "tip": "Mejor a la sombra de mediodía."},
 {"type": "tip", "title": "Caléndula", "body": "Naranja y amarilla, muy resistente y casi sin cuidados en el clima de la costa.",
  "tip": "Se resiembra sola para el año que viene."},
 {"type": "tip", "title": "Flor de Pascua", "body": "La planta de la Navidad. En Jávea crece al aire libre si está protegida del viento.",
  "tip": "Lejos de corrientes y con poco riego."},
 {"type": "cta", "title": "¿Plantamos", "accent": "por ti?", "body": "Plantación de temporada y mantenimiento de jardines en Jávea, todo el año.",
  "button": "Visita y presupuesto gratis", "note": "English spoken · WhatsApp en la bio"},
]
p = carousel(slides, "2026-12/flores-invierno")
contact_sheet(p, sys.argv[1])
