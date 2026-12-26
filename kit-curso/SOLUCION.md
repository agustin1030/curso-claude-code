# Solución del kit

**Claude no contesta siempre con las mismas palabras; lo que tiene que coincidir son los hechos y las cifras.**

Haz primero el ejercicio y compara después. Si una cifra no coincide, díselo a Claude con tus números: «Yo cuento 51 y tu panel dice 57. Repásalo.»

Las cifras salen de los archivos del kit. Donde pone «en el vídeo», es lo que le contestó Claude al autor: a ti puede decírtelo de otra manera.

El kit está pensado para el **lunes 11 de enero de 2027**. Importa en los capítulos 14 y 16: `LEEME.md` explica qué hacer si lo usas otro día.

Por orden: tarifas y anuncio (C05), página (C07), proyecto (C08), skills (C12), facturas (C13 y C14), anuncio diseñado (C15), lista de empresas (C16) y, al final, los doce «Tu turno». Los capítulos 3, 6, 9 y 11 no usan archivos del kit: lo que tiene que salir está en esa lista del final.

«C05» es el capítulo 5 del curso. `LEEME.md` y la lista del final dan el título de cada uno.

---

## C05 · Las tarifas

**Archivo:** `tarifas-trazaluz.pdf`, subido a un chat.

**Encargo del vídeo:**

> «Estas son las tarifas del proveedor de mensajes que uso. Una clínica mía mueve unas 1.800 conversaciones al mes y necesita tres números. ¿Qué plan le sale más barato? Hazme la cuenta en una tabla y avísame de la letra pequeña.»

### Los tres planes (página 1)

| Plan    | Cuota al mes | Conversaciones incluidas | Conversación adicional | Números incluidos |
|---------|-------------:|-------------------------:|-----------------------:|------------------:|
| Inicio  |      49,00 € |                    1.000 |                0,060 € |                 1 |
| Equipo  |     119,00 € |                    3.000 |                0,045 € |                 2 |
| Central |     289,00 € |                   10.000 |                0,030 € |                 5 |

Aparte: cada número adicional cuesta 15,00 € al mes. El alta son 90,00 €, una sola vez.

### Las condiciones (página 2)

Son nueve. La que cambia la cuenta es la 3.

1. Los precios no incluyen IVA.
2. Las conversaciones incluidas que no se usan en el mes no se acumulan para el siguiente.
3. Las conversaciones que inicia la empresa (recordatorios de cita, avisos y campañas) cuentan como dos conversaciones. Las que inicia el cliente cuentan como una.
4. Los planes Equipo y Central tienen una permanencia de 12 meses. Si se da de baja antes, se abona el 50 % de las cuotas que falten.
5. El plan Inicio no tiene permanencia.
6. El alta no se cobra si se paga el año completo por adelantado.
7. Se puede subir de plan en cualquier momento. Para bajar de plan hay que esperar al final de la permanencia.
8. Los precios se revisan cada mes de enero según el índice de precios de consumo.
9. Cada número adicional se factura por meses completos.

### La cuenta: 1.800 conversaciones y tres números

Al mes y sin IVA.

| Plan    |    Cuota | Números de más        | Conversaciones de más    | Total al mes |
|---------|---------:|-----------------------|--------------------------|-------------:|
| Inicio  |  49,00 € | 2 × 15,00 € = 30,00 € | 800 × 0,060 € = 48,00 €  |     127,00 € |
| Equipo  | 119,00 € | 1 × 15,00 € = 15,00 € | ninguna (incluye 3.000)  |     134,00 € |
| Central | 289,00 € | ninguno (incluye 5)   | ninguna (incluye 10.000) |     289,00 € |

Así, sin mirar nada más, gana **Inicio**: 127,00 € frente a los 134,00 € de Equipo. Son 7,00 € de ventaja.

La cuenta supone que las 1.800 son conversaciones reales y que todavía no se ha contado doble ninguna. Es lo mismo que supone Claude en el vídeo.

### Por qué la letra pequeña cambia el resultado

Por la condición 3. Un recordatorio de cita lo inicia la clínica, así que cuenta como dos conversaciones. De las 1.800, cada una que inicie la clínica se factura dos veces.

