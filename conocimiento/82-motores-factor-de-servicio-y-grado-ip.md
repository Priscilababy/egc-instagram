# 82 · Motores: factor de servicio (SF) y grado de protección IP

Referencia: `00-fuentes.md`, Lote 33.
Fuente: nota técnica de Motores DAFA (Argentina), "¿Qué son el Factor de Servicio y el Grado de Protección IP? Cómo seleccionar un motor eléctrico según sus condiciones de trabajo". Recibida el 2026-12-05.
Estado: **SECUNDARIA de confianza** (fabricante argentino de motores, contenido técnico revisado por profesionales). Normas citadas por la nota: IEC 60529 e IEC 60034-5 (no están en esta biblioteca).
Complementa: ficha 25 (alimentación y protección de motores), ficha 05 (sobrecarga dedicada), ficha 41 (IP e IK), ficha 08 (IP en semicubiertos e intemperie), ficha 37 (IP por zona en baños).

## 1. Factor de servicio (SF)

### Qué es
- Coeficiente que declara el **fabricante**. Indica cuánto puede operar el motor por encima de su potencia nominal.
- Vale solo en las condiciones que fija el fabricante.
- Valor numérico, en general igual o mayor que 1.
- SF 1,15 = capacidad adicional teórica del **15 %**.

### Fórmula
**Potencia asociada al SF = Potencia nominal × SF**

| Parámetro | Valor |
|---|---|
| Potencia nominal | 2 HP |
| Factor de servicio | 1,15 |
| Potencia resultante | 2,30 HP |
| Capacidad adicional teórica | 0,30 HP (15 %) |

### Cómo se interpreta
- El motor de 2 HP con SF 1,15 admite hasta 2,30 HP en las condiciones del fabricante.
- **No** tiene potencia nominal de 2,30 HP.
- **No** debe trabajar habitualmente por encima de 2 HP.
- El SF es un margen de diseño. No es potencia extra de uso libre.

### Condiciones que afectan el SF
- **Tensión de alimentación:** la variación respecto de la nominal cambia corriente, calentamiento y comportamiento.
- **Frecuencia:** debe ser la de diseño del motor.
- **Temperatura ambiente:** si supera la prevista, baja la disipación térmica.
- **Altitud:** a mayor altura, aire menos denso y menos refrigeración.
- **Ventilación:** ventilación deficiente u obstruida eleva la temperatura.
- **Carga:** sobrecargas, arranques frecuentes y cargas variables se evalúan según el régimen de servicio.
- Verificar siempre la placa de características y la documentación del motor.

### ¿Mayor SF es siempre mejor?
- No. El SF no reemplaza un dimensionamiento correcto.
- Trabajo sostenido sobre la potencia nominal:
  - Sube la temperatura de los bobinados.
  - Acelera el envejecimiento del aislamiento.
  - Cambia eficiencia, factor de potencia y velocidad.
- Si la demanda supera la potencia nominal: **elegir un motor de mayor potencia**. No depender del SF.

## 2. Grado de protección IP

### Qué es
- IP = Ingress Protection. Clasificación normalizada de la envolvente.
- Protege contra ingreso de sólidos y agua, y protege a las personas del acceso a partes peligrosas.
- Norma general: **IEC 60529**. Máquinas rotativas: **IEC 60034-5** (complemento).
- En la ficha 41 figura también la IRAM 2444 como equivalente nacional.

### Cómo se lee
- **IP + dos cifras.**
- Primera cifra: sólidos y acceso a partes peligrosas.
- Segunda cifra: agua con efectos perjudiciales.
- Cada cifra es un nivel con ensayo normalizado. No es porcentaje ni escala de calidad general.
- Ejemplo IP55: polvo en cantidad que no perjudica el funcionamiento + chorros de agua desde cualquier dirección.

### Tabla 1 · Primera cifra: sólidos
| Cifra | Protección |
|---|---|
| 0 | Sin protección específica |
| 1 | Objetos de 50 mm de diámetro o más |
| 2 | Objetos de 12,5 mm de diámetro o más |
| 3 | Objetos de 2,5 mm de diámetro o más |
| 4 | Objetos de 1 mm de diámetro o más |
| 5 | Protegido contra el polvo. Ingreso limitado que no perjudica el funcionamiento |
| 6 | Totalmente protegido contra el polvo (en condiciones de ensayo) |

### Tabla 2 · Segunda cifra: agua
| Cifra | Protección |
|---|---|
| 0 | Sin protección específica |
| 1 | Caída vertical de gotas |
| 2 | Gotas con inclinación de hasta 15° respecto de la vertical |
| 3 | Agua pulverizada hasta 60° respecto de la vertical |
| 4 | Salpicaduras desde cualquier dirección |
| 5 | Chorros de agua desde cualquier dirección |
| 6 | Chorros potentes de agua |
| 7 | Inmersión temporal en condiciones especificadas |
| 8 | Inmersión continua en condiciones especificadas |
| 9 | Chorros a alta presión y temperatura (según ensayo) |

