"""Etapa 3b: afinar el arbol de decision (CV sobre entrenamiento) y guardar el modelo."""
import joblib
import pandas as pd
from sklearn.metrics import average_precision_score, precision_recall_curve, roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeClassifier, export_text

from preparacion import OBJETIVO, SEMILLA, preprocesador

VARIABLES = ["valor_pagina", "paginas_producto", "duracion_producto", "paginas_admin",
             "tasa_rebote", "tasa_salida", "mes", "tipo_visitante", "fin_de_semana"]

ent = pd.read_csv("data/entrenamiento.csv")
X, y = ent[VARIABLES], ent[OBJETIVO]
cv = StratifiedKFold(5, shuffle=True, random_state=SEMILLA)


def crear(profundidad, hoja):
    # Sin class_weight: asi las probabilidades de las hojas son proporciones reales de compra.
    arbol = DecisionTreeClassifier(max_depth=profundidad, min_samples_leaf=hoja, random_state=SEMILLA)
    return make_pipeline(preprocesador(X), arbol)


print("profundidad hoja_min   AUC     AP   recall con precision>=50%")
resultados = []
for prof in [3, 4, 5, 6, 8]:
    for hoja in [10, 20, 50]:
        p = cross_val_predict(crear(prof, hoja), X, y, cv=cv, method="predict_proba")[:, 1]
        prec, rec, _ = precision_recall_curve(y, p)
        ap = average_precision_score(y, p)
        print("%5d %9d %9.3f %6.3f %8.3f" % (prof, hoja, roc_auc_score(y, p), ap, rec[prec >= 0.5].max()))
        resultados.append((ap, prof, hoja))

# Regla: el arbol mas simple cuya AP quede a menos de 0.015 de la mejor (diferencia dentro del ruido).
mejor_ap = max(r[0] for r in resultados)
_, prof, hoja = min((r for r in resultados if r[0] >= mejor_ap - 0.015), key=lambda r: (r[1], -r[2]))
print("\nelegido (el mas simple dentro de 0.015 de la mejor AP=%.3f): max_depth=%d, min_samples_leaf=%d" % (mejor_ap, prof, hoja))
modelo = crear(prof, hoja).fit(X, y)
joblib.dump(modelo, "models/modelo.joblib")
arbol = modelo[-1]
print("hojas:", arbol.get_n_leaves(), "| profundidad real:", arbol.get_depth())
print(export_text(arbol, feature_names=list(modelo[0].get_feature_names_out()), decimals=2))
