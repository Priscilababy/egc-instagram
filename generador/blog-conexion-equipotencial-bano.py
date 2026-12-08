# -*- coding: utf-8 -*-
"""Portada del blog: conexión equipotencial en el baño (ficha 37, AEA 90364-7-701, 701.413.1.6)."""
import sys
from placa import *

s = encabezado('CONEXIÓN EQUIPOTENCIAL', 'EN EL BAÑO')
items = ['CAÑO METÁLICO DE AGUA', 'DESAGÜE METÁLICO', 'MARCO METÁLICO', 'MASA DEL APARATO']
for i, t in enumerate(items):
    y = 250 + 110 * i
    s += f'<rect x="60" y="{y}" width="500" height="86" rx="14" fill="#F6F8FA" stroke="{NAVY}" stroke-width="4"/>'
    s += texto(310, y + 56, t, 34, NAVY, 'middle')
    s += cable_pe([(560, y + 43), (820, y + 43)])
# Barra equipotencial
s += f'<rect x="820" y="250" width="70" height="416" rx="10" fill="#C9A227" stroke="{NAVY}" stroke-width="4"/>'
s += f'<text x="866" y="458" font-size="34" font-weight="bold" fill="{NAVY}" text-anchor="middle" transform="rotate(-90 866 458)">EQUIPOTENCIAL</text>'
s += cable_pe([(855, 666), (855, 750)])
s += f'<rect x="560" y="750" width="460" height="90" rx="14" fill="#FFF" stroke="{VERDE}" stroke-width="4"/>'
s += texto(790, 808, 'AL PE DEL TABLERO', 36, VERDE, 'middle')
s += mensaje(['Cobre aislado de 2,5 mm²', 'o fleje galvanizado', 'de 20 mm² y 1 mm.'], y=890)
s += firma('AEA 90364-7-701')
guardar(s, sys.argv[1])
