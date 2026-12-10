# -*- coding: utf-8 -*-
"""Portada del blog: iluminación en baños y duchas por zona (ficha 37, AEA 90364-7-701, 701.55 y 701.512.2)."""
import sys
from placa import *

s = encabezado('LUZ EN EL BAÑO', 'QUÉ VA EN CADA ZONA')
filas = [('ZONA 0', 'Solo apta zona 0 · MBTS · IPX7', '#1F6FB2'),
         ('ZONA 1', 'MBTS 12 V CA / 24 V CC · IPX5', '#3E8FD0'),
         ('ZONA 2', 'Clase II · IPX4 · conexión fija', '#7DB7E3'),
         ('ZONA 3', 'Cualquier luminaria · IPX1', '#C3DDF1')]
for i, (z, t, c) in enumerate(filas):
    y = 225 + 150 * i
    s += f'<rect x="60" y="{y}" width="960" height="128" rx="16" fill="#F6F8FA" stroke="{NAVY}" stroke-width="4"/>'
    s += f'<rect x="60" y="{y}" width="230" height="128" rx="16" fill="{c}" stroke="{NAVY}" stroke-width="4"/>'
    s += texto(175, y + 78, z, 42, NAVY if i >= 2 else '#FFF', 'middle')
    s += texto(315, y + 78, t, 38, NAVY)
s += mensaje(['Llaves de 220 V solo en zona 3.', 'Todos los circuitos del baño', 'con diferencial de 30 mA.'], y=850)
s += firma('AEA 90364-7-701')
guardar(s, sys.argv[1])
