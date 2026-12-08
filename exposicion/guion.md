# Guion de exposición · Intención de compra en línea

**Equipo:** Rassiel Poma Baqueata (R) · Jeysi Mishel Sinani Quispe (J)
**Duración supuesta: 10 minutos** (no sé cuánto da el docente; si son 7 o 15, acorten o alarguen la demo, que es el bloque flexible).
**Se expone desde el sitio publicado**, no desde diapositivas: `https://zarielpb.github.io/MC-TemiFinal/`

La exposición vale 50 puntos y se califica por *explicación del proyecto* y *demostración del modelo en funcionamiento*. Por eso 3 de los 10 minutos son la demo, y el resto cuenta una sola historia: **necesidad → datos → modelo → ¿funciona? → pruébenlo → qué pasa con el tiempo.**

## Reparto y tiempos

| Min | Quién | Sección del sitio | Idea que debe quedar |
|---|---|---|---|
| 0:00 a 1:00 | R | Inicio | Qué problema resolvemos y para quién |
| 1:00 a 2:30 | R | Problema y datos | Decisión concreta, criterio de éxito medible, de dónde salen los datos |
| 2:30 a 4:00 | J | Preparación y Modelo | Cómo se limpió sin hacer trampa y por qué un árbol |
| 4:00 a 5:30 | J | Evaluación | Se cumple el criterio, con datos que el modelo no vio |
| 5:30 a 8:30 | R conduce, J explica | Probar el modelo | **Demo en vivo** |
| 8:30 a 9:30 | R | Monitoreo | El modelo envejece: cómo nos damos cuenta |
| 9:30 a 10:00 | J | Inicio | Cierre y limitaciones honestas |

## Texto sugerido (en sus palabras, no leído)

### 1. Apertura (R, 1 min) · sección Inicio
- «Una tienda en línea recibe miles de visitas y solo **una de cada seis termina en compra**.»
- «Regalar un cupón a todos es caro; dárselo a quien ya iba a comprar es dinero perdido. Nuestro modelo estima, *mientras la persona navega*, qué probabilidad tiene de comprar, y recomienda qué hacer.»
- Mostrar la demo viva del inicio un momento (cambia sola entre tres sesiones reales).

### 2. Problema y datos (R, 1,5 min)
- **Decisión:** a quién mostrarle un cupón o envío gratis. Tres acciones: alta probabilidad → no dar descuento y facilitar el pago; media → cupón; baja → no gastar y pedir el correo.
- **Criterio de éxito (decirlo exacto):** «detectar al menos el 70 % de las compras, con una precisión de al menos 50 %, medido con datos que el modelo no vio».
- **Por qué no accuracy:** 84,5 % de las sesiones no compra; un modelo que siempre dijera «no compra» acertaría 84,5 % y no serviría de nada.
- **Datos:** UCI, 12.330 sesiones, 17 variables, sin faltantes. Mencionar que un año de datos, un solo sitio, y que no hay enero ni abril.

### 3. Preparación y modelo (J, 1,5 min)
- Preparación en una frase: **«limpiamos sin hacer trampa»**: quitamos 125 filas duplicadas (para que no caigan en entrenamiento y prueba a la vez), separamos 80/20 *antes* de aprender nada, y el escalado se aprende solo del entrenamiento.
- Modelo: árbol de decisión, **cadena de preguntas de sí/no**. Se comparó con regresión logística y bosque aleatorio. El bosque ganaba por 0,011, una diferencia menor que el ruido, y es una caja negra.
- Reducimos de 17 a 9 variables sin perder rendimiento. Parámetros: profundidad 4, hojas de al menos 50 sesiones, `random_state=42`.
- Abrir el desplegable «Ver el árbol completo» 10 segundos: *«esto es todo el modelo, cualquiera puede leerlo»*.

