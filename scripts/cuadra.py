"""Dibuja la cabecera del perfil: una cuadra de Lima donde cada local es un producto.

    py scripts/cuadra.py     ->  img/cuadra-dia.svg  e  img/cuadra-noche.svg

El texto se convierte en trazos, así el SVG no depende de ninguna fuente externa.
Las animaciones son CSS y se apagan con prefers-reduced-motion.
"""
import random
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

AQUI = Path(__file__).parent
IMG = AQUI.parent / "img"
W, H, PISO = 1200, 560, 484

BUNGEE = TTFont(AQUI / "fuentes/bungee.ttf")
def familjen(peso): return instancer.instantiateVariableFont(TTFont(AQUI / "fuentes/familjen.ttf"), {"wght": peso})
NEGRITA, MEDIA = familjen(700), familjen(500)

def texto(t, x, y, tam, fuente, ancla="start", esp=0.0):
    gs, cmap, k = fuente.getGlyphSet(), fuente.getBestCmap(), tam / fuente["head"].unitsPerEm
    nombres = [cmap[ord(c)] for c in t]
    ancho = sum(gs[n].width * k + esp for n in nombres) - esp
    x -= {"start": 0, "middle": ancho / 2, "end": ancho}[ancla]
    pluma = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for n in nombres:
        gs[n].draw(TransformPen(pluma, (k, 0, 0, -k, x, y)))
        x += gs[n].width * k + esp
    return pluma.getCommands()

