Un termotanque eléctrico se puede instalar dentro del baño, pero no en cualquier lugar ni de cualquier forma. La AEA 90364-7-701 lo admite en la **zona 2** y en la **zona 3**, siempre con **conexión fija** (sin ficha ni tomacorriente), con un grado de protección acorde a la zona y con diferencial de 30 mA como máximo en el circuito. En la zona 0 no se puede instalar nada.

## Por qué el baño tiene reglas propias

La AEA 90364-7-770, la sección de viviendas, remite a la AEA 90364-7-701 para todo lo que se instala en baños, cocinas y lavaderos (770.7.1 e). La 701 se aplica a los locales con bañera, ducha (con o sin receptáculo), hidromasaje, bidé o lavatorio, y por extensión a cocinas y lavaderos.

La 701 divide el local en zonas según la distancia al agua, y para cada zona dice qué aparatos se pueden poner, con qué grado de protección y cómo se alimentan.

## Las zonas del baño, en pocas palabras

Así define las zonas la 701 (701.30):

- **Zona 0:** el interior de la bañera o del receptáculo de la ducha, la parte que se llena de agua sin derramar. En una ducha sin receptáculo, una altura de 10 cm sobre el piso con la misma superficie que la zona 1.
- **Zona 1:** sobre la bañera o el receptáculo, desde el piso terminado hasta 225 cm sobre el punto más alto del fondo, o hasta la salida de agua más alta si está más arriba. En planta, el contorno de la bañera o del receptáculo con duchador fijo, y 120 cm desde la conexión del flexible si el duchador es móvil. En una ducha sin receptáculo, 60 cm desde la flor si el duchador es fijo.
- **Zona 2:** una franja de **60 cm** de ancho por fuera de la zona 1, desde el piso hasta el cielorraso.
- **Zona 3:** todo el resto del local.

Ojo: las **mamparas móviles no limitan las zonas**, y una mampara fija de menos de 225 cm sobre el fondo de la bañera tampoco.

## Dónde puede ir el termotanque

La 701 dice qué aparatos se admiten en cada zona (701.55):

- **Zona 0:** no se instala nada que no sea un aparato normalizado para esa zona, en muy baja tensión de seguridad. Un termotanque no va.
- **Zona 1:** solo aparatos con conexión fija y aptos para esa zona según su fabricante. Si un equipo queda sobre la bañera, la alimentación tiene que entrar vertical desde arriba u horizontal por detrás del equipo (701.512.3). Si el manual del modelo no dice que es apto para zona 1, no va ahí.
- **Zona 2:** la 701 nombra expresamente a los **calentadores de agua instantáneos o acumulativos** entre los aparatos admitidos, siempre con **conexión fija**.
- **Zona 3:** cualquier aparato, con conexión fija o con ficha y toma. En el termotanque, la ficha queda descartada por otra regla.

En la práctica, lo más prolijo es ubicarlo en la zona 2 o en la zona 3: fuera de la vertical de la bañera o de la ducha, y respetando la franja de 60 cm.

## Grado de protección según la zona

El equipo tiene que tener un grado IP que corresponda a la zona donde queda montado (701.512.2):

- Zona 1: **IPX5** como mínimo.
- Zona 2: **IPX4** como mínimo (IPX5 en baños públicos o donde se limpia con chorros de agua).
- Zona 3: **IPX1** como mínimo (IPX5 en baños públicos o con chorros de agua).

La segunda cifra del IP es la protección contra el agua. Se lee en la placa o en el manual del equipo.

## Conexión fija: nada de ficha y toma

Para los calentadores acumulativos, la 701 es directa: el termotanque va **sin ficha ni tomacorriente**. El cable entra al aparato con una conexión que no se puede alcanzar sin herramienta, como pide la cláusula 25.1 de la IEC 60335-2-21 (701.55.7).

Además, el equipo tiene que cumplir la IEC 60335-1 y la IEC 60335-2-21, con **resistencias recubiertas**. En los calentadores instantáneos (hasta 15 litros) rige la IEC 60335-2-35, y están **prohibidos** los de resistencia desnuda en contacto con el agua (701.55.6).

Hay una razón de obra para la conexión fija: en el baño, las llaves y los tomacorrientes de 220 V solo se pueden poner en la zona 3 (701.512.4). Un toma "atrás del termotanque", dentro de la zona 2, no cumple.

