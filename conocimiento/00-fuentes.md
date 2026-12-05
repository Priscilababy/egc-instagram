# 00 · Fuentes leídas

Estado: **PRIMARIA** = texto oficial, se puede usar. **SECUNDARIA** = apunte o nota; usar solo si coincide con una primaria. **NO USAR** = de otro país, desactualizada o con errores.

## Lote 1 (recibido el 2026-09-24)

| Documento | Estado | Notas |
|---|---|---|
| AEA 90364-7-770, edición 2017 (viviendas unifamiliares hasta 63 A) | **PRIMARIA** | Leída completa (91 págs.). Es la base de las fichas 01 a 12. Las páginas citadas son las **impresas** en el encabezado ("Página N"). El ejemplar es de uso exclusivo: no subirlo al repo. |
| Resolución ERSeP 164/2020 (Córdoba) | **PRIMARIA** | Solo sirve para el marco de habilitación en Córdoba (ficha 13). Contiene nombres y DNI de personas: **no copiar nada de ese listado**. |
| Nota EGC "AEA 95101 edición 2015 · instalaciones subterráneas" (docx) | SECUNDARIA | Nota propia de EGC; dice haberse verificado contra el ejemplar impreso de la AEA 95101 ed. 2015, salvo el capítulo de alcance. Es para **vía pública** (redes de distribución), no para el interior de una vivienda. |
| "Guía técnica de aplicación de la norma AEA 95101" (PDF, 8 págs.) | **NO USAR** | Sin autor. Mezcla valores de la edición 2007 ya reemplazados (franjas 0,4–1,2 m, caños 1,5d / 2,5d / 3d, neutro 5 Ω cada 200 m). Contradice a la nota EGC anterior. |
| "Intensidad admisible en cables y conductores" (docx) | **NO USAR** como fuente | Apunte de una charla. Tiene errores frente a la AEA 770: dice que el PE es igual a la fase hasta 35 mm² (la Tabla 770.14.I dice igual hasta 16 mm², 16 mm² entre 16 y 35, S/2 arriba de 35); dice que un 2,5 mm² "va con 16 A y no con 20 A" (la 770 admite 20 A en TUG con 2,5 mm², porque 21 A ≥ 20 A); ubica la cinta de advertencia a 20 cm del cable (la 770 la pone a 0,2 m de la superficie); cita "IRAM 2183 / 2473" para el unipolar (hoy es IRAM NM 247-3). Lo que sí coincide con la 770: 40 °C de referencia, 25 °C en suelo, factores 0,80 y 0,70 por agrupamiento, regla de 3 circuitos / 36 A / 15 bocas. |
| "Electricidad domiciliaria" (PDF, 57 págs., contecpe.com.pe) | **NO USAR** | Es de **Perú**. Colores distintos a los argentinos (fase roja/negra/azul, neutro blanco, tierra verde), calibres AWG y alambre macizo. Todo eso es incorrecto en Argentina. |
| "La instalación eléctrica de la vivienda" (PDF, 16 págs.) | **NO USAR** | Es de **España** (REBT: ICP, circuitos C1–C12, 230 V, neutro azul). No aplica en Argentina. |
| "Cálculo de alimentadores en media tensión" (PDF escaneado) | Fuera de ámbito | Media tensión; no es tema de instalaciones domiciliarias. No se procesó (es imagen, sin texto). |

## Lote 2 · aire acondicionado y reglamentación complementaria (recibido el 2026-09-27)

Códigos usados en las fichas 14 a 22 entre paréntesis.

