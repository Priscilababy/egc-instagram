La resistencia de aislación se mide con **megóhmetro**, con la alimentación cortada y los aparatos desconectados, entre los conductores activos y entre cada uno de ellos y el conductor de protección (PE). En un circuito de 220 V se ensaya con **500 V de corriente continua** y el resultado tiene que ser de **1 MΩ o más**, según la tabla 613.I de la AEA 90364-6 (edición 2025). Si da menos, el circuito no se entrega hasta encontrar y corregir la causa.

## Qué se mide y para qué sirve

La aislación es lo que separa a los conductores entre sí y de la tierra. Un cable pelado al pasarlo por el caño, un empalme mal cubierto o una caja con humedad bajan ese valor, aunque a simple vista todo parezca en orden.

El ensayo aplica una tensión continua entre dos conductores que no deberían tener contacto y muestra la resistencia que hay entre ellos. Cuanto más alta, mejor.

La medición forma parte de la **verificación inicial**, que se hace antes de poner la instalación en servicio y después de cada ampliación o modificación. En el orden de pruebas que recomienda la AEA 90364-6 va en segundo lugar: primero la continuidad de los conductores y después la aislación. La AEA 90364-7-770 (edición 2017) también la incluye en la inspección periódica de la vivienda.

No hay que confundirla con otras dos mediciones:

- la **continuidad del PE** busca un valor muy bajo, porque ahí sí tiene que haber conexión;
- la **puesta a tierra** mide la jabalina y el terreno, y se expresa en Ω, no en MΩ.

## Cuál es el valor mínimo

La tabla 613.I de la AEA 90364-6 fija la tensión de ensayo y el mínimo según la tensión nominal del circuito:

- **Circuitos de MBTS:** ensayo a 250 V de continua, mínimo 0,5 MΩ.
- **Circuitos de hasta 500 V inclusive:** ensayo a 500 V de continua, mínimo 1 MΩ. Es el caso de una vivienda, tanto en 220 V como en 380/220 V.
- **Circuitos de más de 500 V:** ensayo a 1000 V de continua, mínimo 1 MΩ.

Vas a encontrar apuntes y planillas que piden **0,5 MΩ** para una vivienda. Ese valor es el de la AEA 90364-7-770, edición 2017. La AEA 90364-6 es más nueva y más exigente, así que conviene trabajar con 1 MΩ.

Los valores valen para canalizaciones de hasta **100 m**. Si el recorrido es más largo, se divide en tramos de unos 100 m. Cuando no se puede dividir, el mínimo se reduce en proporción inversa a la longitud: para 200 m, la mitad.

## Cómo se mide, en orden

- **Cortá la alimentación** y comprobá que no haya tensión. El ensayo se hace siempre sin servicio.
- **Desconectá los aparatos:** todo lo enchufado, los equipos de conexión fija y las lámparas.
- **Desconectá los DPS** y cualquier otro equipo que pueda influir en la lectura.
- **Dejá cerradas las llaves y las protecciones** del tramo que vas a medir. Con una llave abierta, el retorno queda afuera del ensayo.
- **Verificá que el neutro esté separado de la tierra** en la parte que medís.
- **Elegí 500 V de continua** en el megóhmetro. Los instrumentos tienen que cumplir la serie IEC 61557.
- **Medí y anotá** cada valor, circuito por circuito.

En un circuito monofásico son tres mediciones: **fase contra neutro**, **fase contra PE** y **neutro contra PE**. En trifásico se suma la medición entre fases.

Si hay equipos que se pueden dañar y no los podés desconectar, la AEA 90364-6 indica medir solo los conductores activos **unidos entre sí** contra tierra. Así no aparece la tensión de ensayo entre fase y neutro.

Si un DPS no se puede desconectar, por ejemplo en una toma con descargador incorporado, el ensayo se hace a **250 V de continua**. El mínimo sigue siendo 1 MΩ.

## Qué hacer si el valor da bajo

Supongamos que medís todos los circuitos juntos y el instrumento marca 0,3 MΩ entre fase y PE. Eso todavía no dice dónde está la falla. La guía de la AEA 90364-6 propone ir de lo general a lo particular:

- dividí la instalación en grupos de circuitos y medí cada grupo;
- en el grupo que da bajo, medí cada circuito por separado;
- en el circuito con problemas, revisá primero que no haya quedado nada conectado;
- después separá tramos desde las cajas hasta encontrar el que baja el valor.

Una vez corregida la falla, se **repite** la medición, junto con las pruebas anteriores que la reparación haya podido modificar. Por ejemplo, si rehiciste una conexión del PE, volvé a medir su continuidad.

También importa comparar. Si un circuito da un valor muy distinto de los demás, la norma pide hacer controles adicionales para encontrar la causa, aunque supere el mínimo.

Otro detalle: los circuitos que cortan por contactor o por bobina de mínima tensión se miden **aparte**. Sin tensión, el contactor queda abierto y lo que está después no entra en la medición general.

## Errores comunes en obra

- Medir con un multímetro común en la escala de resistencia: no aplica los 500 V que pide el ensayo.
- Dejar lámparas, fuentes o artefactos conectados y dar por mala una instalación que está bien.
- Olvidarse de los DPS, que alteran la lectura.
- Medir con las llaves de luz abiertas y dejar los retornos sin ensayar.
- Hacer solo fase contra PE y no medir el neutro.
- Anotar "aislación OK" sin el valor, la tensión de ensayo ni el circuito.

## Preguntas frecuentes

**¿El diferencial reemplaza la medición de aislación?** No. El diferencial actúa cuando ya hay una fuga con la instalación en servicio. La medición de aislación permite encontrar el defecto antes de dar tensión. Además, una falla entre fase y neutro no es una fuga a tierra, y el diferencial no la detecta.

**¿Puedo ensayar a 1000 V una instalación de 220 V?** La AEA 90364-7-770 (edición 2017) admite megóhmetro de 500 V o de 1000 V. La tabla 613.I de la AEA 90364-6 indica 500 V para circuitos de hasta 500 V, y ese es el valor que conviene usar y anotar en el informe.

**¿Cada cuánto se repite en una vivienda?** El plazo máximo de la verificación periódica es de 5 años, según la AEA 90364-6. La autoridad local puede pedir plazos menores, y se recomienda una verificación completa cuando cambia el usuario de la vivienda.

## Cómo te ayuda EGC

Medir lleva tiempo de obra y tiene que figurar en lo que cotizás. Con [EGC](https://egc.globalepika.net.ar/) armás el presupuesto y dejás escrito qué incluye el trabajo, también las mediciones antes de la entrega. La medición, el informe y la firma son del profesional interviniente.

## Fuentes

- AEA 90364-6, edición 2025: 611.1, 613.1, 613.3 y tabla 613.I, 622 y guía D.613.3.
- AEA 90364-7-770, edición 2017: 770.19.3.3, 770.19.4, 770.19.5.2 y Tabla 770.19.I.
- Fichas de la base de conocimiento técnico de EGC.
