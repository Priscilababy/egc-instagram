# -*- coding: utf-8 -*-
"""Posteo 2026-12-02 · Poder de corte de la termomagnética: Icn e Ics (IEC 60898-1).
Fuentes: conocimiento/26 (tabla k), 76 (regla de elección), 01 (alcance 10 kA).
Solo filas verificadas: Icn <= 6 kA -> Ics = Icn; 6 a 10 kA -> 75 % (mín. 6 kA)."""
import sys
from placa import *

s = encabezado('PODER DE CORTE', 'Icn e Ics de la termomagnética')

# Dibujo de termomagnética bipolar (izquierda)
x0, y0 = 70, 240
s += f'<rect x="{x0}" y="{y0}" width="230" height="300" rx="14" fill="#F6F8FA" stroke="{NAVY}" stroke-width="5"/>'
s += f'<line x1="{x0+115}" y1="{y0}" x2="{x0+115}" y2="{y0+215}" stroke="{NAVY}" stroke-width="3"/>'
for dx in (57, 172):
    cx = x0 + dx
    s += borne(cx, y0 + 40, CAST if dx == 57 else CEL)
    s += f'<rect x="{cx-26}" y="{y0+105}" width="52" height="90" rx="8" fill="{NAVY}"/>'
    s += f'<rect x="{cx-18}" y="{y0+113}" width="36" height="38" rx="5" fill="{AMARILLO}"/>'
s += f'<rect x="{x0+20}" y="{y0+105+80}" width="190" height="14" fill="{NAVY}"/>'
s += texto(x0 + 115, y0 + 268, 'TM 2P', 40, NAVY, 'middle')

# Definiciones (derecha)
s += caja(330, 240, 690, 140, 'Icn · poder de corte asignado', 34)
s += texto(355, 360, 'Lo máximo que puede cortar', 36, NAVY, negrita=False)
s += caja(330, 400, 690, 140, 'Ics · poder de corte de servicio', 34)
s += texto(355, 520, 'Corta y sigue apta para servicio', 36, NAVY, negrita=False)

# Tabla IEC 60898-1
ty = 575
s += texto(540, ty + 40, 'Relación según IEC 60898-1', 40, NAVY, 'middle')
cols = [(110, 430), (500, 430)]
hy = ty + 65
s += f'<rect x="110" y="{hy}" width="860" height="70" rx="10" fill="{NAVY}"/>'
s += texto(325, hy + 50, 'Icn', 44, '#FFF', 'middle') + texto(540, hy + 50, '→', 44, '#FFF', 'middle') + texto(755, hy + 50, 'Ics', 44, '#FFF', 'middle')
filas = [('3 kA', '3 kA', False), ('4,5 kA', '4,5 kA', False), ('6 kA', '6 kA', False), ('10 kA', '7,5 kA', True)]
for i, (a, b, dest) in enumerate(filas):
    y = hy + 70 + i * 62
    fondo = '#FFF6D6' if dest else ('#F6F8FA' if i % 2 == 0 else '#FFF')
    s += f'<rect x="110" y="{y}" width="860" height="62" fill="{fondo}" stroke="#DDE2E8" stroke-width="2"/>'
    s += texto(325, y + 46, a, 42, NAVY, 'middle') + texto(755, y + 46, b, 42, ROJO if dest else VERDE_OK, 'middle')
    s += texto(540, y + 46, '75 %' if dest else '100 %', 34, GRIS, 'middle')

s += mensaje(['El poder de corte tiene que superar', 'el cortocircuito del lugar donde va.'], x=60, y=1010, tam=40)
s += firma('IEC 60898-1 · AEA 90364')

salida = sys.argv[1] if len(sys.argv) > 1 else 'poder.png'
guardar(s, salida)