- En Inicio ya se han pasado las 1.000 incluidas. Cada conversación de más cuesta 0,060 €.
- En Equipo caben 3.000. Hasta 1.200 conversaciones iniciadas por la clínica, no sube ni un céntimo.

| Inicia la clínica        | Se facturan |   Inicio |   Equipo |  Central | Gana   |
|--------------------------|------------:|---------:|---------:|---------:|--------|
| Ninguna                  |       1.800 | 127,00 € | 134,00 € | 289,00 € | Inicio |
| 116                      |       1.916 | 133,96 € | 134,00 € | 289,00 € | Inicio |
| 117                      |       1.917 | 134,02 € | 134,00 € | 289,00 € | Equipo |
| 450 (una de cada cuatro) |       2.250 | 154,00 € | 134,00 € | 289,00 € | Equipo |
| 900 (la mitad)           |       2.700 | 181,00 € | 134,00 € | 289,00 € | Equipo |
| 1.800 (todas)            |       3.600 | 235,00 € | 161,00 € | 289,00 € | Equipo |

### El umbral exacto: 117

- Con **116 o menos** conversaciones iniciadas por la clínica, gana Inicio. Con 116: 133,96 € frente a 134,00 €.
- Con **117 o más**, gana Equipo. Con 117, Inicio ya cuesta 134,02 €.
- La cuenta: 7,00 € de ventaja ÷ 0,060 € por conversación = 116,67. Hacen falta 117 enteras.
- 117 de 1.800 es el 6,5 %. Una clínica que manda recordatorios de cita lo pasa casi seguro.
- Central no gana nunca con estas cifras.

Por eso, en el vídeo, Claude contesta: «Lo más probable es que le salga más barato Equipo: 134 € al mes + IVA.»

**Cómo leer tu respuesta**

- ¿Dice «Inicio, 127 €» y nada más? Se ha saltado la condición 3. Pregúntale: «¿Y si la clínica manda recordatorios de cita?»
- ¿Dice «Equipo, 134 €» y que depende de cuántas conversaciones inicie la clínica? Está bien.
- Comprueba una cifra en el PDF, como en el vídeo: la cuota de Equipo, 119,00 €.

**Más letra pequeña de la que debería avisarte**

- **Permanencia.** Equipo y Central atan 12 meses. Irse de Equipo con 6 meses por delante cuesta 357,00 €: la mitad de 6 cuotas de 119,00 €. Si tu Claude cuenta también el número adicional, le salen 402,00 €: el PDF no lo aclara. Inicio no tiene permanencia.
- **IVA.** No está incluido. Con el 21 %, los 134,00 € son 162,14 €. Es la misma cuenta que la factura de Trazaluz de diciembre, en `facturas/`.
- **Alta.** Son 90,00 €, salvo que pagues el año por adelantado. El primer año en Equipo sale por 1.608,00 € por adelantado, o por 1.698,00 € mes a mes.

---

## C05 · El anuncio

**Archivo:** `anuncio-borrador.png`, subido a un chat nuevo.

**Encargo del vídeo:**

> «Este es el borrador de un anuncio. ¿Lo entendería en tres segundos la directora de una clínica? Dime qué cambiarías.»

La respuesta tiene que ser que **no**. El borrador está mal a propósito. Esto es lo que se ve:

1. **El titular.** Va todo en mayúsculas y tiene doce palabras: «OPTIMIZA LA OMNICANALIDAD DE TU CLÍNICA CON IA CONVERSACIONAL DE ÚLTIMA GENERACIÓN». Es jerga. No dice qué problema resuelve.
2. **El párrafo.** Una sola frase de 39 palabras, con «soluciones disruptivas», «eficiencia operativa» y «sin fricciones».
3. **Las cuatro viñetas.** Llenas de inglés: «end to end», «customer journey», «stack», «Dashboards», «KPIs» y «Onboarding».
4. **El botón.** Pone «Más info» y no dice qué pasa al pulsarlo. Es diminuto: 115 píxeles de ancho en un anuncio de 1.080. Solo tiene un borde fino y está abajo, en una esquina.
5. **El pie.** «Consulta condiciones. Plazas limitadas.» Es la letra más pequeña del anuncio y da desconfianza.
6. **El conjunto.** Unas 80 palabras y ninguna imagen. En ningún sitio dice qué hace el producto: no salen ni «llamadas» ni «citas».

