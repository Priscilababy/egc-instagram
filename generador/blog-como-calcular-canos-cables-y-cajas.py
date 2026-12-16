# -*- coding: utf-8 -*-
"""Portada del blog: cómo calcular caños, cables y cajas a partir del plano (fichas 39, 07, 04, 06)."""
import sys
from placa import *

CANO = '#8A95A3'
s = encabezado('CÓMPUTO DE MATERIALES', 'DESDE EL PLANO')
# losa
s += f'<rect x="60" y="230" width="960" height="60" rx="8" fill="#DDE2E8"/>' + texto(540, 272, 'LOSA', 32, '#5B6573', 'middle')
# caño: tablero -> sube a la losa -> boca de techo -> llave
s += (f'<polyline points="160,620 160,340 900,340 900,620" fill="none" stroke="{CANO}" stroke-width="18" '
      f'stroke-linejoin="round"/>')
s += (f'<circle cx="640" cy="340" r="30" fill="#FFF" stroke="{NAVY}" stroke-width="6"/>'
      f'<path d="M619,319 L661,361 M661,319 L619,361" stroke="{NAVY}" stroke-width="6"/>')
s += texto(640, 290 + 0, '', 32)
# tablero y llave
s += f'<rect x="70" y="620" width="180" height="170" rx="12" fill="#F6F8FA" stroke="{NAVY}" stroke-width="5"/>'
s += texto(160, 830, 'TABLERO', 34, NAVY, 'middle')
s += f'<rect x="850" y="620" width="100" height="120" rx="12" fill="#F6F8FA" stroke="{NAVY}" stroke-width="5"/>'
s += f'<rect x="885" y="650" width="30" height="60" rx="6" fill="{NAVY}"/>'
s += texto(900, 780, 'LLAVE', 34, NAVY, 'middle')
# cotas
s += texto(400, 400, '6 m', 44, NAVY, 'middle')
s += texto(770, 400, '1,5 m', 40, NAVY, 'middle')
s += texto(190, 500, 'sube 1,50 m', 36, NAVY)
s += texto(870, 500, 'baja 1,50 m', 36, NAVY, 'end')
# fórmulas
s += f'<rect x="60" y="870" width="960" height="160" rx="18" fill="#F6F8FA" stroke="{NAVY}" stroke-width="4"/>'
s += texto(90, 935, 'CAÑO = horizontal + subidas + bajadas', 38, NAVY)
s += texto(90, 1000, 'CABLE = largo del tramo × conductores', 38, NAVY)
s += mensaje(['El PE también se cuenta', 'en cada tramo y cada caja.'], y=1055)
s += firma()

salida = sys.argv[1] if len(sys.argv) > 1 else 'portada.png'
guardar(s, salida)
