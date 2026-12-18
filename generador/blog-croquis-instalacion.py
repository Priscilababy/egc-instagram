# -*- coding: utf-8 -*-
"""Portada del blog: cómo armar el croquis de una instalación eléctrica (fichas 39, 43, 44)."""
import sys
from placa import *

s = encabezado('CROQUIS DE LA', 'INSTALACIÓN ELÉCTRICA')

X0, X1, Y0, Y1 = 170, 790, 330, 750   # ambiente 4,50 x 3,00 m (proporción 1,5)
PARED = 18
# Paredes (trazo grueso)
s += f'<rect x="{X0}" y="{Y0}" width="{X1-X0}" height="{Y1-Y0}" fill="none" stroke="{NAVY}" stroke-width="{PARED}"/>'
# Ventana en la pared de arriba
s += f'<rect x="330" y="{Y0-PARED/2-2}" width="200" height="{PARED+4}" fill="#FFF"/>'
s += f'<line x1="330" y1="{Y0-5}" x2="530" y2="{Y0-5}" stroke="{NAVY}" stroke-width="3"/>'
s += f'<line x1="330" y1="{Y0+5}" x2="530" y2="{Y0+5}" stroke="{NAVY}" stroke-width="3"/>'
s += texto(430, Y0+55, 'ventana', 32, GRIS, 'middle')
# Puerta en la pared de abajo (hoja + barrido)
s += f'<rect x="590" y="{Y1-PARED/2-2}" width="130" height="{PARED+4}" fill="#FFF"/>'
s += f'<line x1="590" y1="{Y1}" x2="590" y2="{Y1-130}" stroke="{NAVY}" stroke-width="5"/>'
s += f'<path d="M590,{Y1-130} A130,130 0 0 1 720,{Y1}" fill="none" stroke="{GRIS}" stroke-width="3" stroke-dasharray="10 8"/>'
s += texto(480, Y1-40, 'puerta', 32, GRIS, 'middle')
s += texto((X0+X1)/2, 560, 'DORMITORIO', 40, NAVY, 'middle')

# Cotas (trazo fino): horizontal arriba
yc = 265
s += f'<line x1="{X0}" y1="{Y0-20}" x2="{X0}" y2="{yc-12}" stroke="{GRIS}" stroke-width="2"/>'
s += f'<line x1="{X1}" y1="{Y0-20}" x2="{X1}" y2="{yc-12}" stroke="{GRIS}" stroke-width="2"/>'
s += f'<line x1="{X0+24}" y1="{yc}" x2="{X1-24}" y2="{yc}" stroke="{GRIS}" stroke-width="2"/>'
s += f'<path d="M{X0},{yc} l24,-6 v12 z M{X1},{yc} l-24,-6 v12 z" fill="{GRIS}"/>'
s += texto((X0+X1)/2, yc-12, '4,50', 36, NAVY, 'middle')
# vertical izquierda
xc = 105
s += f'<line x1="{X0-20}" y1="{Y0}" x2="{xc-12}" y2="{Y0}" stroke="{GRIS}" stroke-width="2"/>'
s += f'<line x1="{X0-20}" y1="{Y1}" x2="{xc-12}" y2="{Y1}" stroke="{GRIS}" stroke-width="2"/>'
s += f'<line x1="{xc}" y1="{Y0+24}" x2="{xc}" y2="{Y1-24}" stroke="{GRIS}" stroke-width="2"/>'
s += f'<path d="M{xc},{Y0} l-6,24 h12 z M{xc},{Y1} l-6,-24 h12 z" fill="{GRIS}"/>'
yv = (Y0+Y1)/2
s += f'<text x="{xc-12}" y="{yv}" font-size="36" font-weight="bold" fill="{NAVY}" text-anchor="middle" transform="rotate(-90 {xc-12} {yv})">3,00</text>'

# Rótulo abajo a la derecha
RX, RY, RW, RH = 540, 830, 480, 290
s += f'<rect x="{RX}" y="{RY}" width="{RW}" height="{RH}" fill="#FFF" stroke="{NAVY}" stroke-width="5"/>'
s += f'<rect x="{RX}" y="{RY}" width="{RW}" height="70" fill="{NAVY}"/>'
s += texto(RX+RW/2, RY+48, 'CROQUIS SIN ESCALA', 36, '#FFF', 'middle')
for i, t in enumerate(['Titular y dirección', 'Electricista y matrícula', 'Cotas en metros']):
    s += texto(RX+24, RY+130+62*i, t, 34)
    if i < 2:
        s += f'<line x1="{RX}" y1="{RY+150+62*i}" x2="{RX+RW}" y2="{RY+150+62*i}" stroke="#DDE2E8" stroke-width="3"/>'

s += texto(RX+RW, RY-18, 'Rótulo abajo a la derecha', 32, GRIS, 'end')
s += mensaje(['Sin escala,', 'pero con', 'cotas reales'], x=60, y=830, tam=40)
s += firma('IRAM 4508')

guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'prueba.png')
