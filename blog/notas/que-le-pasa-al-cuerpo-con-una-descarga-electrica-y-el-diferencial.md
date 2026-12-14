Cuando la corriente pasa por el cuerpo, el daño depende sobre todo de dos cosas: cuánta corriente circula y cuánto tiempo dura el contacto. Con 0,5 mA en alterna ya se siente, con 10 mA la persona puede no poder soltar, y con más corriente o más tiempo puede aparecer la fibrilación ventricular, que es la causa principal de muerte por choque eléctrico. El diferencial de 30 mA salva vidas porque detecta la fuga y corta en milisegundos, antes de que el contacto dure lo suficiente.

## Electrización, electrocución y qué le pasa al cuerpo

**Electrización** es cuando la corriente pasa por el cuerpo: hay un punto de entrada y uno de salida. **Electrocución** es cuando la persona muere por ese paso de corriente.

Los efectos que describe el *Manual del Instalador Electricista* de Córdoba (que se apoya en la IEC 60479-1) son cuatro:

- **Fibrilación ventricular:** el corazón se mueve sin ritmo y deja de bombear sangre. Es la causa principal de muerte por choque eléctrico.
- **Tetanización:** los músculos se contraen sin control. La persona puede quedar agarrada al cable o al equipo y no poder soltarlo.
- **Asfixia:** la corriente afecta el centro nervioso que controla la respiración.
- **Quemaduras:** las profundas también pueden ser mortales.

Ojo: con corriente alta y una gran superficie de contacto puede haber fibrilación **sin marcas en la piel**.

## Los umbrales: cuánta corriente hace falta

El manual da estos umbrales de referencia:

- **Percepción:** 0,5 mA en corriente alterna y 2 mA en corriente continua. Es lo mínimo que se siente.
- **No soltar:** 10 mA en corriente alterna. Por encima de ese valor, la persona puede no soltar lo que agarró, porque los músculos de la mano se contraen.
- **Fibrilación:** no tiene un valor único, porque depende de la corriente y del tiempo juntos. El ejemplo del manual: en alterna, con menos de 100 mA puede haber fibrilación si el contacto dura más de 500 ms.

Hay además un **período vulnerable**: una parte chica del latido, cerca del 10 % del ciclo, en la que el corazón es más sensible. Cuanto más dura el contacto, más probable es que lo alcance.

La corriente continua, en general, es menos peligrosa que la alterna: es más fácil soltar y el umbral de fibrilación es más alto.

## Qué hace más grave un accidente

La intensidad y la duración son los dos factores principales. Después vienen otros que cambian cuánta corriente termina pasando y por dónde:

- **Impedancia del cuerpo:** cambia con la tensión, la humedad de la piel, la superficie y la presión de contacto. Por encima de 50 V la resistencia de la piel cae rápido. El manual toma 2.500 Ω entre mano y pie como valor de referencia.
- **Recorrido:** los que pasan por el tórax o la cabeza son los más graves. Para compararlos se usa el factor de corriente de corazón **F**: para el recorrido mano derecha-pies, F = 0,8. El manual da un ejemplo: 200 mA de mano a mano equivalen en riesgo a 80 mA de mano izquierda a pies.
- **Frecuencia:** a frecuencias muy altas baja el riesgo de fibrilación, pero predominan las quemaduras.

Por eso la AEA acepta como tensiones de seguridad **24 V en lugares secos** y **12 V en lugares húmedos, mojados o con el cuerpo sumergido**, que se logran con un transformador de seguridad (MBTS).

## Contacto directo e indirecto

Las descargas en una vivienda llegan por dos caminos:

- **Contacto directo:** se toca una parte activa, que está en tensión en servicio normal.
- **Contacto indirecto:** se toca una **masa** que quedó en tensión por una falla de aislación. Por ejemplo, la carcasa metálica de un equipo.

En el contacto indirecto, solo una parte de la corriente pasa por la persona: el resto se va a tierra por el conductor de protección de la masa. Si la masa está mal puesta a tierra, o no tiene PE, el contacto indirecto se vuelve tan peligroso como el directo.

Pero el manual es claro: **no hay riesgo cero**. La puesta a tierra sola no garantiza la seguridad. Lo que corta la alimentación es el diferencial.

## Por qué el diferencial salva vidas

La AEA 90364-7-770 pide diferencial de **IΔn ≤ 30 mA**, de actuación no retardada, en **todos los circuitos terminales** (770.14.2.3). Cumple dos funciones:

