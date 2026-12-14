"""Carrusel antes/después del seto de pittosporum (fotos de Oscar, 14-12-2026)."""
import sys; sys.path.insert(0, "tools")
from brand import before_after, carousel, contact_sheet
S = sys.argv[1].rstrip("/") + "/"
p = []
for i, (k, t) in enumerate((("b", "Seto a raya"), ("c", "Más luz y paso"), ("a", "Esquina despejada")), 1):
    out = f"2026-12/seto-antes-despues-{i}.jpg"
    before_after(S + f"{k}-antes.jpg", S + f"{k}-despues.jpg", out, t, kicker=f"SETO DE PITTOSPORUM · JÁVEA", retouch=0.85)
    p.append(out)
p += carousel([{"type": "cta", "title": "¿Tu seto", "accent": "también se ha escapado?",
                "body": "Recorte de setos, limpieza de parterres y mantenimiento de jardines en Jávea todo el año.",
                "button": "Visita y presupuesto gratis", "note": "English spoken · WhatsApp en la bio"}],
              "2026-12/seto-antes-despues", start=4, total=4)
contact_sheet(p, sys.argv[2])