| Documento | Estado | Notas |
|---|---|---|
| (771) AEA 90364-7-771, edición marzo 2006 (viviendas, oficinas y locales unitarios) | **PRIMARIA** | Leída completa (258 págs. impresas). Base de la ficha 14 y de la parte normativa de la 18. Páginas citadas: las **impresas**. Es anterior a la 770: en viviendas dentro del alcance de la 770, manda la 770. Uso exclusivo: no subir el PDF al repo. |
| (R1640) Resolución SAyDS 1640/2012, texto actualizado | **PRIMARIA** | Prohibición de equipos domésticos nuevos con R-22. Arts. 10 a 12 derogados por Res. 15/2024 (Min. Interior). Ficha 19. |
| (F1) Manual de instalación de split pared, frío solo y frío-calor, 09 a 22 mil BTU/h (marca Midea) | SECUNDARIA (fabricante) | Muy completo: distancias, tabla de cañerías, torques, vacío, checklist. Erratas: vacío "−105 Pa" (es ≈ −10⁵ Pa), tabla de torque con N·cm y N·m mezclados, tierra "menor a 4" sin unidad. |
| (F2) Manual de instalación y usuario de multisplit inverter (marca Midea, importa Carrier) | SECUNDARIA (fabricante) | Repite casi todo F1; agrega multisplit y mantenimiento de usuario. Se contradice en la frecuencia del filtro (2 semanas / 3 meses) y en tablas de sección de cable. |
| (F3) Manual de instalación de split frío solo 18 y 22 mil BTU/h, R-22, enero 2006 (marca Carrier) | SECUNDARIA (fabricante, **equipo de R-22, histórico**) | Torques de 1/2" y 5/8" muy superiores a los demás. Largo máximo 15 m en el texto y 20-25 m en su tabla. Fusible máximo 16 A con un modelo de 18 A. |
| (F4) Manual de instalación de multisplit de 2 interiores, agosto 2009 (marca Surrey) | SECUNDARIA (fabricante) | Largo máximo 10 m. Equivalencia de torque en kgf·cm que no cierra; separación trasera de la exterior de solo 4,5 cm en una figura. |
| (BP) "Buenas prácticas en los procesos de instalación y mantenimiento de sistemas de refrigeración y aire acondicionado", Barletta (ONU Ambiente) y Acevedo (ONUDI), MPCEIP Ecuador, 2021 | SECUNDARIA (**confiabilidad alta**) | Documento del programa del Protocolo de Montreal. Base de vacío, nitrógeno, recuperación, refrigerantes y diagnóstico. **No** copiar sus conversiones de unidades (tiene errores en pág. 35 y 74). Sus valores de sobrecalentamiento y subenfriamiento son de refrigeración con válvula termostática, no de split. Cita normas de EE. UU. (DOT, EPA) como referencia, no como norma argentina. |
| (MB) "Manual básico de sistemas de aire acondicionado y extracción mecánica de uso común en arquitectura", Colocho, Daza y Guzmán, Univ. Dr. José Matías Delgado, El Salvador, 2011 | SECUNDARIA (**confiabilidad baja**) | Trabajo de seminario de arquitectura. Sirve para conceptos, ubicación y extracción. **Errores:** dice que la condensadora produce el agua, que R-410A y R-407C "no tienen retirada", fechas europeas del R-22. Tensiones de 110-480 V a 60 Hz: **no aplican** en Argentina. Su fórmula de carga térmica es solo orientativa. |
| (P1) Pliego DGCyE Prov. de Buenos Aires, Región 10, "Instalación de equipos split inverter", General Rodríguez, 2022 (Expte. 4050-236643) | SECUNDARIA | Útil por la **estructura de ítems** de sus 9 cómputos. No usar sus valores eléctricos como regla: erratas ("Dec. 351/96", "IEC 898") y admite retorcer cables de más de 4 mm² (la 770 no). |
| (P2) PETP UNL "Instalaciones eléctricas para aires acondicionados · Aulas", Santa Fe, 2025 | SECUNDARIA | Preinstalación de splits: toma 20 A, condensado PVC Ø 40, caño camisa Ø 60. **NO USAR su tabla de sección de PE** (queda por debajo de la 770). Erratas de normas ("IRAM 62667", "7500 V"). |
| (P3) Anexo VI "Distribución de energía eléctrica", Tribunal Electoral de Santa Fe (sin fecha) | SECUNDARIA | Línea de AA exclusiva y protección por equipo, rotulado, garantía de 12 meses. **No pone diferencial** en la línea de AA: no replicar (la norma lo exige). |
| Anexo VII "Manual de normas y procedimientos de instalación" (redes informáticas en escuelas, DGCyE) | Fuera de ámbito | Cita la "AEA 90365", que no existe. Pide tomas Schuko. Nada de aire acondicionado. |
| Ordenanza 3419/83 de Rosario (reglamento de instalaciones eléctricas interiores) | **NO USAR** (técnicamente) | Texto de 1983, incompleto (remite a un reglamento que no transcribe). Sigue publicado en rosario.gob.ar; no se encontró norma que lo derogue. Superado por la AEA: retorno **negro**, fase roja, neutro azul, tierra con cable desnudo, 15 A para 2,5 mm². Solo sirve como dato histórico. |
| Nota web "Tratamiento de aire: Norma IRAM 80400" (2022) | Fuera de ámbito | Calidad de aire en establecimientos de **salud**, no domicilios. |

## Lote 3 · artículos de la revista Ingeniería Eléctrica (recibido el 2026-10-02)

38 artículos convertidos de PDF a texto. Todos son **SECUNDARIA**: sirven si no contradicen a las fichas 01 a 22. Base de las fichas 23 a 30. De ninguno se copió texto: solo datos en palabras propias. **No** se copiaron correos, sitios personales, marcas ni promociones que traen los artículos.

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Farina, "Sistema de puesta a tierra", partes 1, 2, 4, 5, 6 y 7 (2022-2023) | SECUNDARIA | 23 | Buena base de resistividad, electrodos y cálculo. Errores: unidad "Ω/m" (es Ω·m), fórmulas de cortocircuito mal transcriptas (parte 6), 30 °C de referencia (la 770 usa 40 °C), conductor de PAT de 2,5 mm² (la 770 pide 4 mm²). Todas sus cláusulas son de la **771**. |
| Farina, "Sistema de puesta a tierra", parte 3 (2022) | Fuera de ámbito | 23 | Neutro de transformadores y generadores (media tensión). Solo se rescata la mención de IRAM 2379. |
| Miravalles, "Tierras extrañas" (2021) | SECUNDARIA (opinión y práctica) | 23 | **No usar** su prueba del PE anulando el diferencial (riesgosa, no normalizada). |
| Miravalles, "Calefacción eléctrica y falta de puesta a tierra" (2022) | SECUNDARIA (opinión y práctica) | 23 | "Adaptadores prohibidos" sin cláusula: no afirmar. |
| Farina, "Protección contra las sobretensiones", parte 1 (2024) | SECUNDARIA | 26 | El título no coincide: trata de **sobrecorrientes** (Icn / Ics). |
| Farina, "Protección contra las sobretensiones", partes 2, 3 y 4 (2024-2025) | SECUNDARIA | 24 | Parte 3: umbrales AQ invertidos (gana ficha 05). Parte 4: fila "220-240 V con punto medio" no aplica en Argentina; verificar la Tabla 44.3 antes de publicar. |
| Santos y otros, "Los varistores de óxido metálico" (2026) | SECUNDARIA (confiabilidad alta en lo conceptual) | 24 | Autores vinculados a un fabricante. Trae un correo personal: no copiar. |
| Farina, "Accidentes eléctricos" (2026) | Opinión | — | Sin datos técnicos. |
| Nota institucional sobre productos eléctricos inseguros (2026) | SECUNDARIA (baja) | 29 | Porcentaje de incendios sin fuente: no usar. QR obligatorio: verificar. |
| Nota sobre un laboratorio de ensayos eléctricos (2026) | Fuera de ámbito | — | Comercial y de media tensión. |
| Farina, "Alimentación de los motores eléctricos trifásicos según la reglamentación de la AEA" (2024) | SECUNDARIA (alta, con reservas) | 25 | Sección 558 no verificada. Dice que la protección de cortocircuito "no se menciona": en vivienda sí la exige la 770. |
| Farina, "Tableros, canalización y motores eléctricos" (2026) | SECUNDARIA | 25 | General. |
| Notas de un fabricante de motores: mono o trifásico (2021), motor de baja tensión (2025), ola de calor (2025), altura (2025), mantenimiento (2026), sobrecalentamiento (2026) | SECUNDARIA (fabricante) | 25 | **No usar** "monofásico hasta 14 kW" ni "el monofásico ahorra consumo". Valores de altura: orientativos del fabricante. |
| Nota de un fabricante de bombas, "Bomba centrífuga: paso a paso para purgarla" (2022) | SECUNDARIA (fabricante) | 27 | Manda encender antes de poner la tapa: se reordenó en la ficha. |
| Berizzo, "Motor de inducción asincrónico" (2021) | SECUNDARIA | 25 | Solo conceptos de 50 Hz y V/Hz. Tolerancia de frecuencia 5-10 %: no usar. Alta frecuencia: fuera de ámbito. |
| Berizzo (traducción de Miller), "Ondas de torque en motores eléctricos" (2025) | Fuera de ámbito | — | Teoría avanzada; traducción de un tercero. |
| Farina, "Medición e indicación en tableros eléctricos" (2023) | SECUNDARIA | 26 | Usa "BA4" para no idóneos: error (ver ficha 09). |
| Farina, "Borneras" (2023) | SECUNDARIA (baja) | 26 | Pocos datos concretos. |
| Nota de un fabricante sobre control de temperatura y humedad en tableros (2026) | SECUNDARIA (catálogo) | 26 | Sin valores recomendados. |
| Farina, "Sistema de agua en los inmuebles de propiedad horizontal" (octubre 2019) | SECUNDARIA | 27 | **No usar** "control hasta 48 V": la 770 pide MBTS (ficha 10). No menciona diferencial ni falta de fase. |
| Piumetto, "Algunas cuestiones técnicas acerca de la eficiencia energética" (2024) | SECUNDARIA | 28 | Redactado por la revista a partir de una charla. |
| Nota de un fabricante, "Corrección del factor de potencia: algunos conceptos clave" (2026) | SECUNDARIA (baja-media) | 28 | Sin números. "Mayor consumo de energía" es impreciso. |
| Mendivil, "El electricista matriculado y el profesional de Higiene y Seguridad" (2026) | SECUNDARIA | 29 | Firma conjunta = interpretación del autor. Validez de 12 meses: verificar. Estadística local y promoción de evento: no usar. |
| Farina, "Protección de inmuebles", partes 1 y 2 (2022-2023) | SECUNDARIA | 30 | Transcribe la 771B.9 (escribe "90365": error). |
| Farina, "Mantenimiento e inspección en estaciones de servicio" (2022) | SECUNDARIA (ámbito especial) | 30 | Sección 790. Sin plazos numéricos. |

