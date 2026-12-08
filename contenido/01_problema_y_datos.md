# Problema y datos (Fase 1: Comprensión del negocio y de los datos)

## La necesidad

Una tienda en línea recibe miles de visitas, pero solo una de cada seis termina en compra. Ofrecer un cupón a todos es caro, y ofrecérselo a quien ya iba a comprar es dinero perdido. El equipo de marketing necesita saber, **mientras el visitante aún navega**, qué tan probable es que compre.

**Decisión que se apoya:** a qué visitantes mostrarles un cupón o envío gratis durante su sesión.

| Probabilidad de compra | Acción recomendada |
|---|---|
| Alta | No dar descuento (compraría igual); facilitar el pago |
| Media | Mostrar un cupón o envío gratis |
| Baja | No invertir en ofertas; pedir el correo para remarketing |

Los umbrales entre bandas (0,27 y 0,71) se fijan en la fase de evaluación.

## Criterio de éxito

> El modelo debe detectar **al menos el 70 % de las sesiones que terminan en compra** (recall ≥ 70 %), con una **precisión de al menos 50 %**, medido sobre datos que no se usaron para entrenar.

Se usa recall y precisión, no accuracy: el 84,5 % de las sesiones no compra, así que un modelo que siempre responda "no compra" alcanzaría 84,5 % de accuracy sin detectar ninguna compra.

## El conjunto de datos

- **Nombre:** Online Shoppers Purchasing Intention Dataset
- **Origen:** UCI Machine Learning Repository (id 468), [enlace](https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset). DOI: 10.24432/C5F88Q.
- **Autores:** C. Sakar y Y. Kastro, citado en Sakar, Polat, Katircioglu y Kastro (2019), *Neural Computing and Applications*, DOI 10.1007/s00521-018-3523-0.
- **Tamaño:** 12 330 sesiones (filas) y 18 columnas: 17 variables de entrada y la etiqueta `compra`.
- **Etiqueta:** 1 908 sesiones terminaron en compra (15,5 %) y 10 422 no (84,5 %).
- **Cobertura:** cada sesión pertenece a un usuario distinto, a lo largo de un año. No hay sesiones de enero ni de abril.
- **Calidad:** sin valores faltantes; 125 filas duplicadas (1 %).

### Significado de las variables

Los nombres se tradujeron al español para el análisis; entre paréntesis va el original de UCI.

| Variable (nombre original) | Tipo | Significado |
|---|---|---|
| `paginas_admin` (Administrative) | Entero | Páginas administrativas (cuenta, perfil) visitadas en la sesión |
| `duracion_admin` (Administrative_Duration) | Continua | Tiempo total en páginas administrativas |
| `paginas_info` (Informational) | Entero | Páginas informativas (contacto, ayuda) visitadas |
| `duracion_info` (Informational_Duration) | Continua | Tiempo total en páginas informativas |
| `paginas_producto` (ProductRelated) | Entero | Páginas de producto visitadas |
| `duracion_producto` (ProductRelated_Duration) | Continua | Tiempo total en páginas de producto |
| `tasa_rebote` (BounceRates) | Continua | Promedio de las páginas de la sesión por las que el visitante entró y salió sin hacer nada más (Google Analytics) |
| `tasa_salida` (ExitRates) | Continua | Promedio de las páginas de la sesión que fueron la última de una visita (Google Analytics) |
| `valor_pagina` (PageValues) | Continua | Valor promedio de las páginas vistas antes de completar una compra (Google Analytics) |
| `dia_especial` (SpecialDay) | Continua (0 a 1) | Cercanía de la visita a una fecha especial (San Valentín, Día de la Madre); 1 es el día máximo |
| `mes` (Month) | Categórica | Mes de la visita |
| `sistema_operativo` (OperatingSystems) | Código | Sistema operativo del visitante |
| `navegador` (Browser) | Código | Navegador del visitante |
| `region` (Region) | Código | Región del visitante |
| `tipo_trafico` (TrafficType) | Código | Fuente de la que llegó el visitante |
| `tipo_visitante` (VisitorType) | Categórica | Visitante nuevo, recurrente u otro |
| `fin_de_semana` (Weekend) | Binaria | Si la visita fue en fin de semana |
| `compra` (Revenue) | Binaria | **Etiqueta:** si la sesión terminó en compra |

Notas honestas sobre la tabla: UCI no publica la unidad de las duraciones, y los códigos de sistema operativo, navegador, región y tipo de tráfico están anonimizados, sin diccionario público. Por eso se tratan como categorías sin significado propio.

## Lo que muestran los datos

![Balance de clases, tasa de compra por mes y PageValues](eda.png)

- **Desbalance:** 15,5 % de compras.
- **`valor_pagina` es la señal más fuerte:** con valor 0 compra el 3,9 % de las sesiones; con valor mayor que 0, el 56,3 %.
- **Estacionalidad:** noviembre tiene 25,4 % de compra y febrero 1,6 %.
- **Visitantes nuevos** compran más (24,9 %) que los recurrentes (13,9 %).

## Control de calidad

Se verificó que los datos contienen la información necesaria para tomar la decisión: cada sesión tiene su comportamiento de navegación y la etiqueta real de compra, y una regresión logística sin ajuste ya detecta entre 38 % y 76 % de las compras (según se balancee o no), lo que indica que el criterio de éxito es alcanzable.
