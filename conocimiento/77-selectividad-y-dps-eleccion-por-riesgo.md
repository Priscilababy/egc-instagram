# 77 · Selectividad de termomagnéticas y diferenciales, y elección del DPS por riesgo

Referencia: `00-fuentes.md`, Lote 32. Tablas de la AEA 90364-7-771 (2006) salvo aviso. El método de elección del DPS es de una guía de fabricante (IEC 61643-11).

## Selectividad entre termomagnéticas (5.4.4, pág. 96)
- Objetivo: ante una falla dispara **solo** la protección inmediatamente aguas arriba.
- Regla rápida para selectividad total: dos interruptores en serie con corrientes nominales en relación **≥ 2,5** y ajustes en relación **≥ 1,6**.
- Si no tienen retardo intencional, verificar con las **tablas de selectividad del fabricante**.
- Es una regla práctica. La AEA define selectividad total y parcial (ficha 26), pero esos números no figuran como norma en esta biblioteca.

## Selectividad entre diferenciales (5.4.4, pág. 96)
Hacen falta **las dos** condiciones:
1. **Sensibilidad:** el de aguas arriba tiene IΔn **al menos 2 veces** la del de aguas abajo. Se recomienda **3 veces**.
2. **Tiempo:** el de aguas arriba tarda **más** en disparar que el de aguas abajo, para cualquier corriente de falla. En la práctica: aguas arriba un diferencial **selectivo (S)** o retardado (ficha 05).

**Esquema típico de un edificio:**
- Circuitos terminales: **30 mA**.
- Entrada de los terminales (en los seccionales): **300 mA**.
- Salidas del tablero principal hacia los seccionales: **500 mA**.

**Error típico:**
- Entre 300 mA y 500 mA la relación es **1,67**. No cumple la regla de "al menos 2 veces". Para que haya selectividad, el de 500 mA tendría que ser selectivo y con relación 2 o más (por ejemplo, 300 mA S aguas abajo de 1 A S, o 100 mA aguas abajo de 300 mA S).
- Buen ejemplo de "MAL/BIEN" para enseñar la regla.

## DPS: ubicación y conexión (4.6.4, págs. 63-64)
- DPS de **clase II** (IEC 61643-11) en el **tablero principal**, **aguas arriba del diferencial**.
- Con su propia termomagnética de respaldo (la que indique el fabricante del DPS; ejemplo: 4 × 50 A curva C).
- Cable de conexión del DPS: **16 mm²** como regla general.
- Largo entre el DPS y su protección asociada: **nunca más de 50 cm**. Cuanto más corto, mejor.

## DPS: elección por riesgo (5.4.5, págs. 97-98)
**Riesgo de la carga: R = S + C + I**

| Factor | 1 | 2 | 3 |
|---|---|---|---|
| **S** · sensibilidad (tensión de impulso que soporta el equipo) | > 2,5 kV, categoría III-IV: tableros, aparamenta fija, motores, tomas | 1,5 a 2,5 kV: electrodomésticos (heladera, lavavajillas, microondas) | < 1,5 kV, categoría I-II: informática, TV, alarmas, electrónica |
| **C** · costo del equipo | bajo (< 1.500 €) | medio (1.500 a 15.000 €) | alto (> 15.000 €) |
| **I** · consecuencia de quedarse sin el equipo | ninguna | interrupción parcial de la actividad | interrupción total o pérdidas inaceptables |

**Corriente máxima de descarga (Imax, onda 8/20) del DPS:**

| R | I = 1 | I = 2 | I = 3 |
|---|---|---|---|
| 8 o 9 | 40 kA | 65 kA | 65 kA |
| 6 o 7 | 20 kA | 40 kA | 65 kA |
| ≤ 5 | 20 kA | 20 kA | 40 kA |

- Ejemplo: S = 1, C = 2, I = 1 → **R = 4** → **20 kA**.
- Si el edificio tiene **pararrayos**, el DPS de cabecera sube a **65 kA** (pág. 98).
- Los montos en euros son de la guía del fabricante. No traducirlos a pesos como si fueran norma.

## DPS: tensión máxima de servicio Uc según esquema (pág. 98)

| Conexión | TT | TN-S | TN-C | IT |
|---|---|---|---|---|
| Modo común (fase o neutro contra tierra) | ≥ 1,5 U0 | ≥ 1,1 U0 | ≥ 1,1 U0 | ≥ 1,732 U0 |
| Modo diferencial (fase contra neutro) | ≥ 1,1 U0 | ≥ 1,1 U0 | — | ≥ 1,1 U0 |

- U0 = tensión fase-neutro (230 V). En TT, un DPS entre fase y tierra necesita **Uc ≥ 345 V**.
- **No confundir** modo común / modo diferencial con los DPS **Tipo 1 / Tipo 2 / Tipo 3** (clases de ensayo de IEC 61643-11).

## Avisos para posteos
- Las fichas 05 y 24 dicen que la biblioteca no tenía clases, Up ni ubicación del DPS. Esta ficha agrega un **método de diseño**: ubicación aguas arriba del diferencial, cable corto (≤ 50 cm) y elección de Imax por riesgo. Citarlo como "criterio de diseño", no como "lo exige la AEA".
- Para vivienda, la AEA 770 2026 trae novedades de DPS que esta biblioteca no tiene en texto completo (ficha 49). No mezclar.
