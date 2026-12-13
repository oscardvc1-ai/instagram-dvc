import sys; sys.path.insert(0, "tools")
from brand import carousel, contact_sheet
slides = [
 {"type": "cover", "kicker": "ANTES DE LAS VISITAS", "title": "Jardín listo\npara Navidad", "accent": "5 detalles que lucen",
  "sub": "Para recibir a familia y amigos en Jávea con el jardín de foto."},
 {"type": "tip", "title": "Césped perfilado", "body": "Un último corte y los bordes bien perfilados cambian por completo la vista del jardín.",
  "tip": "En invierno, nunca lo cortes demasiado bajo."},
 {"type": "tip", "title": "Caminos despejados", "body": "Fuera hojas y pinaza de caminos, terrazas y escaleras. Más bonito y sin resbalones.",
  "tip": "Repasa juntas y quita las malas hierbas."},
 {"type": "tip", "title": "Color en la entrada", "body": "Unas macetas con flor de Pascua, ciclamen o pensamientos dan la mejor bienvenida.",
  "tip": "Agrúpalas en número impar: queda más natural."},
 {"type": "tip", "title": "Luces seguras", "body": "Guirnaldas aptas para exterior (IP44 o más) y cables lejos del riego y del cortacésped.",
  "tip": "Con temporizador ahorras y no te olvidas."},
 {"type": "tip", "title": "Riego al mínimo", "body": "Con lluvia y visitas, baja el riego: sin charcos en el césped ni terrazas mojadas.",
  "tip": "Si llueve varios días, desconéctalo."},
 {"type": "cta", "title": "¿Lo dejamos", "accent": "listo por ti?", "body": "Repaso de Navidad y mantenimiento de jardines en Jávea todo el año.",
  "button": "Visita y presupuesto gratis", "note": "English spoken · WhatsApp en la bio"},
]
p = carousel(slides, "2026-12/navidad")
contact_sheet(p, sys.argv[1])