- Contra **contactos indirectos**: en el esquema TT, que es el de las viviendas, el diferencial es la **única** protección por corte automático aceptada. La termomagnética no sirve para eso (770.14.3.2). El objetivo es que la tensión de contacto no pase de 24 V.
- Contra **contactos directos**: es una protección **complementaria**. No reemplaza a la aislación, las barreras ni las envolturas.

Lo que lo hace decisivo es el tiempo. Según la IEC 61008-1, un diferencial de tipo general tiene que disparar en hasta 300 ms con su corriente IΔn, en hasta 150 ms con 2 × IΔn y en hasta 40 ms con 5 × IΔn. Esos tiempos quedan muy por debajo de los 500 ms del ejemplo de fibrilación del manual. "30 mA" es la sensibilidad del aparato, no un tiempo.

El diferencial también ayuda a evitar incendios: una fuga a tierra del orden de 300 a 500 mA puede iniciar uno.

Dos datos de la edición 2026 de la AEA 770, vigente desde el 1/11/2026: el diferencial **tipo AC pasa a ser no apto** en viviendas, y para uso general corresponde el **tipo A** (el proyectista elige A, F o B según el equipamiento). Y la puesta a tierra de protección en TT se admite hasta **100 Ω** usando diferenciales de hasta 300 mA (la edición 2017 pedía 40 Ω). En instalaciones existentes, el cambio de un diferencial AC por uno tipo A es recomendable, no una obligación inmediata.

## Errores comunes en obra

- Creer que con la jabalina alcanza y dejar circuitos sin diferencial. La tierra deriva parte de la corriente, pero el que corta es el diferencial.
- Pensar que la termomagnética protege a las personas. Corta sobrecargas y cortocircuitos; en TT no sirve como protección contra contactos indirectos.
- Confiar en que el diferencial protege de todo. Si una persona toca a la vez fase y neutro, la corriente entra y sale por el mismo circuito y el diferencial no lo detecta.
- Dejar circuitos terminales fuera del diferencial "porque saltaba". Si salta, hay que buscar la fuga, no sacarlo.
- Subestimar una descarga porque no dejó marca. Puede haber fibrilación sin quemaduras visibles.

## Preguntas frecuentes

**¿Qué importa más, los 30 mA o el tiempo?** Las dos cosas. El riesgo depende de la corriente y del tiempo juntos: el diferencial actúa desde 30 mA y corta en hasta 300 ms con esa corriente, y en hasta 40 ms con cinco veces esa corriente. Así el contacto dura muy poco.

**¿El diferencial me protege si toco fase y neutro con las dos manos?** No. En ese caso no hay fuga a tierra: la corriente que entra por la fase vuelve por el neutro y el diferencial no ve diferencia. Por eso la protección contra contactos directos empieza por la aislación, las barreras y las envolturas, y el diferencial es solo complementario.

**¿La corriente continua es segura?** No. En general es menos peligrosa que la alterna, porque es más fácil soltar y el umbral de fibrilación es más alto, pero se percibe desde 2 mA y puede causar daño igual.

## Cómo te ayuda EGC

Cuando presupuestás una instalación, el diferencial de cada circuito tiene que figurar desde el principio, no como un agregado. En el [tablero en EGC](https://egc.globalepika.net.ar/tablero-electrico/) y el [esquema unifilar](https://egc.globalepika.net.ar/esquema-unifilar/) armás las protecciones circuito por circuito y le mostrás al cliente por qué cada una está ahí.

## Fuentes

- *Manual del Instalador Electricista · Categoría III*, 2.ª edición, Fundación Relevando Peligros (Córdoba, 2020), secciones 2.19 y 2.20 (págs. 124-139) y 4.7 (págs. 347-349). Fuente secundaria que cita la IEC 60479-1.
- AEA 90364-7-770, edición 2017, 770.14.2.3 (diferencial de 30 mA en todos los circuitos terminales).
- AEA 90364-7-770, edición 2017, 770.14.3.2 (contactos indirectos en esquema TT).
- AEA 90364-7-770, edición 2026: diferencial tipo AC no apto en viviendas y puesta a tierra de hasta 100 Ω.
- IEC 61008-1: tiempos de actuación del diferencial de tipo general.
- Fichas de la base de conocimiento técnico de EGC.
