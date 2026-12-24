# -*- coding: utf-8 -*-
"""Portada del blog: formato, rótulo, escala y cotas del plano (fichas 44 y 39). Hoja A3 a escala: 2,2 px = 1 mm."""
import sys
from placa import *

E = 2.2
X0, Y0 = 78, 300
s = encabezado('PLANO ELÉCTRICO', 'FORMATO, RÓTULO Y ESCALA')
s += texto(540, 270, 'HOJA A3 · 420 × 297 mm', 40, NAVY, 'middle')
# Hoja, recuadro (25 mm a la izquierda, 10 mm en el resto) y rótulo de 175 × 51 mm
W3, H3 = 420 * E, 297 * E
s += f'<rect x="{X0}" y="{Y0}" width="{W3}" height="{H3}" fill="#FFF" stroke="{GRIS}" stroke-width="4"/>'
rx, ry, rw, rh = X0 + 25 * E, Y0 + 10 * E, 385 * E, 277 * E
s += f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" fill="none" stroke="{NAVY}" stroke-width="5"/>'
tw, th = 175 * E, 51 * E
tx, ty = rx + rw - tw, ry + rh - th
s += f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" fill="#FFF6D6" stroke="{NAVY}" stroke-width="5"/>'
s += texto(tx + tw / 2, ty + 50, 'RÓTULO', 40, NAVY, 'middle') + texto(tx + tw / 2, ty + 94, '175 × 51 mm', 36, NAVY, 'middle')

# Planta: 9 m × 6 m a 1:50 = 180 × 120 mm; ambientes de 5 m y 4 m
px, py, pw, ph, div = 400, 440, 180 * E, 120 * E, 100 * E
P = f'stroke="{NAVY}" stroke-width="10"'
F = f'stroke="{NAVY}" stroke-width="3"'
s += f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="none" {P}/>'
s += f'<path d="M{px+div},{py} V{py+80} M{px+div},{py+150} V{py+ph}" fill="none" {P}/>'
for cx in (px + div / 2, px + div + (pw - div) / 2):   # boca de techo de un efecto (A 2923)
    s += f'<circle cx="{cx}" cy="{py+ph/2}" r="15" fill="{NAVY}"/>'


def cota_h(x1, x2, y, t):
    return (f'<path d="M{x1},{y} H{x2} M{x1},{y-6} V{py-14} M{x2},{y-6} V{py-14}" fill="none" {F}/>'
            f'<path d="M{x1},{y} l24,-6 v12 z M{x2},{y} l-24,-6 v12 z" fill="{NAVY}"/>'
            + texto((x1 + x2) / 2, y - 10, t, 34, NAVY, 'middle'))


s += cota_h(px, px + div, py - 32, '5,00') + cota_h(px + div, px + pw, py - 32, '4,00')
xv = px - 40
s += (f'<path d="M{xv},{py} V{py+ph} M{xv-6},{py} H{px-14} M{xv-6},{py+ph} H{px-14}" fill="none" {F}/>'
      f'<path d="M{xv},{py} l-6,24 h12 z M{xv},{py+ph} l-6,-24 h12 z" fill="{NAVY}"/>')
s += f'<g transform="translate({xv-12},{py+ph/2}) rotate(-90)">' + texto(0, 0, '6,00', 34, NAVY, 'middle') + '</g>'
s += texto(rx + 25, ty + 50, 'ESCALA 1:50', 40) + texto(rx + 25, ty + 94, 'Cotas en metros', 36, negrita=False)

s += mensaje(['Margen izquierdo de 25 mm.', 'Rótulo abajo a la derecha.', 'Todas las escalas, en el rótulo.'], y=985)
s += firma('Normas IRAM')
guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'prueba.png')
