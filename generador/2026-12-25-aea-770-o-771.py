# -*- coding: utf-8 -*-
"""Posteo 2026-12-25 · Oficina o local: cuándo se usa la AEA 771 y no la 770 (fichas 01, 14 y 49)."""
import sys
from placa import *

s = encabezado('¿AEA 770 O AEA 771?', 'CUÁL VA EN CADA OBRA')


def flecha(puntos, color):
    p = ' '.join(f'{x},{y}' for x, y in puntos)
    x, y = puntos[-1]
    return (f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M{x-20},{y-4} h40 l-20,30 z" fill="{color}"/>')


# Pregunta 1
s += f'<rect x="250" y="235" width="580" height="100" rx="20" fill="{NAVY}"/>'
s += texto(540, 301, '¿ES UNA VIVIENDA?', 46, '#FFF', 'middle')
s += flecha([(330, 335), (330, 414)], VERDE_OK) + texto(355, 390, 'SÍ', 42, VERDE_OK)
s += flecha([(830, 285), (900, 285), (900, 754)], GRIS)

# Pregunta 2
s += f'<rect x="60" y="440" width="590" height="235" rx="20" fill="#F6F8FA" stroke="{NAVY}" stroke-width="5"/>'
s += texto(355, 492, '¿CUMPLE TODO ESTO?', 40, NAVY, 'middle')
for i, t in enumerate(['Cabecera de hasta 63 A', 'Cortocircuito de hasta 10 kA', 'Usuarios BA2, evacuación BD1']):
    y = 546 + 50 * i
    s += f'<circle cx="95" cy="{y-12}" r="9" fill="{AMARILLO}"/>' + texto(120, y, t, 35, negrita=False)
s += flecha([(250, 675), (250, 754)], VERDE_OK) + texto(275, 730, 'SÍ', 42, VERDE_OK)
s += f'<polyline points="650,557 900,557" fill="none" stroke="{GRIS}" stroke-width="8"/>'
s += f'<circle cx="900" cy="557" r="12" fill="{GRIS}"/>'
s += texto(775, 537, 'NO', 42, NAVY, 'middle')
s += texto(920, 420, 'NO', 42, NAVY)

# Resultados
s += caja(60, 785, 440, 210, 'AEA 90364-7-770', 40)
s += texto(280, 912, 'Vivienda dentro', 38, NAVY, 'middle') + texto(280, 962, 'de su alcance', 38, NAVY, 'middle')
s += caja(540, 785, 480, 210, 'AEA 90364-7-771', 40)
s += texto(780, 912, 'Oficina, local y vivienda', 36, NAVY, 'middle') + texto(780, 962, 'fuera de la 770', 36, NAVY, 'middle')

s += mensaje(['Oficina o local: AEA 771 (2006),', 'vigente y sin tope de corriente.'], y=1030)
s += firma('AEA 90364')
guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'prueba.png')
