# -*- coding: utf-8 -*-
"""Posteo 2026-12-03 · Motor: cable al 125 % y seccionador bloqueable con candado.
Fuentes: conocimiento/25 (cable 125 %, seccionador con candado en el tablero y junto al motor)
y conocimiento/05 (770.13.3: sobrecarga dedicada, cortocircuito). Esquema unifilar simplificado."""
import sys
from placa import *

s = encabezado('MOTOR: CABLE AL 125 %', 'Y SECCIONADOR CON CANDADO')

X = 200  # eje del unifilar


def seccionador(y):
    """Contacto abierto: llega arriba a y, sale abajo en y+90."""
    return (f'<circle cx="{X}" cy="{y+10}" r="9" fill="{NAVY}"/>'
            f'<line x1="{X}" y1="{y+80}" x2="{X-52}" y2="{y+18}" stroke="{NAVY}" stroke-width="8" stroke-linecap="round"/>'
            f'<circle cx="{X}" cy="{y+80}" r="9" fill="{NAVY}"/>')


def candado(cx, cy):
    return (f'<path d="M{cx-20},{cy} v-18 a20,20 0 0 1 40,0 v18" fill="none" stroke="{NAVY}" stroke-width="8"/>'
            f'<rect x="{cx-32}" y="{cy}" width="64" height="50" rx="8" fill="{AMARILLO}" stroke="{NAVY}" stroke-width="5"/>'
            f'<circle cx="{cx}" cy="{cy+22}" r="7" fill="{NAVY}"/>')


def bloque(y, letra):
    return (f'<rect x="{X-50}" y="{y}" width="100" height="70" rx="10" fill="#FFF" stroke="{NAVY}" stroke-width="5"/>'
            + texto(X, y + 50, letra, 36, NAVY, 'middle'))


# Recuadro del tablero
s += f'<rect x="50" y="230" width="980" height="400" rx="16" fill="#F6F8FA" stroke="{NAVY}" stroke-width="4" stroke-dasharray="18 12"/>'
s += texto(1005, 278, 'TABLERO', 32, GRIS, 'end')

# Línea del unifilar (tramos entre aparatos)
lin = lambda y1, y2: f'<line x1="{X}" y1="{y1}" x2="{X}" y2="{y2}" stroke="{NAVY}" stroke-width="6"/>'
s += lin(240, 262) + lin(342, 400) + lin(470, 520) + lin(590, 800) + lin(882, 905)

# 1. Seccionador con candado en el tablero
s += seccionador(252) + candado(80 + 10, 300)
s += texto(310, 300, 'Seccionador', 40, NAVY)
s += texto(310, 345, 'bloqueable con candado en abierto', 32, NAVY, negrita=False)

# 2. Cortocircuito
s += bloque(400, 'CC')
s += texto(310, 448, 'Protección contra cortocircuito', 36, NAVY)

# 3. Sobrecarga dedicada
s += bloque(520, 'SC')
s += texto(310, 552, 'Sobrecarga: protección propia', 36, NAVY)
s += texto(310, 594, 'del motor (la termomagnética no alcanza)', 32, NAVY, negrita=False)

# 4. Cable al 125 %
s += f'<line x1="{X}" y1="640" x2="{X}" y2="790" stroke="{CAST}" stroke-width="16"/>'
s += texto(310, 695, 'Cable: admite 125 % de In', 40, CAST)
s += texto(310, 745, 'Ej.: motor de 8 A → cable que admita 10 A', 32, NAVY, negrita=False)

# 5. Seccionador junto al motor
s += seccionador(800) + candado(90, 848)
s += texto(310, 840, 'Otro seccionador junto al motor', 36, NAVY)
s += texto(310, 882, 'si arranca solo o no se ve', 32, NAVY, negrita=False)
s += texto(310, 922, 'desde el tablero', 32, NAVY, negrita=False)

# 6. Motor con carcasa a PE
s += f'<circle cx="{X}" cy="965" r="60" fill="#FFF" stroke="{NAVY}" stroke-width="6"/>'
s += texto(X, 985, 'M', 56, NAVY, 'middle')
s += cable_pe([(X + 60, 965), (330, 965)])
s += texto(345, 978, 'PE a la carcasa', 36, VERDE)

s += mensaje(['Cable: 125 % de la In del motor.', 'Seccionador con candado en abierto.'], y=1050)
s += firma('Reglamentación AEA 90364')

salida = sys.argv[1] if len(sys.argv) > 1 else 'motor.png'
guardar(s, salida)
