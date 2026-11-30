# -*- coding: utf-8 -*-
"""Portada del blog: tablero de bombas en edificios (ficha 27, 05 y 10)."""
import sys
from placa import *

s = encabezado('TABLERO DE BOMBAS', 'EN EDIFICIOS')


def fila(y, titulo, linea2):
    r = f'<rect x="60" y="{y}" width="960" height="112" rx="14" fill="#FFF" stroke="{NAVY}" stroke-width="5"/>'
    return r + texto(90, y + 48, titulo, 38) + texto(90, y + 92, linea2, 34, GRIS)


s += fila(240, 'Dos bombas que se alternan', 'Manual o automática, por horas de marcha')
s += fila(372, 'Flotantes en MBTS (hasta 24 V)', 'Cisterna: no en seco · Tanque: lleno')
s += fila(504, 'Cada motor, su protección', 'Sobrecarga dedicada + diferencial 30 mA')
s += fila(636, 'Seccionador con candado', 'En el tablero y junto a la bomba')
s += fila(768, 'Cañería de acero al PE', 'El teflón aísla: puentes entre tramos')
s += mensaje(['La termomagnética sola', 'no protege al motor', 'contra sobrecarga.'], y=920, tam=40)
s += firma()
guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'blog.png')
