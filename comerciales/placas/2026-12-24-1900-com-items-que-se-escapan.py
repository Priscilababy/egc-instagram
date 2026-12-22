# -*- coding: utf-8 -*-
# Placa comercial: ítems que se escapan. Genera comerciales/posts/2026-12-24-1900-com-items-que-se-escapan.jpg
from comercial import *

s = cabecera('LO QUE NO ANOTÁS', 'SALE DE TU GANANCIA.')
s += paso(1, 380, 'La visita', 'Tu tiempo y tu viaje también cuestan.')
s += paso(2, 545, 'La canalización a la vista', 'Más material y más horas.')
s += paso(3, 710, 'Los imprevistos', 'Siempre aparece algo en la obra.')
s += tilde(890, 'En EGC los sumás como ítems.')
s += cta()
s += pie()
salida(s, __file__)