Claude no tiene que decirlos todos, ni en este orden. Lo normal es que hable del titular, de la jerga y del botón, y que proponga un texto nuevo.

En el vídeo propone el titular «¿Tu clínica pierde llamadas?», una sola frase y un botón grande con una acción concreta. El tuyo puede proponer otro. Vale si dice el problema en pocas palabras.

Un dato más: la imagen mide 1.080 × 1.350 píxeles. Es vertical, no cuadrada.

---

## C07 · La página y la calculadora

**Archivo:** `agencia.md`, subido a un chat nuevo.

**Encargos del vídeo:**

> «Con esta ficha, hazme una página de una sola pantalla para presentar Centralita Cero a una clínica: qué hacemos, los tres servicios con su precio y un botón para pedir una demostración. Sobria, y que se lea bien en el móvil.»
>
> «Añade debajo una calculadora: la clínica escribe cuántas llamadas pierde a la semana y cuánto vale una cita, y ve cuánto dinero se le escapa al mes.»

**Qué tiene que salir**

- Una página hecha, no un texto: qué hace la agencia, los tres servicios con su precio y un botón para pedir una demostración.
- Los precios, los de la ficha. Repásalos uno a uno:

| Servicio                      | Montaje |        Cuota |
|-------------------------------|--------:|-------------:|
| Asistente de citas            | 2.400 € | 290 € al mes |
| Presupuestos en cinco minutos | 1.900 € | 190 € al mes |
| Seguimiento automático        | 1.200 € | 150 € al mes |

- Son precios sin IVA.
- El botón no puede llevar a ningún sitio: la ficha no trae correo ni teléfono. Lo normal es que Claude te pida el tuyo.
- Puede salir como un diseño con dos versiones, ordenador y móvil, o como una página suelta. Es lo mismo.

**La calculadora**

En el vídeo hace esta cuenta: llamadas perdidas a la semana × lo que vale una cita × 52 semanas ÷ 12 meses.

- Con 10 llamadas y 50 €: **2.167 € al mes**.
- Con 25 llamadas y 60 €: **6.500 € al mes**. Son 1.500 € a la semana.
- ¿Tu calculadora cuenta cuatro semanas por mes? Entonces salen 2.000 € y 6.000 €. También vale.

Lo que importa es que sepas qué cuenta hace tu página. Haz una a mano y compara.

---

## C08 · El proyecto

**Archivo:** la carpeta `agencia`, con `agencia.md` dentro.

**Instrucciones del proyecto:**

> «Antes de escribir nada, lee agencia.md. Escribe de tú, directo y sin anglicismos. No inventes datos de un cliente: si falta algo, dímelo.»

**Encargo del vídeo:**

> «Escribe el primer mensaje para una gestoría de once personas que hace los presupuestos a mano.»

**Qué tiene que salir**

- Claude lee la ficha él solo. Lo ves en una línea como «leyó un archivo».
- Usa el caso de la ficha: «Una gestoría de once personas: los presupuestos salen en seis minutos. Antes tardaban dos días.»
- Ofrece el servicio que toca: «Presupuestos en cinco minutos». Si da precios, son 1.900 € de montaje y 190 € al mes.
- Escribe de tú, con frases cortas y sin palabras en inglés.
- No se inventa el nombre de la gestoría ni el de la persona. Deja huecos, como «[nombre]», y te dice qué le falta.

¿No cita el caso ni usa tu tono? No ha leído la ficha. Mira que la carpeta esté añadida al proyecto y las instrucciones, guardadas. Si tu proyecto no tiene «Carpeta», sube `agencia.md` al proyecto, como dice el vídeo.

---

## C12 · Las skills

**Archivo:** la carpeta `agencia`, con `agencia.md` dentro.

### 1. Una skill que ya viene: PDF

> «/pdf Pasa agencia.md a un PDF de una página, para enviárselo a un cliente.»

- En la carpeta aparece un PDF de una página. En el vídeo se llama `Centralita-Cero.pdf`.
- La ficha tiene tres partes que un cliente no debería leer: «A quién sí», «A quién no» y «Cómo hablamos». En el vídeo, Claude avisa, pregunta y las quita.
- Se quedan «Qué hacemos», «Qué vendemos» y «Dos casos».
- Si tu Claude no avisa, pídeselo tú. `agencia.md` no cambia.

