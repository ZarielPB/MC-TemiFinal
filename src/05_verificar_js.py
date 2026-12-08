"""Etapa 5b: el arbol en JavaScript debe dar lo mismo que el modelo de Python en TODAS las filas."""
import json
import subprocess

import joblib
import numpy as np
import pandas as pd

modelo = joblib.load("models/modelo.joblib")
V = list(modelo.feature_names_in_)
datos = pd.concat([pd.read_csv("data/entrenamiento.csv"), pd.read_csv("data/prueba.csv")], ignore_index=True)
esperado = modelo.predict_proba(datos[V])[:, 1]

js = """
global.window = global;
require('./docs/modelo.js'); require('./docs/predictor.js');
const filas = JSON.parse(require('fs').readFileSync(0, 'utf8'));
console.log(JSON.stringify(filas.map(f => window.predecir(f))));
"""
salida = subprocess.run(["node", "-e", js], input=datos[V].to_json(orient="records"), capture_output=True, text=True, check=True)
obtenido = np.array(json.loads(salida.stdout))

dif = np.abs(obtenido - esperado)
print("filas comparadas:", len(datos), "| diferencia maxima:", dif.max(), "| filas distintas (>0.001):", int((dif > 1e-3).sum()))
assert dif.max() < 1e-3, "el arbol de JavaScript no coincide con Python"
print("JavaScript y Python coinciden")
