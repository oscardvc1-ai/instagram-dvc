import sys; sys.path.insert(0, "tools")
from brand import carousel, contact_sheet
slides = [
 {"type": "cover", "kicker": "GUÍA DE ENERO", "title": "El jardín\nen enero", "accent": "5 tareas para 2027",
  "sub": "Lo que toca ahora en Jávea para empezar el año con el jardín a punto."},
 {"type": "tip", "title": "Planta árboles y setos", "body": "Con el suelo húmedo y fresco, los árboles y arbustos nuevos arraigan sin estrés antes del calor.",
  "tip": "Riega bien al plantar, aunque llueva."},
 {"type": "tip", "title": "Poda de frutales", "body": "Almendros, ciruelos y granados, sin hoja: es su mejor momento para formar y sanear la copa.",
  "tip": "Corta limpio, por encima de una yema."},
 {"type": "tip", "title": "Atento a las heladas", "body": "Alguna noche fría puede quemar buganvillas, hibiscos y plantas en maceta.",
  "tip": "Arrímalas a la pared o cúbrelas con manta térmica."},
 {"type": "tip", "title": "Revisa el riego", "body": "Limpia filtros, cambia goteros atascados y deja el programador al mínimo hasta marzo.",
  "tip": "Si llueve varios días, desconéctalo."},
 {"type": "tip", "title": "Prepara la primavera", "body": "Aporta compost o estiércol a parterres y alcorques: en marzo las plantas lo agradecen.",
  "tip": "Una capa fina, sin tocar los troncos."},
 {"type": "cta", "title": "¿Empezamos", "accent": "el año juntos?", "body": "Mantenimiento de jardines todo el año en Jávea: villas, casas de vacaciones y comunidades.",
  "button": "Visita y presupuesto gratis", "note": "English spoken · WhatsApp en la bio"},
]
p = carousel(slides, "2026-12/jardin-enero")
contact_sheet(p, sys.argv[1])
