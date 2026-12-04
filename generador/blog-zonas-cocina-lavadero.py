# -*- coding: utf-8 -*-
"""Portada del blog: zonas de la pileta de cocina (AEA 90364-7-701, fig. B.6) y toma sobre mesada (770 ed. 2026)."""
import sys
from placa import *

s = encabezado('TOMAS CERCA DE LA PILETA', 'COCINA Y LAVADERO')

# Vista de frente, esquemática (sin escala). Mesada en y=640, pileta de x=400 a 680.
# Zona 1: 0,15 m a cada lado (x=340..740) y hasta 0,40 m sobre la mesada (y=480), desde el piso.
s += '<rect x="340" y="480" width="400" height="330" fill="#F9D3D4" stroke="#D7141A" stroke-width="4" stroke-dasharray="14 10"/>'
s += texto(540, 792, 'ZONA 1', 36, ROJO, 'middle')
# mesada y bajo mesada
s += f'<rect x="60" y="640" width="960" height="26" fill="{NAVY}"/>'
s += f'<rect x="400" y="666" width="280" height="80" fill="#FFF" stroke="{NAVY}" stroke-width="5"/>'
s += texto(540, 720, 'PILETA', 32, NAVY, 'middle')
s += f'<line x1="60" y1="810" x2="1020" y2="810" stroke="{NAVY}" stroke-width="5"/>'
# canilla
s += f'<path d="M540 640 L540 565 L600 565 L600 590" fill="none" stroke="{GRIS}" stroke-width="14" stroke-linecap="round"/>'
# cotas
s += f'<line x1="340" y1="700" x2="400" y2="700" stroke="{NAVY}" stroke-width="4"/>'
s += f'<line x1="680" y1="700" x2="740" y2="700" stroke="{NAVY}" stroke-width="4"/>'
s += texto(330, 712, '0,15 m', 32, NAVY, 'end')
s += texto(750, 712, '0,15 m', 32, NAVY)
s += f'<line x1="300" y1="480" x2="300" y2="640" stroke="{NAVY}" stroke-width="3"/>'
s += texto(290, 575, '0,40 m', 32, NAVY, 'end')
# toma MAL (dentro de zona 1)
s += f'<rect x="440" y="560" width="70" height="60" rx="8" fill="#FFF" stroke="{ROJO}" stroke-width="5"/>'
s += chip(400, 250, 'MAL', ROJO)
s += f'<line x1="460" y1="308" x2="470" y2="555" stroke="{ROJO}" stroke-width="4"/>'
# toma BIEN (fuera de zona 1, 15 cm sobre la mesada)
s += f'<rect x="860" y="550" width="70" height="60" rx="8" fill="#FFF" stroke="{VERDE_OK}" stroke-width="5"/>'
s += chip(830, 250, 'BIEN', VERDE_OK)
s += f'<line x1="895" y1="308" x2="895" y2="545" stroke="{VERDE_OK}" stroke-width="4"/>'
s += f'<line x1="855" y1="610" x2="855" y2="640" stroke="{NAVY}" stroke-width="3"/>'
s += texto(845, 637, '15 cm', 32, NAVY, 'end')

s += mensaje(['Toma de 220 V fuera de la zona 1', 'y a 15 cm o más de la mesada.'], y=850, tam=40)
s += texto(60, 1080, '- La zona 1 arranca en el piso: bajo', 34)
s += texto(60, 1125, '  mesada de la pileta, sin tomas', 34)
s += texto(60, 1180, '- Diferencial de 30 mA en todo circuito', 34)
s += firma('AEA 90364-7-701')
guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'blog.png')
