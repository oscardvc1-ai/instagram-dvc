import sys; sys.path.insert(0, "tools")
from brand import carousel, contact_sheet
from PIL import Image
import os, tempfile
im = Image.open("google/seto-cipres-recortado-javea.jpg"); w, h = im.size
COVER = os.path.join(tempfile.mkdtemp(), "cover.jpg")
ch = int(w * 0.6); y0 = int(h * 0.30)
im.crop((0, y0, w, y0 + ch)).save(COVER, quality=95)
slides = [
 {"type": "cover", "kicker": "PODA DE INVIERNO", "title": "Poda de invierno", "accent": "qué sí y qué no",
  "sub": "Qué podar ahora en Jávea y qué dejar.", "photo": COVER},
 {"type": "tip", "title": "Frutales caducos", "body": "Almendro, ciruelo o granado: sin hojas se ve bien la estructura y el árbol apenas sufre.",
  "tip": "Quita lo seco, lo cruzado y lo que va hacia dentro."},
 {"type": "tip", "title": "Rosales", "body": "La poda fuerte, a finales de enero o en febrero, justo antes de que vuelvan a brotar.",
  "tip": "Deja 3–5 tallos sanos y corta sobre una yema."},
 {"type": "tip", "title": "Setos: solo un repaso", "body": "Ciprés, pittosporum o eleagnus: ahora basta con perfilar. El recorte fuerte, en primavera.",
  "tip": "Nunca cortes el ciprés hasta la madera vieja."},
 {"type": "tip", "title": "Palmeras", "body": "Hojas secas y restos de flor fuera. Las hojas verdes, no: son su reserva para crecer.",
  "tip": "Mejor en frío: el picudo rojo está menos activo."},
 {"type": "tip", "title": "Esto, mejor no", "body": "Buganvilla, hibisco y lantana se podan en marzo, cuando ya no hay riesgo de frío.",
  "tip": "Podadas ahora, el frío quema los brotes nuevos."},
 {"type": "tip", "title": "Cortes limpios", "body": "Tijeras afiladas y desinfectadas, cortes inclinados y los restos de poda fuera del jardín.",
  "tip": "Ramas gruesas, con serrucho y nunca a tirones."},
 {"type": "cta", "title": "¿Podamos", "accent": "por ti?", "body": "Podas de invierno y mantenimiento de jardines en Jávea: villas, casas de vacaciones y comunidades.",
  "button": "Visita y presupuesto gratis", "note": "English spoken · WhatsApp en la bio"},
]
p = carousel(slides, "2026-12/poda-invierno")
contact_sheet(p, sys.argv[1])
