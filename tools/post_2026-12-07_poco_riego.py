import sys; sys.path.insert(0, "tools")
from brand import carousel, contact_sheet
slides = [
 {"type": "cover", "kicker": "JARDÍN MEDITERRÁNEO", "title": "Bonito y\ncon poca agua", "accent": "6 plantas que triunfan",
  "sub": "Para jardines de Jávea que aguantan sol, viento y sequía sin depender del riego."},
 {"type": "tip", "title": "Lavanda", "body": "Flor y aroma casi todo el año. Le gusta el sol pleno y odia el exceso de agua.",
  "tip": "Recórtala tras la floración para que no se abra."},
 {"type": "tip", "title": "Romero rastrero", "body": "Cubre taludes y bordes, frena la erosión y florece en pleno invierno.",
  "tip": "Ideal para muros y jardineras al sol."},
 {"type": "tip", "title": "Pittosporum", "body": "El seto clásico de la costa: denso, verde todo el año y resistente a la brisa marina.",
  "tip": "Dos recortes al año lo mantienen perfecto."},
 {"type": "tip", "title": "Gaura y agapanto", "body": "Flor ligera en verano con muy poco riego. Dan color a parterres y caminos.",
  "tip": "Plántalos ahora y enraízan con la lluvia."},
 {"type": "tip", "title": "Buganvilla", "body": "Color intenso en muros y pérgolas. Una vez arraigada apenas pide agua.",
  "tip": "No la podes en invierno: espera a marzo."},
 {"type": "tip", "title": "Planta en invierno", "body": "Con el fresco y las lluvias, las plantas nuevas arraigan mejor y llegan fuertes al verano.",
  "tip": "Acolcha con corteza para guardar humedad."},
 {"type": "cta", "title": "¿Renovamos", "accent": "tu jardín?", "body": "Diseño, plantación y mantenimiento de jardines de poco riego en Jávea.",
  "button": "Visita y presupuesto gratis", "note": "English spoken · WhatsApp en la bio"},
]
p = carousel(slides, "2026-12/poco-riego")
contact_sheet(p, sys.argv[1])