## Lote 4 · estudios técnicos de la AEA (recibido el 2026-10-31)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Semerdjian, "Análisis del factor F de incremento del potencial de tierra en redes de BT con gestión de neutro TN múltiplemente conectado a tierra", AEA, v1.0, agosto 2023 (8 págs.), https://aea.org.ar/pdfviewer/estudio-factor-f/ | SECUNDARIA | 35 | Estudio técnico publicado por la AEA, no reglamentación. Trata la **red de la distribuidora** (TN), no la vivienda (TT): para la vivienda mandan las fichas 06, 23, 31 y 33. Se apoya en EN 50522:2022 y AEA 90479-1:2020, que **no** están en esta biblioteca. La fórmula de RPAT (ec. 5) no se pudo leer bien: no usarla. "Todos los derechos reservados": no subir el PDF ni copiar texto. |
| Texto técnico "Evaluación de las incertidumbres de medición" (mediciones directas), con aval de la AEA, recibido el 2026-10-31 (autor no indicado) | SECUNDARIA de confianza | 36 | Resume CIPM INC-1 (1980), GUM (IRAM 35050) y EA-4/02 (IRAM 35051), que **no** están en esta biblioteca. Factores k de la distribución triangular (2,33 / 2,42) no coinciden con la GUM (≈ 1,90 / 2,20): no usarlos sin verificar. Las mediciones indirectas no se recibieron. |

## Lote 5 · baños, cocinas y lavaderos (recibido el 2026-11-06)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| AEA 90364-7-701, **edición 2012**, completa (40 págs.: texto, Anexo A unifilares, Anexo B figuras, Anexo C calefacción por cables y folios) | **PRIMARIA** | 37 | **Base de la ficha 37.** Texto oficial leído desde una copia publicada en Scribd (documento 769406911). Páginas citadas: las impresas. Cotas de las figuras B.6 a B.9 leídas de los dibujos. Verificar vigencia, adendas y corrigendas en aea.org.ar. Uso exclusivo: no subir el PDF al repo. |
| AEA 90364-7-701, edición 2011 (16 págs. de texto, sin anexos) | Reemplazada | — | Primera copia leída (Scribd 400193616). La edición 2012 la reemplaza. Diferencias: en 2011 el caño de zonas 0 y 1 era "rígido"; en 2012 se pide embutido y aislante, con referencia a 521.8 y 521.9. Los pisos calefactores pasaron de 701.771-E a 701.55.7.7 y Anexo C. |
| Tolocka, "Instalaciones eléctricas en baños según la reglamentación AEA", profetolocka.com.ar, 21-10-2024 | SECUNDARIA | 37 | Resume la 701 edición 2012 y coincide con ella. Su Fig. 3 reproduce las figuras B.7 y B.8. Ya no hace falta: la ficha 37 usa el texto completo. |
| Galizia, "Clasificación de áreas en las instalaciones eléctricas", COPAIPA (Salta), febrero 2011 | SECUNDARIA (**histórica**) | 37 | Autor: secretario del CE-10 de la AEA. Describe la **701 edición 2002** y adelanta el borrador de 2011, que coincide con la ficha 37. **No usar** sus figuras 701.A a 701.D de 2002: zona 2 hasta 2,25 m (hoy hasta el cielorraso), zona 3 de 2,40 m (hoy todo el resto del local), lavatorio con H = 60 cm sobre el borde (hoy 0,40 m; el radio de 0,40 m y los 0,15 m siguen igual). Sirve para piscinas (702), saunas (703) y áreas con riesgo de explosión (771), fuera del alcance del planificador. |

