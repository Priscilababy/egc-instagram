# -*- coding: utf-8 -*-
"""Posteo 2026-12-10 · MAL / BIEN: diferencial sin protección contra sobrecarga vs. diferencial protegido.
Regla (ficha 05, AEA 90364-7-770 ed. 2017, 770.15.2.2.5): In del diferencial >= IT en serie aguas arriba,
o >= suma de las IT que tiene aguas abajo."""
import sys
from placa import *

def caja_disp(x, y, w, t, borde=NAVY):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="96" rx="12" fill="#FFF" stroke="{borde}" stroke-width="5"/>'
            + texto(x + w / 2, y + 62, t, 40, ancla='middle'))

def linea(pts):
    p = ' '.join(f'{a},{b}' for a, b in pts)
    return f'<polyline points="{p}" fill="none" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/>'

def panel(Y, etiqueta, color, id_a, mal):
    fondo = '#FFF5F5' if mal else '#F3FBF5'
    s = f'<rect x="50" y="{Y}" width="980" height="385" rx="24" fill="{fondo}" stroke="{color}" stroke-width="5"/>'
    s += chip(80, Y + 20, etiqueta, color)
    r1 = Y + 105
    r2 = Y + 265
    # cabecera -> ID
    s += caja_disp(80, r1, 230, 'IT 40 A')
    s += texto(195, r1 + 135, 'cabecera', 32, GRIS, 'middle')
    s += linea([(310, r1 + 48), (370, r1 + 48)])
    s += caja_disp(370, r1, 260, f'ID {id_a} A', color)
    # ID -> dos IT
    s += linea([(500, r1 + 96), (500, r1 + 128), (440, r1 + 128), (440, r2)])
    s += linea([(500, r1 + 128), (590, r1 + 128), (590, r2)])
    s += caja_disp(345, r2, 190, 'IT 16 A')
    s += caja_disp(555, r2, 190, 'IT 20 A')
    # cuenta
    s += texto(890, r1 + 40, '16 + 20', 44, ancla='middle')
    s += texto(890, r1 + 105, '= 36 A', 44, ancla='middle')
    if mal:
        s += texto(890, r1 + 190, '36 &gt; 25', 52, ROJO, 'middle')
        s += texto(890, r1 + 240, 'nada lo corta', 34, ROJO, 'middle')
    else:
        s += texto(890, r1 + 190, '36 ≤ 40', 52, VERDE_OK, 'middle')
        s += texto(890, r1 + 240, 'queda cubierto', 34, VERDE_OK, 'middle')
    return s

s = encabezado('¿QUIÉN PROTEGE', 'AL DIFERENCIAL?')
s += panel(218, 'MAL · ID DE 25 A', ROJO, 25, True)
s += panel(618, 'BIEN · ID DE 40 A', VERDE_OK, 40, False)
s += mensaje(['ID ≥ la IT de arriba, o ≥ la suma', 'de las IT que tiene abajo'], y=1022)
s += firma()

guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'prueba.png')
