# 75 · Corriente de motores, sección y caída de tensión: fórmulas y ejemplos (PFC UTN, Escuela Técnica N° 6)

Fuente: la misma de la ficha 74 (PFC UTN FRCU, 2018). Memoria de cálculo, puntos 5.3 y 5.4.2 (págs. 91-96), planillas 1 y 4 (págs. 293-302).
Estado: **SECUNDARIA de confianza**. Base normativa: AEA 90364-7-771 (2006). En vivienda, los límites y tablas son los de la 770 (ficha 04).

## Exigencias para elegir la sección (5.3.1, pág. 92)
- El cable no debe pasar su temperatura máxima.
- Debe durar con la corriente de servicio normal.
- **Caída de tensión máxima** en circuitos terminales: **3 %**.
- Circuitos de motores: **5 %** en régimen y **15 %** en el arranque.
- Recomendación del proyecto para líneas seccionales: **1 %** como máximo (pág. 93).
- Secciones mínimas (Tabla 771.13.I): línea principal 4 mm²; seccional 2,5; iluminación 1,5; tomas 2,5; PE 2,5. Coinciden con la 770 (ficha 04).

## Corriente admisible corregida (5.3.2, pág. 92)
- Las tablas de cables están a **40 °C** de ambiente.
- Corriente admisible corregida = admisible de tabla × factor de temperatura × factor de agrupamiento.
- Factor de temperatura (Tabla 771.16.II.a): con 35 °C, **1,08** (PVC) o **1,05** (XLPE/EPR). Con 45 °C: 0,91 (PVC) o 0,96 (XLPE).
- El autor usa **35 °C** para Entre Ríos, según IRAM 11603 (zonas bioambientales). Fuera de su zona, verificar la temperatura de diseño.
- Factor de agrupamiento (Tabla 771.16.IV), una capa en bandeja perforada: 1 circuito 1,00; 2 → 0,88; 3 → 0,82; 4 → 0,77; 6 → 0,73; 9 → 0,72. Agrupados en caño o embutidos: 2 → 0,80; 3 → 0,70; 4 → 0,65; 6 → 0,57; 9 → 0,50.

## Caída de tensión (5.3.4, pág. 92)
**ΔU = k × I × L × (R cos φ + X sen φ)**
- k = **2** en monofásico; k = **√3** en trifásico.
- I = corriente de línea (A). L = largo del circuito (km si R y X están en Ω/km).
- R y X = resistencia y reactancia del cable (Ω/km, del catálogo).
- ΔU % = ΔU / tensión × 100. Monofásico: sobre 220 V. Trifásico: sobre 380 V.
- Se calcula con **toda la carga en el extremo más lejano** (criterio conservador). En talleres se calculó máquina por máquina.
- Si no verifica, subir una sección.

**Ejemplos recalculados de la planilla 1 (cos φ = 1, X despreciable):**
- TUG 2200 VA → 10 A. Cable 2,5 mm² (9,4 Ω/km). L = 18 m. ΔU = 2 × 10 × 0,018 × 9,4 = 3,38 V → **1,54 %**.
- IUG 309 VA → 1,40 A. Cable 1,5 mm² (15,4 Ω/km). L = 15,5 m. ΔU = 0,67 V → **0,30 %**.

## Corriente de un motor trifásico (planilla 4, págs. 300-302)
- Potencia eléctrica absorbida: **Pe (kW) = Pm (HP) × 0,746 / η**.
- Corriente nominal: **In = Pe / (√3 × U × cos φ)**.
- Corriente de arranque directo: **Ia = In × (Ia/In)**, con Ia/In de la placa o del catálogo (entre 4,9 y 6,7 en el proyecto).
- Ejemplo: motor de 2 HP, η = 0,79, cos φ = 0,86, 380 V → Pe = 1,89 kW → In = **3,33 A** → Ia (5,5 ×) = 18,3 A.
- Ejemplo: plegadora de 10 HP, η = 0,868, cos φ = 0,87 → Pe = 8,58 kW → In = **15,0 A** → Ia (6,7 ×) = 100 A. Caída en el arranque: 6,0 % (menor que 15 %: verifica).
- Soldadoras y cortadora de plasma: se cargan por potencia eléctrica de placa, sin arranque.

**Valores típicos de la planilla 4 (orientativos, para estimar sin placa):**

| Potencia | η | cos φ | In a 380 V | Ia/In |
|---|---|---|---|---|
| 1 HP | 0,712 | 0,87 | 1,83 A | 4,9 |
| 2 HP | 0,790 | 0,86 | 3,33 A | 5,5 |
| 3 HP | 0,805 | 0,85 | 4,96 A | 5,6 |
| 5,5 HP | 0,845 | 0,86 | 8,57 A | 6,2 |
| 7,5 HP | 0,856 | 0,86 | 11,5 A | 6,5 |
| 10 HP | 0,868 | 0,87 | 15,0 A | 6,7 |

- Siempre manda la **placa del motor**. Esta tabla es solo para presupuestar.

## Protección contra sobrecarga (5.4.2, pág. 95)
- **ID < IN < IC**: corriente de proyecto < nominal de la termomagnética < admisible del cable.
- **IDS ≤ 1,45 × IC**: IDS es la corriente de disparo seguro en 1 h (In ≤ 63 A) o 2 h (In > 63 A).
- Es la misma regla de la ficha 04 (IB ≤ In ≤ Iz; I2 ≤ 1,45 Iz). Con termomagnéticas IEC 60898-1 la segunda queda cumplida.

## Errores detectados en la planilla 4 (pág. 300)
- Taller de hojalatería: la columna "total Pe" de la amoladora (16,16 kW) y de la sierra (24,74 kW) es errónea. Lo correcto es 1,05 y 2,78 kW (una máquina de cada una). El total del taller da unos 12,4 kW, no 49,49 kW.
- No copiar esos totales.

## Avisos para posteos y para la app
- La fórmula de ΔU sirve para una **calculadora de caída de tensión** (mono y trifásica).
- Con la tabla de motores se puede estimar la corriente de una máquina por HP. Aclarar siempre "valor típico; verificar la placa".
- Para vivienda, citar los límites de caída de la 770 (ficha 04), no los de este proyecto.
