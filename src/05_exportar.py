"""Etapa 5a: exportar el arbol a JavaScript, con umbrales en unidades originales (sin escalar)."""
import json

import joblib

modelo = joblib.load("models/modelo.joblib")
umbrales = json.load(open("models/umbrales.json"))
prep, arbol = modelo[0], modelo[-1].tree_

nombres = list(prep.get_feature_names_out())
esc = prep.named_transformers_["num"]
num = {f"num__{n}": (m, s) for n, m, s in zip(esc.feature_names_in_, esc.mean_, esc.scale_)}
cats = list(prep.named_transformers_["cat"].feature_names_in_)


def hacia_original(i):
    n = nombres[arbol.feature[i]]
    if n in num:
        mu, sigma = num[n]
        return {"k": "num", "f": n[5:], "c": float(arbol.threshold[i] * sigma + mu)}
    var = next(c for c in cats if n.startswith(f"cat__{c}_"))
    return {"k": "cat", "f": var, "c": n[len(f"cat__{var}_"):]}  # umbral 0.5: izquierda = "distinto de c"


nodos = []
for i in range(arbol.node_count):
    if arbol.children_left[i] == -1:
        v = arbol.value[i][0]
        nodos.append({"p": round(float(v[1] / v.sum()), 4)})
    else:
        nodos.append({**hacia_original(i), "i": int(arbol.children_left[i]), "d": int(arbol.children_right[i])})

salida = {"variables": list(modelo.feature_names_in_), "umbrales": umbrales, "nodos": nodos}
open("docs/modelo.js", "w", encoding="utf-8").write("window.MODELO = " + json.dumps(salida, ensure_ascii=False) + ";\n")
print("nodos:", len(nodos), "| hojas:", sum("p" in n for n in nodos))
