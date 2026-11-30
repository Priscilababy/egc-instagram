# 72 · Esquemas de conexión a tierra TN, TT e IT (IRAM 2379:2008)

Fuente: IRAM 2379, segunda edición, 2008-12-30, "Sistemas (redes) de distribución y de alimentación eléctrica en corriente alterna. Clasificación de los esquemas de conexiones (puestas) a tierra de las redes de distribución y de alimentación y de las masas de las instalaciones eléctricas de baja tensión (tensiones nominales de hasta 1 000 V)" (24 págs.). Reemplaza a la edición de diciembre 1985. Páginas citadas: las impresas.
Estado: **PRIMARIA**. Antecedentes: NF C 15-100 (2002) y capítulos de IEC 60364 (cap. 0, pág. 5).
Derechos de IRAM: no subir el PDF ni copiar los dibujos.
La norma **clasifica** esquemas. No fija valores de resistencia ni elige el esquema de la vivienda. En vivienda manda la AEA 770: esquema **TT** (fichas 06, 49 y 50).

## Alcance (cap. 1, pág. 5)
- Redes de corriente alterna de baja tensión, hasta 1 000 V.
- Clasifica cómo se conectan a tierra la alimentación y las masas.
- Esa clasificación se usa para elegir la protección de personas, animales y bienes.
- Remite a IRAM 2281-1, 2281-2 y 2281-3 (puesta a tierra). **No** están en esta biblioteca.

## Definiciones útiles (cap. 3, págs. 5-6)
- **Alimentación:** todo el sistema desde la acometida hasta la fuente. Incluye los conductores de alimentación.
- **Instalación:** todo el sistema entre la acometida y cada punto de utilización.
- **Masas:** partes metálicas accesibles separadas de las partes con tensión solo por aislación básica. Pueden quedar con tensión por una falla.
- **Electrodo dispersor (toma de tierra):** jabalina, cable, alambre o conductor embebido en hormigón en contacto con el suelo.
- **Conductor de protección (PE):** une las masas con la toma de tierra, directo o por un conductor colector.
- **Conductor colector (CPE):** conductor al que llegan varios PE.
- **Placa colectora:** planchuela de cobre o bronce que une PE, colectores, electrodos y masas.
- **Tierra de referencia:** zona del terreno tan alejada del electrodo que no hay diferencias de potencial.
- **Corriente efectiva de falla a tierra:** valor eficaz mínimo de la corriente de falla que hace actuar las protecciones.

## Esquemas de conductores activos (5.1, pág. 7)
- Monofásico bipolar: 2 conductores (L-N o L1-L2).
- Trifásico tripolar: 3 conductores (L1-L2-L3).
- Trifásico tetrapolar: 4 conductores (L1-L2-L3-N).

## Qué significan las letras (5.2, págs. 7-8)
**Primera letra · la alimentación respecto de tierra:**
- **T:** neutro de la alimentación conectado directo a tierra.
- **I:** partes activas aisladas de tierra, o neutro a tierra por una impedancia.

**Segunda letra · las masas de la instalación respecto de tierra:**
- **T:** masas conectadas directo a tierra, sin importar la tierra del neutro.
- **N:** masas conectadas al neutro de la alimentación, que está a tierra.

**Tercera letra (si existe) · neutro y PE:**
- **S:** la protección la hace un conductor distinto del neutro (PE).
- **C:** neutro y protección en un solo conductor (**PEN**).

## Esquemas TN (5.2.1, págs. 8-10)
- Neutro de la alimentación a tierra. Masas unidas a ese neutro por conductores de protección.
- **TN-S:** PE separado del neutro en todo el esquema (fig. 1).
- **TN-C-S:** PEN en una parte del esquema y después N y PE separados (fig. 2).
- **TN-C:** PEN en todo el esquema (fig. 3).
- En TN el lazo de falla es todo metálico. Una falla franca fase-masa se vuelve un **cortocircuito**.
- Casos de TN-C-S:
  - **PEN distribuido:** el PEN va a tierra en varios puntos de la línea (fig. 4).
  - **Equipotencialización del neutro:** el PEN va a tierra solo en la entrada de la instalación. Ahí se separan N y PE (fig. 5).

## Esquema TT (5.2.2, págs. 9-12)
- Neutro de la alimentación a tierra. Masas de la instalación a **tomas de tierra distintas** de la del neutro (fig. 6).
- El lazo de falla pasa por la tierra: falla fase-masa → PE → toma de tierra de las masas → suelo → tierra del neutro → alimentación.
- La corriente de falla es **menor que un cortocircuito**. Igual puede generar tensiones peligrosas (pág. 11).
- Sigue siendo TT aunque las dos tomas de tierra queden unidas de hecho, por ejemplo por cañerías metálicas enterradas (figs. 7 y 8). Pasa a TN solo si cumple todas las reglas del TN (IRAM 2281-3, tabla 3, fila 2).
- **Caso habitual en Argentina (fig. 9, pág. 13):** red pública **TN-C con PEN distribuido** (por ejemplo, preensamblado con el neutro portante a tierra en los soportes) que alimenta una instalación **TT** (inmueble con jabalina propia).

## Esquema IT (5.2.3, págs. 13-15)
- Partes activas aisladas de tierra, o neutro a tierra por una impedancia.
- Masas a tierra separadas (figs. 10 y 11), en forma colectiva (fig. 12) o a la tierra de la alimentación (fig. 13).
- La **primera falla** a tierra da una corriente chica. No genera tensión de contacto peligrosa.
- Se recomienda **no** distribuir el neutro en IT. Si se distribuye, hace falta un estudio técnico.
- La norma no dice dónde se usa el IT. No es el esquema de la vivienda (AEA 770: TT).

## Anexo A · esquemas sin neutro (informativo, págs. 16-19)
- Redes en triángulo con una fase a tierra (TN, TT e IT con L3 a tierra). La norma dice que no son usuales.

## Anexo B · compatibilidad electromagnética (informativo, pág. 20)

| Alimentación | Instalación | Para CEM |
|---|---|---|
| TN-S | TN-S | El más recomendable |
| TN-C | TN-S | Recomendable |
| TN-C | TN-C | No recomendable |
| TN-C | TN-C-S | No recomendable |
| TN-C | TN-C en la entrada hasta la PAT principal y TN-S en los pisos | Recomendable |
| TT | TT | Cubre equipos informáticos dentro del inmueble. No cubre interconexiones entre inmuebles: requiere equipotencialización |
| TT | Transformador de aislación para armar un TN-S | Conveniente |
| IT | IT | Igual que TT |
| IT | Transformador de aislación para armar un TN-S | Conveniente |

- Hospitales, centros de telecomunicaciones y grupos de edificios con redes de datos: conviene TN-S.

## Avisos para posteos
- **No decir "la vivienda puede ser TN".** La IRAM 2379 solo clasifica. En vivienda la AEA 770 exige **TT** (ficha 06).
- **No unir neutro y tierra en el tablero de la vivienda.** Eso convertiría el TT en un TN sin cumplir sus reglas. La separación N-PE la exige la AEA (fichas 05, 06 y 09).
- "La red es TN-C y la casa es TT" es correcto y está dibujado en la fig. 9.
- Valores de resistencia de tierra: no salen de esta norma. Usar fichas 06, 49 y 50.
- La red TN de la distribuidora y el factor F: ficha 35.