### 4. Evaluación (J, 1,5 min)
- Probado con 2.441 sesiones que no se usaron ni para entrenar ni para elegir: **recall 75,7 %, precisión 60,0 %** → **el criterio se cumple.**
- Traducido: «de cada 100 personas que sí compran, detectamos unas 76; de cada 100 alertas, 60 compran».
- Ser honestos: el límite inferior del intervalo de recall es 71,4 %, o sea **cumple con poco margen**.
- Las bandas funcionan: compran 4,7 % (baja), 48,1 % (media) y 78,6 % (alta).

### 5. Demo (3 min): ver guion detallado abajo

### 6. Monitoreo (R, 1 min)
- Un modelo envejece: cambia la temporada, las campañas, el sitio.
- **Señal:** recall mensual. **Se reentrena** si baja de 70 % dos meses seguidos, o de 63 % en un mes.
- Mostrar la tabla por mes: **junio a septiembre bajarían de 70 %, pero tienen 6 a 19 compras por mes**; es ruido, por eso la regla pide dos meses y está pensada para meses con muchas compras.
- Riesgo ético: no usarlo para cobrar más a quien «seguro compra»; no tratarlo como certeza; privacidad.

### 7. Cierre (J, 30 s)
- «Cumple el criterio, es explicable y funciona sin servidor. Sus límites: un solo sitio y un año de datos, y mide quién compra, no si el cupón cambia la decisión: eso se probaría con una prueba A/B.»

## Guion de la demo (3 min)

Antes de empezar: sitio abierto en la sección **Probar el modelo**, formulario con sus valores iniciales.

| # | Acción | Resultado esperado | Qué decir |
|---|---|---|---|
| 1 | Clic en **Caso 1** | **2 % · Baja** · «No inviertas en ofertas: pide su correo» | «Vio 15 páginas de producto pero ninguna de las que suelen ver los compradores. En los datos, con valor de página 0 compra el 3,9 %. En la realidad no compró.» |
| 2 | Clic en **Caso 2** | **48 % · Media** · «Muestra un cupón o envío gratis ahora» | «Aquí el modelo duda, casi una moneda al aire; es donde un cupón puede cambiar el resultado. *En la realidad tampoco compró: una probabilidad no es una certeza.*» |
| 3 | Clic en **Caso 3** | **90 % · Alta** · «No ofrezcas descuento: facilita el pago» | «Valor de página alto y cero rebote. Comprará igual: un cupón sería dinero perdido. En la realidad sí compró.» |
| 4 | Abrir **«¿Cómo llegó el modelo a esta respuesta?»** | 4 preguntas de sí/no | «Así decide: no es magia, son estas cuatro preguntas.» |
| 5 | **Editar en vivo** sobre el Caso 3: pulsar el botón **Ninguna** de *valor de página* y **Calcular** | **5 % · Baja** | «Solo cambié el valor de página a cero y la recomendación se invirtió. Es la variable más importante.» |
| 6 | Pulsar **Algunas** y **Calcular** | **64 % · Media** | «Con un valor intermedio pasa a la banda del cupón.» |
| 7 | Escribir letras o símbolos (`abc`, `-3`, `1e5`) en cualquier campo | El campo los descarta y avisa «Solo se permiten números» | «El formulario solo acepta números; no se puede romper con letras.» |

Si el docente pide **un caso suyo**, que lo escriba él mismo (coma o punto decimal valen). Ojo: la sesión «típica» que trae el formulario por defecto da 0 % porque tiene valor de página 0: no es un error, es la regla más fuerte del árbol.

## Preguntas probables y respuestas

**1. ¿Por qué un árbol y no un modelo más potente?**
Se comparó con bosque aleatorio y regresión logística con validación cruzada. El bosque mejoraba 0,011 de recall, menos que el ruido de la medición, y no se puede explicar ni ejecutar fácil en el navegador. El árbol tiene 16 hojas y se lee completo.

**2. ¿Cómo evitaron la fuga de información (hacer trampa)?**
La variable `compra` no es entrada; se quitaron duplicados; se dividió en entrenamiento y prueba antes de ajustar; el escalado y la codificación se aprenden solo del entrenamiento; los parámetros y umbrales se eligieron con validación cruzada dentro del entrenamiento y la prueba se usó una sola vez.

