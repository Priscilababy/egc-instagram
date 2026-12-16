# -*- coding: utf-8 -*-
"""Posteo 2026-12-17 · Tomacorriente en exterior: grado IP y ubicación (formato CÓMO SE CONECTA).
Fuente: conocimiento/07 (intemperie: IP44 sin chorros, IP55 con chorros; caja sintética o galvanizada),
conocimiento/08 (toma 2P+T IRAM 2071, PE en todas las tomas) y conocimiento/82 (cómo se leen las cifras IP)."""
import sys
from placa import *

s = encabezado('TOMA EN EXTERIOR', 'QUÉ GRADO IP LLEVA')
s += tablero('ID 30 mA', 'IT TUG')

# Cables: fase, neutro y PE directo a la toma (sin cruces)
s += cable([(440, 363), (440, 410), (150, 410), (150, 530)], CAST)
s += cable([(700, 363), (700, 450), (300, 450), (300, 530)], CEL)
s += cable_pe([(920, 363), (920, 490), (450, 490), (450, 530)])

# Caja exterior con la toma
s += f'<rect x="60" y="530" width="480" height="320" rx="20" fill="#FFF" stroke="{NAVY}" stroke-width="5"/>'
s += borne(150, 530, CAST) + borne(300, 530, CEL) + borne(450, 530, VERDE)
s += (texto(150, 590, 'L', 34, CAST, 'middle') + texto(300, 590, 'N', 34, CEL_TXT, 'middle')
      + texto(450, 590, 'PE', 34, VERDE, 'middle'))
# frente de la toma 2P+T (esquemático)
s += (f'<rect x="170" y="612" width="260" height="170" rx="22" fill="#F6F8FA" stroke="{NAVY}" stroke-width="5"/>'
      f'<rect x="216" y="662" width="14" height="44" rx="4" fill="{NAVY}" transform="rotate(30 223 684)"/>'
      f'<rect x="370" y="662" width="14" height="44" rx="4" fill="{NAVY}" transform="rotate(-30 377 684)"/>'
      f'<rect x="293" y="712" width="14" height="44" rx="4" fill="{NAVY}"/>')
s += texto(300, 830, 'CAJA + TOMA + TAPA', 32, NAVY, 'middle')

# Panel: cómo se lee el IP
s += f'<rect x="580" y="530" width="450" height="320" rx="20" fill="#F6F8FA" stroke="{NAVY}" stroke-width="4"/>'
s += texto(805, 585, 'CÓMO SE LEE', 36, NAVY, 'middle')
s += texto(805, 700, 'IP44', 100, NAVY, 'middle')
s += texto(610, 765, '1ª cifra → sólidos', 34, NAVY)
s += texto(610, 820, '2ª cifra → agua', 34, NAVY)

# Tabla: qué IP pide la norma
s += f'<rect x="60" y="880" width="970" height="150" rx="18" fill="#FFF" stroke="{NAVY}" stroke-width="4"/>'
s += f'<line x1="80" y1="955" x2="1010" y2="955" stroke="#DDE2E8" stroke-width="3"/>'
s += texto(90, 935, 'A la intemperie, sin chorros', 38, NAVY, negrita=False)
s += texto(1000, 935, 'IP44 mín.', 40, VERDE_OK, 'end')
s += texto(90, 1007, 'Con chorros de agua', 38, NAVY, negrita=False)
s += texto(1000, 1007, 'IP55 mín.', 40, VERDE_OK, 'end')

s += mensaje(['Caja sintética o galvanizada', 'y diferencial de 30 mA.'], y=1052)
s += firma()

salida = sys.argv[1] if len(sys.argv) > 1 else '2026-12-17-toma-exterior.png'
guardar(s, salida)
