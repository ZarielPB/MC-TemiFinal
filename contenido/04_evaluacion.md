# Evaluación (Fase 4)

El modelo se evaluó con **2 441 sesiones que no se usaron para entrenar ni para elegir el algoritmo** (382 terminaron en compra).

## Umbrales de decisión

Se fijaron con validación cruzada dentro del entrenamiento, sin mirar la prueba:

- **Umbral de compra: 0,27.** Entre los posibles, es el que deja más holgura simultánea sobre el recall (≥ 70 %) y la precisión (≥ 50 %). Una sesión con probabilidad ≥ 0,27 se considera "probable compra".
- **Umbral de probabilidad alta: 0,71.** Es la probabilidad desde la cual, en validación cruzada, al menos el 80 % de las sesiones terminaba comprando.

## Resultados en la prueba

| Métrica | Valor | Intervalo de confianza 95 % |
|---|---|---|
| **Recall** (métrica principal) | **75,7 %** | 71,4 % a 80,0 % |
| **Precisión** | **60,0 %** | 55,9 % a 64,5 % |
| F1 | 0,669 | – |
| AUC | 0,922 | – |
| Accuracy | 88,3 % | – |

Los intervalos salen de repetir 1 000 veces el cálculo con muestras al azar de la prueba (bootstrap): indican cuánto podría variar el resultado con otras sesiones.

![Matriz de confusión y curva precisión-recall](evaluacion.png)

Matriz de confusión: de 382 compras reales el modelo detectó **289** y dejó pasar 93; de 2 059 sesiones sin compra marcó como "probable compra" a 193.

## ¿Se cumple el criterio de éxito?

**Sí.** El criterio era recall ≥ 70 % y precisión ≥ 50 % sobre datos no vistos: se obtuvo 75,7 % y 60,0 %. El límite inferior del intervalo de recall (71,4 %) también supera el 70 %, aunque con poco margen.

## Comportamiento por banda de recomendación

| Banda | Probabilidad | Sesiones en la prueba | Compraron realmente |
|---|---|---|---|
| Baja | < 0,27 | 1 959 | 4,7 % |
| Media | 0,27 a 0,71 | 295 | 48,1 % |
| Alta | ≥ 0,71 | 187 | 78,6 % |

Las bandas separan bien: la tasa real de compra sube de 4,7 % a 48,1 % y a 78,6 %. El modelo no es perfecto, pero ordena a los visitantes de manera útil para decidir a quién ofrecerle un cupón.

## Limitaciones

- La prueba tiene solo 382 compras, por eso los intervalos son amplios.
- El modelo no ha visto enero ni abril, y cada sesión del conjunto pertenece a un usuario distinto; no se evaluó con datos de otro año.
- Un 24 % de las compras (93 de 382) no se detecta, y 4 de cada 10 sesiones marcadas como "probable compra" no compran.

## Control de calidad

El modelo se evaluó con datos que no se usaron en el entrenamiento ni en la elección del algoritmo y sus parámetros. Los umbrales se fijaron con validación cruzada del entrenamiento, de modo que la prueba se usó una sola vez para medir.