## Lote 6 · símbolos gráficos IRAM (recibido el 2026-11-06)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| IRAM 2010 Parte III, "Símbolos gráficos electrotécnicos. Aparatos y dispositivos de mando y protección", diciembre 1988 (33 págs., escaneada sin texto) | **PRIMARIA** (con reservas de vigencia) | 38 | Equivale a IEC 617-7 (1983), hoy reemplazada por IEC 60617. Sirve para esquemas y unifilares, **no** para el plano de planta. No trae símbolo propio de diferencial ni de termomagnética. Verificar edición vigente en iram.org.ar. Derechos de IRAM: no subir el PDF ni copiar los dibujos. |

## Lote 7 · manual de capacitación de Córdoba (recibido el 2026-11-06)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| *Manual del Instalador Electricista · Categoría III*, 2.ª edición, Fundación Relevando Peligros, Córdoba, 2020 (408 págs.) | SECUNDARIA | 39, 40, 41, 42 | Manual de capacitación para la Ley 10.281 de Córdoba. Se apoya en la AEA 90364-7-771 (2006) y en la Guía de 10 kW de la AEA. Útil para croquis, cómputo desde el plano, efectos de la corriente, lámparas, presupuesto e inspección. Los módulos I y II (matemática y electrotecnia básica) no se procesaron como fichas. |

**No usar del manual** (contradice la 770 o normas vigentes; en vivienda manda la 770):
- Tiempos de disparo del diferencial 0,2 s / 0,1 s / 0,04 s con 10 × IΔn (pág. 137). Vale IEC 61008-1: 300 ms / 150 ms / 40 ms con 5 × IΔn.
- Hasta 3 circuitos en un caño con carga total de **20 A** (págs. 285 y 298). La 770 admite termomagnéticas que sumen hasta **36 A** (ficha 07).
- Retornos y alimentación de llaves de **1,5 mm²** (pág. 309). La 770 pide **1 mm²** como mínimo (ficha 04).
- Termomagnética de **15 A** con cable de 1,5 mm² en el ejemplo (pág. 333). En la 770 el IUG lleva hasta **16 A** (ficha 02).
- Circuitos IUE y TUE con 12 bocas y tabla de puntos mínimos por ambiente (págs. 280-287): son de la **771**. En vivienda dentro de la 770, usar la ficha 02.
- Zonas del baño de la **edición 2002** de la 701 (pág. 311: zona 2 hasta 2,25 m, zona 3 de 2,40 m). Usar la ficha 37 (edición 2012).
- Símbolo de "termomagnético unipolar o monofásico" (tabla 13, pág. 57): en vivienda monofásica la 770 prohíbe termomagnéticas unipolares (ficha 05).
- Caída de tensión 3 % / 5 % y aislación de 1000 Ω/V (págs. 322-323 y 349): usar las fichas 04 y 12.

## Lote 8 · símbolos de planta y dibujo técnico (recibido el 2026-11-06)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| IRAM 2010, Sección IV, "Símbolos gráficos electrotécnicos para instalaciones de alumbrado, calefacción y fuerza motriz", Apéndice II de un libro técnico (4 págs., escaneadas, sin datos del libro) | **PRIMARIA** (reproducción; vigencia a verificar) | 43 | **Simbología para el plano de planta**: bocas, llaves, tomas, tableros, medidor, cañerías y montantes. Desciende de la IRAM 2010 de 1941. Tiene un toma sin tierra (A 2919) que en vivienda no corresponde: usar A 2920. |
| IRAM, *Manual de normas de aplicación para dibujo técnico*, edición XXVII (146 págs., escaneado) | **PRIMARIA** | 44 | Se procesaron IRAM 4502 (líneas), 4503 (letras), 4504 (formatos), 4505 (escalas), 4508 (rótulo) y 4513 (acotación). Las normas de dibujo mecánico (roscas, engranajes, perfiles, terminado superficial) no aplican. Derechos de IRAM: no subir el PDF. |
| Resolución ENRE 207/95: Reglamentación AEA para la ejecución de instalaciones eléctricas en inmuebles (1995) | **NO USAR** | — | Reglamentación vieja, reemplazada por la AEA 90364 (770, 771, 701). Solo dato histórico. |
| Anexo VII "Manual de normas y procedimientos de instalación" (redes informáticas en escuelas) | Fuera de ámbito | — | Ya registrado en el Lote 2. Recibido otra vez. |

## Lote 9 · código de edificación (recibido el 2026-11-06)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Código de Edificación de la Ciudad de Buenos Aires, texto ordenado Ley 6.100 y Ley 6.438 (BOCBA 17/08/2021), 492 págs. | **PRIMARIA** (solo CABA) | 45 | Se procesaron: clases de locales, alturas, superficies y lados mínimos de vivienda, cocina, circulaciones, unir y dividir locales, puertas, baños, iluminación y ventilación, medidores, instalaciones eléctricas y muros. **No** trae espesores de tabiques ni muros comunes: los remite a los Reglamentos Técnicos, que no están en esta biblioteca. Fuera de CABA, usar solo como referencia. |

## Lote 10 · código de edificación de Córdoba (recibido el 2026-11-06)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Código de Edificación de la Ciudad de Córdoba, compilado, Ord. 9387/95 y modificatorias (hasta Ord. 13238/22), reglamentado por Dec. 463/96. Dirección de Obras Privadas y Uso del Suelo. 124 págs. | **PRIMARIA** (solo ciudad de Córdoba) | 46 | Se procesaron: grupos de locales, dimensiones mínimas de vivienda, alturas, iluminación y ventilación, baños, subdivisión, puertas y pasillos, muros, instalación eléctrica y medidores. **No** fija espesores de muros ni tabiques, ni ancho de puertas y pasillos internos de la vivienda. La instalación eléctrica la remite a EPEC y a la AEA 90364-7-771 ed. 2006 "o las que la reemplacen". Fuera de la ciudad de Córdoba, usar solo como referencia. |

