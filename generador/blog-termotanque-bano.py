# -*- coding: utf-8 -*-
"""Portada blog: termotanque eléctrico en el baño (ficha 37, AEA 90364-7-701)."""
import sys
from placa import *

s = encabezado('TERMOTANQUE', 'EN EL BAÑO')
# Zonas en corte (vista lateral): bañera a la izquierda
x0 = 90
# zona 1 (sobre la bañera) y zona 2 (franja 60 cm)
s += f'<rect x="{x0}" y="300" width="300" height="560" fill="#FDE2E2" stroke="{ROJO}" stroke-width="3"/>'
s += f'<rect x="{x0+300}" y="300" width="180" height="560" fill="#FFF1C9" stroke="{AMARILLO}" stroke-width="3"/>'
s += f'<rect x="{x0+480}" y="300" width="420" height="560" fill="#E3F4E8" stroke="{VERDE_OK}" stroke-width="3"/>'
# bañera
s += f'<rect x="{x0+10}" y="770" width="280" height="90" rx="14" fill="#FFF" stroke="{NAVY}" stroke-width="5"/>'
s += texto(x0+150, 830, 'ZONA 0', 32, NAVY, 'middle')
s += texto(x0+150, 360, 'ZONA 1', 40, ROJO, 'middle')
s += texto(x0+150, 410, 'EVITAR', 40, ROJO, 'middle')
s += texto(x0+390, 360, 'ZONA 2', 36, '#9A6B00', 'middle')
s += texto(x0+390, 405, '60 cm', 32, '#9A6B00', 'middle')
s += texto(x0+690, 360, 'ZONA 3', 40, VERDE_OK, 'middle')
# termotanque en zona 2-3
for cx in (x0+390, x0+690):
    s += (f'<rect x="{cx-70}" y="470" width="140" height="230" rx="60" fill="#FFF" stroke="{NAVY}" stroke-width="5"/>') + texto(cx, 597, 'TERMO', 32, NAVY, 'middle')
s += texto(x0+390, 755, 'SÍ', 40, VERDE_OK, 'middle') + texto(x0+690, 755, 'SÍ', 40, VERDE_OK, 'middle')
s += texto(x0+150, 560, 'solo si el', 32, ROJO, 'middle', False)
s += texto(x0+150, 600, 'fabricante', 32, ROJO, 'middle', False)
s += texto(x0+150, 640, 'lo admite', 32, ROJO, 'middle', False)
lin = ['Conexión fija, sin ficha', 'ni toma. Diferencial 30 mA.']
w = int(max(ancho_texto(l, 40) for l in lin) + 62)
s += mensaje(lin, x=(ANCHO - w) // 2, y=910, ancho=w)
s += firma('AEA 90364-7-701')
guardar(s, sys.argv[1])
