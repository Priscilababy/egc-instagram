Los símbolos de la norma IRAM 2010 Parte III muestran **qué función cumple** cada contacto o aparato, no cómo es por fuera. Un esquema o un unifilar se lee mirando el contacto básico (abierto o cerrado) y la **marca** que lleva encima: una cruz, una raya o un semicírculo cambian por completo qué aparato es. Con unas pocas reglas se entiende casi cualquier tablero o comando.

## Qué es la IRAM 2010 Parte III y para qué sirve

La IRAM 2010 Parte III se titula "Dibujo técnico. Símbolos gráficos electrotécnicos. Aparatos y dispositivos de mando y protección". La edición que se usa como base es la de **diciembre de 1988**, y equivale a la IEC 617-7 de 1983. Por eso cada símbolo tiene un número del tipo **07-13-05**: es la numeración de esa IEC.

Esta parte sirve para **esquemas funcionales y unifilares**: tableros, comandos de motores, contactores, pulsadores y protecciones. **No** sirve para el plano de planta. Las bocas, las llaves de un ambiente y los tomacorrientes dibujados sobre el plano de la casa salen de otra sección de la IRAM 2010, no de esta.

Un dato de vigencia que conviene tener presente: la IEC 617 fue reemplazada por la **IEC 60617**. Antes de citar la IRAM 2010 Parte III como vigente en un documento formal, conviene revisar en el sitio de IRAM si hay una edición más nueva.

## La regla de base: el símbolo muestra la función

La norma lo dice al principio (capítulo I): cada símbolo representa la **función** del contacto o del aparato, no su forma física. Dos aparatos que se ven muy distintos en el tablero pueden dibujarse con el mismo símbolo si hacen lo mismo en el circuito.

Algunas ideas para leer cualquier esquema:

- Se puede agregar un **círculo chico**, lleno o vacío, que marca el punto donde articula el contacto.
- Hay dos contactos básicos: el **normalmente abierto (NA)** y el **normalmente cerrado (NC)** (07-02-03). Las demás variantes de la sección 2 combinan esos dos, por ejemplo el contacto de dos posiciones en el que el NC abre antes de que cierre el otro (07-02-04).
- El símbolo del contacto NA (07-02-01 / 07-02-02) es también el **símbolo general de interruptor**.
- Algunos símbolos viejos, de la IEC 117-3 de 1963, siguen en uso y la norma los junta en el **Anexo A**. Por eso en planos antiguos aparecen dibujos que no coinciden con los actuales.

## Las marcas que cambian el significado

Sobre el contacto básico se agregan marcas que indican qué tipo de aparato es. Son la clave para leer un unifilar:

- **Semicírculo** (07-01-01): función **contactor**.
- **Cruz** (07-01-02): función **interruptor de potencia automático**, es decir, un aparato que abre solo ante una falla.
- **Raya** (07-01-03): función **seccionador**.
- **Semicírculo con raya** (07-01-04): **seccionador bajo carga**.
- **Cuadrado lleno** (07-01-05): **apertura automática**.
- **Triángulo** (07-01-06): **contacto de posición**, el clásico fin de carrera.
- **Triángulo chico** (07-01-07): retorno automático.
- **Círculo** (07-01-08): retorno no automático.

Con esto ya se distingue lo importante. Un contacto con **cruz** es un interruptor automático (07-13-05). Un contacto con **raya** es un seccionador (07-13-06). Si además tiene el semicírculo, es un seccionador bajo carga (07-13-08). Y la norma trae también el **seccionador manual con dispositivo de bloqueo** (07-13-10).

## Mando manual, bobinas y arrancadores

En los comandos aparecen los mandos manuales de la sección 7:

- **07-07-01**: interruptor manual NA, símbolo general.
- **07-07-02**: **pulsador NA**, que vuelve solo a su posición.
- **07-07-03**: botón tirador NA, que también vuelve solo.
- **07-07-04**: interruptor NA con mando rotativo, que **no** vuelve solo.

Un detalle que ahorra confusiones: los mandos de "oprimir" o "tirar" ya se entienden con retorno automático, así que **no hace falta dibujar el retorno**.

La **bobina** de un relé o de un contactor (órgano de mando, 07-15-01 / 07-15-02) se dibuja como un **rectángulo**. Hay variantes para los relés temporizados: al desenergizar (07-15-07), al energizar (07-15-08) y en ambos casos (07-15-09).