## Lote 11 · Reglamentos Técnicos de muros, CABA (recibido el 2026-11-06)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Reglamento Técnico RT 020105-01 "Muros cerámicos", versión 2 (dic. 2022). Anexo 17, Res. MJGGC-SSGU 205/22. 7 págs. | **PRIMARIA** (solo CABA) | 48 | Fija medianeras de 0,30 y 0,45 m, muro privativo de 0,15 m, canaletas (5 cm en medianera de 0,30 y en muro privativo) y nichos de medidores a 5 cm del eje. **No** fija tabiques interiores de ladrillo. |
| Reglamento Técnico RT-041300-020105-02 "Muros no cerámicos", versión 2 (dic. 2022). Anexo 18, Res. MJGGC-SSGU 205/22. 6 págs. | **PRIMARIA** (solo CABA) | 47 | Espesores mínimos de HCCA: 12,5 cm exterior y entre unidades; 7,5 cm tabique interior y sanitario; 10 cm caja de escalera. Procedimiento para embutir caños en HCCA. Hormigón y piedra: sin espesores fijos. |

## Lote 12 · AEA 770 edición 2026 (recibido el 2026-11-06)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| @aeaconectada (cuenta oficial de la AEA), Instagram, 26/10/2026: "Lo que debés saber de la nueva edición de AEA 90364-7-770", carrusel de 5 placas | **OFICIAL, resumen** | 49 | Tipo AC no apto; PAT máx. 100 Ω en TT con diferencial ≤ 300 mA (antes 40 Ω); movilidad eléctrica, FV, calefacción por cables, SAI/UPS, THD, simultaneidad, IEC 61439. No trae texto ni fecha de vigencia. Falta el texto completo de la edición 2026. |
| Electroclima, carrusel "AEA 90364-7-770 · Nueva edición (noviembre 2026)", Instagram, placas 2 a 9 de 10 | **SECUNDARIA** (divulgación) | 50 | Comparación 2017 vs 2026 por tema. Columna 2017 coincide con las fichas 02, 04, 06 y 07. Placas generadas con IA: confirmar cada valor 2026 con el texto de la norma. Excepción de 200 Ω y cambio de TUG en dormitorio > 12 m²: verificar. |

## Lote 13 · AEA 770 edición 2026, presentación oficial (recibido el 2026-11-19)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Video "Experiencia AEAconectada", canal oficial de YouTube de la AEA (fsa10yqfvFg), 1 h 37 min. Transcripción automática | **OFICIAL, oral** (redactores del Comité 10) | 52 | Confirma la ficha 51 y corrige: tipo B no para todo wallbox; 200 Ω con autoridad provincial y 30 mA; IUE 120 VA × 2/3 confirmado. La transcripción puede tener errores. |
| Nota "Novedades en la sección 770 de la AEA 90364", crónica del encuentro "Experiencia AEA conectada" (medio sin identificar) | **SECUNDARIA** (crónica de presentación oficial) | 51 | Obligatoria desde 1/3/2027. Errores detectados: tipos B y F invertidos; excepción de 200 Ω sin la condición de 30 mA; "10 A por carga" mal redactado. Dato dudoso: IUE 500 → 120 VA por boca. Confirmar con el texto de la norma. |

## Lote 14 · pilar y acometida T1 de Edenor y Edesur (recibido el 2026-11-22)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Edenor, "Acometida aérea - Tarifa 1 · Pilar de mampostería para suministro individual" (T1-AA-SMT-M), oct. 2025. https://www.edenor.com/files/2026-03/T1-AA-SMT-M.pdf | **PRIMARIA** (área Edenor) | 53 | Medidas del pilar, alturas, caños, protecciones y conductores del TP. Dibujo sin texto seleccionable: cotas leídas a ojo. |
| Edenor, "Pilar para suministro individual construido sobre línea municipal" (T1-AA-SMT-LM), oct. 2025. https://www.edenor.com/files/2025-12/T1-AA-SMT-LM.pdf | **PRIMARIA** (área Edenor) | 53 | Acometida en fachada, distancias de seguridad a la edificación, escalinata en zona inundable. |
| Edenor, "Acometida subterránea · individuales o agrupados hasta 6 medidores" (T1-AS-SMT), oct. 2025. https://www.edenor.com/files/2025-12/T1-AS-SMT.pdf | **PRIMARIA** (área Edenor) | 53 | Caja de toma 60 A, caño de 100 mm, poder de corte distinto al de la aérea. |
| Edesur, DGFV01 Anexo A "Inst. T1 Acom. Aérea" (pilar de mampostería mono y trifásico, fachada), publicado mar. 2026. https://www.edesur.com.ar/wp-content/uploads/2026/03/Pilart1_planos_aereos.pdf | **PRIMARIA** (área Edesur) | 53 | Medidas en mm, lista de materiales con matrícula Edesur. Hojas de fachada no transcriptas. |
| Edesur, "Pilar para medidor T1 tipo subterráneo" (2020). https://www.edesur.com.ar/wp-content/uploads/2020/06/pilart1_planos_subterraneo.pdf | **PRIMARIA** (área Edesur) | 53 | Monofásico transcripto. Remite al Anexo L (no publicado en el PDF). |
| Edenor, poste de madera en zona inundable (T1-AA-SMT-P-ZRI) y fichas de medidores agrupados | Sin procesar | — | Listados en https://www.edenor.com/hogares-y-comercios/nuevo-medidor |
| ENRE, Reglamento para la Conexión de Nuevos Suministros (T1R Edenor/Edesur), Res. ENRE 225/2011 y 269/2012 | Sin procesar | — | No se pudo leer (lectura automática bloqueada). |

## Lote 15 · reglamentos del ENRE para Edenor y Edesur (recibido el 2026-11-22)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| ENRE, Reglamento de Suministro de Energía Eléctrica (Edenor y Edesur, RQT 2025-2030), actualizado por Anexo XV Res. ENRE 303/2025 y Anexo XVI Res. ENRE 304/2025. 32 págs. https://www.argentina.gob.ar/enre/reglamentos/de-suministro | **PRIMARIA** (regulación) | 54 | Quién pone qué, límite de responsabilidad en el primer seccionamiento del TP, inspección en 5 días hábiles con constancia escrita, un solo punto de suministro, centro de transformación > 60 kVA, suspensión. Sin medidas de pilar. |
| ENRE, Reglamento de Aplicación para el Sistema de Medición Autoadministrada (Anexos I y II, 26/10/2018). 8 págs. https://www.argentina.gob.ar/enre/reglamentos/de-aplicacion-para-el-sistema-de-medicion-autoadministrada | **PRIMARIA** (solo Edenor) | 54 | Medidor prepago bicuerpo: medición afuera, teclado adentro. Sin detalles de montaje. |

