# -*- coding: utf-8 -*-
# Placa comercial: listas de precios. Genera comerciales/posts/2026-12-31-1900-com-listas-de-precios.jpg
from comercial import *

s = cabecera('TUS LISTAS,', 'DESDE EXCEL.')
s += paso(1, 380, 'Lista de Electricidad', 'Ya viene cargada en EGC.')
s += paso(2, 545, 'Tus propias listas', 'Las sumás a la que ya está.')
s += paso(3, 710, 'La planilla del proveedor', 'La importás desde Excel.')
s += tilde(890, 'Presupuestás con tus listas.')
s += cta()
s += pie()
salida(s, __file__)
