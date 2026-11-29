import sys; sys.path.insert(0, "tools")
from brand import carousel, contact_sheet
slides = [
 {"type": "cover", "kicker": "GUÍA DE DICIEMBRE", "title": "El jardín\nen diciembre", "accent": "5 tareas clave",
  "sub": "Lo que toca hacer ahora en Jávea para que el jardín pase el invierno sano."},
 {"type": "tip", "title": "Ajusta el riego", "body": "Con menos sol y algo de lluvia, el jardín necesita mucha menos agua que en verano.",
  "tip": "Reduce días en el programador y riega de mañana."},
 {"type": "tip", "title": "Revisa el goteo", "body": "Goteros atascados o tubos rotos por raíces o animales: mejor detectarlo ahora que en julio.",
  "tip": "Una vuelta con el riego en marcha basta."},
 {"type": "tip", "title": "Protege del viento", "body": "El poniente y los temporales de levante tumban plantas jóvenes y secan las hojas.",
  "tip": "Entutora árboles nuevos y agrupa las macetas."},
 {"type": "tip", "title": "Acolchado", "body": "Una capa de corteza o mantillo en parterres guarda la humedad y frena las malas hierbas.",
  "tip": "Cinco centímetros alrededor de arbustos y rosales."},
 {"type": "tip", "title": "Limpia y sanea", "body": "Fuera hojas caídas, ramas secas y flores pasadas: menos hongos y plagas en primavera.",
  "tip": "Los restos sanos, al compost."},
 {"type": "cta", "title": "¿Lo cuidamos", "accent": "por ti?", "body": "Mantenimiento de jardines todo el año en Jávea: villas, casas de vacaciones y comunidades.",
  "button": "Visita y presupuesto gratis", "note": "English spoken · WhatsApp en la bio"},
]
p = carousel(slides, "2026-11/diciembre")
contact_sheet(p, sys.argv[1])