## Lote 16 · Edesur, pilar subterráneo y Anexo L (recibido el 2026-11-22)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Edesur, "Pilar para medidor T1 tipo subterráneo" (pilart1_planos_subterraneo.pdf, 4 hojas, archivo 2015). https://www.edesur.com.ar/wp-content/uploads/2020/06/pilart1_planos_subterraneo.pdf | **PRIMARIA** (área Edesur) | 53, 55 | Hoja 1 en la ficha 53. Hojas 2 a 4 (pilar trifásico, fachada mono y tri) en la ficha 55. |
| Edesur, "Requisitos de seguridad eléctrica (Anexo L)", 1 hoja (archivo 2015) | **PRIMARIA** (área Edesur) | 55 | Basado en la Res. ENRE 1098/2006: doble aislación, cierre con herramienta, IP43/IK10 ("IP439"), interruptor automático en el TP, normas de cables y protecciones, señalización. |

## Lote 17 · Res. ENRE 225/2011 y Declaración de Conformidad (recibido el 2026-11-22)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Resolución ENRE N° 225/2011 (15/6/2011), texto de la resolución, 6 págs. | **PRIMARIA** (regulación) | 56 | Aprueba el Reglamento para la Conexión de Nuevos Suministros (Edenor, Edesur, Edelap). Deroga Res. 336/2009 y Nota 92.639. |
| Anexo I de la Res. ENRE 225/2011, texto copiado de la web del ENRE | **PRIMARIA** (regulación) | 56 | Definiciones, requisitos T1R monofásica (puntos 3.1 a 3.10), inspección inicial, inspección periódica; T1R trifásica, T1G, T2 y T3 BT. Modificado por la Res. 269/2012 (no recibida). |
| ENRE, formulario "Declaración de Conformidad de Instalaciones Eléctricas" T1R monofásico, edición 0 (2018). https://www.argentina.gob.ar/sites/default/files/conexiondomiciliaria_formulariodci_feb2018.pdf | **PRIMARIA** (formulario oficial) | 56 | Ítems a–e, variantes de protección con y sin tablero seccional. Cita la AEA versión 2006 (desactualizado). |
| Res. ENRE 336/2009 (y 184/2009, 264/2009) | **DEROGADA** | — | No usar. Derogada por la Res. 225/2011, Art. 3°. |

## Lote 18 · Res. ENRE 269/2012 (recibido el 2026-11-22)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Resolución ENRE N° 269/2012 (26/9/2012, BO 2/10/2012, N° 32.492, pág. 29). https://www.argentina.gob.ar/normativa/nacional/norma-202726 | **PRIMARIA** (regulación) | 57 | Sustituye el punto 3.8 de la Res. 225/2011 (texto nuevo en su Anexo I, no publicado) y aprueba el formulario DCI (Anexo II). DCI también para cambio de tarifa y aumento de potencia. |

## Lote 19 · quién firma la DCI y sello S (recibido el 2026-11-22)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Resolución COPIME N° 95/2026 (28/4/2026, BO 11/5/2026, N° 35.906, pág. 31), texto de argentina.gob.ar/normativa | **PRIMARIA** | 58 | Idóneos con cursos no homologados (CIMEBA Nivel 3; ACYEDE, Mónaco, Newton, Milán, Aula 365): siguen inscriptos, pero los nuevos, reinscriptos y provisorios vencidos no pueden firmar DCI. |
| Resolución SICyM N° 92/98 (16/2/1998, BO 18/2/1998, N° 28.839, pág. 5), texto actualizado de Infoleg | **PRIMARIA** | 58 | Sello S: certificación obligatoria del equipamiento de baja tensión (≤ 1.000 V CA / 1.500 V CC) por organismo acreditado OAA, según IRAM o IEC. Prohíbe clases de aislación 0 y 0I. |

## Lote 20 · pilar de obra y certificados del Colegio de Técnicos PBA (recibido el 2026-11-22)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| ENRE, "Reglamento para la Conexión de Pilares de Obra", edición 2024 (4 págs.) | **PRIMARIA** (regulación) | 59 | T1G mono y trifásico, Edenor y Edesur: requisitos 3.1 a 3.12, inspección inicial, inspección anual obligatoria, final de obra con Res. 225/2011 y 269/2012. |
| Colegio de Técnicos de la Provincia de Buenos Aires, Res. N° 782/11 (13/10/2011) con Anexos 1 a 3 (CAIE T1R monofásico, Planillas A y B). PDF escaneado | **SECUNDARIA** (modelo de un colegio) | 60 | Certificados para el visado colegial en Edenor, Edesur y Edelap. Planilla B con mediciones de aislación (MΩ), PAT (Ω) y continuidad. Hojas 5 y 6: ejemplos con datos de prueba, no transcriptos. |

## Lote 21 · formularios DCI del COPITEC (leídos el 2026-11-22)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| COPITEC, "Formularios Varios a Utilizar": DCI Trifásico Planillas A y B, DCI Monofásico (Anexo II, ed. 0, 12/10/2012), DCI Distribuida mono y trifásico. https://www.copitec.org.ar/formularios-varios-a-utilizar/ | **PRIMARIA** (formularios de un consejo profesional) | 61 | Leídos por resumen automático del PDF. La DCI monofásica es el Anexo II de la Res. ENRE 269/2012. Planillas A y B = modelo Res. 717/10, igual al del Colegio de Técnicos PBA. |

## Lote 22 · formularios DCI originales y nota de autorización de Edenor (recibido el 2026-11-22)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| COPITEC, PDF originales: DCI Planilla Monofásico, Monofásico actualizado, Trifásico Planillas A y B, Distribuida mono y trifásico | **PRIMARIA** | 62 | Texto verificado. Corrige la lectura automática de la ficha 61. Error del formulario: PAT de la Planilla B en "MΩ" (debe ser Ω). |
| COPITEC, lista "Normativa de referencia" (links a Res. ENRE 225/11 y 269/12, Res. CTPBA 717/10, Res. SICyM 92/98, AEA vigente) | **PRIMARIA** (índice de fuentes) | 62 | — |
| Edenor, "Nota de autorización" PSC-1155-A, rev. 2 (ed. 30/05/2023, act. 01/03/2024). https://www.edenor.com/files/2025-07/Nota-Autorizacion.pdf | **PRIMARIA** | 62 | El titular autoriza a un tercero a hacer el trámite; se adjuntan los DNI. |