def r(x, y, w, h, c, extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'
def c(x, y, rad, col, extra=""): return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{col}" {extra}/>'
def p(d, col="none", extra=""): return f'<path d="{d}" fill="{col}" {extra}/>'
def trazo(d, col, g, extra=""): return p(d, "none", f'stroke="{col}" stroke-width="{g}" stroke-linecap="round" stroke-linejoin="round" {extra}')

MAGENTA, AMARILLO, VERDE, CELESTE, NARANJA, VIOLETA = "#E5267F", "#FFC21A", "#12A667", "#1E9BD7", "#F26B1D", "#7A45DB"

# nombre, techo, fachada de día, fachada de noche, fondo del letrero, color de las letras
LOCALES = [
    ("FILO",       238, "#8FC7C1", "#24474F", "#171B2E", AMARILLO),
    ("CARTA VIVA", 212, "#F0B65A", "#6B3A3E", MAGENTA, "#FFFFFF"),
    ("VUELTO",     262, "#E98B7C", "#5E2B4A", AMARILLO, "#C2185B"),
    ("HUELLA",     228, "#A9C98B", "#2C4B45", "#FFFFFF", VERDE),
    ("CANCHITA",   None, None, None, VERDE, "#FFFFFF"),
    ("NIVEL",      206, "#A79AD8", "#352A66", "#171B2E", "#4FE0FF"),
]

def interior(i, x, noche):
    """Lo que se ve en la vitrina de cada local (100 x 84 desde x, 392)."""
    y, o = 392, []
    osc = "#2B2238" if noche else "#3A3F55"
    if i == 0:   # barbería: sillón y espejo
        o += [r(x+58, y+12, 30, 40, "#DFF3F5", 'rx="15"'), p(f"M{x+16} {y+30}h10v24h26v10h-36z", MAGENTA), r(x+30, y+64, 6, 14, osc), r(x+20, y+76, 26, 5, osc), c(x+21, y+26, 7, osc)]
    if i == 1:   # restaurante: mesa, plato con humo
        o += [r(x+12, y+54, 76, 6, osc), r(x+46, y+60, 6, 22, osc), p(f"M{x+28} {y+44}h44q-4 10 -22 10t-22 -10z", "#FFFFFF"), p(f"M{x+34} {y+44}q16 -16 32 0z", NARANJA),
              trazo(f"M{x+42} {y+24}q-6 -7 0 -14M{x+56} {y+24}q-6 -7 0 -14", "#FFFFFF", 3, 'class="humo"')]
    if i == 2:   # bodega: estantes
        cols = [MAGENTA, VERDE, CELESTE, NARANJA, "#FFFFFF", VIOLETA]
        for f in range(3):
            o.append(r(x+6, y+24+f*26, 88, 3, osc))
            for k in range(7):
                a = 12 + (k*5+f*7) % 7
                o.append(r(x+9+k*12, y+24+f*26-a, 8, a, cols[(k+f*2) % 6], 'rx="1.5"'))
    if i == 3:   # veterinaria: huella
        o += [p(f"M{x+50} {y+36}c14 0 24 14 24 24s-10 12 -24 8c-14 4 -24 2 -24 -8s10 -24 24 -24z", VERDE)] + [c(x+a, y+b, 8, VERDE) for a, b in ((26, 34), (41, 20), (59, 20), (74, 34))]
    if i == 5:   # tienda de juegos: mando
        o += [p(f"M{x+26} {y+30}h48c14 0 20 32 12 38c-8 4 -14 -12 -20 -12h-32c-6 0 -12 16 -20 12c-8 -6 -2 -38 12 -38z", "#4FE0FF"),
              r(x+28, y+41, 14, 4, osc), r(x+33, y+36, 4, 14, osc), c(x+65, y+39, 3.4, MAGENTA), c(x+72, y+46, 3.4, AMARILLO)]
    return "".join(o)

def local(i, x, noche):
    nombre, techo, dia, nox, fondo, letra = LOCALES[i]
    w, o, retardo = 200, [], f"{0.5 + i*0.42:.2f}s"
    if techo is None: return cancha(i, x, noche, retardo)
    f = nox if noche else dia
    sombra = "#000000"
    o.append(r(x, techo, w, PISO-techo, f))
    o.append(r(x, techo, w, 9, sombra, 'opacity=".16"'))
    o.append(r(x+w-5, techo, 5, PISO-techo, sombra, 'opacity=".12"'))
    # segundo piso
    alto = 318 - techo - 34
    if alto > 24:
        for k in range(2):
            vx = x + 26 + k*84
            on = noche and (i + k) % 2 == 0
            col = "#FFD98A" if on else ("#171433" if noche else "#5B7488")
            o.append(r(vx, techo+22, 64, alto, col, 'rx="2"' + (f' class="luz" style="animation-delay:{0.2+i*.3:.1f}s"' if on else "")))
            o.append(trazo(f"M{vx+32} {techo+22}v{alto}", f, 4))
            if on and i == 5: o.append(p(f"M{vx+44} {techo+22+alto}v-14a7 7 0 1 1 10 0v14z", "#352A66"))
            if i in (1, 3): o.append(trazo(f"M{vx-4} {techo+26+alto}h72M{vx} {techo+26+alto}v-12M{vx+16} {techo+26+alto}v-12M{vx+48} {techo+26+alto}v-12M{vx+64} {techo+26+alto}v-12M{vx-4} {techo+14+alto}h72", "#1D1A2E" if noche else "#3E4A5C", 2.4))
    # vitrina y puerta
    calido = "#FFE6A8" if noche else "#DCEAF0"
    apagado = "#1A1636" if noche else "#DCEAF0"
    o.append(r(x+14, 390, 104, 88, apagado))
    o.append(r(x+130, 390, 54, PISO-390, apagado))
    cl = f'class="luz" style="animation-delay:{retardo}"' if noche else ""
    o.append(f'<g {cl}>' + r(x+14, 390, 104, 88, calido) + interior(i, x+16, noche) + r(x+130, 390, 54, PISO-390, calido) + '</g>')
    o.append(trazo(f"M{x+157} 390v{PISO-390}", f, 4)); o.append(c(x+150, 440, 3, "#2B2238")); o.append(c(x+164, 440, 3, "#2B2238"))
    # toldo
    n, a = 10, w / 10
    for k in range(n):
        col = letra if k % 2 == 0 else "#FFFFFF"
        if letra == "#FFFFFF": col = fondo if k % 2 == 0 else "#FFFFFF"
        o.append(p(f"M{x+k*a:.0f} 366h{a:.0f}v16a{a/2:.0f} {a/2:.0f} 0 0 1 -{a:.0f} 0z", col, 'opacity=".72"' if noche else ""))
    # letrero
    tam = min(33, 172 / (len(nombre) * 0.72 + .2))
    borde = letra if noche else "#1D1A2E"
    o.append(r(x+8, 318, w-16, 50, fondo, 'rx="5"'))
    d = texto(nombre, x + w/2, 343 + tam*.36, tam, BUNGEE, "middle")
    if noche:
        o.append(p(d, letra, 'opacity=".22"'))
        o.append(f'<g class="neon" style="animation-delay:{retardo}">' + r(x+8, 318, w-16, 50, "none", f'rx="5" stroke="{borde}" stroke-width="2.5"') + p(d, letra) + "</g>")
        o.append(p(f"M{x+10} {PISO}h{w-20}l16 40h-{w+12}z", "url(#charco)", f'class="luz" style="animation-delay:{retardo}"'))
    else:
        o.append(p(d, letra))
    return "".join(o)

def cancha(i, x, noche, retardo):
    """La canchita: losa cercada, arco, reflectores y una pelota que rebota."""
    o = []
    malla = "#6F6A9B" if noche else "#8FA2AE"
    poste = "#1D1A2E" if noche else "#4A5768"
    o.append(r(x, 392, 200, PISO-392, "#1F6B4F" if noche else "#4DAF7C"))
    o.append(trazo(f"M{x} 446h200M{x+100} 392v92", "#FFFFFF", 2.5, 'opacity=".65"'))
    if noche: o.append(p(f"M{x+22} 262L{x-14} 484H{x+150}ZM{x+178} 262L{x+50} 484H{x+214}Z", "url(#foco)", f'class="luz" style="animation-delay:{retardo}"'))
    o.append(trazo("".join(f"M{x+k*20} 376v70l0 0" for k in range(11)) + "".join(f"M{x} {376+k*14}h200" for k in range(6)), malla, 1, 'opacity=".55"'))
    o.append(trazo(f"M{x+56} 470v-52h88v52", "#FFFFFF", 5))
    o.append(trazo("".join(f"M{x+56+k*11} 420v46" for k in range(1, 8)) + "".join(f"M{x+58} {428+k*10}h84" for k in range(4)), "#FFFFFF", 1, 'opacity=".6"'))
    for px in (x+22, x+178):
        o.append(r(px-3, 262, 6, PISO-262, poste)); o.append(r(px-17, 250, 34, 14, poste, 'rx="3"'))
        o.append(r(px-13, 253, 26, 8, "#FFF6CF" if noche else "#E9EEF1", f'rx="2" ' + (f'class="luz" style="animation-delay:{retardo}"' if noche else "")))
    o.append(r(x+8, 318, 184, 50, VERDE, 'rx="5"'))
    d = texto("CANCHITA", x+100, 354, 29, BUNGEE, "middle")
    o.append((p(d, "#FFFFFF", 'opacity=".25"') + f'<g class="neon" style="animation-delay:{retardo}">' + r(x+8, 318, 184, 50, "none", 'rx="5" stroke="#FFFFFF" stroke-width="2.5"') + p(d, "#FFFFFF") + "</g>") if noche else p(d, "#FFFFFF"))
    o.append(f'<ellipse cx="{x+100}" cy="477" rx="10" ry="3" fill="#000" opacity=".25"/><g class="bote">' + c(x+100, 467, 9, "#FFFFFF") + p(f"M{x+100} 462l5 4l-2 6h-6l-2 -6z", "#1D1A2E") + "</g>")
    return "".join(o)

def techos(noche):
    """Lo que hay sobre los techos de Lima: tanques de agua, fierros, antena, ropa y un gato."""
    osc, o = ("#0F0D24" if noche else "#3E4A5C"), []
    tanque = "#123A63" if noche else "#2F6EA5"
    for x, y in ((44, 238), (1120, 206)):
        o.append(p(f"M{x} {y}v-34q0 -6 6 -7l6 -5h20l6 5q6 1 6 7v34z", tanque)); o.append(trazo(f"M{x} {y-12}h44M{x} {y-23}h44", osc, 1.6, 'opacity=".5"'))
    o.append(trazo("".join(f"M{x} 262v-{a}" for x, a in ((420, 24), (426, 30), (434, 26), (566, 22), (573, 31), (580, 25))), osc, 2.6))
    o.append(trazo("M448 246Q500 256 552 246", osc, 1.6))
    for x, col in ((462, MAGENTA), (486, "#FFFFFF"), (512, CELESTE), (534, AMARILLO)):
        o.append(p(f"M{x} 250h16v16h-16z", col, 'class="ropa"' + (' opacity=".75"' if noche else "")))
    o.append(trazo("M760 228v-34M746 200h28M750 208h20", osc, 2.6))
    # gato
    o.append(f'<g transform="translate(300 212)">' + p("M0 0c-2 -14 4 -20 9 -22l-1 -9l5 4h6l5 -4l-1 10c2 6 -1 9 -3 11l3 10z", osc) + trazo("M2 -2c-14 2 -18 -8 -14 -16", osc, 3.6, 'class="cola"') + (c(11, -20, 1.4, AMARILLO) + c(18, -20, 1.4, AMARILLO) if noche else "") + "</g>")
    return "".join(o)

def torres(noche):
    """Las torres de oficinas al fondo: el software también es para empresas."""
    a, o = random.Random(11), []
    for x, y, w, tipo in ((636, 150, 58, 0), (706, 96, 66, 1), (786, 128, 52, 0), (852, 52, 70, 2), (936, 104, 60, 0), (1010, 70, 56, 1)):
        cuerpo = ("#3A2B6E", "#33265F", "#443079")[tipo] if noche else ("#A9BCC8", "#9DB2C0", "#B5C5CF")[tipo]
        if tipo == 1: o.append(p(f"M{x} {y}L{x+w} {y-22}V320H{x}Z", cuerpo))
        else: o.append(r(x, y, w, 320-y, cuerpo))
        if tipo == 2: o.append(trazo(f"M{x+w/2} {y}v-30", cuerpo, 4)); o.append(c(x+w/2, y-31, 3, MAGENTA, 'class="faro"'))
        for fila in range(int((300-y)//15)):
            for col in range(int((w-12)//11)):
                prende = a.random() < (.42 if noche else .8)
                if prende: o.append(r(x+8+col*11, y+12+fila*15, 6, 8, a.choice(["#FFD98A", "#FFE9BC", "#FFB86B"]) if noche else "#DCE8EE", 'opacity=".9"'))
    return "".join(o)

def cerros(noche):
    a = random.Random(7)
    lejos, cerca = ("#2A2058", "#1D1744") if noche else ("#C9CFCB", "#B4BDB7")
    o = [p("M0 300L90 236L190 268L330 176L470 250L600 190L760 262L900 172L1040 236L1130 196L1200 226V484H0Z", lejos),
         p("M0 330L140 262L280 300L440 226L590 292L720 240L860 300L1010 222L1200 282V484H0Z", cerca)]
    colores = ["#FFD98A", "#FFB86B", "#FFF1C9"] if noche else ["#E7C9B1", "#D9DDE0", "#C7A48E", "#A9C0CC"]
    for _ in range(150):
        x, y = a.randint(4, 1190), a.randint(214, 330)
        import bisect
        pts = [(0,300),(90,236),(190,268),(330,176),(470,250),(600,190),(760,262),(900,172),(1040,236),(1130,196),(1200,226)]
        j = min(max(bisect.bisect([q[0] for q in pts], x)-1, 0), len(pts)-2)
        (x0, y0), (x1, y1) = pts[j], pts[j+1]
        borde = y0 + (y1-y0)*(x-x0)/(x1-x0) + 12
        if y < borde: continue
        s = 3 if noche else a.choice([5, 6, 7])
        o.append(r(x, y, s, s, a.choice(colores), 'opacity=".85"'))
    return "".join(o)

def mototaxi(noche):
    n = "#15122B"
    luz = p("M118 34L230 20V64L118 44Z", "url(#faro)") if noche else ""
    rueda = lambda x, y, rad: f'<g transform="translate({x} {y})">' + c(0, 0, rad, n) + c(0, 0, rad*.5, "#C9CED6") + "</g>"
    return ('<g class="moto"><g transform="translate(0 474)">' + luz +
        p("M6 48V8q0 -8 8 -8h52q8 0 11 7l14 28v13z", CELESTE) + p("M10 6q0 -10 10 -10h46q10 0 12 10z", MAGENTA) +
        p("M16 12h22v18h-22zM44 12h20l9 18h-29z", "#FFE6A8" if noche else "#E4F0F4") + r(6, 36, 84, 5, AMARILLO) +
        trazo("M90 40h16l10 -14M112 22l12 4M106 40l10 10", n, 5) + p("M88 30q10 -8 20 0l-2 10h-18z", MAGENTA) +
        c(99, 8, 8, n) + p("M92 16h13l5 16h-18z", AMARILLO) + trazo("M102 20l14 8", AMARILLO, 5) +
        c(120, 32, 4, "#FFF6CF") + rueda(26, 50, 12) + rueda(118, 50, 12) + "</g></g>")

def escena(noche):
    cielo = [("0", "#12102E"), (".45", "#2E1D56"), (".8", "#7C2F62")] if noche else [("0", "#BFD0DA"), (".5", "#DCE3E4"), (".85", "#F3E6D3")]
    tinta, tenue = ("#FFFFFF", "#E8D9F2") if noche else ("#1D1A2E", "#3C3A52")
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d"><title id="t">Matías Flores, software de todo tipo, de la bodega a la empresa</title>',
         f'<desc id="d">Una cuadra de Lima con torres de oficinas al fondo, {"de noche, con los letreros encendidos" if noche else "de día"}: barbería Filo, restaurante Carta Viva, bodega Vuelto, veterinaria Huella, la canchita y la tienda de videojuegos Nivel. Pasa un mototaxi.</desc>',
         "<style>.moto{animation:pasa 19s linear infinite}@keyframes pasa{0%{transform:translateX(-260px)}100%{transform:translateX(1260px)}}"
         ".bote{animation:bote .62s cubic-bezier(.3,0,.6,1) infinite alternate-reverse}@keyframes bote{from{transform:translateY(0)}to{transform:translateY(-26px)}}"
         ".cola{transform-origin:2px -2px;animation:cola 2.6s ease-in-out infinite alternate}@keyframes cola{to{transform:rotate(16deg)}}"
         ".humo{animation:humo 2.8s ease-in-out infinite alternate}@keyframes humo{from{opacity:.3}to{opacity:.95}}"
         ".ropa{transform-box:fill-box;transform-origin:top;animation:ropa 3.2s ease-in-out infinite alternate}@keyframes ropa{from{transform:skewX(-5deg)}to{transform:skewX(6deg)}}"
         ".poste{animation:poste 1.6s linear infinite}@keyframes poste{to{transform:translateY(-24px)}}"
         ".faro{animation:faro 1.8s ease-in-out infinite alternate}@keyframes faro{to{opacity:.15}}"
         ".luz{animation:luz .5s ease-out backwards}@keyframes luz{from{opacity:0}}"
         ".neon{animation:neon 1s linear backwards}@keyframes neon{0%{opacity:0}12%{opacity:1}20%{opacity:.1}38%{opacity:.1}44%{opacity:1}54%{opacity:.35}64%{opacity:1}}"
         "@media (prefers-reduced-motion:reduce){*{animation:none!important}.moto{transform:translateX(640px)}}</style><defs>",
         '<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1">' + "".join(f'<stop offset="{a}" stop-color="{b}"/>' for a, b in cielo) + "</linearGradient>",
         '<linearGradient id="charco" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE0A0" stop-opacity=".5"/><stop offset="1" stop-color="#FFE0A0" stop-opacity="0"/></linearGradient>',
         '<linearGradient id="foco" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF6CF" stop-opacity=".26"/><stop offset="1" stop-color="#FFF6CF" stop-opacity="0"/></linearGradient>',
         '<linearGradient id="faro"><stop offset="0" stop-color="#FFF6CF" stop-opacity=".7"/><stop offset="1" stop-color="#FFF6CF" stop-opacity="0"/></linearGradient>',
         f'<clipPath id="marco"><rect width="{W}" height="{H}" rx="18"/></clipPath><clipPath id="palo"><rect x="122" y="394" width="11" height="58" rx="5"/></clipPath></defs><g clip-path="url(#marco)">',
         r(0, 0, W, H, "url(#cielo)"), torres(noche), cerros(noche), techos(noche)]
    s += [local(i, i*200, noche) for i in range(6)]
    # poste de barbero
    s.append('<g clip-path="url(#palo)">' + r(122, 394, 11, 58, "#FFFFFF") + '<g class="poste">' + "".join(p(f"M120 {390+k*12}l15 -9v6l-15 9z", MAGENTA if k % 2 else CELESTE) for k in range(9)) + "</g></g>" + r(120, 391, 15, 5, "#2B2238", 'rx="2"') + r(120, 450, 15, 5, "#2B2238", 'rx="2"'))
    # vereda y pista
    s += [r(0, PISO, W, 14, "#4A4270" if noche else "#D8D4CB"), r(0, PISO+14, W, H, "#1B1736" if noche else "#77808A"), r(0, PISO+14, W, 4, "#000", 'opacity=".2"')]
    s.append(trazo("".join(f"M{x} 546h52" for x in range(20, W, 104)), "#F3E6D3", 4, 'opacity=".45"'))
    # cables
    cable = "#0B0A1C" if noche else "#4A5768"
    s.append(trazo("M-10 288Q195 330 400 278T800 282T1210 276M-10 298Q200 348 400 286T800 290T1210 288", cable, 1.8, 'opacity=".75"'))
    s += [r(396, 200, 8, PISO-200, cable), r(376, 214, 48, 6, cable), r(376, 230, 48, 5, cable)]
    s.append(mototaxi(noche))
    s.append(p(texto("Matías Flores", 44, 104, 92, NEGRITA, esp=-2), tinta))
    s.append(p(texto("Software de todo tipo, de la bodega a la empresa", 48, 150, 27, MEDIA), tenue))
    s.append("</g></svg>")
    return "".join(s)

if __name__ == "__main__":
    IMG.mkdir(exist_ok=True)
    for n in ("dia", "noche"):
        f = IMG / f"cuadra-{n}.svg"
        f.write_text(escena(n == "noche"), encoding="utf-8", newline="\n")
        print(f.name, f.stat().st_size // 1024, "KB")
