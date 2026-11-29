import sys; sys.path.insert(0, "tools")
from brand import carousel, contact_sheet
slides = [
 {"type": "cover", "kicker": "CASAS DE VACACIONES", "title": "Tu jardín\nsin ti", "accent": "siempre a punto",
  "sub": "¿Pasas el invierno fuera de Jávea? Así cuidamos el jardín mientras no estás."},
 {"type": "tip", "title": "Visitas fijas", "body": "El mismo equipo, los mismos días de cada mes. Sin tener que llamar ni recordar nada.",
  "tip": "Tú decides la frecuencia: semanal o quincenal."},
 {"type": "tip", "title": "Riego bajo control", "body": "Ajustamos el programador a cada temporada y revisamos goteros y fugas en cada visita.",
  "tip": "Ni plantas secas ni facturas de agua sorpresa."},
 {"type": "tip", "title": "Podas en su época", "body": "Setos, arbustos y frutales recortados cuando toca, sin que tengas que pedirlo.",
  "tip": "Cada planta, en su momento."},
 {"type": "tip", "title": "Siempre limpio", "body": "Hojas, malas hierbas y restos de poda fuera en cada visita. El jardín nunca se descuida.",
  "tip": "Nada de volver y encontrar una selva."},
 {"type": "tip", "title": "Listo para tu vuelta", "body": "Césped segado, setos recortados y parterres limpios el día que llegas.",
  "tip": "Dinos la fecha y lo dejamos perfecto."},
 {"type": "cta", "title": "¿Te vas fuera?", "accent": "nosotros lo cuidamos", "body": "Contratos de mantenimiento de jardín en Jávea, todo el año.",
  "button": "Visita y presupuesto gratis", "note": "English spoken · WhatsApp en la bio"},
]
p = carousel(slides, "2026-12/vacaciones")
contact_sheet(p, sys.argv[1])
