# -*- coding: utf-8 -*-
"""Portada del blog: resistencia de aislación (fichas 70 y 12). Ensayo fase contra PE, circuito sin tensión."""
import sys
from placa import *

s = encabezado('RESISTENCIA DE AISLACIÓN', '¿CÓMO SE MIDE?')

# Instrumento
s += caja(70, 250, 400, 290, 'MEGÓHMETRO', 38)
s += f'<rect x="110" y="345" width="320" height="100" rx="12" fill="#E9F3EA" stroke="{NAVY}" stroke-width="4"/>'
s += texto(270, 412, '≥ 1 MΩ', 54, VERDE_OK, 'middle')
s += texto(270, 503, '500 V CC', 42, NAVY, 'middle')

# Conductores del circuito: puntas libres a la izquierda
s += texto(790, 290, 'Circuito sin tensión', 38, NAVY, 'middle')
s += texto(790, 335, 'y sin aparatos', 38, NAVY, 'middle')
for y, t, c in ((400, 'FASE', CAST), (480, 'NEUTRO', CEL_TXT)):
    s += cable([(640, y), (830, y)], CAST if t == 'FASE' else CEL)
    s += texto(850, y + 13, t, 38, c)
s += cable_pe([(640, 560), (830, 560)])
s += texto(850, 573, 'PE', 38, VERDE)

# Puntas de prueba: a fase y a PE
s += cable([(470, 400), (640, 400)], RET, True) + borne(640, 400, RET)
s += cable([(470, 500), (560, 500), (560, 560), (640, 560)], RET2, True) + borne(640, 560, RET2)

s += f'<line x1="70" y1="620" x2="1010" y2="620" stroke="#DDE2E8" stroke-width="4"/>'
s += texto(70, 685, 'Tres mediciones por circuito:', 42)
for i, t in enumerate(('Fase contra neutro', 'Fase contra PE (la del dibujo)', 'Neutro contra PE')):
    y = 750 + 62 * i
    s += f'<circle cx="90" cy="{y-13}" r="11" fill="{AMARILLO}"/>' + texto(120, y, t, 40, NAVY, negrita=False)

s += mensaje(['Circuito de 220 V: ensayo a 500 V CC', 'y 1 MΩ como mínimo'], y=930, tam=42)
s += texto(70, 1175, 'Antes de medir, desconectá los DPS', 38)
s += firma('AEA 90364-6')
guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'prueba.png')
