# Preparación de los datos (Fase 2)

Todas las transformaciones están en `src/preparacion.py` y se aplican en este orden.

| # | Transformación | Justificación |
|---|---|---|
| 1 | **Traducción al español** de nombres de columnas y de valores (meses, tipo de visitante) | Facilita leer el análisis y el formulario del sitio; no cambia ningún dato |
| 2 | **Eliminar 125 filas duplicadas** (12 330 → 12 205) | Una fila repetida podría caer en entrenamiento y en prueba a la vez y hacer que la métrica parezca mejor de lo que es |
| 3 | **Datos faltantes: no se requiere tratamiento** | El conjunto no tiene valores faltantes (verificado) |
| 4 | **`fin_de_semana` y `compra` a 0/1** | Los modelos trabajan con números |
| 5 | **Codificación one-hot** de `mes`, `tipo_visitante`, `sistema_operativo`, `navegador`, `region` y `tipo_trafico` | Son categorías, no cantidades: el navegador 8 no es "mayor" que el 2. One-hot evita inventar un orden |
| 6 | **Escalado estándar** de las 11 variables numéricas | Las duraciones llegan a decenas de miles y las tasas a 0,2; sin escalar, las duraciones dominarían en modelos sensibles a la escala |
| 7 | **División 80 % entrenamiento / 20 % prueba, estratificada** (`random_state=42`) | La prueba nunca se usa para entrenar y ambos grupos conservan la proporción de compras (15,6 %) |

## Resultado

| Conjunto | Filas | Tasa de compra |
|---|---|---|
| Entrenamiento | 9 764 | 15,6 % |
| Prueba | 2 441 | 15,6 % |

Tras la codificación, las 17 variables de entrada se convierten en 73 columnas numéricas.

El escalado y la codificación se **ajustan únicamente con el conjunto de entrenamiento** y luego se aplican a la prueba. Así no se filtra información de la prueba al entrenamiento.

## Control de calidad

Se verificó con comprobaciones automáticas que no quedan datos faltantes, que `compra` (lo que se quiere predecir) no se usa como entrada, que ninguna fila aparece a la vez en entrenamiento y en prueba, y que la transformación no produce valores vacíos.
