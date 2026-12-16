Para calcular caños, cables y cajas a partir del plano se ubican en la planta el tablero, las bocas, las llaves y las tomas, se trazan las cañerías desde el tablero y se mide cada tramo. El largo de caño es el tramo horizontal más las subidas y bajadas a cada caja; el largo de cable es el largo de cada tramo multiplicado por la cantidad de conductores que pasan por él. Con eso, más el conteo de cajas, curvas y accesorios, sale la lista de materiales.

## El método paso a paso

Un manual de capacitación de Córdoba propone este método (no es la norma, pero sirve para cualquier vivienda):

- **Ubicar en planta** el medidor, el tablero, las bocas de luz, las tomas, las llaves y el número de circuito de cada boca.
- **Trazar las cañerías** desde el tablero: primero a la boca de techo de cada ambiente y de ahí a las llaves y las tomas.
- **Medir cada tramo horizontal** sobre el plano, con la escala del plano o con las cotas.
- **Sumar las subidas y bajadas** a cada caja.
- **Largo de caño** = tramo horizontal + subidas + bajadas.
- **Largo de cable** = largo del tramo × cantidad de conductores que pasan por ese tramo.
- **Contar** las cajas por tipo, las curvas, los conectores o boquillas, las llaves y las tomas.
- **Armar la tabla resumen** con cantidad, precio unitario y monto.

Si no tenés plano, se miden los ambientes en el lugar y se arma un croquis con las cotas reales. No hace falta que esté en escala, pero sí que respete la proporción entre largos y anchos.

## Las alturas para calcular subidas y bajadas

Para sumar los tramos verticales, el manual usa alturas de cálculo: salida alta a 2,20 m, llaves y tomas a media altura a 1,10 m, tomas bajas a 0,30 m y tablero a 1,10 m. Son **valores para computar**, no reglas de montaje.

En obra mandan las alturas de la reglamentación. Según la AEA 90364-7-770 edición 2026, las tomas van a **20 cm o más** del piso, las tomas sobre mesada a **15 cm o más** de la mesada y las llaves a **1,10 m** de alto. Si en tu obra las cajas quedan a otra altura, usá la altura real en el cómputo.

## Cuántos cables pasan por cada tramo

Acá es donde más se equivoca el cómputo. Antes de multiplicar, definí qué conductores van en cada tramo y su sección:

- **Todos los conductores de un circuito, incluido el PE, van en el mismo caño** (AEA 90364-7-770).
- El **conductor de protección** recorre toda la instalación desde la barra de tierra, **incluidas las cajas y bocas sin tomacorriente**. También llega a la caja de la llave.
- Secciones mínimas (AEA 90364-7-770, Tabla 770.11.I): IUG 1,5 mm²; TUG y TUE 2,5 mm²; alimentación y retornos de llaves 1 mm²; PE 2,5 mm².

Por eso conviene sumar el cable **por sección y por color**, no como un total único.

Además, la norma pide dejar al menos **0,1 m de cable** en cada caja: sumá ese sobrante por caja y por conductor.

## Ejemplo práctico: un dormitorio

Supongamos un dormitorio con losa a 2,60 m de alto (dato del ejemplo, no de la norma). El circuito IUG sale del tablero, a 1,10 m, sube a la losa, recorre 6 m hasta la boca de techo y de ahí baja a la llave, que está a 1,5 m de distancia horizontal y a 1,10 m de alto.

**Tramo 1, tablero a boca de techo:**

- Caño: 6 m horizontales + subida de 2,60 − 1,10 = 1,50 m. Total: **7,50 m**.
- Conductores: fase y neutro de 1,5 mm², y PE de 2,5 mm².
- Cable: 7,50 m de fase, 7,50 m de neutro y 7,50 m de PE.

**Tramo 2, boca de techo a llave:**

- Caño: 1,5 m horizontales + bajada de 2,60 − 1,10 = 1,50 m. Total: **3 m**.
- Conductores: alimentación de la llave, retorno y PE.
- Cable: 3 m de alimentación, 3 m de retorno (en un color no reservado) y 3 m de PE.

A eso se le suma el sobrante en cada caja. Después se repite lo mismo con el circuito de tomas, que va en **otro caño**: en obra nueva, la edición 2026 pide un circuito de uso general por canalización.