## Lote 23 · Edesur, DCI para electrodependientes (recibido el 2026-11-22)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Edesur, "Consideraciones sobre el Certificado DCI", v1, enero 2025 (18 págs.), con facsímil de la Nota ENRE NO-2021-82208385-APN-ENRE#MEC (2/9/2021). https://www.edesur.com.ar/wp-content/uploads/2025/01/Consideraciones-sobre-el-certificado-DCI-V1.pdf | **PRIMARIA** | 63 | DCI para recibir la FAE (electrodependientes): opción toda la vivienda u opción circuito independiente con plano; verificaciones a–g de Edesur (tensión > 95 %, IRAM 2071, PE en tomas, cámara de PAT); desvíos que invalidan la DCI. |

## Lote 24 · Planilla DCI del COPIME (recibido el 2026-11-22)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| COPIME, "Planilla DCI COPIME" (Planillas A y B, 2 hojas, archivo de enero 2022). Pie: "Anexo I - Planilla A - Resolución Nº 1027" | **PRIMARIA** (formulario de un consejo profesional) | 64 | PAT en Ω (correcto). Canalizaciones en mm. Inmueble con piso, nomenclatura y UF. Cierre con texto heredado ("Colegio de Ingenieros de la Prov. de Buenos Aires"). |

## Lote 25 · Edenor, juego completo de fichas T1 (recibido el 2026-11-22)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Edenor, fichas técnicas T1 "Octubre 2025": T1-AA-SMT-M, T1-AA-SMT-LM, T1-AA-SM-3, T1-AA-SM-6, T1-AA-SMT-3M-2T, T1-AA-ST-3, T1-AA-SMT-GC-6, T1-AS-SMT, T1-AS-SMT-GC-6 (PDF de 2 a 4 hojas cada una) | **PRIMARIA** | 65 | Agrupados y gabinete colectivo. Poder de corte por ficha (corrige la ficha 53). IP419 interior. Cotas 0,30 m (M) y 0,20 m (AS) leídas en el dibujo ampliado. |
| Edenor, página de nuevo medidor (texto e imágenes copiados por Fran) | **PRIMARIA** (web oficial) | 65 | 7 medidores o más: consultar a Edenor. Canales del trámite. Esquema de poste de madera para zona inundable de San Fernando y Tigre: **no recibido**. |

## Lote 26 · Áreas de concesión Edenor y Edesur (recibido el 2026-11-22)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Edenor, página "Nuestra área" (texto copiado por Fran): 20 municipios + zona noroeste de CABA, en 3 regiones | **PRIMARIA** (web oficial) | 66 | Lista completa de partidos de Edenor. |
| ENRE, mapa de distribución Edenor / Edesur (imagen de argentina.gob.ar) | **PRIMARIA** (imagen) | 66 | Sirve para ver la división de CABA. No alcanza para listar los partidos de Edesur. |

## Lote 27 · Edenor, poste de madera para zona inundable (recibido el 2026-11-22)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Edenor, ficha T1-AA-SMT-P-ZRI "Octubre 2025" (3 hojas, archivo de nov. 2025). Esquema exclusivo para zona inundable de San Fernando y Tigre | **PRIMARIA** | 67 | Poste de madera de 5,5 m, Ø 150 mm. Retención 4 m mín. Cajas estancas IP549 con TP. Caja a 2 m con escalera o a 1,40 m sin escalera. ICS 4.500 / 6.000 A. |

## Lote 28 · Edesur, T1 aérea en fachada y Tarifa 2 (recibido el 2026-11-22)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Edesur, DGFV01 Anexo A "Inst. T1 Acom. Aérea" (Pilart1_planos_aereos.pdf, 4 hojas, archivo 2020), hojas 3 y 4 | **PRIMARIA** | 68 | Fachada mono y tri: caño 34 mm int., retención 3.000 mm mín., caja base 1.200 / borde superior 1.800, caños 19/32 mm, cable 4/6 mm². Cita "res 95/98" (es Res. SICyM 92/98). |
| Edesur, planos "T2 Aérea" y "T2 Subterránea" (4 hojas cada uno, sin código ni fecha) | **PRIMARIA** | 68 | Medición directa (TM y diferencial tetrapolares 63 A, cable 16 mm²) e indirecta hasta 100 kW. Pilar 1.000 × 500 mm. |

## Lote 29 · ENRE, pilares de obra (leído el 2026-11-22)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| ENRE, página "Pilares de obra" (argentina.gob.ar/enre/uso-eficiente-y-seguro/pilares-de-obra) | **PRIMARIA** | 69 | Remite a los requisitos constructivos de cada distribuidora y a la Res. ENRE 380/2015. Certificación anual si la obra dura más de un año. Sin medidas. |
| ENRE, formulario DCI "Pilar de Obra" T1G (pilarobra_formulariodci_mar2018.pdf) | **PRIMARIA** (leído por resumen automático) | 69 | Verifica el Anexo I de la Res. ENRE 380/2015. Inicial o anual. Ítems a–e. Nota (2) admite diferencial en el seccional: el reglamento 2024 lo pide en el principal. |
| Textos de Google, Variplast, cooperativa sin nombre e imagen de kit (pasados por Fran) | **NO USAR** | — | Fuentes no oficiales o de otra jurisdicción. Variplast contradice a Edenor (tablero a 1 m, termomagnética de 32 A máx.). |

## Lote 30 · AEA 90364-6, verificaciones (leído el 2026-11-26)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| AEA 90364-6, 3.ª edición 2025 (ISBN 978-987-1975-88-4), PDF pasado por Fran | **PRIMARIA** | 70 | Verificación inicial y periódica, tablas 613.I (aislación) y 613.II (diferenciales), muestreo IRAM 15-1, frecuencias (622), informes, mantenimiento y manual de operaciones. Desde este lote, la AEA 90364-6 **sí** está en la biblioteca. Aislación ≥ 1 MΩ: difiere de la ficha 12 (770 ed. 2017, 0,5 MΩ). |

