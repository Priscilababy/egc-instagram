# 79 · Pararrayos: cuándo hace falta y qué nivel de protección (PFC UTN, Escuela Técnica N° 6)

Fuente: la misma de la ficha 74 (PFC UTN FRCU, 2018). Puntos 4.10 y 5.8 (págs. 79-81 y 111-117).
Estado: **SECUNDARIA, método antiguo**. Usa el cálculo de frecuencia de rayos de normas anteriores (tablas C-1 a C-4 y eficiencia E). La norma argentina vigente de protección contra rayos es la **AEA 92305** (serie IEC 62305), que usa un análisis de riesgo distinto y **no** está en esta biblioteca.
Usar esta ficha para **explicar conceptos**, no para dimensionar un pararrayos hoy.

## ¿Hace falta pararrayos? (5.8.1, págs. 111-114)
Se instala si **Nd > Nc**.

**Nd · rayos directos esperados por año**
- **Nd = Ng × Ae × 10⁻⁶** (rayos por año).
- Ng = densidad de rayos a tierra del lugar (rayos/km²/año). Sale del **mapa isoceráunico** de Argentina. En San José (Entre Ríos) el proyecto toma **8**.
- **Ae = a × b + 6 × H × (a + b) + 9 × π × H²** (m²). Es el área equivalente: el edificio "atrae" rayos de una zona mayor que su planta.
- a y b = lados del edificio (m). H = altura (m).

**Nc · rayos aceptados por año**
- **Nc = 3 × 10⁻³ / (C2 × C3 × C4 × C5)**.

| Coeficiente | Valores |
|---|---|
| **C2** · construcción (estructura / techo) | estructura metálica con techo metálico 0,5; estructura y techo comunes 1; metálica con techo común 1; común con techo metálico 1; si la estructura o el techo es inflamable, 2 a 3 |
| **C3** · contenido | sin valor o no inflamable 0,5; valor común 2; gran valor o inflamable 5; excepcional, explosivo 10 |
| **C4** · ocupación | no ocupada 0,5; normalmente ocupada 3; evacuación difícil o riesgo de pánico 7 |
| **C5** · consecuencias en el entorno | sin necesidad de continuidad 1; con necesidad de continuidad 5; varias consecuencias 10 |

**Ejemplo del proyecto (recalculado):**
- Edificio de 62 × 70 m y 10 m de alto → Ae = 4340 + 7920 + 2827 = **15 087 m²**.
- Nd = 8 × 15 087 × 10⁻⁶ = **0,12 rayos por año** (uno cada 8 años, aproximadamente).
- Escuela: C2 = 1, C3 = 2, C4 = **7** (riesgo de pánico), C5 = 1 → Nc = 3 × 10⁻³ / 14 = **0,0002**.
- 0,12 > 0,0002 → **hace falta pararrayos**.

## Nivel de protección (5.8.2.1, pág. 115)
- **Eficiencia requerida: E = 1 − Nc / Nd**. Ejemplo: 1 − 0,0002 / 0,12 = **0,998**.

| Nivel | Eficiencia E |
|---|---|
| I + medidas complementarias | E > 0,98 |
| I | 0,95 < E ≤ 0,98 |
| II | 0,90 < E ≤ 0,95 |
| III | 0,80 < E ≤ 0,90 |
| IV | 0 < E ≤ 0,80 |

- Resultado del proyecto: **nivel I + medidas complementarias**.
- Corriente de cresta del rayo de diseño: 200 kA (nivel I), 150 kA (II), 100 kA (III-IV).

## Instalación elegida (págs. 79-81 y 115-117)
- Pararrayos **con dispositivo de cebado** (activo) sobre el punto más alto (SUM), a **16 m** del suelo: 6 m sobre el techo.
- Radio de cobertura necesario: **66 m** (hasta la esquina más lejana).
- Bajada: **cobre de 50 mm²**, hilos de 1,7 mm o más (IEC 62561-2).
- Si la bajada es de mayor sección que la malla de tierra, la malla toma esa sección (ficha 78).
- Por estar a **más de 10 m**, lleva **baliza** roja de señalización (pág. 81).

## Advertencias
- Los pararrayos con dispositivo de cebado tienen norma IRAM propia (IRAM 2426, citada en el listado de materiales). La serie IEC 62305 no los incluye. Antes de publicar sobre "pararrayos activos", verificar la posición de la AEA 92305.
- El mapa isoceráunico y los coeficientes C2-C5 son de normas reemplazadas. No presentarlos como "lo que pide la norma hoy".
- DPS cuando hay pararrayos: ficha 77.

## Avisos para posteos
- Tema útil y seguro: "¿Por qué un edificio atrae rayos de un área mayor que su techo?" (fórmula de Ae).
- Tema útil y seguro: "La bajada del pararrayos va a tierra, y esa tierra se une a la de la instalación".
- No dar valores de Ng de memoria. Si se cita uno, decir de qué mapa sale.
