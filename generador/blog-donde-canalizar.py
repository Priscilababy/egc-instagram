# -*- coding: utf-8 -*-
"""Portada del blog: dónde se puede canalizar en CABA (fichas 47 y 48)."""
import sys
from placa import *

s = encabezado('¿DÓNDE SE PUEDE', 'CANALIZAR EN CABA?')

LADR = '#E3B79B'
HCCA = '#DDE2E8'
CM = 7   # px por cm (corte en planta)


def muro(cx, titulo, sub, esp, relleno, canal, y=350, largo=240):
    """Corte en planta: muro horizontal de 'esp' cm con una canaleta de 5 cm y el caño adentro."""
    an, al = 400, esp * CM
    x = cx - an / 2
    b = texto(cx, 268, titulo, 42, NAVY, 'middle') + texto(cx, 316, sub, 34, NAVY, 'middle', False)
    b += f'<rect x="{x}" y="{y}" width="{an}" height="{al}" fill="{relleno}" stroke="{NAVY}" stroke-width="5"/>'
    if canal:
        w, h = 60, 5 * CM
        b += f'<rect x="{cx-w/2}" y="{y-3}" width="{w}" height="{h+3}" fill="#FFF"/>'
        b += f'<polyline points="{cx-w/2},{y-2} {cx-w/2},{y+h} {cx+w/2},{y+h} {cx+w/2},{y-2}" fill="none" stroke="{NAVY}" stroke-width="5"/>'
        b += f'<circle cx="{cx}" cy="{y+h-12}" r="8" fill="#FFF" stroke="{RET}" stroke-width="5"/>'
    return b


s += muro(290, 'MEDIANERA', 'ladrillo de 0,30 m', 30, LADR, True)
s += texto(290, 480, 'Canaleta:', 38, NAVY, 'middle') + texto(290, 530, 'máx. 5 cm', 46, VERDE_OK, 'middle')
s += muro(790, 'MURO PRIVATIVO', 'ladrillo de 0,15 m', 15, LADR, True)
s += texto(790, 510, 'Canaleta: máx. 5 cm', 38, VERDE_OK, 'middle')
s += texto(790, 558, 'Solo al levantar el muro', 36, NAVY, 'middle')

s += f'<line x1="70" y1="600" x2="1010" y2="600" stroke="#DDE2E8" stroke-width="4"/>'

# Pilar
s += texto(290, 660, 'PILAR DE SOSTÉN', 42, NAVY, 'middle')
s += f'<rect x="190" y="690" width="200" height="200" fill="{LADR}" stroke="{NAVY}" stroke-width="5"/>'
s += f'<line x1="215" y1="715" x2="365" y2="865" stroke="{ROJO}" stroke-width="16"/><line x1="365" y1="715" x2="215" y2="865" stroke="{ROJO}" stroke-width="16"/>'
s += texto(290, 945, 'No se canaliza*', 42, ROJO, 'middle')

# HCCA
s += texto(790, 660, 'TABIQUE DE HCCA', 42, NAVY, 'middle')
y, al, w, h = 720, 12.5 * CM, 60, 5 * CM
s += f'<rect x="590" y="{y}" width="400" height="{al}" fill="{HCCA}" stroke="{NAVY}" stroke-width="5"/>'
s += f'<rect x="{790-w/2}" y="{y}" width="{w}" height="{h}" fill="{GRIS}" stroke="{NAVY}" stroke-width="5"/>'
s += f'<circle cx="790" cy="{y+h-13}" r="8" fill="#FFF" stroke="{NAVY}" stroke-width="4"/>'
s += f'<line x1="720" y1="{y-10}" x2="860" y2="{y-10}" stroke="{AMARILLO}" stroke-width="9" stroke-dasharray="14 7"/>'
s += texto(790, 865, 'Relleno: mortero 1:3', 36, NAVY, 'middle')
s += texto(790, 912, 'más malla de refuerzo', 36, NAVY, 'middle')

m = ['Antes de picar, fijate qué muro es:', 'el límite cambia en cada caso']
an = int(max(ancho_texto(l, 40) for l in m) + 62)
s += mensaje(m, x=int((ANCHO - an) / 2), y=985)
s += texto(540, 1203, '* Salvo que no afecte la sección de cálculo', 32, NAVY, 'middle', False)
s += firma('REGLAMENTO TÉCNICO CABA')
guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'prueba.png')
