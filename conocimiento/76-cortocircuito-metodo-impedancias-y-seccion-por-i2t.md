# 76 · Corriente de cortocircuito por el método de las impedancias y sección por esfuerzo térmico (PFC UTN, Escuela Técnica N° 6)

Fuente: la misma de la ficha 74 (PFC UTN FRCU, 2018). Puntos 5.4.1 (págs. 93-95), 5.7.2 (págs. 103-106) y planilla 5 (págs. 303-306).
Estado: **SECUNDARIA de confianza**. Tablas de la AEA 90364-7-771 (2006).
Sirve para edificios con transformador propio o cercano. En una vivienda chica, la AEA 770 parte de un valor fijo de cortocircuito (hasta 10 kA, ficha 05).

## Método de las impedancias (5.4.1, págs. 93-95)
Se suman por separado las resistencias (R) y las reactancias (X) desde la fuente hasta el punto de falla.

**1. Red de media tensión aguas arriba del transformador**
- **Z0 = U² / Scc**. U = tensión compuesta en vacío. Scc = potencia de cortocircuito de la red (la da la distribuidora).
- En 13,2 kV el autor toma R0 / Z0 = 0,2. Entonces **R0 = 0,2 Z0** y **X0 = 0,98 Z0**.

**2. Transformador**
- **ZT = ucc × U² / Sn**. ucc = tensión de cortocircuito en por unidad (dato de placa). Sn = potencia del transformador.
- **RT = Pcc × U² / Sn²**. Pcc = pérdidas en el cobre (catálogo).
- **XT = √(ZT² − RT²)**.

**3. Cables**
- R y X por km del catálogo, multiplicados por el largo.

**4. Corriente de cortocircuito en cada punto**
- Trifásica: **Icc = (U / √3) / Z total**. Z total = √(ΣR² + ΣX²) hasta ese punto.
- Punto A: bornes del transformador (red + transformador).
- Punto B: entrada del tablero principal (A + cable de acometida).
- Punto N: cada circuito terminal (B + todos los cables hasta ahí).
- Monofásica: se suma la impedancia del neutro (ZLN): **Icc = (U / √3) / (ZN + ZLN)**.

**Regla de elección:** el **poder de corte** de cada termomagnética debe ser **mayor** que la Icc máxima donde se instala (pág. 95).

## Resultados del proyecto (planilla 5, transformador de 200 kVA)
- Entrada del seccional más cercano (34 m de 95 mm²): **5,39 kA**. La planilla 3 lista ese mismo cable como 70 mm²: el proyecto no es coherente en ese dato.
- Seccionales con 16 mm² a 26-89 m: entre **1,3 y 3,1 kA**.
- Terminales alimentados con 2,5 mm² a 16-29 m: entre **0,62 y 0,74 kA**.
- Conclusión práctica: la corriente de cortocircuito **baja rápido con el largo y la sección chica**. Un terminal lejano tiene poca Icc.
- Por eso importa la **longitud máxima de actuación** de la planilla 1: si el cable es muy largo, la Icc no alcanza para el disparo magnético.

## Sección mínima por esfuerzo térmico (5.7.2.1, pág. 103)
**S ≥ I × √t / k**
- S = sección (mm²). I = corriente de falla (A). t = tiempo de desconexión (s).
- k = factor del material y la aislación. Ejemplos del proyecto: **143** cobre con XLPE; **115** cobre con PVC; **153** cobre desnudo en condiciones normales.

**Ejemplo del proyecto · barra de tierra:** I = 3428 A, t = 0,01 s, k = 143 → **S ≥ 2,4 mm²**.
**Ejemplo del proyecto · cable de la malla:** I = 3428 A, t = 0,1 s, k = 115 → **S ≥ 9,4 mm²**.

**Observaciones a estos ejemplos:**
- El autor toma t = 0,01 s, que en la Tabla 771.18.I es para TT con 230 V < U0 ≤ 400 V. Con U0 = 220 V corresponde la columna 120-230 V: **0,06 s** en TT. Con 0,06 s y k = 143 da S ≥ 5,9 mm².
- Para tiempos menores que 0,1 s la fórmula adiabática pierde precisión. Para esos casos conviene usar la energía I²t que deja pasar la protección (dato del fabricante).
- En TT la corriente de falla a tierra queda limitada por las resistencias de tierra. Usar la Icc del transformador es una hipótesis conservadora.
- Para el cable de la malla toma k = 115 (cable de línea con PVC), aunque los cables del proyecto son XLPE (k = 143).

## Tiempos máximos de desconexión, circuitos terminales (Tabla 771.18.I, pág. 103)

| Esquema | 50-120 V ca | 120-230 V ca | 120-230 V cc | 230-400 V ca | 230-400 V cc |
|---|---|---|---|---|---|
| TN | 0,4 s | 0,2 s | 5 s | 0,06 s | 0,2 s |
| TT | 0,2 s | 0,06 s | 0,2 s | 0,01 s | 0,02 s |

- Valores de la 771 (2006). Para vivienda, ver fichas 05 y 50.

## Sección del conductor de tierra (Tabla 771-C.II, pág. 106)
- Si es del mismo material que la línea: igual a S hasta 16 mm²; **16 mm²** entre 16 y 35; **S/2** arriba de 35.
- Si es de otro material: multiplicar por **k1 / k2** (k1 del cable de línea, k2 del de protección).
- Ejemplo del proyecto: línea de 120 mm², malla de cobre desnudo → S = (115 / 153) × 120 / 2 = **45,1 mm²** → adopta **50 mm²**.
- k del cobre desnudo (Tabla 771-C.VII): **224** visible en área restringida (500 °C), **153** condiciones normales (200 °C), **131** con riesgo de incendio (150 °C).

## Avisos para posteos y para la app
- Calculadora posible: Icc en un punto con datos del transformador y de los cables. Mostrar la fórmula y pedir datos de placa.
- Mensaje para obra: "la térmica tiene que cortar la Icc del lugar". En vivienda: poder de corte según ficha 05.
- No publicar "2,4 mm² alcanza para la barra de tierra" sin las observaciones de arriba.
