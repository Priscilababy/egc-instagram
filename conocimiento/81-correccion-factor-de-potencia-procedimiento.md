# 81 · Corrección del factor de potencia: medición, batería automática y programación del regulador (PFC UTN, Escuela Técnica N° 6)

Fuente: la misma de la ficha 74 (PFC UTN FRCU, 2018). Puntos 4.11 y 5.9 (págs. 82-86 y 118-123).
Estado: **SECUNDARIA de confianza**. La parte de equipos sigue el catálogo de un fabricante. Complementa la ficha 28.
Aplica a edificios con motores y tarifa con cargo por energía reactiva. En una vivienda no se usa batería de capacitores.

## Qué es (5.9.1, pág. 118)
- Las cargas inductivas (motores, transformadores) desfasan la corriente respecto de la tensión. El ángulo es φ.
- **cos φ = potencia activa (kW) / potencia aparente (kVA)**.

## Para qué sirve corregirlo (5.9.2, pág. 118)
- Evitar **recargos** de la distribuidora por energía reactiva.
- Liberar **potencia disponible** en el transformador y los cables.
- Bajar la **corriente**: permite secciones menores para la misma potencia activa.
- Bajar las **pérdidas** por calentamiento (efecto Joule).
- Bajar la **caída de tensión** aguas arriba del punto donde se conecta la batería.

## Cómo se dimensiona cuando no se conocen las cargas (5.9.5, págs. 121-122)
1. Poner en marcha la instalación.
2. Medir con un **analizador de redes** en el tablero principal durante **7 días o más**, en época de actividad normal (pág. 121). El punto 4.11.3 (pág. 83) dice 15 días: el texto no es coherente. Usar "una semana como mínimo".
3. Registrar: potencia activa, potencia reactiva, cos φ y **distorsión armónica** (THD) de tensión y de corriente.
4. Con la potencia activa (kW), el cos φ medido y el cos φ objetivo, sacar de una tabla el coeficiente. **Potencia de la batería (kVAr) = kW × coeficiente**.
5. Elegir el tipo de equipo según los armónicos (abajo).

**Seguridad para conectar el analizador (pág. 121):**
- Revisar el instrumento: continuidad de los fusibles con multímetro y aislación con megóhmetro. El proyecto pide 1000 Ω/V. Para la instalación, el mínimo vigente es otro (ficha 70).
- Usar los elementos de protección personal.
- Verificar **ausencia de tensión** en el punto de conexión y seccionar aguas arriba.
- Respetar la **secuencia de fases** que indica el instrumento al colocar pinzas de tensión y de corriente.
- Dejar el equipo en un lugar sin riesgo para las personas.
- Al terminar, desconectar y bajar los datos a una PC.

## Fórmula del coeficiente (no está en el proyecto)
- La tabla del proyecto equivale a: **coeficiente = tan φ1 − tan φ2**. φ1 = ángulo actual. φ2 = ángulo objetivo.
- Ejemplo: de cos φ 0,80 a 0,95 → tan φ1 = 0,750 y tan φ2 = 0,329 → coeficiente **0,421**. 100 kW × 0,421 = **42 kVAr**.
- Es la relación trigonométrica estándar. Se agrega para que la app pueda calcularla sin tabla.

## Tipo de equipo según armónicos (pág. 123)
- **Gh / Sn**: Gh = potencia total de cargas no lineales (variadores, soldadoras inverter, fuentes). Sn = potencia del transformador.
- Gh / Sn **menor que 15 %**: equipo **estándar**.
- Gh / Sn **entre 15 y 50 %**: equipo con **filtro de rechazo** de armónicos (el fabricante lo llama "SAH").
- Gh / Sn **mayor que 50 %**: **filtros pasivos o activos**.
- Criterio de un fabricante. Sirve para orientar.

## Equipo automático (5.9.3, pág. 119)
- **Regulador:** mide el cos φ y conecta o desconecta escalones para acercarse al objetivo.
- **Contactores:** conectan cada escalón de capacitores.
- **Capacitores:** aportan la energía reactiva.
- **Transformador de corriente (TI):** lee la corriente de **toda** la instalación (pág. 119).
- La tensión la toma la propia batería al conectarse.
- Batería con **interruptor automático** en cabecera.

## Programación del regulador (5.9.4, pág. 120)
Datos a cargar en la puesta en marcha:
- El **cos φ objetivo**.
- La relación **C/K**: corriente reactiva del primer escalón vista en el secundario del TI.

**C/K = Q1 / (√3 × U × RTI)**
- Q1 = potencia reactiva del primer escalón (VAr).
- U = tensión entre fases (V).
- RTI = relación del TI (por ejemplo 400/5 = 80).
- Ejemplo de cálculo (no está en el proyecto): Q1 = 10 kVAr, U = 400 V, TI 400/5 → C/K = 10 000 / (1,732 × 400 × 80) = **0,18 A**.

## Avisos para posteos y para la app
- Calculadora posible: **kVAr necesarios** con kW, cos φ actual y cos φ objetivo.
- Calculadora posible: **C/K** del regulador.
- La ficha 28 dice que "mayor consumo de energía" es impreciso. Mantener el criterio: corregir el cos φ baja **corriente, pérdidas y recargos**; no baja la energía activa que consume la máquina.
