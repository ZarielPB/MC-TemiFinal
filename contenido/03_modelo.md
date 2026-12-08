# Modelo (Fase 3)

## Algoritmo elegido: árbol de decisión

Un árbol de decisión clasifica una sesión haciendo una cadena de preguntas de sí o no ("¿el valor de página es mayor que X?", "¿el mes es noviembre?") hasta llegar a una hoja que indica la probabilidad de compra.

### Por qué se ajusta al problema

- **Es un problema de clasificación supervisada** con una etiqueta conocida (`compra`), y el árbol maneja bien variables numéricas y categóricas mezcladas.
- **Es explicable:** quien toma la decisión puede ver por qué una sesión recibe una probabilidad alta. Para una recomendación comercial, eso importa más que una décima de precisión.
- **Es liviano:** con 16 hojas se puede ejecutar directamente en el navegador, sin servidor.
- **Rinde igual que modelos más complejos** en esta comparación (ver abajo).

### Cómo se eligió

Se compararon tres algoritmos con validación cruzada de 5 pliegues **solo sobre el conjunto de entrenamiento**. La columna final es el criterio de éxito expresado en la validación: el recall máximo que se alcanza manteniendo una precisión de al menos 50 %.

| Algoritmo | Variables | AUC | Recall con precisión ≥ 50 % |
|---|---|---|---|
| Regresión logística | 17 | 0,899 | 0,760 |
| Árbol de decisión | 17 | 0,919 | 0,836 |
| Bosque aleatorio | 17 | 0,917 | 0,856 |
| Regresión logística | 9 | 0,900 | 0,763 |
| Árbol de decisión | 9 | 0,920 | 0,852 |
| Bosque aleatorio | 9 | 0,930 | 0,863 |

- Con **9 variables** se rinde igual o mejor que con las 17, así que se usan solo 9. Esto además simplifica el formulario del sitio.
- El bosque aleatorio supera al árbol por solo 0,011 de recall. Esa diferencia es menor que el ruido de la validación cruzada y no compensa un modelo de 200 árboles imposible de explicar.
- La regresión logística es la más débil, probablemente porque la relación entre las variables y la compra no es lineal (es una explicación probable, no se comprobó).

### Variables de entrada (9)

`valor_pagina`, `paginas_producto`, `duracion_producto`, `paginas_admin`, `tasa_rebote`, `tasa_salida`, `mes`, `tipo_visitante`, `fin_de_semana`.

Se descartaron `sistema_operativo`, `navegador`, `region`, `tipo_trafico`, `dia_especial`, `paginas_info`, `duracion_info` y `duracion_admin`. Al quitarlas en conjunto el rendimiento no empeoró; no se probó su efecto una por una.

### Parámetros principales

Se probaron profundidades de 3 a 8 y hojas mínimas de 10, 20 y 50. Se eligió el árbol **más simple cuyo rendimiento quedó a menos de 0,015 de la mejor opción**: la mejor tenía profundidad 6 y 48 hojas, pero con profundidad 4 se obtiene casi lo mismo.

| Parámetro | Valor | Qué significa |
|---|---|---|
| `max_depth` | 4 | Máximo de 4 preguntas seguidas antes de llegar a una hoja |
| `min_samples_leaf` | 50 | Cada hoja agrupa al menos 50 sesiones, para evitar conclusiones basadas en pocos casos |
| `random_state` | 42 | Semilla fija |
| `class_weight` | ninguno | Las probabilidades reflejan proporciones reales de compra, no inflan artificialmente la clase minoritaria |

Resultado: un árbol de **16 hojas**, guardado en `models/modelo.joblib`.

## Control de calidad

Se fijó la semilla aleatoria (`random_state=42`) y se comprobó reentrenando el modelo que produce exactamente las mismas probabilidades. Además, la elección se hizo solo con validación cruzada dentro del entrenamiento: el conjunto de prueba no se tocó.
