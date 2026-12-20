# -*- coding: utf-8 -*-
"""Portada del blog: qué incluir en un presupuesto eléctrico para no perder plata."""
import sys
from placa import *

s = encabezado('PRESUPUESTO ELÉCTRICO', 'LO QUE NO PUEDE FALTAR')
items = [('Visita al lugar', 'antes de cotizar'),
         ('Materiales', 'y mano de obra'),
         ('Altura de trabajo', 'andamios, plataformas'),
         ('Energía en obra', 'grupo y combustible'),
         ('Viáticos', 'traslado, km, horas'),
         ('Gastos generales', 'y ganancia'),
         ('Pruebas finales', 'antes de entregar')]
y = 250
for t, sub in items:
    s += (f'<rect x="70" y="{y}" width="56" height="56" rx="10" fill="#FFF" stroke="{VERDE_OK}" stroke-width="5"/>'
          f'<polyline points="{82},{y+30} {95},{y+44} {116},{y+14}" fill="none" stroke="{VERDE_OK}" stroke-width="8" '
          f'stroke-linecap="round" stroke-linejoin="round"/>')
    s += texto(150, y + 42, t, 40) + texto(560, y + 42, sub, 32, GRIS, negrita=False)
    y += 92
s += mensaje(['Lo que no está escrito', 'en el presupuesto,', 'lo pagás vos.'], y=905)
s += firma('Presupuesto de obra')
guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'portada.png')
