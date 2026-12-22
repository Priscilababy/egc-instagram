# -*- coding: utf-8 -*-
# Placa comercial: qué incluye el precio. Genera comerciales/posts/2026-12-26-1000-com-que-incluye-el-precio.jpg
from comercial import *

s = cabecera('"PENSÉ QUE ESO', 'ESTABA INCLUIDO."')
s += paso(1, 380, 'Qué incluye el precio', 'Escrito en el PDF del presupuesto.')
s += paso(2, 545, 'Qué no incluye', 'También escrito, antes de empezar.')
s += paso(3, 710, 'El cliente lo lee', 'Le llega el PDF por WhatsApp.')
s += tilde(890, 'Menos discusiones después.')
s += cta()
s += pie()
salida(s, __file__)
