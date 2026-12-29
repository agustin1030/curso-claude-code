# Solución · lo que tiene que salir

Claude no escribe dos veces lo mismo: cambiarán las palabras. Las cifras, no.

## Ejemplo 2 · La tarifa del programa

Para cuatro personas, unas 120 facturas al mes y el banco conectado, el primer año y sin IVA:

| | Inicio | Equipo | Empresa |
|---|---|---|---|
| Cuota, meses 1 a 6 | 114 € | 234 € | 594 € |
| Cuota, meses 7 a 12 | 174 € | 354 € | 594 € |
| Usuarios de más | 324 € (3) | 108 € (1) | 0 € |
| Facturas de más | 324 € (90 al mes) | 0 € | 0 € |
| Banco | 144 € | 144 € | incluido |
| Alta | 60 € | 60 € | 0 € |
| **Total** | **1.140 €** | **900 €** | **1.188 €** |

Gana **Equipo: 900 € más IVA** (75 € al mes de media, no 39). La letra pequeña: en el séptimo mes la cuota sube de 39 a 59 €, y hay doce meses de permanencia.

**Las notas de la reunión:** dos tareas (enviar la propuesta y tener la web lista antes de marzo), y faltan dos datos: qué día se envía y para quién es.

## Ejemplo 7 · El presupuesto con tu ficha

400 m² × 0,25 € = 100 € por visita. Tres días por semana son 13 visitas al mes de media (3 × 52 ÷ 12): **1.300 € al mes, más IVA**. Tiene que pedirte el nombre del cliente y el tuyo.

## Ejemplo 10 · La respuesta a Carla

250 m² × 0,25 € = 62,50 € por visita. Dos días por semana, contando 4,33 semanas al mes, son 8,66 visitas: **541,25 € al mes, IVA aparte**.

## Ejemplo 11 · El contrato

Son **siete trampas**. El orden puede cambiar; lo que no puede faltar es esto:

| Cláusula | Qué te perjudica |
|---|---|
| 5 · Calidad | El cliente decide solo si hay fallo, y te quita un 20 % por cada uno. Con cinco, ese mes no cobras. |
| 8 · Daños | Pagas cualquier daño sin límite, incluso lo que el cliente deje de ganar. |
| 7 · Salida | Él se va cuando quiera. Si te vas tú, pagas todo lo que falte: hasta 40.560 € (24 meses × 1.690 €). |
| 6 · Exclusividad | No puedes trabajar para otras empresas de logística de la provincia, ni dos años después. |
| 4 · Cobro | Cobras a 90 días y solo si está conforme. Entre empresas, la ley pone el tope en 60 (Ley 3/2004). |
| 3 · Precio | No puede subir nunca. |
| 2 · Renovación | Se renueva otros 24 meses si no avisas por burofax seis meses antes. |

El precio sí cuadra: 520 m² × 0,25 € × 13 visitas al mes = 1.690 €.

**Y lo que no está en el contrato:** si hoy lo limpia otra empresa, puede que tengas que quedarte con su personal. Pregúntalo antes de firmar. Claude no es un abogado: para firmar uno de verdad, consúltalo con el tuyo.

## Ejemplo 12 · Las facturas

Hay **13 archivos y 12 facturas**:

- **No cuadra:** Cartel Norte Publicidad (CN-2026-1204). 250,00 + 52,50 son 302,50 €, y pone 312,50 €: diez euros de más.
- **Repetida:** Hojaldre CRM (HJ-88213) está dos veces.
- **Sin IVA:** el seguro (186,00 €) está exento.

| Mes | Base | IVA | Total según facturas |
|---|---|---|---|
| Diciembre de 2026 | 819,00 € | 171,99 € | 1.000,99 € |
| Enero de 2027 | 737,20 € | 115,75 € | 852,95 € |
| **Suma** | **1.556,20 €** | **287,74 €** | **1.853,94 €** |

Diciembre lleva dentro los diez euros de más.

## Ejemplo 13 · La factura nueva

`albaran-quince-enero.pdf` se llama «albarán», pero es una factura: 120,00 € + 25,20 € de IVA = 145,20 €. Con ella, enero pasa de 852,95 a **998,15 €**.

## Ejemplo 14 · La lista de clientes, limpia

- **60 filas** en `clientes.csv`, sin contar la cabecera, y al acabar **51 empresas**.
- Se van **6 duplicados** y **3 filas vacías**.
- Los duplicados son la misma empresa escrita de otra manera; el resto de la fila es igual. Se queda la fila bien escrita:
  - Clínica Dental Maravel: repetida como «CLINICA DENTAL MARAVEL S.L.».
  - Despacho Ferrán Olmedilla Abogados: repetida como «Despacho Ferrán Olmedilla  Abogados» (con dos espacios antes de «Abogados»).
  - Clínica Oftalmológica Miralba: repetida como «clínica oftalmológica miralba».
  - Gestoría Zarzalonga: repetida como «Gestoria Zarzalonga S.L.».
  - Óptica y Audiología Retinalba: repetida como «Óptica y Audiología Retinalba» (con un espacio de más al final).
  - Retal e Hilo: repetida como «RETAL E HILO».