## Qué caño y qué caja elegir

- **Diámetro mínimo** (AEA 90364-7-770, 770.10.3.8.4): 13 mm interiores en circuitos terminales (RL16, RS16, RSP16 o RP16) y 15 mm en circuitos principales o seccionales.
- **Llenado:** si el caso no está en las tablas, los cables con su aislación no ocupan más del **35 %** de la sección interior del caño.
- **Caño corrugado por dentro:** se elige la medida inmediata superior. El ejemplo de la norma: dos cables de 2,5 mm² más PE van en RS16 / RP16 si el caño es liso, y en RS19 / RP20 si es corrugado por dentro.
- **Tipo de caño (edición 2026):** caños según IRAM 62386. El corrugado liviano (código 23) es solo para construcción en seco; en mampostería, códigos 33 o 44.

Para las cajas, el control es de volumen. Volumen útil (Tabla 770.10.X): rectangular 5 × 10, 120 cm³; cuadrada 10 × 10, 200 cm³; octogonal grande, 120 cm³; octogonal chica, 75 cm³. Por cada cable que pasa o deriva (Tabla 770.10.XI): 1,5 mm², 6 cm³; 2,5 mm², 8,5 cm³; 4 mm², 12 cm³. Por dispositivo (Tabla 770.10.XII): llave 1P de 6 a 25 cm³; toma de 10 A de 18 a 38 cm³; toma de 20 A de 32 a 40 cm³.

Se suman cables y dispositivos y se compara con el volumen útil.

## Curvas y cajas de paso

- **Máximo 3 curvas** entre bocas, cajas o gabinetes. Si el recorrido necesita más, va una caja en el medio.
- En tramos rectos sin derivación, **una caja de paso cada 15 m** como mínimo.
- Recorridos **ortogonales**: tramos verticales y horizontales, paralelos a las aristas. Nada de caños en diagonal por la pared.
- **Sin empalmes ni derivaciones dentro de los caños.**

## Errores comunes en obra

- Computar solo los tramos horizontales y quedarse corto de caño y de cable en las subidas y bajadas.
- Olvidar el PE en los tramos a las llaves y en las cajas sin toma.
- Sumar todo el cable como una sola sección, cuando hay 1, 1,5 y 2,5 mm² en la misma obra.
- Meter varios circuitos de uso general en el mismo caño en una obra nueva.

## Preguntas frecuentes

**¿Las alturas de 2,20 m, 1,10 m y 0,30 m son las de la norma?** No. Son alturas de cálculo de un manual de capacitación. Las de montaje salen de la AEA 90364-7-770.

**¿El PE se cuenta en todos los tramos?** Sí. Todos los conductores de un circuito, incluido el PE, van en el mismo caño, y el PE recorre todas las cajas y bocas, también las que no tienen toma.

**¿Cuántos cables entran en una caja?** Depende del volumen útil de la caja y de lo que hay adentro. Sumás el volumen de cada cable según su sección y el del dispositivo, y lo comparás con el volumen útil de la Tabla 770.10.X.

## Cómo te ayuda EGC

En EGC cargás los circuitos y la app te ayuda con la sección del cable, la termomagnética y la caída de tensión de cada uno. Probá la [calculadora AEA de EGC](https://egc.globalepika.net.ar/calculadora-seccion-cable/) antes de pasar el cómputo al presupuesto.

## Fuentes

- AEA 90364-7-770, edición 2017: 770.10.3.1 (tendido y curvas), 770.10.3.6.2 (cajas de paso), 770.10.3.8.1 (colocación de cables), 770.10.3.8.2 (circuitos en el mismo caño), 770.10.3.8.4 y Tablas 770.10.X a 770.10.XII (caños y cajas), Tabla 770.11.I (secciones mínimas).
- AEA 90364-7-770, edición 2026: canalizaciones independientes en obra nueva, caños IRAM 62386 (códigos 23, 33 y 44), alturas de tomas y llaves.
- *Manual del Instalador Electricista · Categoría III*, Fundación Relevando Peligros, Córdoba, 2020: método de cómputo desde el plano y alturas de cálculo (TP 1).
- Fichas de la base de conocimiento técnico de EGC.
