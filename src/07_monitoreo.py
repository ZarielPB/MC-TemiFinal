"""Etapa 7: indicador de monitoreo (recall mensual) calculado sobre un registro de sesiones.

El registro necesita las columnas `mes`, las 9 variables del modelo y `compra` (resultado real).
Aqui se demuestra con la muestra de prueba; en produccion seria el registro real de la tienda.
"""
import json

import joblib
import numpy as np
import pandas as pd

RECALL_MIN, PRECISION_MIN = 0.70, 0.50


def indicador_mensual(registro, modelo, umbral):
    """Recall y precision por mes, con el margen de error (95 %) del recall."""
    p = modelo.predict_proba(registro[list(modelo.feature_names_in_)])[:, 1]
    r = registro.assign(pred=(p >= umbral).astype(int))
    filas = []
    for mes, g in r.groupby("mes"):
        compras = int(g.compra.sum())
        vp = int(((g.pred == 1) & (g.compra == 1)).sum())
        rec = vp / compras if compras else np.nan
        prec = vp / int(g.pred.sum()) if g.pred.sum() else np.nan
        margen = 1.96 * np.sqrt(rec * (1 - rec) / compras) if compras else np.nan
        filas.append((mes, len(g), compras, rec, margen, prec))
    return pd.DataFrame(filas, columns=["mes", "sesiones", "compras", "recall", "margen_95", "precision"])


def reentrenar(tabla):
    """Regla: recall < 70 % dos meses seguidos, o un solo mes por debajo de 63 % (70 % menos el margen tipico)."""
    r = tabla.recall.to_numpy()
    return bool(((r[1:] < RECALL_MIN) & (r[:-1] < RECALL_MIN)).any() or (r < 0.63).any())


if __name__ == "__main__":
    # Comprobaciones de la regla con casos conocidos
    t = lambda *v: pd.DataFrame({"recall": v})
    assert not reentrenar(t(0.75, 0.72, 0.71))
    assert not reentrenar(t(0.75, 0.68, 0.75))  # un mes flojo aislado no basta
    assert reentrenar(t(0.75, 0.68, 0.69))      # dos meses seguidos bajo 70 %
    assert reentrenar(t(0.75, 0.60, 0.75))      # caida fuerte en un mes

    modelo = joblib.load("models/modelo.joblib")
    umbral = json.load(open("models/umbrales.json"))["compra"]
    pru = pd.read_csv("data/prueba.csv")
    tabla = indicador_mensual(pru, modelo, umbral)
    print(tabla.round(3).to_string(index=False))
    print("\nvalor_pagina > 0: entrenamiento %.1f %% | prueba %.1f %%" % (
        100 * (pd.read_csv("data/entrenamiento.csv").valor_pagina > 0).mean(), 100 * (pru.valor_pagina > 0).mean()))
    print("compras por mes en el conjunto completo (promedio): %.0f" % (
        pd.concat([pd.read_csv("data/entrenamiento.csv"), pru]).groupby("mes").compra.sum().mean()))
