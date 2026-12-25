# -*- coding: utf-8 -*-
# Placa comercial: clientes y obras. Genera comerciales/posts/2026-12-29-1900-com-clientes-y-obras.jpg
from comercial import *

s = cabecera('CADA CLIENTE,', 'CON TODO LO SUYO.')
s += paso(1, 380, 'Sus presupuestos', 'Lo que le cotizaste, a mano.')
s += paso(2, 545, 'Sus obras y saldos', 'Qué hiciste y qué falta cobrar.')
s += paso(3, 710, 'Sus protocolos', 'Los de puesta a tierra, con el resto.')
s += tilde(890, 'Todo en un solo lugar.')
s += cta()
s += pie()
salida(s, __file__)
