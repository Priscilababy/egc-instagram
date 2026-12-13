# -*- coding: utf-8 -*-
"""Posteo 2026-12-14 · Masa y masa extraña: cuál es cuál y cómo se conecta cada una.
Formato CÓMO SE CONECTA. Fuentes: conocimiento/01 (770.3.1), 06 (PE, derivaciones) y 37 (701.413.1.6)."""
import sys
from placa import *

s = encabezado('MASA Y MASA EXTRAÑA', 'CÓMO SE CONECTA CADA UNA')
s += tablero(it_txt='IT')

# --- 1 · MASA: termotanque eléctrico (carcasa metálica) ---
# Fase y neutro a la bornera; PE directo al borne de tierra de la carcasa.
s += cable([(440, 363), (440, 470)], CAST)
s += cable([(700, 363), (700, 470)], CEL)
s += cable_pe([(870, 363), (870, 470)])
s += caja(380, 470, 560, 230, 'TERMOTANQUE ELÉCTRICO', 34)
s += borne(440, 470, CAST) + borne(700, 470, CEL) + borne(870, 470, VERDE)
s += (texto(440, 590, 'L', 40, CAST, 'middle') + texto(700, 590, 'N', 40, CEL_TXT, 'middle')
      + texto(870, 590, 'PE', 40, VERDE, 'middle'))
s += texto(660, 670, 'carcasa metálica', 36, NAVY, 'middle', negrita=False)

s += chip(60, 470, 'MASA', NAVY, 44)
s += texto(60, 580, 'Es del equipo', 34)
s += texto(60, 622, 'eléctrico.', 34)
s += texto(60, 672, 'Va al PE.', 34, VERDE_OK)

# --- 2 · MASA EXTRAÑA: caño metálico de agua ---
# Conexión equipotencial (verde-amarillo) del PE a la abrazadera del caño, por separado.
s += cable_pe([(990, 363), (990, 795)])
s += f'<rect x="60" y="805" width="960" height="60" rx="10" fill="#B8C0CA" stroke="#5B6573" stroke-width="4"/>'
s += f'<rect x="962" y="795" width="56" height="80" rx="8" fill="#5B6573"/>'
s += texto(500, 847, 'CAÑO METÁLICO DE AGUA DEL BAÑO', 32, NAVY, 'middle')

s += chip(60, 715, 'MASA EXTRAÑA', NAVY, 44)
s += texto(500, 912, 'No es de la instalación eléctrica,', 34, NAVY, 'middle')
s += texto(500, 952, 'pero puede traer un potencial.', 34, NAVY, 'middle')

s += mensaje(['Masa: derivación del PE.', 'Extraña: unión equipotencial', 'al PE (2,5 mm² mínimo).'], y=985)
s += firma()

salida = sys.argv[1] if len(sys.argv) > 1 else 'masa.png'
guardar(s, salida)