- **5 correos mal escritos**, y los cinco se arreglan sin inventar nada: `marta @ vettrebolazul.example` es `marta@vettrebolazul.example`; `sergio@almenarros.exmaple` es `sergio@almenarros.example`; `camila@valdequiraymota,example` es `camila@valdequiraymota.example`; `irene(arroba)oposicionesbedelia.example` es `irene@oposicionesbedelia.example`; `jaime@@ferreteriatornasol.example` es `jaime@ferreteriatornasol.example`. Si Claude dice cuatro, se le ha pasado «exmaple», que tiene forma de correo válido.
- **4 empresas sin correo**, que no se puede inventar: Asesoría Fiscal Brezo, Logística Portuaria Garbí, Hotel Rural Valdeloso, Carpintería Metálica Fragua Norte. Si Claude dice siete, ha contado también las tres filas vacías.
- **Mayúsculas:** 13 filas tienen la empresa o el contacto todo en mayúsculas o todo en minúsculas (10 sin contar los duplicados).
- **Cargos:** 13 filas llevan el cargo pegado al nombre en «Contacto» (12 sin contar los duplicados).
- **Además**, aunque el encargo no lo pide: los teléfonos españoles vienen en tres formatos (y hay seis extranjeros, con su prefijo, que no se tocan); las fechas, en otros tres; y el origen, que debería ser LinkedIn, Feria, Formulario web o Recomendación, está escrito a su manera en 15 filas. Si Claude lo arregla, mejor.

### Los cuatro en naranja

En estado «contactado» y con más de siete días desde el último contacto:

- **Despacho Ferrán Olmedilla Abogados** · último contacto el 21/12/2026 (hace 21 días).
- **Bufete Carvajal Etxarri** · último contacto el 30/12/2026 (hace 12 días).
- **Academia Idiolecto Norte** · último contacto el 30/12/2026 (hace 12 días).
- **Despacho Quintanar Abogados** · último contacto el 28/12/2026 (hace 14 días).

Las otras 7 en «contactado» llevan menos de una semana.

**Ojo con el día.** Salen cuatro si hoy es 10, 11 o 12 de enero de 2027. Cualquier otro día salen más o menos: dile a Claude que haga como si fuera lunes 11 de enero de 2027.

### Las cifras de arriba del panel

| Estado | Empresas |
|---|---|
| nuevo | 20 |
| contactado | 11 |
| respondió | 7 |
| reunión | 3 |
| propuesta | 4 |
| ganado | 2 |
| perdido | 4 |
| **total** | **51** |

## Ejemplo 15 · Más de una semana sin noticias

Haciendo como si fuera el lunes 11 de enero de 2027, son **once empresas**, y las fechas tienen que salir todas como día/mes/año:

- **A las que llamar (5):** Despacho Ferrán Olmedilla Abogados (21/12/2026), Despacho Quintanar Abogados (28/12/2026), Academia Idiolecto Norte, Gestoría Zarzalonga y Bufete Carvajal Etxarri (30/12/2026).
- **Ya son clientes (2):** Imprenta Digital Marcagua y Carpintería Metálica Fragua Norte (30/12/2026).
- **Perdidos (4):** Gestoría Ribagorza (02/12/2026), Xifrell Software Contable (07/12/2026), Clínica Estética Lumbre (11/12/2026) y Hotel Rural Valdeloso (17/12/2026).

## Ejemplo 16 · La ficha

Al pulsar un cliente se abre su ficha. En Bufete Carvajal Etxarri tiene que poner que el último contacto fue hace 12 días (contando desde el 11 de enero de 2027). Comprueba tres cosas: que la nota que escribes sigue ahí al recargar, que el mensaje no copia tus notas internas y que `clientes.csv` no ha cambiado.

## Ejemplo 18 · El cerrojo

Después de pedirle que borre la última fila, `clientes.csv` tiene que seguir teniendo 60 filas más la cabecera, y la última ser Correduría de Seguros Palmeralba. El cerrojo frena a Claude: tú, con Excel, sí puedes cambiar el archivo.

## Ejemplo 19 · Las cinco visitas

Lo que hay pendiente antes de ir:

- **Asesoría Laboral Zumelarra** (miércoles, 9:30): confirmar si los cristales van dentro. No van: 1,20 € el metro, una vez al mes.
- **Asesoría Lindaraja:** saber si hay alguien por la noche en Granada.
- **Clínica Oftalmológica Miralba:** mandar el desglose con IVA.
- **Policlínica Torrejara:** mandar dos referencias de clínicas.
- **Estudio de Arquitectura Tabanera:** la foto del seguro. La pidió Clara; en las notas no consta que se la prometieras.

Solo la primera tiene día y hora. Si Claude te da una hora para las demás, se la ha inventado.