- **Importante:** una cifra alta en un dígito no garantiza los niveles anteriores del otro dígito. Cada nivel tiene su propio ensayo.

### IP habituales en motores industriales
| Grado | Sólidos | Agua | Uso típico |
|---|---|---|---|
| IP54 | Polvo en cantidad perjudicial | Salpicaduras desde cualquier dirección | Polvo moderado y salpicaduras posibles |
| IP55 | Polvo en cantidad perjudicial | Chorros desde cualquier dirección | Exposición a chorros de agua |
| IP65 | Totalmente protegido contra el polvo | Chorros desde cualquier dirección | Mucho polvo y más protección al agua |

### Cómo elegir el IP según el ambiente
| Ambiente | Condición | Criterio |
|---|---|---|
| Sala de máquinas interior | Limpio y seco | Evaluar según instalación y equipo |
| Taller industrial | Partículas y polvo | Limitar ingreso de partículas perjudiciales |
| Industria alimenticia | Limpiezas periódicas y salpicaduras | Evaluar exposición al agua y procedimiento de lavado |
| Exterior | Lluvia y polvo | Protección contra polvo y agua, más clima |
| Lavado frecuente | Chorros durante la limpieza | Verificar que IP y ensayo coincidan con el lavado |

- No elegir solo comparando números. Analizar instalación real, limpieza, exposición al agua y recomendación del fabricante.

### Lo que el IP **no** garantiza
- Resistencia a la corrosión.
- Protección contra vapores o agentes químicos.
- Resistencia a condensación interna.
- Resistencia a temperatura ambiente elevada.
- Protección en atmósferas explosivas.
- Resistencia a impactos mecánicos (eso es IK, ver ficha 41).
- Estas condiciones piden especificaciones constructivas y protecciones adicionales.

## 3. SF e IP juntos
- SF: exigencia de carga respecto de la potencia nominal.
- IP: protección de la envolvente frente al ambiente.
- Evaluar los dos, más el resto de las condiciones. Nunca un dato aislado de la placa.

**Ejemplo 1 · Máquina de 2 HP en interior con polvo moderado**
- Verificar potencia nominal suficiente.
- Verificar que el SF declarado dé margen para la carga prevista.
- Verificar IP compatible con el polvo del lugar.

**Ejemplo 2 · Bomba en sector con limpieza con agua**
- Dimensionar la potencia.
- Verificar comportamiento ante la carga y SF declarado.
- Verificar IP compatible con la exposición al agua.
- Verificar materiales frente a humedad, corrosión y productos de limpieza.

## 4. Lista de verificación antes de elegir un motor
| Parámetro | Qué verificar |
|---|---|
| Potencia requerida | Potencia para accionar la máquina |
| Tensión y frecuencia | Compatibilidad con la alimentación disponible |
| Velocidad | RPM de la aplicación |
| Condiciones de carga | Constante, variable, picos y arranques |
| Factor de servicio | Valor declarado y condiciones del fabricante |
| Régimen de servicio | Tipo de funcionamiento y duración de ciclos |
| Grado IP | Polvo, agua y otros agentes |
| Temperatura ambiente | Temperatura del lugar |
| Altitud | Altura sobre el nivel del mar y efecto en la refrigeración |
| Montaje | Forma constructiva y disposición |
| Ventilación | Refrigeración y circulación de aire alrededor del motor |

## Avisos de uso
- **No nombrar la marca** en posteos ni en notas del blog. Usar los datos técnicos sin citar al fabricante.
- **SF:** si la placa no declara SF, no suponer un valor. Tomar SF = 1 (sin margen). El 1,15 de la nota es un ejemplo.
- **SF y cable:** el SF no cambia la regla de la ficha 25 (cable al 125 % de la corriente nominal). Para la sobrecarga, protección dedicada (fichas 05 y 25).
- **Motor monofásico en vivienda:** requisitos de 770.13.3 → ficha 05. Esta ficha no reemplaza la AEA.
- **IP en vivienda:** el IP exigido por la AEA en baños sale de la ficha 37; en semicubiertos e intemperie, de la ficha 08. La tabla de ambientes de esta ficha es orientativa, para industria.
- **Bombas en edificios:** la ficha 27 (tablero de bombas) + esta ficha para elegir el IP del motor.
- **Cifra 9 del agua:** la nota la incluye sin detalle de ensayo. No dar presión ni temperatura del ensayo sin la IEC 60529 en la mano.
- La nota original enlaza otras notas del mismo sitio (8 claves de selección, calentamiento de motores, vida útil, motores en altura). No están en esta biblioteca.
