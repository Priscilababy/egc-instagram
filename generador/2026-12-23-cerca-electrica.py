# -*- coding: utf-8 -*-
"""Posteo 2026-12-23 · Cerca eléctrica: qué exige la reglamentación (fichas 10 y 30)."""
import sys
from placa import *

s = encabezado('CERCA ELÉCTRICA', 'CIRCUITO Y ALTURA')
s += tablero(it_txt='IT 2 P')

# Circuito propio hasta la boca del energizador
s += cable([(440, 363), (440, 430), (640, 430), (640, 480)], CAST)
s += cable([(700, 363), (700, 430), (780, 430), (780, 480)], CEL)
s += cable_pe([(920, 363), (920, 480)])
s += f'<rect x="570" y="480" width="450" height="110" rx="14" fill="#F6F8FA" stroke="{NAVY}" stroke-width="5"/>'
s += borne(640, 480, CAST) + borne(780, 480, CEL) + borne(920, 480, VERDE)
s += texto(795, 556, 'BOCA PROPIA (ACU)', 34, NAVY, 'middle')

# Cordón del equipo y energizador
s += cable([(795, 590), (795, 640)], '#3C4650')
s += f'<rect x="570" y="640" width="450" height="120" rx="14" fill="#FFF" stroke="{NAVY}" stroke-width="5"/>'
s += texto(795, 692, 'ENERGIZADOR', 40, NAVY, 'middle') + texto(795, 738, 'IEC 60335-2-76', 34, GRIS, 'middle')

s += mensaje(['Circuito exclusivo,', 'diferencial de 30 mA,', 'cerca a 2,5 m o más.'], y=500)

# Muro, cerca y piso
PISO = 1175
s += f'<rect x="330" y="985" width="450" height="{PISO-985}" fill="#D9DEE4" stroke="{NAVY}" stroke-width="4"/>'
for x in (350, 555, 760):
    s += f'<line x1="{x}" y1="985" x2="{x}" y2="835" stroke="#5B6573" stroke-width="10"/>'
for y in (850, 890, 930):
    s += f'<line x1="335" y1="{y}" x2="775" y2="{y}" stroke="{RET2}" stroke-width="5"/>'
    for x in (350, 555, 760):
        s += f'<circle cx="{x}" cy="{y}" r="9" fill="{AMARILLO}" stroke="{NAVY}" stroke-width="3"/>'
s += f'<line x1="50" y1="{PISO}" x2="1030" y2="{PISO}" stroke="{NAVY}" stroke-width="6"/>'
# Salida a la cerca (violeta) y a la jabalina del energizador
s += f'<polyline points="660,760 660,930" fill="none" stroke="{RET2}" stroke-width="8"/>'
for y in (850, 890, 930):
    s += f'<circle cx="660" cy="{y}" r="8" fill="{RET2}"/>'
s += f'<polyline points="920,760 920,{PISO}" fill="none" stroke="#5B6573" stroke-width="8"/>'
s += f'<line x1="920" y1="{PISO}" x2="920" y2="1222" stroke="#B4692E" stroke-width="14"/>'
# Rótulo de la jabalina, con fondo blanco sobre el cable
s += '<rect x="815" y="880" width="210" height="100" fill="#FFF"/>'
s += texto(920, 922, 'JABALINA', 32, '#5B6573', 'middle') + texto(920, 964, 'DEL EQUIPO', 32, '#5B6573', 'middle')
# Cartel
s += f'<rect x="385" y="1020" width="340" height="115" rx="8" fill="{AMARILLO}" stroke="{NAVY}" stroke-width="5"/>'
s += texto(555, 1066, 'CARTEL: CERCA', 34, NAVY, 'middle') + texto(555, 1112, 'ELÉCTRICA', 34, NAVY, 'middle')
# Cota
s += (f'<line x1="285" y1="930" x2="285" y2="{PISO-4}" stroke="{NAVY}" stroke-width="5"/>'
      f'<line x1="265" y1="930" x2="325" y2="930" stroke="{NAVY}" stroke-width="4"/>'
      f'<path d="M285,930 l-11,24 h22 z M285,{PISO-4} l-11,-24 h22 z" fill="{NAVY}"/>')
s += texto(258, 1045, '2,5 m', 52, NAVY, 'end') + texto(258, 1095, 'o más', 44, NAVY, 'end')
s += texto(640, 812, 'A LA CERCA', 32, RET2, 'end')
s += firma('AEA 90364-7-770')
guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'cerca.png')
