# -*- coding: utf-8 -*-
"""Posteo 2026-12-21 · Tablero seccional: qué lleva en la cabecera (CÓMO SE CONECTA)."""
import sys
from placa import *

s = encabezado('TABLERO SECCIONAL', 'QUÉ LLEVA EN LA CABECERA')

def aparato(x, y, w, h, lineas, borde=NAVY, grosor=4, tam=40):
    r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#FFF" stroke="{borde}" stroke-width="{grosor}"/>'
    n = len(lineas); paso = tam + 8
    y0 = y + h/2 - (n - 1) * paso / 2 + tam * 0.36
    for i, l in enumerate(lineas):
        r += texto(x + w/2, y0 + i * paso, l, tam, NAVY, 'middle')
    return r

# ── Tablero principal ──
s += f'<rect x="45" y="215" width="990" height="140" rx="16" fill="#F6F8FA" stroke="{NAVY}" stroke-width="4"/>'
s += texto(70, 278, 'TABLERO', 36) + texto(70, 322, 'PRINCIPAL', 36)

# ── Línea seccional ──
s += cable([(540, 335), (540, 535)], CAST)
s += cable([(660, 335), (660, 535)], CEL)
s += cable_pe([(900, 335), (900, 545)])
s += texto(70, 425, 'LÍNEA SECCIONAL', 34, GRIS)

s += aparato(440, 235, 320, 100, ['IT BIPOLAR'])
s += f'<rect x="840" y="235" width="120" height="100" rx="10" fill="#FFF" stroke="{VERDE}" stroke-width="4"/>'
s += texto(900, 303, 'PE', 48, VERDE, 'middle')

# ── Tablero seccional ──
s += f'<rect x="45" y="455" width="990" height="590" rx="16" fill="#F6F8FA" stroke="{NAVY}" stroke-width="4"/>'
s += texto(70, 515, 'TABLERO', 36) + texto(70, 559, 'SECCIONAL', 36)

# Barras internas: fase y neutro desde la salida de la cabecera
s += cable([(540, 635), (540, 665)], CAST)
s += cable([(190, 735), (190, 665), (580, 665)], CAST)
s += cable([(660, 635), (660, 700)], CEL)
s += cable([(310, 735), (310, 700), (700, 700), (700, 735)], CEL)
# Fase al circuito 2 con salto sobre el neutro (no hay conexión)
s += (f'<path d="M580,665 V676 A24,24 0 0 1 580,724 V735" fill="none" stroke="{CAST}" '
      f'stroke-width="{W}" stroke-linejoin="round"/>')

# Entre ID e IT, y salidas
for cx in (250, 640):
    s += cable([(cx-60, 835), (cx-60, 865)], CAST) + cable([(cx+60, 835), (cx+60, 865)], CEL)
    s += cable([(cx-60, 945), (cx-60, 985)], CAST) + cable([(cx+60, 945), (cx+60, 985)], CEL)
s += cable_pe([(900, 625), (900, 985)])

# Cabecera (destacada)
s += aparato(400, 535, 400, 100, ['CORTE GENERAL', 'BIPOLAR'], AMARILLO, 8)
s += f'<rect x="840" y="545" width="120" height="80" rx="10" fill="#FFF" stroke="{VERDE}" stroke-width="4"/>'
s += texto(900, 603, 'PE', 48, VERDE, 'middle')

# Circuitos
for cx, nombre in ((250, 'IUG'), (640, 'TUG')):
    s += aparato(cx-150, 735, 300, 100, ['ID 30 mA', 'TIPO A'], tam=36)
    s += aparato(cx-150, 865, 300, 80, ['IT BIPOLAR'], tam=36)
    s += texto(cx, 1025, nombre, 36, NAVY, 'middle')
s += texto(900, 1025, 'PE', 36, VERDE, 'middle')

s += mensaje(['Cabecera: corte general', 'bipolar, fase y neutro.'], y=1058)
s += firma('AEA 90364-7-770')

salida = sys.argv[1] if len(sys.argv) > 1 else 'cabecera.png'
guardar(s, salida)
