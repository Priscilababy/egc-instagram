# -*- coding: utf-8 -*-
# Placa comercial: presupuesto rápido. Genera comerciales/posts/2026-12-08-1900-com-presupuesto-rapido.jpg
from comercial import *

s = cabecera('¿TARDÁS DOS DÍAS', 'EN PRESUPUESTAR?')
s += paso(1, 380, 'Lo armás en la obra', 'Desde el celular, aun sin señal.')
s += paso(2, 545, 'Sale un PDF prolijo', 'Con tu logo y tu matrícula.')
s += paso(3, 710, 'Lo mandás por WhatsApp', 'Antes de irte de la obra.')
s += tilde(890, 'Llegás primero que la competencia.')
s += cta()
s += pie()
salida(s, __file__)
