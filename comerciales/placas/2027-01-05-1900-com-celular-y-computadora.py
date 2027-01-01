# -*- coding: utf-8 -*-
# Placa comercial: celular y computadora. Genera comerciales/posts/2027-01-05-1900-com-celular-y-computadora.jpg
from comercial import *

s = cabecera('CELULAR EN LA OBRA,', 'COMPU EN LA OFICINA.')
s += paso(1, 380, 'Cargás en la obra', 'Desde el celular, en el momento.')
s += paso(2, 545, 'Seguís en la oficina', 'En la computadora, más cómodo.')
s += paso(3, 710, 'Todo en la misma cuenta', 'Tus datos, sincronizados.')
s += tilde(890, 'Sin pasar nada de un lado al otro.')
s += cta()
s += pie()
salida(s, __file__)
