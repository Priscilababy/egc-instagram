# -*- coding: utf-8 -*-
"""Posteo 2026-12-08 · AIRE · CONEXIÓN: refrigerantes R-410A, R-32 y R-290 (ficha 19)."""
import sys
from placa import *

NARANJA = '#D9822B'

gases = [
    ('R-410A', 'A1', VERDE_OK, ['NO', 'INFLAMABLE'], 'HFC (mezcla)', '≈ 2.088'),
    ('R-32', 'A2L', NARANJA, ['LIGERAMENTE', 'INFLAMABLE'], 'HFC', '675'),
    ('R-290', 'A3', ROJO, ['MUY', 'INFLAMABLE'], 'HC (propano)', '3'),
]

s = encabezado('REFRIGERANTES', 'R-410A · R-32 · R-290')
X0, WC, GAP, Y0, HC = 50, 316, 16, 230, 400
for i, (nom, clase, col, infl, tipo, pcg) in enumerate(gases):
    x = X0 + i * (WC + GAP)
    cx = x + WC / 2
    s += caja(x, Y0, WC, HC, nom, 44)
    s += texto(cx, Y0 + 160, clase, 72, col, 'middle')
    s += texto(cx, Y0 + 210, infl[0], 32, col, 'middle')
    s += texto(cx, Y0 + 248, infl[1], 32, col, 'middle')
    s += f'<line x1="{x+30}" y1="{Y0+275}" x2="{x+WC-30}" y2="{Y0+275}" stroke="#DDE2E8" stroke-width="3"/>'
    s += texto(cx, Y0 + 320, tipo, 32, NAVY, 'middle', negrita=False)
    s += texto(cx, Y0 + 370, f'PCG {pcg}', 34, NAVY, 'middle')

s += texto(60, 680, 'Letra: toxicidad (A = baja). Número: inflamabilidad.', 32, GRIS, negrita=False)

items = ['Identificá el gas por la placa del equipo.',
         'No mezclar gases ni aceites.',
         'Manifold y mangueras para cada gas.',
         'R-32 y R-290: sin llamas cerca, ventilación,',
         'herramientas aptas y equipo a tierra.',
         'Nunca ventear: se recupera.']
y = 745
for j, t in enumerate(items):
    sangria = j == 4
    if not sangria:
        s += f'<rect x="62" y="{y-24}" width="16" height="16" fill="{AMARILLO}"/>'
    s += texto(98, y, t, 34, NAVY, negrita=False)
    y += 50

s += mensaje(['No son intercambiables: cada', 'equipo con el gas de su placa.'], y=1050, tam=38)
s += firma('Manual del fabricante')

salida = sys.argv[1] if len(sys.argv) > 1 else 'refrigerantes.png'
guardar(s, salida)
