# -*- coding: utf-8 -*-
"""Posteo 2026-12-04 · MAL/BIEN: tablero lleno y sin nombres vs. reserva del 20 % y circuitos identificados.
Fuente: conocimiento/09 (770.16.4, ed. 2017) y 50 (ed. 2026: más precisión en reserva e identificación)."""
import sys
from placa import *

X0, MOD = 90, 90  # inicio del riel y ancho de un módulo de 18 mm (esquemático)


def aparato(x, Y, nombre):
    """Aparato bipolar de 2 módulos: dos palancas."""
    return (f'<rect x="{x}" y="{Y+100}" width="170" height="160" rx="12" fill="#F6F8FA" stroke="{NAVY}" stroke-width="4"/>'
            f'<rect x="{x+42}" y="{Y+122}" width="26" height="62" rx="6" fill="{NAVY}"/>'
            f'<rect x="{x+102}" y="{Y+122}" width="26" height="62" rx="6" fill="{NAVY}"/>'
            + texto(x + 85, Y + 238, nombre, 40, ancla='middle'))


def rotulo(x, Y, t, color=NAVY, fondo='#FFF6D6'):
    return (f'<rect x="{x}" y="{Y+275}" width="170" height="58" rx="8" fill="{fondo}" stroke="{color}" stroke-width="3"/>'
            + texto(x + 85, Y + 316, t, 32, color, 'middle'))


def panel(Y, mal):
    color = ROJO if mal else VERDE_OK
    fondo = '#FFF5F5' if mal else '#F3FBF5'
    s = f'<rect x="50" y="{Y}" width="980" height="370" rx="24" fill="{fondo}" stroke="{color}" stroke-width="5"/>'
    s += chip(80, Y + 20, 'MAL' if mal else 'BIEN', color)
    s += texto(210 if mal else 240, Y + 64, 'LLENO Y SIN NOMBRES' if mal else 'RESERVA Y CON NOMBRES', 40, color)
    # riel DIN
    s += f'<rect x="70" y="{Y+165}" width="940" height="30" fill="#B8C0CA"/>'
    if mal:
        for i, n in enumerate(['ID', 'IT', 'IT', 'IT', 'IT']):
            x = X0 + 2 * MOD * i
            s += aparato(x, Y, n) + rotulo(x, Y, '?', ROJO, '#FFF')
    else:
        for i, (n, r) in enumerate([('ID', '30 mA'), ('IT', 'LUCES'), ('IT', 'TOMAS'), ('IT', 'AIRE')]):
            x = X0 + 2 * MOD * i
            s += aparato(x, Y, n) + rotulo(x, Y, r)
        x = X0 + 2 * MOD * 4
        s += (f'<rect x="{x}" y="{Y+100}" width="170" height="160" rx="12" fill="#FFF" stroke="{VERDE_OK}" '
              f'stroke-width="4" stroke-dasharray="14 10"/>'
              + texto(x + 85, Y + 192, 'LIBRE', 40, VERDE_OK, 'middle'))
        s += rotulo(x, Y, '20 %', VERDE_OK, '#FFF')
    return s


s = encabezado('¿TABLERO SIN LUGAR', 'PARA UN CIRCUITO MÁS?')
s += panel(210, True)
s += panel(600, False)
s += mensaje(['Dejá 20 % de reserva libre', 'y cada circuito con su nombre'], y=1000)
s += firma('AEA 90364-7-770')

salida = sys.argv[1] if len(sys.argv) > 1 else '2026-12-04-tablero-reserva.png'
guardar(s, salida)
