# -*- coding: utf-8 -*-
"""Posteo 2027-01-01 · Zonas 0, 1, 2 y 3 del baño con sus medidas (formato CONEXIÓN).
Fuente: conocimiento/37 (AEA 90364-7-701 ed. 2012: 701.30.2 a 701.30.5 y 701.512.4).
Corte en escala: 270 px por metro. Bañera con duchador fijo."""
import sys
from placa import *

s = encabezado('ZONAS DEL BAÑO', 'CUÁNTO MIDE CADA UNA')
E = 270
PISO, TECHO = 950, 248
X0, XB, X2, XF = 60, 465, 465 + int(0.6 * E), 1020   # pared, borde de bañera, fin de zona 2, fin del dibujo
FONDO = PISO - 27                                   # fondo de la bañera a 10 cm del piso
Z1 = FONDO - int(2.25 * E)                          # tope de la zona 1
C0, C1, C2, C3 = '#F29A9A', '#FBD3B0', '#FFF0B8', '#DDF2E3'
ACERO = '#5B6573'


def flecha(x1, y1, x2, y2):
    if x1 == x2:
        p = f'M{x1},{y1} l-12,22 h24 z M{x2},{y2} l-12,-22 h24 z'
        l = f'<line x1="{x1}" y1="{y1+16}" x2="{x2}" y2="{y2-16}" stroke="{NAVY}" stroke-width="5"/>'
    else:
        p = f'M{x1},{y1} l22,-12 v24 z M{x2},{y2} l-22,-12 v24 z'
        l = f'<line x1="{x1+16}" y1="{y1}" x2="{x2-16}" y2="{y2}" stroke="{NAVY}" stroke-width="5"/>'
    return l + f'<path d="{p}" fill="{NAVY}"/>'


# Zonas
s += f'<rect x="{X0}" y="{TECHO}" width="{XF-X0}" height="{PISO-TECHO}" fill="{C3}"/>'
s += f'<rect x="{XB}" y="{TECHO}" width="{X2-XB}" height="{PISO-TECHO}" fill="{C2}"/>'
s += f'<rect x="{X0}" y="{Z1}" width="{XB-X0}" height="{PISO-Z1}" fill="{C1}"/>'
s += (f'<path d="M{X0},{Z1} H{XB} V{PISO} M{XB},{TECHO} V{Z1} M{X2},{TECHO} V{PISO}" fill="none" '
      f'stroke="{NAVY}" stroke-width="4" stroke-dasharray="16 10"/>')

# Bañera: el interior es la zona 0
s += (f'<path d="M{X0},800 H{XB} V{PISO-4} H{X0} z" fill="{C1}" stroke="{NAVY}" stroke-width="5"/>'
      f'<path d="M84,800 V{FONDO-25} a25,25 0 0 0 25,25 H416 a25,25 0 0 0 25,-25 V800 z" fill="{C0}" stroke="{NAVY}" stroke-width="5"/>')
s += texto(225, 878, 'ZONA 0', 42, ancla='middle')

# Duchador fijo
s += (f'<path d="M{X0},420 H165 V440" fill="none" stroke="{ACERO}" stroke-width="12" stroke-linejoin="round"/>'
      f'<path d="M125,466 L145,438 H185 L205,466 z" fill="{ACERO}"/>')
for x, dx in ((138, -10), (165, 0), (192, 10)):
    s += f'<line x1="{x}" y1="482" x2="{x+dx}" y2="600" stroke="{ACERO}" stroke-width="5" stroke-dasharray="14 12"/>'

# Medidas y rótulos
s += texto(215, 690, 'ZONA 1', 46, ancla='middle')
s += flecha(412, Z1 + 2, 412, FONDO - 2)
s += texto(394, 560, '2,25 m', 44, ROJO, 'end')
cx2 = (XB + X2) / 2
s += texto(cx2, 420, 'ZONA 2', 38, ancla='middle')
s += flecha(XB + 3, 560, X2 - 3, 560) + texto(cx2, 535, '0,60 m', 44, ROJO, 'middle')
s += texto(cx2, 640, 'hasta el', 32, ancla='middle') + texto(cx2, 678, 'techo', 32, ancla='middle')
cx3 = (X2 + XF) / 2
s += texto(cx3, 420, 'ZONA 3', 46, ancla='middle') + texto(cx3, 466, 'el resto del baño', 36, ancla='middle')

# Toma 2P+T y llave (esquemáticos) a 1,10 m
yc = PISO - int(1.10 * E)
for x in (cx3 - 95, cx3 + 95):
    s += f'<rect x="{x-65}" y="{yc-65}" width="130" height="130" rx="14" fill="#FFF" stroke="{NAVY}" stroke-width="5"/>'
xt = cx3 - 95
s += (f'<rect x="{xt-32}" y="{yc-32}" width="12" height="36" rx="3" fill="{NAVY}" transform="rotate(30 {xt-26} {yc-14})"/>'
      f'<rect x="{xt+20}" y="{yc-32}" width="12" height="36" rx="3" fill="{NAVY}" transform="rotate(-30 {xt+26} {yc-14})"/>'
      f'<rect x="{xt-6}" y="{yc+8}" width="12" height="36" rx="3" fill="{NAVY}"/>')
s += f'<rect x="{cx3+95-22}" y="{yc-42}" width="44" height="84" rx="8" fill="#F6F8FA" stroke="{NAVY}" stroke-width="5"/>'
s += texto(cx3, yc + 122, 'Tomas y llaves', 38, VERDE_OK, 'middle')
s += texto(cx3, yc + 168, 'de 220 V: solo acá', 38, VERDE_OK, 'middle')

# Pared, cielorraso y piso
s += f'<path d="M{XF},{TECHO} H{X0} V{PISO} H{XF}" fill="none" stroke="{NAVY}" stroke-width="8"/>'

s += texto(60, 1008, 'Bañera con duchador fijo. Los 2,25 m van desde su fondo.', 34, negrita=False)
s += mensaje(['Marcá las zonas en la pared', 'antes de picar las cajas.'], y=1042)
s += firma('AEA 90364-7-701')
guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'prueba.png')
