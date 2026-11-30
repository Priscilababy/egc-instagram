El tablero de bombas de un edificio maneja **dos bombas centrífugas**, una en marcha y otra de reserva, que se **alternan** para gastarse parejo. Arrancan y paran según dos flotantes: el de la **cisterna**, que impide que la bomba trabaje en seco, y el del **tanque elevado**, que la para al llegar al nivel máximo. Además, cada bomba es un motor de instalación fija con sus propias protecciones, y la cañería de acero tiene que quedar conectada a la puesta a tierra.

## Cómo es el sistema de agua de un edificio

El esquema típico tiene estas partes, en el orden en que circula el agua:

- **Cisterna**, con una válvula de flotante mecánica en la entrada de agua.
- **Dos bombas centrífugas**: una trabaja y la otra queda de reserva.
- **Caño de subida**, con una **válvula de retención** cerca de las bombas.
- **Tanque elevado**, desde donde baja el agua a los departamentos.

Las bombas se comandan desde un **tablero de bombas** ubicado cerca de ellas. Ese tablero se alimenta desde el tablero general del edificio, en el circuito de **servicios generales**, el mismo grupo donde están los ascensores y la iluminación de los espacios comunes. Si el edificio tiene grupo electrógeno, las bombas se consideran carga de emergencia.

## Qué lleva el tablero de bombas

El tablero reúne la maniobra, la protección y el automatismo de las dos bombas. Lo que no puede faltar:

- **Alternancia.** Las bombas se turnan para que el desgaste quede repartido. La conmutación puede ser **manual** o **automática**, por ejemplo por horas de marcha.
- **Selector manual / automático.** Sirve para la puesta en marcha, para el mantenimiento y para seguir dando servicio cuando falla el automatismo.
- **Entradas de los dos flotantes.** El de la cisterna corta o bloquea el arranque si falta agua. El del tanque elevado corta cuando el tanque está lleno.
- **Protección de cada motor** (más abajo, lo que pide la reglamentación).
- **Barra de PE** identificada, a la que llegan los PE de los motores y la cañería.
- Como opción, una **alarma** que avise si una bomba se para estando en marcha.

En obra conviene rotular cada bomba y cada protección en el tablero. Cuando hay que trabajar sobre una bomba con la otra en servicio, el rótulo evita cortar la equivocada.

## Los flotantes: dónde van y en qué tensión

Cada flotante se conecta en una **caja cercana** al tanque o a la cisterna, y desde ahí los cables de control van al tablero **en cañería**. Las cajas de paso y de bornes tienen que ser **estancas**: están en un ambiente húmedo o mojado.

Acá aparece un punto en el que los artículos técnicos y la norma no coinciden. Hay bibliografía que habla de comandar los flotantes "hasta 48 V". La reglamentación AEA 90364-7-770 (770.7.1 h, edición 2017) es más estricta: los circuitos de comando que trabajan en ambientes mojados, **incluidos los tanques cisterna y elevado**, van en **MBTS**, muy baja tensión sin puesta a tierra. Eso significa:

- Tensión de hasta **24 V**.
- Fuente de seguridad según IEC 61558-2-6 (transformador) o IEC 61558-2-16 (fuente). **Nunca un autotransformador.**
- Secundario y masas del circuito MBTS **sin conexión a tierra** ni al PE.

