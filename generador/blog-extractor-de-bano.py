# -*- coding: utf-8 -*-
"""Portada blog · Extractor de baño: dónde se conecta (fichas 08, 21, 37)."""
import sys
from placa import *

s = encabezado('EXTRACTOR DE BAÑO', 'DÓNDE SE CONECTA')
s += tablero(it_txt='IUG 16 A')

# Fase a la llave; neutro y PE directo al extractor; retorno (gris) de la llave al extractor
s += cable([(440, 363), (440, 410), (260, 410), (260, 463)], CAST)
s += cable([(700, 363), (700, 783)], CEL)
s += cable_pe([(920, 363), (920, 783)])
s += cable([(260, 706), (260, 740), (545, 740), (545, 783)], RET, punteado=True)

# Llave unipolar
s += caja(80, 480, 360, 226, 'LLAVE · ZONA 3', 34)
s += (f'<line x1="260" y1="552" x2="260" y2="590" stroke="{NAVY}" stroke-width="5"/>'
      f'<circle cx="260" cy="590" r="10" fill="{NAVY}"/>'
      f'<line x1="260" y1="590" x2="226" y2="650" stroke="{NAVY}" stroke-width="8" stroke-linecap="round"/>'
      f'<circle cx="260" cy="660" r="10" fill="#FFF" stroke="{NAVY}" stroke-width="5"/>'
      f'<line x1="260" y1="670" x2="260" y2="706" stroke="{NAVY}" stroke-width="5"/>')
s += borne(260, 480, CAST) + borne(260, 706, RET)

# Bornera del extractor
s += f'<rect x="480" y="800" width="540" height="110" rx="14" fill="#F6F8FA" stroke="{NAVY}" stroke-width="5"/>'
s += borne(545, 800, RET) + borne(700, 800, CEL) + borne(920, 800, VERDE)
s += (texto(545, 870, 'L', 36, RET, 'middle') + texto(700, 870, 'N', 36, CEL_TXT, 'middle')
      + texto(920, 870, 'PE', 36, VERDE, 'middle'))
s += texto(750, 960, 'EXTRACTOR · ZONA 2 o 3', 36, NAVY, 'middle')

# Ícono del extractor (rejilla con aspas)
cx, cy = 260, 860
s += f'<rect x="{cx-90}" y="{cy-90}" width="180" height="180" rx="18" fill="#FFF" stroke="{NAVY}" stroke-width="6"/>'
s += f'<circle cx="{cx}" cy="{cy}" r="68" fill="none" stroke="{GRIS}" stroke-width="5"/>'
for a in (0, 120, 240):
    s += f'<ellipse cx="{cx}" cy="{cy-34}" rx="16" ry="34" fill="{GRIS}" transform="rotate({a} {cx} {cy})"/>'
s += f'<circle cx="{cx}" cy="{cy}" r="14" fill="{NAVY}"/>'

s += mensaje(['Extractor de 220 V: zona 2 o 3.', 'Llave de 220 V: siempre en zona 3.'], y=1010)
s += firma('AEA 90364-7-701')

salida = sys.argv[1] if len(sys.argv) > 1 else 'extractor.png'
guardar(s, salida)
