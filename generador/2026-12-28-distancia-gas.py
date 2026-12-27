# -*- coding: utf-8 -*-
"""Posteo 2026-12-28 · Distancia de la instalación eléctrica a la instalación de gas (formato CONEXIÓN).
Fuente: conocimiento/08 (AEA 90364-7-770 ed. 2017, 770.17: tableros y cajas a no menos de 50 cm
de las bocas de salida o llaves de gas)."""
import sys
from placa import *

s = encabezado('ELECTRICIDAD Y GAS', 'QUÉ DISTANCIA DEJAR')
CX, CY, R = 540, 500, 240
ACERO = '#5B6573'


def cota(x1, x2):
    c = (x1 + x2) / 2
    return (f'<line x1="{x1+16}" y1="{CY}" x2="{x2-16}" y2="{CY}" stroke="{NAVY}" stroke-width="6"/>'
            f'<path d="M{x1+2},{CY} l22,-13 v26 z M{x2-2},{CY} l-22,-13 v26 z" fill="{NAVY}"/>'
            + texto(c, CY - 24, '50 cm', 46, ROJO, 'middle') + texto(c, CY + 48, 'mínimo', 34, NAVY, 'middle'))


# Zona libre de cajas alrededor de la llave de gas
s += (f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="#FFF5F5" stroke="{ROJO}" stroke-width="5" stroke-dasharray="20 14"/>')
s += texto(CX, 345, 'SIN CAJAS', 38, ROJO, 'middle')

# Cañería y llave de gas
s += f'<line x1="{CX}" y1="{CY}" x2="{CX}" y2="780" stroke="{ACERO}" stroke-width="22"/>'
s += f'<circle cx="{CX}" cy="{CY}" r="36" fill="#FFF" stroke="{ACERO}" stroke-width="10"/>'
s += f'<rect x="{CX-8}" y="{CY-62}" width="16" height="66" rx="8" fill="{ACERO}"/>'
s += texto(CX, 415, 'LLAVE DE GAS', 34, NAVY, 'middle')

# Piso
s += f'<line x1="60" y1="780" x2="1020" y2="780" stroke="{GRIS}" stroke-width="6"/>'

# Caja con toma 2P+T (esquemática)
s += f'<rect x="80" y="400" width="220" height="200" rx="20" fill="#FFF" stroke="{NAVY}" stroke-width="6"/>'
s += (f'<rect x="138" y="452" width="16" height="50" rx="4" fill="{NAVY}" transform="rotate(30 146 477)"/>'
      f'<rect x="226" y="452" width="16" height="50" rx="4" fill="{NAVY}" transform="rotate(-30 234 477)"/>'
      f'<rect x="182" y="512" width="16" height="50" rx="4" fill="{NAVY}"/>')
s += texto(190, 645, 'CAJA', 36, ancla='middle')

# Tablero
s += f'<rect x="780" y="370" width="220" height="260" rx="16" fill="#F6F8FA" stroke="{NAVY}" stroke-width="6"/>'
for i in range(4):
    x = 806 + 43 * i
    s += (f'<rect x="{x}" y="440" width="38" height="110" rx="5" fill="#FFF" stroke="{NAVY}" stroke-width="4"/>'
          f'<rect x="{x+12}" y="472" width="14" height="38" rx="3" fill="{NAVY}"/>')
s += texto(890, 675, 'TABLERO', 36, ancla='middle')

s += cota(300, CX - 41) + cota(CX + 41, 780)

# Qué cuenta
s += texto(60, 845, 'Se mide desde la llave o la boca de salida de gas a:', 38)
for i, t in enumerate(['cajas de tomas, llaves y luces', 'cajas de paso, registro y derivación', 'tableros']):
    y = 905 + 54 * i
    s += f'<circle cx="82" cy="{y-13}" r="10" fill="{AMARILLO}"/>' + texto(110, y, t, 38, negrita=False)

s += mensaje(['Preguntá dónde va el gas', 'antes de amurar las cajas.'], y=1048)
s += firma('AEA 90364-7-770')
guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'prueba.png')