Si falla una sola de esas condiciones, el circuito deja de ser MBTS. Lo explicamos en detalle en la nota sobre [el flotante del tanque y la MBTS](https://egc.globalepika.net.ar/blog/nota/flotante-de-tanque-de-agua-por-que-el-comando-va-en-mbts). Cómo se pasa del circuito de comando en MBTS al mando de la bomba depende del equipo: se verifica en el manual del fabricante.

## Lo que pide la reglamentación para cada bomba

Cada bomba es un motor de instalación fija. La AEA 90364-7-770 (770.13.3, edición 2017) pide:

- Un **dispositivo de maniobra** que arranque y pare el motor abriendo **fase y neutro** si es monofásico, o **todas las fases a la vez** si es trifásico.
- En trifásicos, un dispositivo que **detecte la falta de una fase** y corte. Con una fase menos, sube la corriente en las que quedan y el motor se calienta.
- **Protección de sobrecarga dedicada** al motor. La termomagnética y el fusible **no sirven** para eso. La norma no nombra un aparato puntual: se elige según el motor y lo que indique su fabricante.
- Protección contra **cortocircuito** y contra **fuga a tierra**, propia o compartida. Todo circuito terminal lleva además diferencial de **30 mA** no retardado (770.14.2.3).

Dos criterios más de la reglamentación AEA 90364 para motores, que aparecen en los artículos técnicos:

- **Cable al 125 %.** El cable de un motor admite al menos el 125 % de su corriente nominal. Con varios motores, el 125 % del más grande más la nominal de los demás; si un enclavamiento impide que arranquen juntos, se cuentan solo los que pueden arrancar a la vez. Con alternancia, en general marcha una sola bomba por vez, pero eso lo define el tablero que se instala.
- **Seccionador con candado.** Cada motor lleva en el tablero un seccionador que se pueda bloquear en abierto. Si el arranque es automático o el motor no se ve desde el tablero, va otro seccionador bloqueable junto al motor. Con flotantes, la bomba puede arrancar sola: el candado protege a quien trabaja sobre ella.

## Puesta a tierra de la cañería

Este es el detalle que más se olvida. En una cañería de acero roscada, el **teflón de las roscas aísla**: caños, codos y válvulas pueden quedar sin continuidad eléctrica entre sí aunque estén bien ajustados.

- Si no se comprueba la continuidad **midiendo**, se ponen **puentes conductores** entre caños, codos y válvulas.
- La cañería se conecta a la **barra de PE del tablero de bombas**, y esa barra a la puesta a tierra general del edificio.
- Las masas de los motores van al PE por **derivación**, nunca en serie de una a otra (770.14.4.5).
- Las derivaciones a masas y equipos son de cobre aislado verde-amarillo de **2,5 mm²** como mínimo (770.14.4.6).

## Errores comunes en obra

- Conectar el flotante dentro de la cisterna o del tanque directamente a 220 V, o con un comando de más de 24 V.
- Confiar en la termomagnética como única protección del motor: contra sobrecarga no sirve.
- Dejar la cañería de acero sin puentes y suponer que la rosca da continuidad.
- No dejar seccionador bloqueable junto a la bomba cuando el arranque es automático.
- Hacer andar la bomba en seco para "probar el giro". Antes de energizar, la bomba tiene que estar cebada y con todas las tapas y protecciones puestas; el sentido de giro se verifica según el manual de la bomba.

## Preguntas frecuentes

**¿Para qué sirve la alternancia si una sola bomba alcanza?** Para que las dos se desgasten parejo y la de reserva esté en condiciones cuando haga falta.

**¿El flotante de la cisterna puede ir a 220 V si está en una caja fuera del agua?** El flotante trabaja dentro de la cisterna, y la AEA pide MBTS para los circuitos de comando en tanques cisterna y elevado. La caja de conexión fuera del agua no cambia eso: tiene que ser estanca y el circuito de comando, MBTS.

**¿La cañería de agua necesita PE si es de plástico?** La exigencia de la nota es para cañería metálica, que es una masa y puede quedar sin continuidad por el teflón. Los motores y el tablero van siempre al PE, sea cual sea el material del caño.

## Cómo te ayuda EGC

Con el [tablero en EGC](https://egc.globalepika.net.ar/tablero-electrico/) cargás los circuitos del tablero de servicios generales y del tablero de bombas, y armás el [esquema unifilar](https://egc.globalepika.net.ar/esquema-unifilar/) para dejarlo en la sala de máquinas. Así el próximo técnico sabe qué protege a cada bomba.

## Fuentes

- AEA 90364-7-770, edición 2017: 770.7.1 h (comandos en lugares mojados en MBTS), 770.13.3 (motores de instalación fija), 770.14.1 (MBTS), 770.14.2.3 (diferencial de 30 mA), 770.14.4.5 (conductor PE) y 770.14.4.6 (conexión de las masas).
- Reglamentación AEA 90364 (criterios para motores: cable al 125 %, seccionamiento bloqueable).
- Farina, "Sistema de agua en los inmuebles de propiedad horizontal", Ingeniería Eléctrica, octubre 2019.
- Fichas de la base de conocimiento técnico de EGC.
