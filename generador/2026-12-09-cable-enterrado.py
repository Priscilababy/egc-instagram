# -*- coding: utf-8 -*-
"""Posteo 2026-12-09 · Cable enterrado dentro del terreno de la vivienda (corte de zanja).
Fuente: conocimiento/11 (AEA 90364-7-770, cables directamente enterrados)."""
import sys
from placa import *

s = encabezado('CABLE ENTERRADO', 'EN EL TERRENO')

# Escala: 0,1 m = 80 px. Superficie y=300, cinta (0,2 m) y=460, cable (0,7 m) y=860.
SUP, CINTA, CAB = 300, 460, 860
X1, X2 = 300, 560            # zanja
XC = (X1 + X2) // 2

# Terreno natural y relleno de la zanja
s += f'<rect x="45" y="{SUP}" width="990" height="{975-SUP}" fill="#EFE3CF"/>'
s += f'<rect x="{X1}" y="{SUP}" width="{X2-X1}" height="{975-SUP}" fill="#DCC49C"/>'
# Arena o tierra zarandeada alrededor del cable
s += f'<rect x="{X1}" y="800" width="{X2-X1}" height="175" fill="#F5E9BF"/>'
s += f'<rect x="{X1}" y="{SUP}" width="{X2-X1}" height="{975-SUP}" fill="none" stroke="#8A6A3E" stroke-width="4"/>'
# Pasto / nivel del terreno
s += f'<rect x="45" y="{SUP-14}" width="990" height="14" fill="#5BA34A"/>'
s += texto(60, SUP - 30, 'NIVEL DEL TERRENO', 34, '#3F7A33', negrita=True)

# Cinta de advertencia roja y blanca a 0,2 m
s += f'<rect x="{X1+10}" y="{CINTA-11}" width="{X2-X1-20}" height="22" fill="#FFF" stroke="{ROJO}" stroke-width="3"/>'
for x in range(X1 + 10, X2 - 10, 40):
    s += f'<rect x="{x}" y="{CINTA-11}" width="20" height="22" fill="{ROJO}"/>'

# Ladrillo atravesado (0,25 x 0,05 m a escala) sobre la arena
s += f'<rect x="{XC-100}" y="760" width="200" height="40" rx="3" fill="#B5532E" stroke="#7A3315" stroke-width="3"/>'
# Cable con envoltura
s += (f'<circle cx="{XC}" cy="{CAB}" r="30" fill="#2B2B2B"/>'
      f'<circle cx="{XC-9}" cy="{CAB-6}" r="9" fill="{CAST}"/>'
      f'<circle cx="{XC+9}" cy="{CAB-6}" r="9" fill="{CEL}"/>'
      f'<circle cx="{XC}" cy="{CAB+10}" r="8" fill="{AMAR_PE}" stroke="{VERDE}" stroke-width="4"/>')
s += texto(XC, 955, 'ARENA', 32, '#7A5A2A', 'middle')

# Cotas a la izquierda
def flecha_v(x, y1, y2, color=NAVY):
    return (f'<line x1="{x}" y1="{y1+4}" x2="{x}" y2="{y2-4}" stroke="{color}" stroke-width="4"/>'
            f'<path d="M{x-12},{y1+20} L{x},{y1} L{x+12},{y1+20} z" fill="{color}"/>'
            f'<path d="M{x-12},{y2-20} L{x},{y2} L{x+12},{y2-20} z" fill="{color}"/>')
s += flecha_v(270, SUP, CINTA) + texto(255, 398, '0,2 m', 40, NAVY, 'end')
s += f'<line x1="270" y1="{CINTA}" x2="{X1+10}" y2="{CINTA}" stroke="{NAVY}" stroke-width="3" stroke-dasharray="8 6"/>'
s += flecha_v(80, SUP, CAB)
s += f'<rect x="92" y="610" width="140" height="100" fill="#EFE3CF"/>'
s += texto(100, 650, '0,7 m', 40) + texto(100, 696, 'MÍNIMO', 32)
s += f'<line x1="80" y1="{CAB}" x2="{XC-34}" y2="{CAB}" stroke="{NAVY}" stroke-width="3" stroke-dasharray="8 6"/>'

# Rótulos a la derecha
def guia(y_obj, x_obj, y_txt):
    return f'<polyline points="{x_obj},{y_obj} 590,{y_txt} 610,{y_txt}" fill="none" stroke="{NAVY}" stroke-width="3"/>'
s += guia(CINTA, X2 - 10, CINTA) + texto(620, CINTA - 8, 'CINTA DE AVISO', 36) + texto(620, CINTA + 36, '"PELIGRO ELÉCTRICO"', 32)
s += guia(780, XC + 100, 760) + texto(620, 772, 'LADRILLOS', 36) + texto(620, 812, 'ATRAVESADOS', 36)
s += guia(CAB, XC + 32, 890) + texto(620, 900, 'CABLE CON', 36) + texto(620, 940, 'ENVOLTURA', 36)

s += mensaje(['Unipolar sin envoltura,', 'nunca enterrado:', 'ni siquiera en caño.'], y=992, tam=40)
s += firma('AEA 90364-7-770')

guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'cable-enterrado.png')
