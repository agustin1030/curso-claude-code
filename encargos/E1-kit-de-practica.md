# E1 · Kit de práctica: los datos de la agencia

**Dueño:** E  ·  **Estado:** abierto  ·  **Carpeta:** `kit/`

## Por qué importa
Todo el curso se graba sobre estos archivos, y son los que descarga el espectador. Si los datos son creíbles, el curso lo es.

## Qué se entrega

### 1. `kit/agencia.md` — la ficha de la agencia ficticia
- Tres nombres propuestos para la agencia (el autor elige) y su especialidad.
- Qué vende: tres servicios, cada uno con qué resuelve, precio de montaje y cuota mensual. Cifras prudentes y redondas.
- Cliente ideal, en cuatro líneas que se puedan comprobar mirando una fila de la lista: sector, tamaño, ciudad o zona, y una señal («atienden citas por teléfono»).
- A quién **no** vende.
- Tono: cómo escribe la agencia, con dos frases que sí diría y dos que nunca.
- Dos casos de éxito inventados, con una cifra cada uno.

### 2. `kit/leads-sucios.csv` — la lista del nivel 1
60 filas, UTF-8, separadas por comas. Columnas: `Empresa, Contacto, Email, Telefono, Sector, Empleados, Ciudad, Origen, Ultimo contacto, Estado, Notas`.

Tiene que estar sucia **a propósito y contada**:

| Suciedad | Cuántas |
|---|---|
| Duplicados (misma empresa con mayúsculas, espacios o «S.L.» distintos) | 6 |
| Filas vacías | 3 |
| Correos mal escritos (sin @, dominio con errata, espacios) | 5 |
| Nombres en MAYÚSCULAS o en minúsculas | 10 |
| Nombre y cargo mezclados en `Contacto` | 12 |
| Teléfonos en tres formatos distintos | todos |
| Fechas en tres formatos distintos | todas |
| `Origen` escrito de varias formas (LinkedIn, linkedin, Feria, feria Madrid…) | 15 |
| Filas sin correo | 4 |

Después de limpiar tienen que quedar **51 empresas**. Sectores variados: clínicas, inmobiliarias, despachos, gestorías, academias, talleres, tiendas online, logística. De 3 a 250 empleados.

Reparto de encaje con el cliente ideal: unas **12 encajan de lleno**, unas 20 a medias y el resto no. Así el nivel 2 tiene algo que decidir.

`Estado`: nuevo, contactado, respondió, reunión, propuesta, ganado, perdido. Entre las contactadas, **cuatro** llevan más de siete días sin contestar respecto a la fecha más reciente de la lista: son las del seguimiento del nivel 5.

### 3. `kit/notas-web/` — diez notas
Una por cada uno de los diez mejores leads: `nombre-de-la-empresa.md`, de cinco a ocho líneas, con «lo que dice su web»: qué hacen, cuántas sedes, cómo se pide cita o presupuesto y un detalle con el que abrir un mensaje.

### 4. `kit/SOLUCION.md` — para comprobar
Las 51 empresas que quedan, los diez mejores leads con su porqué y las cuatro del seguimiento. Con esto P comprueba en la grabación que Claude lo hace bien.

### 5. `kit/LEEME.md`
Qué es cada archivo, en seis líneas, para el espectador.

## Reglas
- **Todo inventado.** Empresas y personas ficticias; comprueba que el nombre no sea el de una empresa real conocida.
- Correos en dominios `.example` (por ejemplo `laura@dentalrivas.example`). Teléfonos claramente ficticios.
- Sin datos sensibles (salud, deudas, opiniones).
- España y Latinoamérica mezcladas en las ciudades.

## Terminado cuando
Los cinco puntos están en `kit/`, las cuentas de la tabla cuadran con el archivo y `SOLUCION.md` coincide con los datos.
