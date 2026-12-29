# -*- coding: utf-8 -*-
# Placa comercial: tareas rápidas. Genera comerciales/posts/2027-01-02-1000-com-tareas-rapidas.jpg
from comercial import *

s = cabecera('LO DE SIEMPRE,', 'CON UN TOQUE.')
s += paso(1, 380, 'Abrís el presupuesto', 'Desde el celular, en la obra.')
s += paso(2, 545, 'Tocás la tarea', 'Los trabajos más comunes, a mano.')
s += paso(3, 710, 'Se suma sola', 'Sin escribir todo de nuevo.')
s += tilde(890, 'Tareas rápidas, dentro de EGC.')
s += cta()
s += pie()
salida(s, __file__)
