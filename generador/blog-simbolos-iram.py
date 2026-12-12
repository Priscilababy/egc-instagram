# -*- coding: utf-8 -*-
"""Portada del blog: símbolos IRAM 2010 Parte III para esquemas y unifilares (ficha 38)."""
import sys
from placa import *

s = encabezado('SÍMBOLOS IRAM', 'PARA UNIFILARES')


def fila(y, num, marca, aparato):
    r = f'<rect x="60" y="{y}" width="250" height="100" rx="14" fill="#FFF" stroke="{NAVY}" stroke-width="5"/>'
    r += texto(185, y + 64, num, 42, NAVY, 'middle')
    return r + texto(340, y + 44, marca, 40) + texto(340, y + 88, aparato, 34, GRIS)


s += texto(60, 300, 'La marca sobre el contacto dice qué es:', 36)
s += fila(340, '07-01-02', 'Cruz', 'interruptor automático')
s += fila(470, '07-01-03', 'Raya', 'seccionador')
s += fila(600, '07-01-01', 'Semicírculo', 'contactor')
s += mensaje(['El símbolo muestra la función,', 'no la forma del aparato.'], y=760, tam=40)
s += texto(60, 1000, '- Sirve para esquemas y unifilares', 34)
s += texto(60, 1050, '- No es para el plano de planta', 34)
s += firma('IRAM 2010 Parte III')
guardar(s, sys.argv[1] if len(sys.argv) > 1 else 'blog.png')
