"""Etapa 3a: comparar algoritmos con validacion cruzada SOLO sobre entrenamiento."""
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, precision_recall_curve, roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeClassifier

from preparacion import OBJETIVO, SEMILLA, preprocesador

REDUCIDAS = ["valor_pagina", "paginas_producto", "duracion_producto", "paginas_admin",
             "tasa_rebote", "tasa_salida", "mes", "tipo_visitante", "fin_de_semana"]

ent = pd.read_csv("data/entrenamiento.csv")
y = ent[OBJETIVO]
cv = StratifiedKFold(5, shuffle=True, random_state=SEMILLA)

modelos = {
    "reg. logistica": LogisticRegression(max_iter=1000, class_weight="balanced", random_state=SEMILLA),
    "arbol (prof. 5)": DecisionTreeClassifier(max_depth=5, min_samples_leaf=20, class_weight="balanced", random_state=SEMILLA),
    "bosque aleatorio": RandomForestClassifier(n_estimators=200, max_depth=8, min_samples_leaf=5,
                                               class_weight="balanced_subsample", random_state=SEMILLA, n_jobs=-1),
}

print("%-18s %-9s %6s %6s %s" % ("modelo", "variables", "AUC", "AP", "recall con precision>=50%"))
for nombre_vars, cols in [("17 (todas)", [c for c in ent.columns if c != OBJETIVO]), ("9 (reducida)", REDUCIDAS)]:
    X = ent[cols]
    for nombre, m in modelos.items():
        p = cross_val_predict(make_pipeline(preprocesador(X), m), X, y, cv=cv, method="predict_proba")[:, 1]
        prec, rec, _ = precision_recall_curve(y, p)
        print("%-18s %-12s %6.3f %6.3f %.3f" % (nombre, nombre_vars, roc_auc_score(y, p),
                                                average_precision_score(y, p), rec[prec >= 0.5].max()))
