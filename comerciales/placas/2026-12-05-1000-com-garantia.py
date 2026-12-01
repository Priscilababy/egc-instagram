# -*- coding: utf-8 -*-
# Placa comercial: constancia de garantía. Genera comerciales/posts/2026-12-05-1000-com-garantia.jpg
from comercial import *

s = cabecera('LA GARANTÍA,', 'POR ESCRITO.')
s += paso(1, 380, 'Elegís el plazo', '6 meses, 1 año o 2 años.')
s += paso(2, 545, 'Una por cada trabajo', 'Cada obra con su constancia.')
s += paso(3, 710, 'El cliente la tiene escrita', 'Nada queda "de palabra".')
s += tilde(890, 'Claro para vos y para tu cliente.')
s += cta()
s += pie()
salida(s, __file__)
