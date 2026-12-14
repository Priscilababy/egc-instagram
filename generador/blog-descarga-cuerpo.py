# -*- coding: utf-8 -*-
"""Portada blog: qué le pasa al cuerpo con una descarga eléctrica (fichas 40 y 05)."""
import sys
from placa import *

s = encabezado('DESCARGA EN EL CUERPO', 'Y EL DIFERENCIAL')
s += texto(ANCHO // 2, 262, 'Corriente alterna por el cuerpo', 40, NAVY, 'middle')

filas = [
    ('0,5 mA', 'Se siente', NAVY, '#FFFFFF'),
    ('10 mA', 'Puede no soltar', '#9A6B00', '#FFF1C9'),
    ('30 mA', 'Actúa el diferencial', VERDE_OK, '#E3F4E8'),
]
y = 310
for val, desc, col, fondo in filas:
    s += f'<rect x="60" y="{y}" width="960" height="120" rx="18" fill="{fondo}" stroke="{col}" stroke-width="4"/>'
    s += texto(100, y + 78, val, 52, col)
    s += texto(370, y + 76, desc, 44, col)
    y += 145
# fibrilación: corriente y tiempo
s += f'<rect x="60" y="{y}" width="960" height="170" rx="18" fill="#FDE2E2" stroke="{ROJO}" stroke-width="4"/>'
s += texto(100, y + 72, 'Fibrilación', 52, ROJO)
s += texto(100, y + 130, 'Depende de la corriente y del tiempo', 38, ROJO, 'start', False)

lin = ['La tierra sola no alcanza:', 'el diferencial es el que corta.']
w = int(max(ancho_texto(l, 40) for l in lin) + 62)
s += mensaje(lin, x=(ANCHO - w) // 2, y=985, ancho=w)
s += firma('AEA 90364')
guardar(s, sys.argv[1])
