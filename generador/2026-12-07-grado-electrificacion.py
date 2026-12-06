# -*- coding: utf-8 -*-
"""Posteo 2026-12-07 · Grado de electrificación y circuitos mínimos (ficha 02, Tablas 770.7.I y 770.7.II).
Ficha 52: en la edición 2026 grado, circuitos mínimos y puntos mínimos quedan sin cambios."""
import sys
from placa import *

s = encabezado('GRADO DE ELECTRIFICACIÓN', 'CIRCUITOS MÍNIMOS')
s += texto(540, 268, 'Superficie = cubierta + 50 % de la semicubierta', 36, NAVY, 'middle')

filas = [
    ('MÍNIMO', 'hasta 60 m²', '2 circuitos', ['1 IUG + 1 TUG']),
    ('MEDIO', 'más de 60 hasta 130 m²', '3 circuitos', ['2 IUG + 1 TUG', 'o 1 IUG + 2 TUG']),
    ('ELEVADO', 'más de 130 hasta 200 m²', '5 circuitos', ['2 IUG + 3 TUG', 'o 3 IUG + 2 TUG']),
    ('SUPERIOR', 'más de 200 m²', '6 circuitos', ['los del elevado', '+ 1 de libre elección']),
]
tonos = ['#9FB3C8', '#5F7FA3', '#2F5580', NAVY]
y = 300
for (g, sup, n, det), t in zip(filas, tonos):
    s += f'<rect x="60" y="{y}" width="960" height="150" rx="16" fill="#F6F8FA" stroke="#C9D2DC" stroke-width="3"/>'
    s += f'<rect x="60" y="{y}" width="22" height="150" rx="8" fill="{t}"/>'
    s += texto(105, y + 62, g, 46)
    s += texto(105, y + 115, sup, 34, '#3A4A5C')
    s += f'<line x1="590" y1="{y+20}" x2="590" y2="{y+130}" stroke="#C9D2DC" stroke-width="3"/>'
    s += texto(615, y + 52, n, 42, NAVY)
    for i, d in enumerate(det):
        s += texto(615, y + 95 + 38 * i, d, 32, '#3A4A5C', negrita=False)
    y += 162

lin = ['Son mínimos: podés poner', 'más circuitos, nunca menos.']
w = int(max(ancho_texto(l, 40) for l in lin) + 2 * 26 + 10)
s += mensaje(lin, x=(ANCHO - w) // 2, y=985, ancho=w)
s += firma('AEA 90364-7-770')

salida = sys.argv[1] if len(sys.argv) > 1 else '2026-12-07-grado-electrificacion.png'
guardar(s, salida)