## Lote 31 · normas IRAM de símbolos, tierra y fichas (recibido el 2026-11-30)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| IRAM 2010 Parte VI, "Símbolos para generación, transformación y conversión de energía eléctrica", diciembre 1990 (20 págs., escaneada). El archivo se llamaba "parte 4" | **PRIMARIA** (con reservas de vigencia) | 71 | Equivale a IEC 617-6 (1983), hoy IEC 60617. Motores, transformadores, inversor, rectificador, baterías y generador fotovoltaico para unifilares. No sirve para el plano de planta. Derechos de IRAM: no subir el PDF. |
| IRAM 2379, 2.ª edición 2008-12-30 (24 págs.) | **PRIMARIA** | 72 | Clasificación TN-S, TN-C-S, TN-C, TT e IT. No fija valores de resistencia ni elige el esquema de la vivienda (manda la AEA 770: TT). Remite a IRAM 2281-1, 2281-2 y 2281-3, que no están en esta biblioteca. |
| IRAM 2073, 3.ª edición 2009-11-12 (17 págs., escaneada) | **PRIMARIA** | 73 | Fichas (machos) 2P+T de 10 A y 20 A, 250 V. Medidas, colores de bornes y posición de espigas vista desde las espigas. Se apoya en IRAM-NM 60884-1, que no está en esta biblioteca. **No** es la norma del tomacorriente (IRAM 2071). |

## Lote 32 · proyecto final de carrera UTN, Escuela Técnica N° 6 (recibido el 2026-11-30)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Cabral, D., *Instalación Eléctrica de Escuela Técnica N° 6, San José (E. R.)*, PFC Ingeniería Electromecánica, UTN FRCU, 2018 (366 págs. con anexos). Tutor: Ing. J. M. Morales | **SECUNDARIA de confianza** | 74 a 81 | Proyecto completo de un edificio escolar: típicos, cargas, sección, caída de tensión, cortocircuito, selectividad, DPS, malla de tierra (Schwarz), pararrayos, bandejas, tableros y factor de potencia. Base: AEA 90364-7-771 (2006). **No** es vivienda. |

**No usar del proyecto** (detalle en cada ficha):
- La cita "AEA 90364-7-701" como norma general (es la de baños). Las tablas que usa son de la 771.
- Diferenciales clase AC en obra nueva (no aptos desde la 770 2026 en vivienda).
- 3 × 380 / 220 V como tensión normalizada (hoy 400 / 230 V).
- "Resolución N° 206/08" que exige 10 Ω: no identificada.
- Tiempo de desconexión de 0,01 s para U0 = 220 V en TT (corresponde 0,06 s, ficha 76).
- Totales de potencia del taller de hojalatería de la planilla 4 (ficha 75).
- Cuenta de módulos del tablero TTBE1: da 38,4, no 32 (ficha 80).
- Selectividad 300 / 500 mA entre diferenciales: no cumple la relación de 2 veces del propio proyecto (ficha 77).
- Método de pararrayos con coeficientes C2-C5 y eficiencia E: reemplazado por AEA 92305 / IEC 62305 (ficha 79).
- Marcas y códigos de productos.

## Lote 33 · nota técnica de un fabricante de motores (recibido el 2026-12-05)

| Documento | Estado | Ficha | Notas |
|---|---|---|---|
| Motores DAFA, *¿Qué son el Factor de Servicio y el Grado de Protección IP? Cómo seleccionar un motor eléctrico según sus condiciones de trabajo*, nota técnica (motoresdafa.com.ar) | **SECUNDARIA de confianza** | 82 | Fabricante argentino de motores. Contenido revisado por profesionales. Cita IEC 60529 e IEC 60034-5. |

**No usar de la nota:**
- El nombre de la marca en posteos y notas.
- El SF 1,15 como valor general: es un ejemplo. Vale el SF de la placa.

## Normas citadas que **no** están en esta biblioteca

Si un tema depende de ellas, verificar en fuente oficial antes de afirmar:
- AEA 90364 partes 1 a 5 (reglas generales; por ejemplo, dónde va la llave unipolar). La Parte 6 (verificaciones, incluida la prueba de polaridad 613.8) **ya está incorporada** en la ficha 70 (Lote 30).
- AEA 90364-7-701: **ya incorporada** completa en la ficha 37 (edición 2012, Lote 5).
- AEA 95150 (acometida, pilar y medición). Las fichas de Edenor y Edesur (ficha 53) cubren el pilar T1 de cada distribuidora, no la AEA 95150.
- AEA 92305 (protección contra rayos). La ficha 79 explica el método viejo; no reemplaza a esta norma.
- IRAM 2071 (tomacorrientes 2P+T: posición de los bornes). La ficha (macho) sí está: IRAM 2073 en la ficha 73.
- IEC 61008 / 61009 (diferenciales), IEC 60898-1 (termomagnéticas).
- AEA 90364-3 (influencias externas, AQ), 90364-4-43 (sobrecorrientes), 90364-4-44 (sobretensiones, 442 y 443), 90364-5 (sección 558 motores, 552), 90364-8 (eficiencia energética), 90364-7-790 (estaciones de servicio). Citadas en el Lote 3.
- IEC 61643-11 (DPS), IEC 60038 (tensiones normalizadas), IEC 60721 (condiciones ambientales), IEC 60034-1 (motores), IEC 60034-5 (IP de máquinas rotativas), IEC 60529 (grados IP; resumen en la ficha 82).
- IRAM 2379 (esquemas de conexión a tierra): **ya incorporada** en la ficha 72 (Lote 31). IRAM 2281-1, 2281-2 y 2281-3 (puesta a tierra), IRAM-NM 60884-1 (fichas y tomacorrientes, requisitos generales), IRAM 2004 (conductores de cobre desnudo).
- Resolución SRT 900/2015 (texto completo), Ley 19.587 y Decreto 351/79.