### 2. Tu skill: primer-contacto

> «Crea una skill que se llame primer-contacto. Cuando te dé el nombre de una empresa y un detalle suyo, escribe el primer mensaje con mi método: lee antes agencia.md; de tú, menos de 90 palabras, el detalle al principio y una sola pregunta al final.»

- Claude crea un archivo, `SKILL.md`, con tus reglas.
- Puede añadir alguna regla suya. En el vídeo añade cinco, y lo avisa. Quita las que no quieras.

### 3. La prueba

> «/primer-contacto Gestoría Urdiales y Coto: once personas, hacen los presupuestos a mano.»

El mensaje tiene que cumplir tus cuatro reglas:

- Empieza por el detalle: son once y hacen los presupuestos a mano.
- Tiene menos de 90 palabras. En el vídeo, 66.
- Lleva una sola pregunta, y es lo último.
- Va de tú y usa la ficha: los presupuestos, en seis minutos; antes, dos días.

Cuenta las palabras y las preguntas. Es lo más fácil de comprobar.

---

## C13 · Las facturas

**Archivo:** la carpeta `facturas`.

**Encargo del vídeo:**

> «En esta carpeta hay doce facturas de gastos de mi agencia. Léelas y hazme una hoja con fecha, proveedor, concepto, base, IVA y total, que pueda abrir en Excel. Avísame de las que no cuadren.»

**Qué tiene que salir**

- **Cuántas hay.** En la carpeta hay 13 archivos, pero son 12 facturas.
- **La repetida.** `invoice_HJ-88213.pdf` e `invoice_HJ-88213 (1).pdf` son el mismo documento: Hojaldre CRM, n.º HJ-88213, del 02/01/2027, 68,97 €. Se cuenta una sola vez.
- **La que no cuadra.** `CN-2026-1204 campaña clinicas.pdf`: Cartel Norte Publicidad, n.º CN-2026-1204, del 18/12/2026. La base son 250,00 € y el IVA 52,50 €: suman 302,50 €. La factura pone 312,50 €. Sobran **10,00 €**.
- **Las otras once cuadran.** En todas, la base más el IVA da el total.
- **El seguro va sin IVA.** El recibo de Mutua Altozano de Seguros, de 186,00 €, dice que está exento. No es un error.
- **La hoja.** Doce filas, una por factura. Si sale en CSV, es normal: se abre con Excel.

### Las sumas

| Periodo           | Facturas |       Base |      IVA |          Total |
|-------------------|---------:|-----------:|---------:|---------------:|
| Diciembre de 2026 |        5 |   819,00 € | 171,99 € |     1.000,99 € |
| Enero de 2027     |        7 |   737,20 € | 115,75 € |       852,95 € |
| **Total**         |       12 | 1.556,20 € | 287,74 € | **1.853,94 €** |

- El total es el que pone cada factura. Con la de Cartel Norte corregida, diciembre baja a 990,99 € y el total a 1.843,94 €.
- ¿A Claude le salen 1.922,91 €? Ha contado dos veces la repetida.

### Las doce, una a una

| Fecha      | Proveedor                 | Número        |     Base |     IVA |    Total | Nota |
|------------|---------------------------|---------------|---------:|--------:|---------:|------|
| 01/12/2026 | La Nave Trece             | 2026/377      | 180,00 € | 37,80 € | 217,80 € |      |
| 01/12/2026 | Trazaluz Mensajería       | TZ-2026-11847 | 134,00 € | 28,14 € | 162,14 € |      |
| 14/12/2026 | Escuela Tinta Nueva       | TN/26/2210    | 120,00 € | 25,20 € | 145,20 € |      |
| 18/12/2026 | Cartel Norte Publicidad   | CN-2026-1204  | 250,00 € | 52,50 € | 312,50 € | (1)  |
| 30/12/2026 | Brezo y Lanza Asesores    | H-2026/0931   | 135,00 € | 28,35 € | 163,35 € |      |
| 02/01/2027 | Hojaldre CRM              | HJ-88213      |  57,00 € | 11,97 € |  68,97 € | (2)  |
| 02/01/2027 | Mutua Altozano de Seguros | RC-0000-4471  | 186,00 € |  0,00 € | 186,00 € | (3)  |
| 04/01/2027 | La Nave Trece             | 2027/014      | 216,00 € | 45,36 € | 261,36 € |      |
| 04/01/2027 | Trazaluz Mensajería       | TZ-2027-00112 | 143,54 € | 30,14 € | 173,68 € |      |
| 05/01/2027 | Albacora Telefonía        | A27-000391    |  38,90 € |  8,17 € |  47,07 € |      |
| 07/01/2027 | Dominios Peñaflor         | DP-27-00058   |  68,90 € | 14,47 € |  83,37 € |      |
| 08/01/2027 | Papelería El Tintero Azul | T-004512      |  26,86 € |  5,64 € |  32,50 € |      |

