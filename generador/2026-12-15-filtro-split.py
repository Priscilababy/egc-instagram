# -*- coding: utf-8 -*-
"""AIRE · MAL/BIEN: filtro sucio vs. filtro limpio en la unidad interior de un split.
Fuentes: ficha 20 (rutina, frecuencia según uso y manual) y US DOE Energy Saver
(filtro tapado: menos caudal de aire, menos eficiencia, suciedad que llega a la serpentina)."""
import sys
from placa import *

MUGRE = '#8B7355'


def flecha(x1, y1, x2, y2, color, grosor):
    """Flecha recta de (x1,y1) a (x2,y2) con punta triangular."""
    import math
    ang = math.atan2(y2 - y1, x2 - x1)
    L = grosor * 2.6
    bx, by = x2 - L * math.cos(ang), y2 - L * math.sin(ang)
    px, py = -math.sin(ang) * L * 0.7, math.cos(ang) * L * 0.7
    return (f'<line x1="{x1}" y1="{y1}" x2="{bx:.0f}" y2="{by:.0f}" stroke="{color}" stroke-width="{grosor}" stroke-linecap="round"/>'
            f'<polygon points="{x2},{y2} {bx+px:.0f},{by+py:.0f} {bx-px:.0f},{by-py:.0f}" fill="{color}"/>')


def unidad(Y, sucio):
    """Unidad interior vista de frente. El aire entra por arriba (filtro) y sale por la persiana de abajo."""
    x, w = 90, 400
    s = ''
    # cuerpo
    s += f'<rect x="{x}" y="{Y+170}" width="{w}" height="140" rx="26" fill="#FFF" stroke="{NAVY}" stroke-width="6"/>'
    # filtro (franja superior con malla)
    fondo = '#D9CBB5' if sucio else '#EAF6FD'
    s += f'<rect x="{x+20}" y="{Y+180}" width="{w-40}" height="44" rx="8" fill="{fondo}" stroke="{NAVY}" stroke-width="4"/>'
    for i in range(1, 12):
        xx = x + 20 + i * (w - 40) / 12
        s += f'<line x1="{xx:.0f}" y1="{Y+180}" x2="{xx:.0f}" y2="{Y+224}" stroke="{NAVY}" stroke-width="2"/>'
    s += f'<line x1="{x+20}" y1="{Y+202}" x2="{x+w-20}" y2="{Y+202}" stroke="{NAVY}" stroke-width="2"/>'
    if sucio:
        import random
        r = random.Random(7)
        for _ in range(40):
            cx, cy = r.uniform(x + 28, x + w - 28), r.uniform(Y + 186, Y + 218)
            s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r.uniform(4,8):.0f}" fill="{MUGRE}"/>'
    # persiana de salida
    s += f'<rect x="{x+60}" y="{Y+268}" width="{w-120}" height="22" rx="8" fill="{NAVY}"/>'
    s += texto(x + w / 2, Y + 256, 'FILTRO ↑', 32, NAVY, 'middle')
    # flujo de aire
    if sucio:
        for xx in (180, 290, 400):
            s += flecha(xx, Y + 105, xx, Y + 160, GRIS, 8)
        s += flecha(290, Y + 300, 290, Y + 340, GRIS, 8)
    else:
        for xx in (180, 290, 400):
            s += flecha(xx, Y + 90, xx, Y + 162, CEL_TXT, 16)
        for xx in (200, 290, 380):
            s += flecha(xx, Y + 298, xx + (xx - 290) * 0.3, Y + 362, CEL_TXT, 16)
    return s


def panel(Y, etiqueta, color, sucio, lineas):
    fondo = '#FFF5F5' if sucio else '#F3FBF5'
    s = f'<rect x="45" y="{Y}" width="990" height="400" rx="24" fill="{fondo}" stroke="{color}" stroke-width="5"/>'
    s += chip(75, Y + 20, etiqueta, color)
    s += unidad(Y, sucio)
    for i, l in enumerate(lineas):
        s += texto(560, Y + 125 + 56 * i, l, 40, color if i == 0 else NAVY)
    return s


s = encabezado('FILTRO SUCIO', 'VS. FILTRO LIMPIO')
s += panel(215, 'MAL · FILTRO SUCIO', ROJO, True,
           ['Pasa menos aire', 'Enfría menos', 'Gasta más energía', 'Se ensucia la', 'serpentina'])
s += panel(635, 'BIEN · FILTRO LIMPIO', VERDE_OK, False,
           ['El aire circula', 'Rinde mejor', 'Consume menos', 'Protege la', 'serpentina'])
s += mensaje(['Limpiá el filtro según el uso', 'y lo que diga el manual.'], x=45, y=1055)
s += firma('Manual del fabricante')

salida = sys.argv[1] if len(sys.argv) > 1 else 'prueba.png'
guardar(s, salida)
