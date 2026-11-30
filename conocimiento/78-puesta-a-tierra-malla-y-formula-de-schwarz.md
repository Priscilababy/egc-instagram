# 78 · Puesta a tierra con malla y jabalinas: cálculo por la fórmula de Schwarz

Referencia: `00-fuentes.md`, Lote 32. Tablas de la AEA 90364-7-771 (2006) salvo aviso. El método es de la IRAM 2281-1, que no está en esta biblioteca.

## Ejemplo de diseño: malla de 9 jabalinas (págs. 30 y 75-77)
- Esquema **TT**: tierra de servicio (neutro de la distribuidora) y tierra de protección (masas) eléctricamente independientes.
- Para asegurar el TT, la toma de tierra de protección se aleja de la de servicio más de **10 veces el radio equivalente** de la mayor (pág. 76; ver ficha 33).
- **Malla de 20 × 20 m** con **9 jabalinas** separadas **10 m o más**, en el patio.
- La malla llega a la **barra principal de tierra (BPT)** del tablero principal. La BPT es también la **barra equipotencial principal**.
- A la BPT van todos los PE: masas, tableros, bornes de tierra de tomas, cajas, caños, bandejas y canalizaciones metálicas.
- Jabalinas: cobre-acero IRAM 2309, **2 m** de largo, **5/8"**.
- Cabeza de la jabalina a **0,50 m bajo el nivel del suelo** (según IEC 60305, pág. 77).
- Cable de la malla y bajada a la BPT: **cobre desnudo de 50 mm²**, enterrado a **0,50 m** (cálculo en ficha 76).
- Unión cable-jabalina con **morsa** y **caja de inspección** a nivel del suelo en cada jabalina (pág. 78).
- Si la bajada del pararrayos es de mayor sección, la malla usa esa sección (pág. 78).

## Valores límite usados (pág. 107)
- AEA 90364-7-771 (2006): tierra de protección **≤ 40 Ω**. Recomienda **< 10 Ω** para la tierra del pararrayos.
- Para vivienda, el valor vigente es el de la AEA 770 2026: **≤ 100 Ω** con las condiciones de las fichas 49, 50 y 52 (ver sección siguiente).

## Relación con la AEA 770 edición 2026 (≤ 100 Ω)
- **100 Ω es un máximo.** La malla del ejemplo da unos **0,55 Ω**: cumple con muchísimo margen. No hay que cambiar nada por ese límite.
- Condición del TT: **Ra × IΔn ≤ 24 V** (ficha 05). Con 0,55 Ω y un diferencial de 300 mA da 0,17 V. Cumple aun con 500 mA.
- También cumple el 40 Ω de la 771 (2006) y la recomendación de menos de 10 Ω para la tierra del pararrayos.
- **Una sola jabalina ya alcanzaría los 100 Ω en ese suelo.** Estimación usual para una jabalina: R ≈ ρ / (2π × L) × ln(4L / d). Con ρ = 20 Ω·m, L = 2 m y d = 14,6 mm da unos **10 Ω**.
- La malla grande se justifica por el **pararrayos**, la superficie del edificio y la equipotencialidad, no por el límite de 100 Ω.
- **Punto a revisar: la independencia del TT.** Las tierras de servicio y de protección deben estar separadas más de 10 veces el radio equivalente (ficha 33). Una malla grande tiene un radio equivalente grande.
- Aproximación usual para una malla: r ≈ √(A / π). Con 400 m² da unos 11 m. Habría que alejarla más de unos **110 m** de la tierra de servicio más cercana. La Tabla 771.3.II solo trae jabalinas: confirmar este valor con un profesional.
- Si no se logra esa distancia, las tierras quedan unidas de hecho. Según la IRAM 2379 el esquema sigue siendo TT, pero sin la independencia que pide la AEA (ficha 72). En ese caso lo define el profesional a cargo.

## Fórmula de Schwarz (IRAM 2281-1, págs. 107-110)
La resistencia de una malla con jabalinas es **menor** que cada parte sola, pero **mayor** que las dos en paralelo.

**R = (R1 × R2 − R12²) / (R1 + R2 − 2 × R12)**
- R1 = resistencia de la malla (conductores horizontales).
- R2 = resistencia de todas las jabalinas.
- R12 = resistencia mutua entre malla y jabalinas.

**R1 = ρ / (π × l1) × [ ln(2 × l1 / h'') + K1 × l1 / √A − K2 ]**
**R2 = ρ / (2 × n × π × l2) × [ ln(8 × l2 / d2) − 1 + 2 × K1 × (l2 / √A) × (√n − 1)² ]**
**R12 = ρ / (π × l1) × [ ln(2 × l1 / l2) + K1 × l1 / √A − K2 + 1 ]**

Datos:
- ρ = resistividad del suelo (Ω·m).
- l1 = largo total de cable de la malla (m). l2 = largo de una jabalina (m).
- h = profundidad de la malla (m). **h'' = √(d1 × h)**. d1 = diámetro del cable de la malla (m).
- A = área de la malla (m²). n = número de jabalinas. d2 = diámetro de la jabalina (m).
- K1 y K2 = constantes de forma. Salen de las figuras F4 y F5 de la IRAM 2281-1 según la relación de lados a/b y la profundidad.

**Ejemplo (recalculado):**
- ρ = 20 Ω·m (greda, precipitaciones normales). l1 = 120 m (6 tramos de 20 m). l2 = 2 m. h = 0,5 m. d1 = 0,008 m → h'' = 0,063 m. A = 400 m². n = 9. d2 = 0,0146 m. a/b = 1 → K1 = 1,32 y K2 = 5,5.
- R1 = **0,57 Ω**. R2 = **1,25 Ω**. R12 = **0,44 Ω**.
- **R = (0,57 × 1,25 − 0,44²) / (0,57 + 1,25 − 2 × 0,44) = 0,55 Ω**.
- La fórmula es una **estimación**. La IRAM 2281-1 pide **medir** la resistencia en obra (pág. 110; ver fichas 32, 34 y 70).

## Resistividad del suelo (Tabla 771-C.VIII, pág. 289)

| Suelo | Valor más probable | Lluvias normales (> 500 mm/año) | Lluvias escasas (< 500 mm/año) | Aguas subterráneas salinas |
|---|---|---|---|---|
| Aluvial y arcillas livianas | 5 Ω·m | — | — | 1 a 5 |
| Arcillas | 10 | 5 a 20 | 10 a 100 | 3 a 10 |
| Greda | 20 | 10 a 20 | 50 a 300 | 3 a 10 |
| Tierra calcárea porosa | 50 | 30 a 100 | 50 a 300 | 3 a 10 |
| Arenisca porosa | 100 | 30 a 300 | > 1000 | 10 a 30 |
| Cuarzos y caliza compacta | 300 | 100 a 1000 | > 1000 | 30 a 100 |
| Pizarras arcillosas | 1000 | 300 a 3000 | > 1000 | 30 a 100 |
| Granito | 1000 | 300 a 3000 | > 1000 | 30 a 100 |
| Pizarras rajadizas, rocas ígneas | 2000 | > 1000 | > 1000 | 30 a 100 |

- Sirve para **estimar**. El valor real se mide con el método de Wenner (ficha 32).

## Avisos para posteos y para la app
- Calculadora posible: resistencia de una malla con jabalinas por Schwarz. Pedir K1 y K2 o fijarlos para mallas cuadradas a 0,5 m (1,32 y 5,5) con aviso.
- Mensaje para obra: "la cuenta da una idea; el valor que vale es el medido".
- No publicar "hay que llegar a 10 Ω" como exigencia general para la tierra de protección.
