# -*- coding: utf-8 -*-
"""Portada del blog: inspección periódica, plazos máximos (fichas 70 y 12)."""
import sys
from placa import *


def fila(y, anios, quien):
    s = f'<rect x="80" y="{y}" width="920" height="120" rx="16" fill="#F6F8FA" stroke="{NAVY}" stroke-width="4"/>'
    s += f'<rect x="80" y="{y}" width="230" height="120" rx="16" fill="{NAVY}"/>'
    s += texto(195, y + 78, anios, 50, '#FFFFFF', 'middle')
    s += texto(340, y + 76, quien, 40)
    return s


s = encabezado('INSPECCIÓN PERIÓDICA', 'CADA CUÁNTO SE REVISA')
s += texto(80, 290, 'Plazo máximo según el inmueble', 40, GRIS)
s += fila(330, '5 años', 'Vivienda')
s += fila(470, '3 años', 'Oficina, comercio, consorcio')
s += fila(610, '2 años', 'Pública concurrencia')
s += fila(750, '1 año', 'Riesgo incendio, médico')
s += mensaje(['Se mide PE, aislación ≥ 1 MΩ,', 'tierra y diferencial a 5 IΔn', 'Sin informe previo: todas las pruebas'], x=60, y=920, tam=40)
s += firma('AEA 90364-6')

guardar(s, sys.argv[1])