- (1) No cuadra: debería poner 302,50 €.
- (2) Repetida: está en dos archivos.
- (3) Exenta de IVA.

Las fechas van como en España: día/mes/año. Si Claude escribe un número sin guiones, como CN20261204 o HJ88213, es la misma factura: a veces lo lee así del PDF.

Haz como en el vídeo y repasa dos de las que da por buenas. Por ejemplo: Trazaluz Mensajería de diciembre, 134,00 + 28,14 = 162,14 €; y La Nave Trece de diciembre, 180,00 + 37,80 = 217,80 €.

---

## C14 · La tarea programada

**Archivo:** la carpeta `facturas`.

**Instrucciones de la tarea, «Gastos del lunes»:**

> «Revisa la carpeta de facturas. Si hay alguna nueva desde la última vez, añádela a gastos.csv y dime cuánto llevo gastado este mes. No borres ni envíes nada.»

**Qué tiene que salir la primera vez**

- No existe `gastos.csv`, así que Claude lo crea y apunta las 12 facturas. La repetida, una vez.
- **Gastado este mes, enero de 2027: 852,95 €.** Son 7 facturas:

| Fecha      | Proveedor                 |    Total |
|------------|---------------------------|---------:|
| 02/01/2027 | Hojaldre CRM              |  68,97 € |
| 02/01/2027 | Mutua Altozano de Seguros | 186,00 € |
| 04/01/2027 | La Nave Trece             | 261,36 € |
| 04/01/2027 | Trazaluz Mensajería       | 173,68 € |
| 05/01/2027 | Albacora Telefonía        |  47,07 € |
| 07/01/2027 | Dominios Peñaflor         |  83,37 € |
| 08/01/2027 | Papelería El Tintero Azul |  32,50 € |

- Diciembre de 2026 suma 1.000,99 €.
- Vuelve a avisar de la factura de Cartel Norte: 302,50 € frente a 312,50 €.
- No borra ni envía nada. En la carpeta siguen los 13 PDF, y hay un archivo nuevo: `gastos.csv`.

**Ojo con la fecha.** «Este mes» es el mes en que se ejecuta la tarea. Si no estás en enero de 2027, añade al final de las instrucciones: «Haz como si hoy fuera lunes 11 de enero de 2027.» Si no, contará otro mes: en diciembre de 2026 salen 1.000,99 €, y en cualquier otro mes, nada.

Si la ejecutas otra vez sin añadir facturas, no debería apuntar ninguna nueva.

---

## C15 · El anuncio, diseñado por Claude

**Archivo:** ninguno. `anuncio-borrador.png` es el «antes», para comparar.

**Encargos del vídeo:**

> «Diseña un anuncio cuadrado para Instagram de Centralita Cero, pensado para directoras de clínicas. Titular: “¿Tu clínica pierde llamadas?”. Debajo, una sola frase y un botón que diga “Míralo en 15 minutos”. Sobrio, cálido y con un solo color de acento.»
>
> «Hazme al lado otra versión con el fondo oscuro, para compararlas.»

**Qué tiene que salir**

- Un anuncio cuadrado. En el vídeo mide 1.080 × 1.080.
- El titular, tal cual: «¿Tu clínica pierde llamadas?»
- Debajo, una sola frase. La escribe Claude: léela y comprueba que no promete nada que no esté en `agencia.md`.
- Un botón que dice «Míralo en 15 minutos».
- Un solo color de acento. Los colores cambian de una vez a otra: en el vídeo, fondo arena y botón terracota.
- La segunda versión sale al lado, con el fondo oscuro y el mismo texto. La primera no cambia.
- Después cambias tú un texto a mano. En el vídeo, la frase pasa a ser «Que ninguna llamada se quede sin respuesta.»

