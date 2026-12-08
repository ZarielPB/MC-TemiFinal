"""Etapa 4: evaluacion. Umbrales elegidos con validacion cruzada del entrenamiento; prueba se usa una sola vez."""
import json

import joblib
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.metrics import (ConfusionMatrixDisplay, confusion_matrix, f1_score, precision_recall_curve,
                             precision_score, recall_score, roc_auc_score)
from sklearn.model_selection import StratifiedKFold, cross_val_predict

from preparacion import OBJETIVO, SEMILLA

RECALL_MIN, PRECISION_MIN, PRECISION_ALTA = 0.70, 0.50, 0.80

modelo = joblib.load("models/modelo.joblib")
V = list(modelo.feature_names_in_)
ent, pru = pd.read_csv("data/entrenamiento.csv"), pd.read_csv("data/prueba.csv")

# 1) Umbrales con validacion cruzada del entrenamiento (la prueba no interviene)
p_cv = cross_val_predict(clone(modelo), ent[V], ent[OBJETIVO], method="predict_proba",
                         cv=StratifiedKFold(5, shuffle=True, random_state=SEMILLA))[:, 1]
prec, rec, umb = precision_recall_curve(ent[OBJETIVO], p_cv)
margen = np.minimum(rec[:-1] - RECALL_MIN, prec[:-1] - PRECISION_MIN)  # holgura al peor de los dos requisitos
t_compra = float(umb[margen.argmax()])
t_alta = float(umb[prec[:-1] >= PRECISION_ALTA].min())
umbrales = {"compra": round(t_compra, 2), "alta": round(t_alta, 2)}
json.dump(umbrales, open("models/umbrales.json", "w"))
print("umbrales (CV entrenamiento):", umbrales)

# 2) Evaluacion unica sobre prueba
y = pru[OBJETIVO].to_numpy()
p = modelo.predict_proba(pru[V])[:, 1]
pred = (p >= umbrales["compra"]).astype(int)
rec_t, prec_t = recall_score(y, pred), precision_score(y, pred)
print("\nPRUEBA n=%d (compras=%d)" % (len(y), y.sum()))
print("AUC=%.3f  recall=%.3f  precision=%.3f  F1=%.3f  accuracy=%.3f" % (
    roc_auc_score(y, p), rec_t, prec_t, f1_score(y, pred), (pred == y).mean()))
tn, fp, fn, tp = confusion_matrix(y, pred).ravel()
print("VN=%d FP=%d FN=%d VP=%d" % (tn, fp, fn, tp))

rng = np.random.default_rng(SEMILLA)
bs = [(recall_score(y[i], pred[i]), precision_score(y[i], pred[i])) for i in (rng.integers(0, len(y), len(y)) for _ in range(1000))]
(r_lo, p_lo), (r_hi, p_hi) = np.percentile(bs, 2.5, axis=0), np.percentile(bs, 97.5, axis=0)
print("IC 95%% bootstrap: recall [%.3f, %.3f]  precision [%.3f, %.3f]" % (r_lo, r_hi, p_lo, p_hi))
print("CRITERIO:", "SE CUMPLE" if rec_t >= RECALL_MIN and prec_t >= PRECISION_MIN else "NO SE CUMPLE")

banda = pd.cut(p, [-1, umbrales["compra"] - 1e-9, umbrales["alta"] - 1e-9, 2], labels=["baja", "media", "alta"])
print("\nbandas en prueba:")
print(pd.DataFrame({"banda": banda, "y": y}).groupby("banda", observed=True).y.agg(sesiones="size", tasa_compra="mean").round(3).to_string())

fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
ConfusionMatrixDisplay(confusion_matrix(y, pred), display_labels=["No compra", "Compra"]).plot(ax=ax[0], colorbar=False, cmap=LinearSegmentedColormap.from_list("calido", ["#FBF5EC", "#E7A27F", "#B65F38"]))
ax[0].set_title("Matriz de confusión (prueba)")
ax[0].set_xlabel("Predicho"); ax[0].set_ylabel("Real")
pr, rc, _ = precision_recall_curve(y, p)
ax[1].plot(rc, pr, color="#C9693F")
ax[1].axvline(RECALL_MIN, ls="--", c="#B8A99A"); ax[1].axhline(PRECISION_MIN, ls="--", c="#B8A99A")
ax[1].scatter([rec_t], [prec_t], c="#3A2E2A", zorder=3, label="umbral elegido")
ax[1].set_xlabel("Recall"); ax[1].set_ylabel("Precisión"); ax[1].set_title("Precisión vs. recall (prueba)")
ax[1].legend()
plt.tight_layout()
plt.savefig("docs/evaluacion.png", dpi=130)
