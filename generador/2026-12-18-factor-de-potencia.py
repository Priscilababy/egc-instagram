# -*- coding: utf-8 -*-
"""Factor de potencia explicado simple (posteo del 2026-12-18). Formato: CONCEPTO / CÓMO SE CALCULA."""
import sys
from placa import *

P_C = '#1E8E48'   # potencia activa
Q_C = '#E07B00'   # potencia reactiva
S_C = NAVY        # potencia aparente

s = encabezado('FACTOR DE POTENCIA', 'EXPLICADO SIMPLE')

# Triángulo de potencias
x0, y0, x1, y1 = 110, 615, 560, 315
s += f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="{P_C}" stroke-width="14" stroke-linecap="round"/>'
s += f'<line x1="{x1}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{Q_C}" stroke-width="14" stroke-linecap="round"/>'
s += f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{S_C}" stroke-width="14" stroke-linecap="round"/>'
s += f'<rect x="{x1-36}" y="{y0-36}" width="36" height="36" fill="none" stroke="{GRIS}" stroke-width="4"/>'
s += f'<path d="M{x0+130},{y0} A130,130 0 0 0 {x0+107},{y0-74}" fill="none" stroke="{NAVY}" stroke-width="5"/>'
s += texto(x0 + 150, y0 - 22, 'φ', 44)
s += texto((x0 + x1) / 2, y0 + 55, 'P · activa (W)', 36, P_C, 'middle')
s += texto(x1 + 22, 430, 'Q', 40, Q_C)
s += texto(x1 + 22, 475, 'reactiva', 34, Q_C)
s += texto(x1 + 22, 515, '(VAr)', 34, Q_C)
s += texto(150, 420, 'S · aparente', 36, S_C)
s += texto(150, 462, '(VA)', 36, S_C)

# Fórmula y lectura
s += f'<rect x="750" y="300" width="280" height="110" rx="16" fill="#F6F8FA" stroke="{NAVY}" stroke-width="4"/>'
s += texto(890, 372, 'cos φ = P / S', 40, NAVY, 'middle')
s += texto(770, 480, '1 = ideal', 34, P_C)
s += texto(770, 560, 'Motores y', 32, Q_C)
s += texto(770, 598, 'bobinas lo bajan', 32, Q_C)

# Ejemplo de corriente
s += texto(60, 745, 'Misma carga útil: 2200 W a 220 V', 38)
filas = [('cos φ 1', 10, '10 A'), ('cos φ 0,8', 12.5, '12,5 A'), ('cos φ 0,5', 20, '20 A')]
for i, (et, amp, t) in enumerate(filas):
    y = 775 + 68 * i
    s += texto(60, y + 42, et, 36)
    largo = int(amp * 25)
    s += f'<rect x="300" y="{y}" width="{largo}" height="54" rx="10" fill="{AMARILLO if i else P_C}"/>'
    s += texto(300 + largo + 20, y + 42, t, 38)
s += texto(60, 1010, 'I = P / (U × cos φ)', 36, GRIS)

s += mensaje(['Bajo cos φ: más corriente', 'por el mismo trabajo útil.'], y=1035, tam=38)
s += firma('Conceptos de electrotecnia')

salida = sys.argv[1] if len(sys.argv) > 1 else 'factor.png'
guardar(s, salida)