Compáralo con el borrador: el titular baja de doce palabras a cuatro, queda una sola frase y el botón se ve.

---

## C16 · La lista de empresas

**Archivo:** `leads-sucios.csv`, dentro de la carpeta `agencia`.

### 1. La limpieza

> «En esta carpeta hay un archivo, leads-sucios.csv. Límpialo: quita los duplicados y las filas vacías, arregla mayúsculas y correos mal escritos, y separa el nombre del cargo. Guarda el resultado como leads.csv, sin tocar el original, y dime qué has cambiado.»

- **De partida:** 60 filas, sin contar la cabecera.
- **Al acabar:** 51 empresas, en un archivo nuevo, `leads.csv`.
- **Se van 9 filas:** 3 vacías y 6 duplicadas.
- `leads-sucios.csv` se queda como estaba.

Los números de fila son los que ves en Excel. La cabecera es la fila 1. Si Excel te lo enseña todo en una columna, o con letras raras en los acentos, no lo arregles ni lo guardes: el archivo está bien y Claude lo lee igual.

**Filas vacías: 3.** Son las filas 9, 25 y 43.

**Duplicados: 6.** Es la misma empresa, escrita de otra manera. El resto de la fila es igual.

| Empresa                            | Repetida como                               | Filas   |
|------------------------------------|---------------------------------------------|---------|
| Clínica Oftalmológica Miralba      | «clínica oftalmológica miralba»             | 3 y 7   |
| Gestoría Zarzalonga                | «Gestoria Zarzalonga S.L.»                  | 15 y 32 |
| Despacho Ferrán Olmedilla Abogados | igual, con dos espacios antes de «Abogados» | 16 y 19 |
| Retal e Hilo                       | «RETAL E HILO»                              | 20 y 56 |
| Óptica y Audiología Retinalba      | igual, con un espacio de más al final       | 34 y 60 |
| Clínica Dental Maravel             | «CLINICA DENTAL MARAVEL S.L.»               | 35 y 45 |

Da igual cuál de las dos filas conserve Claude. Al final, cada empresa sale una vez y bien escrita.

**Correos mal escritos: 5.** Se arreglan sin inventar nada.

| Fila | Antes                                     | Después                            | Qué falla       |
|-----:|-------------------------------------------|------------------------------------|-----------------|
|   29 | `jaime@@ferreteriatornasol.example`       | `jaime@ferreteriatornasol.example` | dos arrobas     |
|   30 | `irene(arroba)oposicionesbedelia.example` | `irene@oposicionesbedelia.example` | «(arroba)»      |
|   33 | `camila@valdequiraymota,example`          | `camila@valdequiraymota.example`   | una coma        |
|   39 | `marta @ vettrebolazul.example`           | `marta@vettrebolazul.example`      | espacios de más |
|   42 | `sergio@almenarros.exmaple`               | `sergio@almenarros.example`        | «exmaple»       |

¿Claude solo encuentra cuatro? Lo normal es que se le haya pasado «exmaple»: parece un correo bueno.

**Empresas sin correo: 4.** Logística Portuaria Garbí, Carpintería Metálica Fragua Norte, Asesoría Fiscal Brezo y Hotel Rural Valdeloso (filas 5, 11, 17 y 48). No se pueden inventar: se quedan en blanco. ¿Te dice siete? Ha contado también las filas vacías.

**Mayúsculas: 10 nombres**, sin contar los duplicados.

- 6 empresas: «CENTRO MÉDICO ALFÉIZAR», «FISIOTERAPIA ALCORCE», «clínica dermatológica sotavento», «distribuciones alimentarias becerril», «VIAJES QUILLAMAR», «TRANSPORTES RUIDALBA EXPRÉS».
- 4 contactos: «manuel cobos», «MAITE SANZ», «matías araya», «FERNANDA QUIRARTE».
- Tienen que quedar como los demás: «Centro Médico Alféizar», «Manuel Cobos».
- Tres de las filas duplicadas también venían así: «clínica oftalmológica miralba», «RETAL E HILO» y «CLINICA DENTAL MARAVEL S.L.». Si tu Claude las cuenta, le salen hasta 13.

