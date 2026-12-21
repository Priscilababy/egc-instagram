# -*- coding: utf-8 -*-
"""El split no enfría: orden de revisión (ficha 20, BP p. 38-44, 72 y 94; ficha 17, BP p. 71-72)."""
import sys
from placa import *

s = encabezado('EL SPLIT NO ENFRÍA', 'QUÉ REVISAR PRIMERO')


def num(x, y, n):
    return (f'<circle cx="{x}" cy="{y}" r="27" fill="{AMARILLO}" stroke="{NAVY}" stroke-width="4"/>'
            + texto(x, y + 13, n, 36, ancla='middle'))


# Cañerías (dos caños aislados) entre interior y exterior
for d in (0, 26):
    s += (f'<polyline points="{430},{330+d} {600-d},{330+d} {600-d},{500+d} {690},{500+d}" fill="none" '
          f'stroke="{GRIS}" stroke-width="11" stroke-linejoin="round"/>')

# Unidad interior
s += f'<rect x="150" y="262" width="290" height="125" rx="22" fill="#FFF" stroke="{NAVY}" stroke-width="5"/>'
for x in range(180, 411, 23):                      # filtro
    s += f'<line x1="{x}" y1="280" x2="{x}" y2="318" stroke="{GRIS}" stroke-width="4"/>'
s += f'<line x1="172" y1="299" x2="418" y2="299" stroke="{GRIS}" stroke-width="4"/>'
s += f'<line x1="180" y1="362" x2="410" y2="362" stroke="{NAVY}" stroke-width="7" stroke-linecap="round"/>'
s += texto(295, 250, 'INTERIOR', 32, ancla='middle')
for x in (220, 295, 370):                          # impulsión
    s += (f'<path d="M{x},400 v34 m-11,-12 l11,13 l11,-13" fill="none" stroke="{CEL_TXT}" stroke-width="6" '
          f'stroke-linecap="round" stroke-linejoin="round"/>')

# Control remoto
s += (f'<rect x="75" y="462" width="62" height="112" rx="12" fill="#FFF" stroke="{NAVY}" stroke-width="5"/>'
      f'<rect x="87" y="475" width="38" height="32" rx="4" fill="{CEL}"/>')
for y in (526, 548):
    for x in (96, 116):
        s += f'<circle cx="{x}" cy="{y}" r="6" fill="{NAVY}"/>'
s += texto(212, 530, 'CONTROL', 32)

# Unidad exterior
s += f'<rect x="690" y="290" width="310" height="270" rx="18" fill="#FFF" stroke="{NAVY}" stroke-width="5"/>'
s += f'<circle cx="875" cy="405" r="88" fill="#F6F8FA" stroke="{NAVY}" stroke-width="5"/>'
for a in (0, 90, 180, 270):
    s += (f'<path d="M875,405 q38,-24 24,-72 q-36,12 -24,72" fill="{GRIS}" transform="rotate({a} 875 405)"/>')
s += f'<circle cx="875" cy="405" r="13" fill="{NAVY}"/>'
s += f'<rect x="850" y="507" width="130" height="38" rx="6" fill="#F6F8FA" stroke="{NAVY}" stroke-width="4"/>'
for x in (872, 901, 930, 959):
    s += f'<circle cx="{x}" cy="526" r="8" fill="{NAVY}"/>'
s += texto(845, 270, 'EXTERIOR', 32, ancla='middle')
for y in (500, 526):                               # llaves de servicio
    s += f'<rect x="672" y="{y-11}" width="36" height="22" rx="4" fill="{CAST}"/>'

s += num(175, 518, '1') + num(105, 322, '2') + num(985, 325, '3') + num(815, 526, '4') + num(642, 455, '5')

# Lista
pasos = [('Control:', 'modo frío y temperatura elegida'),
         ('Interior:', 'filtro, serpentina y turbina limpios'),
         ('Exterior:', 'serpentina limpia, ventilador gira'),
         ('Eléctrica:', 'bornes firmes, tensión y corriente'),
         ('Gas:', 'presiones de alta y de baja')]
for i, (a, b) in enumerate(pasos):
    y = 640 + 72 * i
    s += num(90, y - 12, str(i + 1)) + texto(140, y, a, 38) + texto(345, y, b, 37, negrita=False)

s += mensaje(['¿Las dos presiones y la corriente bajas?', 'Puede faltar gas: entonces hay una fuga.',
              'Se repara antes de cargar.'], x=60, y=975)
s += firma('Manual del fabricante')

salida = sys.argv[1] if len(sys.argv) > 1 else 'prueba.png'
guardar(s, salida)
