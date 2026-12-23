"""Botones con logo y fichas de tecnologías del perfil.   py scripts/botones.py"""
import re
from cuadra import AQUI, IMG, NEGRITA, texto, r, c, p, trazo, MAGENTA, AMARILLO, VERDE

def ancho(t, tam):
    k, cm = tam / NEGRITA["head"].unitsPerEm, NEGRITA.getBestCmap()
    return sum(NEGRITA["hmtx"][cm[ord(x)]][0] * k for x in t)

def svg(w, h, titulo, cuerpo): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{titulo}</title>{cuerpo}</svg>'
def guarda(n, s): (IMG / f"{n}.svg").write_text(s, encoding="utf-8", newline="\n")

T = "#1D1A2E"
ICONOS = {   # dibujados en una caja de 24 x 24
    "portafolio": lambda k: trazo("M3 6.5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2zM3 9.5h18", k, 2) + c(6, 7, .9, k) + c(9, 7, .9, k) + trazo("M7 13h5M7 16h3M15.5 13h2v3h-2z", k, 1.8),
    "cv": lambda k: trazo("M6 2.5h8.5L19 7v13.500a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1v-17a1 1 0 0 1 1-1zM14 3v4.500h4.500M8.500 12h7M8.500 15h7M8.500 18h4", k, 1.9),
    "linkedin": lambda k: r(2, 2, 20, 20, k, 'rx="3.5"') + r(5.6, 9.8, 2.7, 8.6, "#0A66C2") + c(6.95, 6.9, 1.6, "#0A66C2") + p("M10.400 9.800h2.600v1.200c.5-.9 1.500-1.450 2.700-1.450c2.300 0 3.100 1.500 3.100 3.800v5.050h-2.700v-4.600c0-1.200-.3-2-1.400-2s-1.600.8-1.600 2v4.600h-2.700z", "#0A66C2"),
    "correo": lambda k: trazo("M3 6.500a1.500 1.500 0 0 1 1.500-1.500h15a1.500 1.500 0 0 1 1.500 1.500v11a1.500 1.500 0 0 1-1.500 1.500h-15a1.500 1.500 0 0 1-1.500-1.500zM3.500 7l8.500 6.500l8.500-6.500", k, 2),
}
for n, t, fondo, tinta in (("portafolio", "Portafolio", MAGENTA, "#FFFFFF"), ("cv", "CV en PDF", AMARILLO, T), ("linkedin", "LinkedIn", "#0A66C2", "#FFFFFF"), ("correo", "Correo", "#0E8A55", "#FFFFFF")):
    w = round(ancho(t, 19) + 72)
    # borde inferior más oscuro: el botón se lee como una pieza de letrero
    guarda(f"boton-{n}", svg(w, 52, t, r(0, 4, w, 48, fondo, 'rx="10"') + r(0, 4, w, 48, "#000", 'rx="10" opacity=".28"') + r(0, 0, w, 48, fondo, 'rx="10"') + f'<g transform="translate(18 12)">{ICONOS[n](tinta)}</g>' + p(texto(t, 52, 30.5, 19, NEGRITA), tinta)))

TEC = [("typescript", "TypeScript", "#2F6FB7"), ("javascript", "JavaScript", "#F2D51D"), ("react", "React", "#12303C"), ("angular", "Angular", "#C5113A"), ("tailwindcss", "Tailwind", "#0B7FA8"), ("nodedotjs", "Node.js", "#3A7D34"), ("express", "Express", "#3A3F4D"), ("python", "Python", "#2F6A9E"), ("openjdk", "Java", "#C25A00"),
       ("springboot", "Spring Boot", "#4A862A"), ("dotnet", "C# y .NET", "#512BD4"), ("sap", "SAP", "#0A6ED1"), ("postgresql", "PostgreSQL", "#33608A"), ("sqlite", "SQLite", "#0F5A8A"), ("pandas", "pandas", "#3B2A86"), ("claude", "Claude API", "#B8573A"), ("whatsapp", "WhatsApp", "#138A45"), ("cloudflare", "Cloudflare", "#C75F0A")]
for a, n, fondo in TEC:
    d = re.search(r'<path d="([^"]+)"', (AQUI / f"logos/{a}.svg").read_text(encoding="utf-8")).group(1)
    k = T if a == "javascript" else "#61DAFB" if a == "react" else "#FFFFFF"
    guarda(f"tec-{a}", svg(88, 88, n, r(0, 0, 88, 88, fondo, 'rx="14"') + f'<g transform="translate(26 15) scale(1.5)">{p(d, k)}</g>' + p(texto(n, 44, 73, 13, NEGRITA, "middle"), "#FFFFFF" if a != "javascript" else T)))