**Nombre y cargo: 12 contactos** llevan el cargo pegado al nombre, de cinco maneras: «Pau Vidiella (Socio)», «Diego Pastor - Propietario», «Leo Marchena / Fundador», «Joan Ferrandis, Propietario», «Propietario: Óscar Lledó». El cargo pasa a una columna nueva. Las otras 39 empresas no traen cargo. ¿Te dice 13? Ha contado dos veces a Laura Mengual: su clínica es una de las repetidas.

**Lo que el encargo no pide.** Las fechas vienen en tres formatos. Los teléfonos españoles, en tres; además hay 6 de otros países. Y el origen está escrito a su manera en 15 empresas: «linkedin», «FERIA», «Form web»… Si Claude no los toca, está bien: no se lo has pedido. Si los unifica y te lo dice, también. En el vídeo arregla el origen y deja como están las fechas y los teléfonos.

### 2. El panel

> «Con leads.csv, hazme un panel en una sola página, panel.html: arriba, cuántos leads hay en cada estado; debajo, la lista con un buscador y un filtro por sector. Que funcione con doble clic, sin internet. Enséñamelo en el navegador.»

**Cuántas hay en cada estado**

| Estado     | Empresas |
|------------|---------:|
| nuevo      |       20 |
| contactado |       11 |
| respondió  |        7 |
| reunión    |        3 |
| propuesta  |        4 |
| ganado     |        2 |
| perdido    |        4 |
| **Total**  |   **51** |

- La suma: 20 + 11 + 7 + 3 + 4 + 2 + 4 = 51.
- ¿Tu panel suma 57? Está leyendo la lista sin limpiar.

**Las pruebas del vídeo**

- Buscas «gestor»: quedan 4 de 51. Son las cuatro gestorías.
- Filtras por el sector «Clínica dental»: quedan 4 de 51. En la lista hay 30 sectores.
- Buscas «despacho»: quedan 4 si tu buscador mira también el sector, y 2 si solo mira el nombre.

### 3. Los cuatro de más de siete días

> «Marca en naranja los que llevan más de siete días en contactado.»

El lunes 11 de enero de 2027 son cuatro:

| Empresa                            | Último contacto | Días |
|------------------------------------|-----------------|-----:|
| Despacho Ferrán Olmedilla Abogados | 21/12/2026      |   21 |
| Despacho Quintanar Abogados        | 28/12/2026      |   14 |
| Academia Idiolecto Norte           | 30/12/2026      |   12 |
| Bufete Carvajal Etxarri            | 30/12/2026      |   12 |

- Las otras 7 empresas en «contactado» llevan 6 días o menos.
- Tres llevan 6 días justos, desde el 05/01/2027: Ferretería Industrial Tornasol, Grupo Veterinario Cornamusa y Óptica y Audiología Retinalba. El miércoles 13 ya pasan de siete, y salen 7 en naranja.
- Se cuentan los días desde el último contacto. La lista no dice desde cuándo está cada empresa en «contactado».
- Las fechas con barra van como en España: 08/01/2027 es el 8 de enero.

**¿No te salen cuatro? Mira la fecha.** Estas cuatro salen si «hoy» es del 7 al 12 de enero de 2027. Desde el 16 de enero salen las 11 que están en «contactado». Díselo a Claude: «Haz como si hoy fuera lunes 11 de enero de 2027.»

---

## Los doce «Tu turno»

Son para hacerlos con tu negocio. Si aún no tienes con qué, practica con el archivo del kit que se indica.

**1. C03 · Pide bien**

- **Qué pide:** Pídele a Claude el primer mensaje para un cliente tuyo: quién eres y a quién escribes, qué quieres y cómo lo quieres. Después, afínalo una vez.
- **Archivo:** Ninguno. Para practicar con la agencia, sus datos están en `agencia.md`.
- **Está bien si:** El mensaje usa lo que le has contado y cumple el formato que pediste. Al afinarlo, no pierde lo importante.

**2. C05 · Archivos e imágenes**

- **Qué pide:** Sube un PDF que tengas sin leer: unas tarifas, un presupuesto. Pídele una cuenta concreta y la letra pequeña.
- **Archivo:** Un PDF tuyo. Para practicar: `tarifas-trazaluz.pdf`.
- **Está bien si:** Te hace la cuenta que le pides, te avisa de la letra pequeña, y la cifra que compruebas en el PDF coincide.