Para motores, el **arrancador** tiene un símbolo general (07-14-01): un rectángulo con diagonales en la parte de arriba. De ahí salen variantes, como el arranque **estrella-triángulo** (07-14-06), el directo por contactor para dos sentidos de marcha (07-14-05) o el arrancador por autotransformador (07-14-07).

## Fusibles, descargadores y relés de medición

En la parte de protección:

- **07-21-01**: **fusible**, símbolo general, un rectángulo chico atravesado por la línea. Si un lado se dibuja con trazo grueso (07-21-02), ese es el lado que queda con tensión.
- **07-21-07**: interruptor-fusible. **07-21-08**: seccionador-fusible. **07-21-09**: seccionador bajo carga-fusible.
- **07-22-03**: **descargador**, un rectángulo con una flecha.

Los relés de medición usan símbolos de magnitud. Entre ellos está la **corriente diferencial Id** (07-16-05), además de la tensión de falla a masa, la tensión residual y la corriente de neutro. Hay relés armados de ejemplo, como el de falta de tensión U = 0 (07-17-01), el de tensión mínima U < (07-17-07) o el de falta de fase en trifásico (07-17-12).

## ¿Y el diferencial y la termomagnética?

Acá está la trampa más común. La IRAM 2010 Parte III **no trae un símbolo armado** para el "interruptor diferencial" de vivienda ni para la "termomagnética". Lo que sí trae son las piezas: el interruptor de potencia automático (contacto con cruz, 07-13-05) y la magnitud **corriente diferencial Id** (07-16-05).

Por eso, en un unifilar prolijo no conviene inventar un dibujo propio. Lo correcto es armar el símbolo con lo que da la norma, o con la parte de la IRAM que corresponda, y acompañarlo con los datos del aparato: polos, corriente nominal y, en el diferencial, la sensibilidad.

## Errores comunes en obra

- Usar los símbolos de esta parte en el **plano de planta**. Las bocas, llaves y tomas sobre el plano salen de otra sección de la IRAM 2010.
- Dibujar un **seccionador** (raya) donde va un **interruptor automático** (cruz). En el papel la diferencia es una sola marca, pero son aparatos distintos.
- **Inventar** un símbolo único de diferencial o de termomagnética y no aclarar qué representa.
- Confundir el **semicírculo** (contactor) con el **semicírculo con raya** (seccionador bajo carga).
- Copiar símbolos de un plano viejo sin saber que pueden ser los del **Anexo A** (IEC 117-3 de 1963).

## Preguntas frecuentes

**¿La IRAM 2010 Parte III sirve para dibujar el plano eléctrico de la casa?** No. Es para esquemas funcionales y unifilares: tableros, comandos y protecciones. Los símbolos del plano de planta (bocas, llaves, tomas) están en otra sección de la IRAM 2010.

**¿Qué diferencia hay en el dibujo entre un seccionador y un interruptor automático?** La marca sobre el contacto. El seccionador lleva una **raya** (07-01-03) y el interruptor de potencia automático lleva una **cruz** (07-01-02). El seccionador bajo carga suma un semicírculo a la raya.

**¿Hay que dibujar la flecha de retorno en un pulsador?** No. La norma aclara que los mandos de oprimir o tirar ya se entienden con retorno automático, así que el pulsador NA (07-07-02) se dibuja sin marcar el retorno.

## Cómo te ayuda EGC

En EGC cargás los circuitos del tablero y la app arma el [esquema unifilar](https://egc.globalepika.net.ar/esquema-unifilar/) con símbolos normalizados, listo para imprimir en PDF. EGC arma el documento; la firma y la responsabilidad son del profesional interviniente.

## Fuentes

- IRAM 2010 Parte III, "Dibujo técnico. Símbolos gráficos electrotécnicos. Aparatos y dispositivos de mando y protección", diciembre 1988: cap. I (pág. 3), secciones 1, 2, 7, 13, 14, 15, 16, 17, 21 y 22 (págs. 4 a 25) y Anexo A.
- IEC 617-7 (1983), equivalente de la IRAM 2010 Parte III; hoy reemplazada por IEC 60617.
- Fichas de la base de conocimiento técnico de EGC.
