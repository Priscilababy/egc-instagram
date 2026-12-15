# -*- coding: utf-8 -*-
"""Posteo 2026-12-16 · Caños embutidos: máximo 3 curvas entre cajas y caja de paso cada 15 m (ficha 07)."""
import sys
from placa import *

CANO = '#C3CAD3'
CANO_B = '#5B6573'


def cano(d):
    """Caño embutido: trazo grueso gris con borde."""
    return (f'<path d="{d}" fill="none" stroke="{CANO_B}" stroke-width="34" stroke-linejoin="round" stroke-linecap="butt"/>'
            f'<path d="{d}" fill="none" stroke="{CANO}" stroke-width="24" stroke-linejoin="round" stroke-linecap="butt"/>')


def cajita(x, y, t=None):
    s = (f'<rect x="{x}" y="{y}" width="100" height="100" rx="10" fill="#FFF" stroke="{NAVY}" stroke-width="6"/>'
         f'<circle cx="{x+50}" cy="{y+50}" r="12" fill="none" stroke="{NAVY}" stroke-width="4"/>')
    if t:
        s += texto(x + 50, y + 145, t, 32, NAVY, 'middle')
    return s


def numero(x, y, n):
    return (f'<circle cx="{x}" cy="{y}" r="30" fill="{AMARILLO}" stroke="{NAVY}" stroke-width="4"/>'
            + texto(x, y + 14, str(n), 40, NAVY, 'middle'))


s = encabezado('CAÑOS EMBUTIDOS', 'CURVAS Y CAJAS DE PASO')

# ── Bloque 1: máximo 3 curvas entre cajas ──
s += texto(60, 270, 'Entre dos cajas: máximo 3 curvas', 40)
# Caja A abajo a la izquierda, caja B abajo a la derecha
s += cano('M190,520 H330 Q380,520 380,470 V430 Q380,380 430,380 H780 Q830,380 830,430 V470')
s += cajita(90, 470, 'CAJA')
s += cajita(780, 470, 'CAJA')
s += numero(440, 560, 1) + numero(320, 345, 2) + numero(890, 345, 3)

# ── Bloque 2: caja de paso en tramo recto ──
s += f'<line x1="45" y1="680" x2="1035" y2="680" stroke="#DDE2E8" stroke-width="3"/>'
s += texto(60, 745, 'Tramo recto: caja de paso cada 15 m', 40)
s += cano('M190,850 H440 M540,850 H880')
s += cajita(90, 800, 'CAJA') + cajita(440, 800, 'CAJA DE PASO') + cajita(880, 800, 'CAJA')
# cotas
for x1, x2 in ((140, 490), (490, 930)):
    s += (f'<line x1="{x1}" y1="980" x2="{x2}" y2="980" stroke="{GRIS}" stroke-width="4"/>'
          f'<line x1="{x1}" y1="962" x2="{x1}" y2="998" stroke="{GRIS}" stroke-width="4"/>'
          f'<line x1="{x2}" y1="962" x2="{x2}" y2="998" stroke="{GRIS}" stroke-width="4"/>'
          f'<rect x="{(x1+x2)/2-105}" y="960" width="210" height="44" fill="#FFF"/>'
          + texto((x1 + x2) / 2, 994, 'máx. 15 m', 36, NAVY, 'middle'))

s += mensaje(['¿Más curvas o más metros?', 'Caja de paso accesible.'], y=1040)
s += firma()

salida = sys.argv[1] if len(sys.argv) > 1 else 'canos.png'
guardar(s, salida)
