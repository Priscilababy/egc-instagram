# -*- coding: utf-8 -*-
"""Posteo 2026-12-01 · AIRE · CONEXIÓN: diámetros de cañería, largo máximo y desnivel de un split (ficha 17)."""
import sys
from placa import *

COBRE = '#B8692E'
GRIS_OSC = '#5B6573'


def unidad_interior(x, y):
    return (f'<rect x="{x}" y="{y}" width="300" height="100" rx="22" fill="#FFF" stroke="{NAVY}" stroke-width="6"/>'
            f'<line x1="{x+30}" y1="{y+72}" x2="{x+270}" y2="{y+72}" stroke="{GRIS}" stroke-width="5"/>'
            + texto(x + 150, y + 50, 'INTERIOR', 34, NAVY, 'middle'))


def unidad_exterior(x, y):
    return (f'<rect x="{x}" y="{y}" width="260" height="220" rx="14" fill="#FFF" stroke="{NAVY}" stroke-width="6"/>'
            f'<circle cx="{x+95}" cy="{y+135}" r="62" fill="none" stroke="{GRIS_OSC}" stroke-width="5"/>'
            f'<circle cx="{x+95}" cy="{y+135}" r="10" fill="{GRIS_OSC}"/>'
            f'<line x1="{x+45}" y1="{y+135}" x2="{x+145}" y2="{y+135}" stroke="{GRIS_OSC}" stroke-width="5"/>'
            f'<line x1="{x+95}" y1="{y+85}" x2="{x+95}" y2="{y+185}" stroke="{GRIS_OSC}" stroke-width="5"/>'
            + texto(x + 130, y + 46, 'EXTERIOR', 30, NAVY, 'middle'))


def flecha_doble(x1, y1, x2, y2):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{NAVY}" stroke-width="4" '
            f'marker-start="url(#pf)" marker-end="url(#pf)"/>')


s = encabezado('CAÑERÍA DE UN SPLIT', 'DIÁMETROS Y LARGOS')
s += ('<defs><marker id="pf" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" '
      f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{NAVY}"/></marker></defs>')

# Unidades: interior arriba a la izquierda, exterior abajo a la derecha
s += unidad_interior(90, 250)
s += unidad_exterior(730, 420)
# Caños: gas (grueso) y líquido (fino), con aislación
s += (f'<polyline points="250,350 250,500 730,500" fill="none" stroke="{COBRE}" stroke-width="22" stroke-linejoin="round"/>'
      f'<polyline points="210,350 210,540 730,540" fill="none" stroke="{COBRE}" stroke-width="10" stroke-linejoin="round"/>')
s += texto(300, 485, 'GAS · caño grueso', 32, COBRE)
s += texto(300, 590, 'LÍQUIDO · caño fino', 32, COBRE)
# Cotas
s += flecha_doble(70, 300, 70, 530)
s += f'<text x="0" y="0" font-size="32" font-weight="bold" fill="{NAVY}" text-anchor="middle" transform="translate(48,415) rotate(-90)">DESNIVEL</text>'
s += texto(420, 292, 'Desnivel máx.: 5 a 10 m', 34, NAVY)
s += texto(420, 340, 'Largo máx.: 10 a 25 m', 34, NAVY)
s += texto(420, 388, '(según el manual)', 32, GRIS_OSC, negrita=False)
s += f'<line x1="400" y1="250" x2="400" y2="400" stroke="{AMARILLO}" stroke-width="6"/>'

# Tabla de diámetros
T = 650
cols = (90, 470, 760)   # inicio columnas: equipo, líquido, gas
s += f'<rect x="60" y="{T}" width="960" height="72" rx="12" fill="{NAVY}"/>'
s += texto(90, T + 50, 'EQUIPO', 36, '#FFF') + texto(570, T + 50, 'LÍQUIDO', 36, '#FFF', 'middle') + texto(880, T + 50, 'GAS', 36, '#FFF', 'middle')
filas = [('09 · 2.250 frig/h', '1/4"', '3/8"'),
         ('12 y 18', '1/4"', '1/2"'),
         ('22 · 5.500 frig/h', '1/4" o 3/8"', '5/8"')]
for i, (eq, liq, gas) in enumerate(filas):
    y = T + 72 + 66 * i
    fondo = '#F6F8FA' if i % 2 == 0 else '#FFF'
    s += f'<rect x="60" y="{y}" width="960" height="66" fill="{fondo}"/>'
    s += texto(90, y + 46, eq, 34, NAVY) + texto(570, y + 46, liq, 36, COBRE, 'middle') + texto(880, y + 46, gas, 36, COBRE, 'middle')
s += f'<rect x="60" y="{T}" width="960" height="{72 + 66*3}" rx="12" fill="none" stroke="{NAVY}" stroke-width="4"/>'
s += texto(60, T + 72 + 66 * 3 + 42, 'Frigorías aproximadas. Manda el manual del modelo.', 32, GRIS_OSC, negrita=False)

s += mensaje(['Más largo que el precargado', '(en general 5 m): gas extra', 'por metro, según el manual.'], y=985, tam=38)
s += firma('Manual del fabricante')

salida = sys.argv[1] if len(sys.argv) > 1 else 'caneria.png'
guardar(s, salida)
