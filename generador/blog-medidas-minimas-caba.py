# -*- coding: utf-8 -*-
"""Portada del blog: medidas mínimas de una vivienda en CABA (ficha 45)."""
import sys
from placa import *

s = encabezado('MEDIDAS MÍNIMAS', 'DE UNA VIVIENDA EN CABA')
P = 16

def muro(x1, y1, x2, y2):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{NAVY}" stroke-width="{P}" stroke-linecap="square"/>'

X0, X1, Y0, Y1 = 80, 1000, 260, 860
YA, YB = 560, 690      # pasillo entre YA y YB
XM = 600               # divide dormitorio / baño
s += muro(X0, Y0, X1, Y0) + muro(X0, Y1, X1, Y1) + muro(X0, Y0, X0, Y1) + muro(X1, Y0, X1, Y1)
s += muro(XM, Y0, XM, YA) + muro(X0, YA, X1, YA) + muro(X0, YB, X1, YB)

def puerta(x, y):
    """Vano de 100 px en muro horizontal, hoja hacia arriba."""
    return (f'<rect x="{x}" y="{y-P/2-1}" width="100" height="{P+2}" fill="#FFF"/>'
            f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y-100}" stroke="{NAVY}" stroke-width="5"/>'
            f'<path d="M{x},{y-100} A100,100 0 0 1 {x+100},{y}" fill="none" stroke="{GRIS}" stroke-width="3" stroke-dasharray="10 8"/>')

s += puerta(450, YA) + puerta(860, YA)
s += texto(340, 330, 'DORMITORIO', 40, NAVY, 'middle')
s += texto(110, 395, '9 m²', 48, VERDE_OK)
s += texto(110, 450, 'lado 2,80 m', 36)
s += texto(110, 500, 'altura 2,60 m', 36)
s += texto(800, 330, 'BAÑO TIPO II', 40, NAVY, 'middle')
s += texto(630, 395, '2,50 m²', 48, VERDE_OK)
s += texto(630, 450, 'lado 1,50 m', 36)
s += texto(540, 638, 'PASILLO · ancho 1,00 m', 40, NAVY, 'middle')
s += texto(540, 755, 'COCINA', 40, NAVY, 'middle')
s += texto(540, 815, '3 m² · lado 1,50 m', 40, VERDE_OK, 'middle')
s += texto(540, 925, 'Puertas: 0,80 m de paso libre', 44, NAVY, 'middle')
s += texto(540, 972, 'Esquema sin escala', 32, GRIS, 'middle')
m = ['Antes de ubicar llaves y tomas,', 'controlá las medidas del plano']
w = int(max(ancho_texto(l, 40) for l in m) + 62)
s += mensaje(m, x=int((ANCHO-w)/2), y=1015)
s += firma('CÓDIGO DE EDIFICACIÓN CABA')
guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'prueba.png')
