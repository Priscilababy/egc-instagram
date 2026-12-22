# -*- coding: utf-8 -*-
"""Portada del blog: símbolos IRAM 2010 Sección IV para el plano de planta (ficha 43)."""
import sys
from placa import *

s = encabezado('SÍMBOLOS IRAM', 'PARA EL PLANO DE LA CASA')
T = f'fill="none" stroke="{NAVY}" stroke-width="6"'
filas = [
    (f'<circle cx="175" cy="Y" r="28" fill="{NAVY}"/>', 'Boca de techo', 'círculo lleno'),
    (f'<circle cx="175" cy="Y" r="28" {T}/>', 'Boca de fuerza motriz', 'círculo vacío'),
    ('TP', 'Tablero principal', 'dos diagonales'),
    ('TS', 'Tablero seccional', 'una diagonal'),
    ('M', 'Caja de medidor', 'letra M en un recuadro'),
]
y = 300
for dib, nombre, det in filas:
    if dib in ('TP', 'TS'):
        g = f'<rect x="100" y="{y-25}" width="150" height="50" {T}/><line x1="100" y1="{y+25}" x2="250" y2="{y-25}" {T}/>'
        if dib == 'TP':
            g += f'<line x1="100" y1="{y-25}" x2="250" y2="{y+25}" {T}/>'
    elif dib == 'M':
        g = f'<rect x="140" y="{y-35}" width="70" height="70" {T}/>' + texto(175, y + 17, 'M', 48, NAVY, 'middle')
    else:
        g = dib.replace('"Y"', f'"{y}"')
    s += g + texto(320, y - 2, nombre, 44) + texto(320, y + 42, det, 36, GRIS, negrita=False)
    y += 128
s += mensaje(['Todo plano lleva una referencia', 'con cada símbolo usado.'], y=930)
s += firma('IRAM 2010 Sección IV')
guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'portada.png')
