# -*- coding: utf-8 -*-
"""Posteo 2026-12-11 · Doble aislación (clase II): qué significa el doble cuadrado y cuándo no lleva PE.
Formato comparativo CONEXIÓN: aparato clase I (masa al PE) vs. aparato clase II (sin PE)."""
import sys
from placa import *


def doble_cuadrado(cx, cy, lado=110, color=NAVY):
    """Símbolo de clase II (IEC 60417-5172): dos cuadrados concéntricos."""
    a, b = lado, lado * 0.52
    return (f'<rect x="{cx-a/2}" y="{cy-a/2}" width="{a}" height="{a}" fill="none" stroke="{color}" stroke-width="9"/>'
            f'<rect x="{cx-b/2}" y="{cy-b/2}" width="{b}" height="{b}" fill="none" stroke="{color}" stroke-width="9"/>')


def simbolo_tierra(cx, cy, color=VERDE):
    return (f'<g stroke="{color}" stroke-width="7" stroke-linecap="round">'
            f'<line x1="{cx}" y1="{cy-30}" x2="{cx}" y2="{cy}"/>'
            f'<line x1="{cx-30}" y1="{cy}" x2="{cx+30}" y2="{cy}"/>'
            f'<line x1="{cx-19}" y1="{cy+13}" x2="{cx+19}" y2="{cy+13}"/>'
            f'<line x1="{cx-8}" y1="{cy+26}" x2="{cx+8}" y2="{cy+26}"/></g>')


def panel(Y, clase2):
    color = VERDE_OK
    s = f'<rect x="50" y="{Y}" width="980" height="370" rx="24" fill="#F6F8FA" stroke="{NAVY}" stroke-width="4"/>'
    s += chip(75, Y + 20, 'CLASE II' if clase2 else 'CLASE I', NAVY, 38)
    s += texto(330, Y + 64, 'sin PE en el aparato' if clase2 else 'la masa va al PE', 38, color if clase2 else VERDE)
    # Toma (siempre con PE de la instalación)
    s += caja(80, Y + 100, 290, 245, 'TOMA', 34)
    yf, yn, yp = Y + 200, Y + 255, Y + 310
    for yy, t, c in ((yf, 'F', CAST), (yn, 'N', CEL_TXT), (yp, 'PE', VERDE)):
        s += texto(330, yy + 12, t, 36, c, 'end')
    # Aparato
    titulo = 'APARATO'
    s += caja(640, Y + 100, 360, 245, titulo, 34)
    s += cable([(370, yf), (640, yf)], CAST) + cable([(370, yn), (640, yn)], CEL)
    s += borne(370, yf, CAST) + borne(370, yn, CEL) + borne(370, yp, VERDE)
    s += borne(640, yf, CAST) + borne(640, yn, CEL)
    if clase2:
        s += doble_cuadrado(820, Y + 250, 120)
        s += texto(505, yp + 12, 'no se usa', 32, GRIS, 'middle')
    else:
        s += cable_pe([(370, yp), (640, yp)]) + borne(640, yp, VERDE)
        # carcasa metálica
        s += (f'<rect x="700" y="{Y+190}" width="270" height="130" rx="12" fill="#C9CFD7" stroke="#5B6573" stroke-width="5"/>')
        s += texto(835, Y + 245, 'carcasa', 34, NAVY, 'middle') + texto(835, Y + 288, 'metálica', 34, NAVY, 'middle')
        s += cable_pe([(640, yp), (700, yp)])
    return s


s = encabezado('DOBLE AISLACIÓN', 'CLASE II: CUÁNDO NO LLEVA PE')
s += panel(212, False)
s += panel(597, True)
s += mensaje(['Aparato clase II: no se conecta al PE.',
              'La instalación igual lleva PE',
              'en todas las bocas y diferencial 30 mA.'], x=50, y=982, tam=38)
s += firma()

salida = sys.argv[1] if len(sys.argv) > 1 else '2026-12-11-doble-aislacion.png'
guardar(s, salida)