## El circuito y el diferencial

La 701 exige un **diferencial de 30 mA o menos en todos los circuitos terminales del local** (701.412.5). Coincide con la regla general de la 770: todos los circuitos terminales llevan diferencial de 30 mA como máximo, sin retardo (770.14.2.3). En obra nueva, la edición 2026 de la 770 pide diferencial **tipo A** como mínimo: el tipo AC ya no es apto. En instalaciones existentes, el cambio del AC al tipo A se recomienda, no es obligatorio de inmediato.

El tipo de circuito sale de la **corriente del equipo**, no de los litros (TUG hasta 10 A, TUE hasta 20 A, o ACU si es un solo equipo sin derivaciones). Lo más ordenado es darle un circuito exclusivo. En monofásico, la termomagnética es bipolar con los dos polos protegidos. El detalle de la sección y la térmica está en la nota [qué circuito y qué protección lleva un termotanque eléctrico](https://egc.globalepika.net.ar/blog/nota/termotanque-electrico-que-circuito-y-que-proteccion-lleva).

Otra regla que suele olvidarse: **los tableros están prohibidos dentro del baño** (701.512.4). La protección del termotanque va en el tablero de la casa, fuera del local.

## Canalización y equipotencial

El caño que llega al termotanque va **embutido**. Para equipos en zonas 2 y 3 puede ser metálico o aislante; en zonas 0 y 1, solo aislante (701.512.3). Si es aislante, va a 5 cm o más de la cara terminada de la pared. Si queda menos profundo, se cubre con una barrera continua de mortero 1:3 (cemento y arena, sin cal ni yeso) de 1 cm de espesor como mínimo, que sobresalga 1 cm o más a cada lado del caño.

El termotanque es una masa: el conductor de protección (PE, verde-amarillo) llega a su borne de tierra. Y en los baños con bañera o ducha, la 701 exige una **conexión equipotencial suplementaria** en las zonas 0, 1 y 2, que une los conductores de protección con las masas y las masas extrañas accesibles, como las cañerías metálicas de agua. El conductor es de cobre aislado de 2,5 mm² como mínimo (701.413.1.6). En un termotanque, eso incluye mirar cómo quedaron las cañerías metálicas de entrada y salida de agua.

## Errores comunes en obra

- Enchufar el termotanque a un tomacorriente puesto detrás del equipo, dentro de la zona 2.
- Colgarlo sobre la bañera, dentro de la zona 1, sin que el manual diga que el modelo es apto para esa zona.
- Tomar la mampara como límite de zona: si es móvil, o si es fija de menos de 225 cm, no corta nada.
- Poner la térmica del termotanque en una cajita dentro del baño: los tableros están prohibidos ahí.

## Preguntas frecuentes

**¿Puedo poner el termotanque arriba de la ducha?** Dentro de la zona 1, solo si el fabricante declara apto el modelo para esa zona, con conexión fija e IPX5. Lo más simple es correrlo a la zona 2 o 3.

**¿El termotanque puede ir enchufado a un toma?** No. La 701 pide que el termotanque eléctrico se conecte sin ficha ni toma, con un cable que no se pueda desconectar sin herramienta.

**¿Qué diferencial lleva?** De 30 mA o menos, como todos los circuitos terminales del baño. En obra nueva, tipo A como mínimo según la edición 2026 de la AEA 90364-7-770.

## Cómo te ayuda EGC

Con la [calculadora AEA de EGC](https://egc.globalepika.net.ar/calculadora-seccion-cable/) verificás la sección, la termomagnética y la caída de tensión del circuito del termotanque antes de presupuestar. Así llegás a la obra con el circuito resuelto.

## Fuentes

- AEA 90364-7-701, edición 2012: 701.1, 701.30, 701.412.5, 701.413.1.6, 701.512.2, 701.512.3, 701.512.4, 701.55, 701.55.6 y 701.55.7.
- AEA 90364-7-770, edición 2017: 770.7.1 e y 770.14.2.3.
- AEA 90364-7-770, edición 2026: diferencial tipo AC no apto en obra nueva (resumen oficial de la AEA y explicación del Comité 10).
- IEC 60335-2-21, cláusula 25.1, citada por la AEA 90364-7-701.
- Fichas de la base de conocimiento técnico de EGC.
