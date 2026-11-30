# 74 · Proyecto eléctrico paso a paso: método, típicos por local y planilla por circuito

Referencia: `00-fuentes.md`, Lote 32. Tablas de la AEA 90364-7-771 (2006) salvo aviso.

## Puntos desactualizados a corregir
- La norma general de inmuebles es la **771** (o la 770 en vivienda). La 701 es solo baños, cocinas y lavaderos (ficha 37).
- Diferencial **clase AC**: desde la AEA 770 edición 2026 es no apto en viviendas (fichas 49 y 50). En obra nueva usar tipo A o el que corresponda.
- Las normas de tableros IEC 60439 fueron reemplazadas por la serie IEC 61439 (la 770 2026 la menciona, ficha 49).
- Los ejemplos usan 3 × 380 / 220 V. La tensión normalizada hoy es 3 × 400 / 230 V (IEC 60038). Los resultados cambian poco.

## Orden de trabajo de un proyecto
1. Relevar necesidades con los usuarios y ver instalaciones parecidas.
2. Dividir el edificio en **sectores** (por planta y por zona).
3. Fijar los **típicos** de cada local: bocas, tomas, iluminación.
4. Ubicar la acometida cerca del transformador de la distribuidora (pág. 10).
5. Ubicar y dimensionar tableros: principal → seccionales → terminales.
6. Calcular cargas, potencia máxima simultánea y grado de electrificación.
7. Calcular corriente, sección y caída de tensión de cada circuito (ficha 75).
8. Calcular cortocircuito y elegir protecciones (fichas 76 y 77).
9. Elegir canalizaciones, bandejas y gabinetes (ficha 80).
10. Diseñar la puesta a tierra (ficha 78) y el pararrayos (ficha 79).
11. Prever la corrección del factor de potencia (ficha 81).
12. Armar el listado de materiales (pág. 87).

## Típicos por local (págs. 11-18)
Son **criterios de diseño**, no requisitos de la AEA. Los lux salen del Manual AADL Tomo II.

| Local | Bocas de iluminación | Lux promedio | Tomas (boca doble 2×10 A+T a 0,4 m) |
|---|---|---|---|
| Aula | 1 cada 7,5 m², mínimo 2 | 500 | 2 en la pared del pizarrón (una a 0,4 m y otra a 1,8 m para proyector), 2 en la pared opuesta, 1 en cada pared restante |
| Oficina | 1 cada 9 m², mínimo 1 | 500 | 1 cada 9 m², mínimo 2 |
| Pasillo, escalera, rampa | 1 cada 5 m de largo o en cada descanso | — | — |
| Hall | 1 cada 9 m² | 200 | 1 cada 18 m², mínimo 1 |
| SUM | 1 cada 9 m² | 300 | 1 cada 9 m², mínimo 2 |
| Comedor | 1 cada 18 m² | 200 | 1 cada 6 m², mínimo 2 |
| Biblioteca | 1 cada 9 m² | 400 | 1 cada 9 m², mínimo 2 |
| Baño | 1 cada 18 m² | 100 | 2 bocas cerca de la puerta |
| Depósito | 1 cada 9 m² | 100 | 1 cada 18 m², mínimo 1 |
| Taller metalmecánica | según cálculo | 500 | mono y trifásicas según máquinas |
| Taller carpintería y hojalatería | según cálculo | 300 | mono y trifásicas según máquinas |

- Ventiladores de techo: van en el circuito de iluminación. Cada uno cuenta como una boca (pág. 11).
- Computadoras: circuito de **tensión estabilizada (ATE)**, máximo 15 bocas dobles, tomas **rojos** (págs. 11-12).
- Talleres: circuito aparte para extractores (pág. 18).
- Iluminación: cálculo con software (DIALux) o con el método del Manual AADL Tomo II. El software da más exactitud (pág. 39).

## Alturas y distancias usadas (págs. 36-37)
- Llaves junto a la puerta: caja a **1,1 m** del piso y a **0,15 m o menos** del marco.
- Tomas: **0,4 m** del piso.
- Tomas sobre mesada: **0,1 m o más** por encima de la mesada.
- Tomas de máquinas en talleres: **4P+T** (IRAM-IEC 60309) a **1 m** del piso.
- Edición 2026 de la 770 para vivienda: tomas a 0,20 m o más del piso, 0,15 m sobre mesada, llaves a 1,10 m y a 0,25 m del marco (ficha 50). Para vivienda, usar esos valores.

## Tipos de circuito usados (pág. 90)
- **IUG:** iluminación de uso general. Potencia de la simulación lumínica más ventiladores.
- **TUG:** tomas de uso general. **2200 VA por circuito** cuando no se conocen las cargas.
- **TUE:** tomas de uso especial. Solo en talleres, con la carga real.
- **ACU:** alimentación de carga única (aire acondicionado de oficinas).
- **ATE:** alimentación de tensión estabilizada. 2200 VA por circuito.
- **OCE:** circuitos de máquinas de taller (planillas 1 y 4).

## Grado de electrificación de un edificio (pág. 90)
- Sale de la Tabla 771.8.IV con superficie y potencia máxima simultánea.
- Más de 150 m² y más de 12,2 kVA → grado **Superior**.
- Cantidad de "locales" = potencia total ÷ 12,2 kVA. Con ese número se toma el coeficiente de simultaneidad de la Tabla 771.9.III. Se aplica en los tableros terminales.
- Ejemplo: un edificio de unos 4300 m² de planta con talleres necesitó un transformador de **200 kVA** (pág. 91).

## Codificación de tableros (págs. 20-21)
- **T.P.1:** tablero principal.
- **T.S.B.E:** Tablero Seccional, planta Baja, sector Este.
- **T.T.A.O.2:** Tablero Terminal, planta Alta, sector Oeste, número 2.
- La sigla dice qué tablero es y dónde está. Sirve para planos y para rotular en obra.

## Condiciones ambientales y de uso (pág. 91, Tablas 771.11.I y II)
- Ambiente normal en Argentina: AA4 (−5 a 40 °C), AB4, AD1, AQ2 (descargas atmosféricas indirectas), entre otras.
- Ejemplo de edificio educativo: BA4 (personas instruidas), BC3 (contacto frecuente con tierra), BD3 (alta densidad, evacuación fácil), BE2 (riesgo de incendio).
- Con alta densidad de personas y riesgo de incendio conviene usar cables **libres de halógenos** y canalizaciones no propagantes de llama (págs. 35 y 46).

## Planilla de cálculo por circuito (págs. 293-307)
Cada circuito lleva una fila con estas columnas. Sirve como modelo para una calculadora:
- Tablero, circuito, locales, número de bocas, fase.
- Potencia máxima simultánea (VA) y corriente (A).
- Sección de fase y de PE (mm²), resistencia (Ω/km).
- Corriente máxima de cortocircuito (kA).
- Longitud del circuito y **longitud máxima de actuación** (m): largo hasta el cual la protección dispara por cortocircuito. Sale de tablas del fabricante.
- Caída de tensión (%).
- Termomagnética y diferencial elegidos.
- Ejemplo recalculado y correcto: TUG de 2200 VA → 10 A, 2,5 mm², 18 m, ΔU = 1,54 %, termomagnética C 2 × 16 A, diferencial 2 × 25 A 30 mA.
