# -*- coding: utf-8 -*-
"""Portada del blog: medidas mínimas, Córdoba vs. CABA (fichas 45 y 46)."""
import sys
from placa import *

s = encabezado('MEDIDAS MÍNIMAS', 'CÓRDOBA VS. CABA')

PISO, ESC = 640, 140          # 140 px por metro

def corte(x, ciudad, alto, bajada):
    """Corte de un dormitorio: cielorraso, llave a 1,10 m y su bajada."""
    an, techo, llave = 400, PISO - int(alto * ESC), PISO - int(1.10 * ESC)
    b = texto(x + an/2, 258, ciudad, 42, NAVY, 'middle')
    b += f'<rect x="{x}" y="{techo}" width="{an}" height="{PISO-techo}" fill="#F6F8FA" stroke="{NAVY}" stroke-width="12"/>'
    b += f'<line x1="{x+70}" y1="{techo+8}" x2="{x+70}" y2="{llave-24}" stroke="{RET}" stroke-width="12"/>'
    b += f'<rect x="{x+48}" y="{llave-24}" width="44" height="48" rx="6" fill="#FFF" stroke="{NAVY}" stroke-width="5"/>'
    b += texto(x + 115, techo + 75, 'Bajada', 36)
    b += texto(x + 115, techo + 130, bajada, 48, VERDE_OK)
    b += texto(x + 115, llave + 13, 'Llave a 1,10 m', 36)
    b += texto(x + an/2, PISO + 58, 'Altura ' + ('%.2f' % alto).replace('.', ',') + ' m', 44, NAVY, 'middle')
    return b

s += corte(90, 'CÓRDOBA', 2.40, '1,30 m') + corte(590, 'CABA', 2.60, '1,50 m')

# Comparación de superficies
filas = [('Único dormitorio', '10 m²', '9 m²'), ('Monoambiente', '15 m²', '18 m²'),
         ('Cocina', '2,40 m²', '3 m²'), ('Baño con ducha', '2,60 m²', '2,50 m²')]
y = 735
s += f'<rect x="70" y="{y}" width="940" height="60" rx="10" fill="{NAVY}"/>'
s += texto(95, y+43, 'Superficie mínima', 36, '#FFF') + texto(640, y+43, 'Córdoba', 36, '#FFF', 'middle') + texto(880, y+43, 'CABA', 36, '#FFF', 'middle')
for i, (a, c, d) in enumerate(filas):
    yy = y + 60 + 58*i
    s += texto(95, yy+43, a, 36) + texto(640, yy+43, c, 38, VERDE_OK, 'middle') + texto(880, yy+43, d, 38, VERDE_OK, 'middle')
    s += f'<line x1="70" y1="{yy+58}" x2="1010" y2="{yy+58}" stroke="#DDE2E8" stroke-width="3"/>'
m = ['20 cm menos de altura:', 'cambia el cómputo de cada bajada']
w = int(max(ancho_texto(l, 38) for l in m) + 62)
s += mensaje(m, x=int((ANCHO-w)/2), y=1046, tam=38)
s += firma('CÓDIGOS DE EDIFICACIÓN')
guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'prueba.png')
