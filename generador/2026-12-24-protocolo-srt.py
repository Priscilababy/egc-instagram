# -*- coding: utf-8 -*-
"""Protocolo SRT 900/15: qué hace el electricista (ficha 29; Res. SRT 900/2015, arts. 1 a 4)."""
import sys
from placa import *

s = encabezado('PROTOCOLO SRT 900/15', 'QUÉ HACE EL ELECTRICISTA')


def num(x, y, n):
    return (f'<circle cx="{x}" cy="{y}" r="27" fill="{AMARILLO}" stroke="{NAVY}" stroke-width="4"/>'
            + texto(x, y + 13, n, 36, ancla='middle'))


# Tablero con diferencial y barra PE
s += f'<rect x="60" y="235" width="380" height="185" rx="16" fill="#F6F8FA" stroke="{NAVY}" stroke-width="5"/>'
s += texto(415, 280, 'TABLERO', 34, ancla='end')
s += f'<rect x="85" y="300" width="130" height="95" rx="10" fill="#FFF" stroke="{NAVY}" stroke-width="4"/>'
s += texto(150, 363, 'ID', 44, ancla='middle')

# PE: barra -> troncal con derivaciones (nunca en serie) y barra -> jabalina
s += cable_pe([(415, 347), (870, 347), (870, 420)])
s += cable_pe([(610, 347), (610, 420)])
s += f'<circle cx="610" cy="347" r="13" fill="{VERDE}"/>'
s += cable_pe([(345, 390), (345, 520)])
s += f'<rect x="275" y="300" width="140" height="95" rx="10" fill="#FFF" stroke="{VERDE}" stroke-width="4"/>'
s += texto(345, 363, 'PE', 44, VERDE, 'middle')

# Toma y máquina
for cx, w, t in ((610, 180, 'TOMA'), (870, 230, 'MÁQUINA')):
    s += f'<rect x="{cx-w/2}" y="430" width="{w}" height="100" rx="14" fill="#FFF" stroke="{NAVY}" stroke-width="5"/>'
    s += borne(cx, 430, VERDE) + texto(cx, 500, t, 36, ancla='middle')

# Terreno y jabalina
s += f'<line x1="200" y1="520" x2="440" y2="520" stroke="{CAST}" stroke-width="6"/>'
for x in range(215, 440, 32):
    s += f'<line x1="{x}" y1="523" x2="{x-14}" y2="540" stroke="{CAST}" stroke-width="4"/>'
s += f'<line x1="345" y1="508" x2="345" y2="600" stroke="#5B6573" stroke-width="16" stroke-linecap="round"/>'
s += texto(170, 588, 'JABALINA', 32, ancla='middle')

s += num(400, 580, '1') + num(740, 347, '2') + num(95, 290, '3')

pasos = [('Tierra:', 'medir la resistencia en ohm'),
         ('Masas:', 'continuidad de cada una al PE'),
         ('Diferencial:', 'corriente y tiempo de disparo'),
         ('Protocolo:', 'cargar datos y observaciones')]
for i, (a, b) in enumerate(pasos):
    y = 685 + 78 * i
    s += num(90, y - 12, str(i + 1)) + texto(140, y, a, 38) + texto(375, y, b, 37, negrita=False)

s += mensaje(['Las mediciones valen 12 meses.', '¿Algo no cumple?', 'Plan de acción para adecuarlo.'], x=60, y=975)
s += firma('Res. SRT 900/2015')

guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'prueba.png')