**3. C06 · Búsqueda web e investigación**

- **Qué pide:** Con la búsqueda normal, que es gratis: pídele que busque qué herramientas usa hoy tu cliente ideal, en una tabla, con la fuente de cada dato. Abre dos fuentes y compruébalas.
- **Archivo:** Ninguno.
- **Está bien si:** Cada dato trae su enlace, y las dos páginas que abres dicen lo mismo que la tabla.

**4. C07 · Documentos, hojas y páginas**

- **Qué pide:** Dale a Claude lo que vendes y a qué precio. Pídele una página de una sola pantalla. Después, una calculadora.
- **Archivo:** Tu ficha: una página con qué vendes, a quién, a qué precio y cómo hablas. Para practicar: `agencia.md`.
- **Está bien si:** Los precios de la página son los de tu ficha, y la calculadora da lo mismo que tu cuenta a mano.

**5. C08 · Proyectos**

- **Qué pide:** Crea el proyecto de tu negocio: tres normas y un archivo que cuente qué vendes.
- **Archivo:** Tu ficha. Para practicar: la carpeta `agencia`.
- **Está bien si:** En un chat nuevo del proyecto, Claude usa tu ficha y tus normas sin que se las repitas.

**6. C09 · Memoria**

- **Qué pide:** Escribe tus instrucciones: a qué te dedicas y cómo quieres que te conteste. Después, en un chat: «Recuerda esto:» y un dato de tu negocio. Abre la memoria y mira si está.
- **Archivo:** Ninguno.
- **Está bien si:** El dato aparece en la memoria.

**7. C11 · Conectores**

- **Qué pide:** Conecta una sola app, la que más uses. Pregúntale algo que hoy miras a mano: tus huecos de esta semana, por ejemplo.
- **Archivo:** Ninguno. Hace falta una app tuya: el calendario, el correo.
- **Está bien si:** Lo que contesta coincide con lo que ves tú en esa app.

**8. C12 · Skills**

- **Qué pide:** Eso que explicas siempre igual (un presupuesto, una respuesta, un informe): pídele a Claude, en un chat, que lo guarde como una skill. Después, úsala con la barra.
- **Archivo:** Ninguno. Para repetir la del vídeo: la carpeta `agencia`.
- **Está bien si:** Al usarla, sigue tus reglas sin que se las repitas.

**9. C13 · Dale una carpeta y que trabaje**

- **Qué pide:** Dale a Claude la carpeta de facturas del kit, o una copia de diez tuyas, y pídele la hoja de gastos. Que te avise de las que no cuadren.
- **Archivo:** La carpeta `facturas`.
- **Está bien si:** Con el kit: 12 filas, una factura repetida, una que no cuadra por 10,00 € y 1.853,94 € en total.

**10. C14 · Tareas programadas**

- **Qué pide:** Programa una sola tarea: eso que haces a mano cada lunes. Que lo prepare Claude y lo envíes tú.
- **Archivo:** Ninguno. Para repetir la del vídeo: la carpeta `facturas`.
- **Está bien si:** Al ejecutarla a mano hace lo que pediste, y no envía ni borra nada.

**11. C15 · Diseña con Claude Design**

- **Qué pide:** Tu anuncio, en Claude Design: un titular con el problema de tu cliente, una frase y un botón. Dos retoques: otra versión al lado y un texto cambiado a mano.
- **Archivo:** Ninguno. `anuncio-borrador.png` te enseña lo que no hay que hacer.
- **Está bien si:** Se lo enseñas tres segundos a alguien de fuera, y sabe qué se vende.

**12. C16 · Constrúyelo con Claude Code**

- **Qué pide:** El proyecto final. Tu lista de clientes, limpia, y un panel con buscador, hechos con Claude Code en una carpeta tuya.
- **Archivo:** Una copia de tu lista, en una carpeta nueva. Para practicar: `leads-sucios.csv`, en la carpeta `agencia`.
- **Está bien si:** Con el kit: de 60 filas a 51 empresas, y los estados suman 51. Con tu lista: el original sigue intacto y las cifras del panel cuadran con las tuyas.

Los capítulos 1, 2, 4 y 10 no tienen «Tu turno».