**3. ¿Por qué no usaron accuracy?**
Porque el 84,5 % de las sesiones no compra: «siempre no compra» ya daría 84,5 % sin detectar nada. Usamos recall y precisión de la clase «compra».

**4. ¿`valor_pagina` no es trampa?** *(pregunta peligrosa: no maquillar)*
Es la variable más fuerte y la calcula Google Analytics como el valor promedio de las páginas vistas antes de una compra. **UCI no aclara si la compra de esa misma sesión influye en la cifra.** Si influyera, el rendimiento real sería menor que el medido. Es una limitación que dejamos escrita en el sitio.

**5. ¿Qué significa que el Caso 2 dé 48 % y no haya comprado?**
Que es una probabilidad: de cada 100 sesiones así, unas 48 compran. Por eso se recomienda un cupón: es la banda de las indecisas.

**6. ¿Cómo saben que el cupón funciona?**
**No lo sabemos**: el modelo predice quién compra, no el efecto del cupón. Que la banda media sea la mejor para ofrecerlo es una hipótesis. Se comprobaría con una prueba A/B, con un grupo de control sin oferta.

**7. ¿Por qué da pocos porcentajes distintos?**
Porque un árbol de 16 hojas solo puede dar 16 probabilidades. Es el costo de que sea simple y explicable.

**8. ¿Por qué 9 variables y no 17?**
Con 9 el rendimiento fue igual o mejor, y el formulario es más simple. Las quitamos en conjunto; no probamos su efecto una por una.

**9. ¿Qué pasa si la tienda es otra, o es otro año?**
No lo sabemos: son datos de un solo sitio y un año, sin enero ni abril. Habría que reentrenar y volver a evaluar.

**10. ¿La regla de monitoreo habría dado falsa alarma?**
Sí, con la muestra de prueba: junio a septiembre quedan bajo 70 %, pero con 6 a 19 compras por mes y márgenes de ±20 a ±40 puntos. Lo dijimos en el sitio: la regla es para meses con muchas compras; con menos, medir por trimestre.

**11. ¿Es ético?**
Hay tres riesgos que dejamos escritos: usarlo para cobrar más a quien «seguro compra», tratarlo como certeza (4 de cada 10 alertas no compran) y el rastreo de navegación, que requiere consentimiento. No usa datos personales como edad, sexo o ubicación.

**12. ¿Qué mejorarían?**
Más meses de datos (enero y abril), probar el cupón con una prueba A/B, aclarar con la tienda qué calcula `valor_pagina` y comparar contra más modelos.

**13. ¿Qué es random_state / por qué 80/20?**
`random_state=42` fija el azar para que entrenar dé siempre el mismo resultado (lo comprobamos). 80/20 es una división estándar que deja 2.441 sesiones de prueba, con 382 compras.

## Plan B

- **El sitio funciona sin internet:** las tipografías y el modelo están dentro de la carpeta. Lleven la carpeta `docs/` en un USB y abran `docs/index.html` con doble clic.
- Si falla GitHub Pages: abrir la copia local; es idéntica.
- Si falla el proyector o el equipo: tengan capturas de pantalla de los tres casos (guárdenlas como imágenes).
- Si preguntan algo que no saben: *«no lo comprobamos»* es una buena respuesta. No inventen.

## Lista antes de entrar

- [ ] Abrir el sitio y recargar con Ctrl+Shift+R (que cargue la versión nueva).
- [ ] Probar los 3 casos y el cambio a «Ninguna» **una vez** antes de empezar.
- [ ] Copia de `docs/` en USB y capturas guardadas.
- [ ] Zoom del navegador al 110 a 125 % para que se lea desde atrás.
- [ ] Ensayar con cronómetro: la demo no debe pasar de 3 minutos.
- [ ] Cada una repasa las preguntas del bloque que expone.

## Lo que no deben decir

- «El modelo acierta el 88 %»: es accuracy y engaña por el desbalance.
- «El cupón aumenta las ventas»: no lo medimos.
- «Está listo para producción»: es un prototipo con un año de datos de un solo sitio.
