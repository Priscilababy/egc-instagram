# -*- coding: utf-8 -*-
# Placa comercial: funciona sin conexión. Genera comerciales/posts/2026-12-03-1900-com-sin-conexion.jpg
from comercial import *

s = cabecera('¿OBRA SIN SEÑAL?', 'EGC FUNCIONA IGUAL.')
s += paso(1, 380, 'Trabajás sin conexión', 'En la obra, aunque no haya señal.')
s += paso(2, 545, 'Cargás lo que necesitás', 'Sin esperar a tener datos.')
s += paso(3, 710, 'Se sincroniza solo después', 'Cuando vuelve la conexión.')
s += tilde(890, 'La señal no te frena el trabajo.')
s += cta()
s += pie()
salida(s, __file__)
