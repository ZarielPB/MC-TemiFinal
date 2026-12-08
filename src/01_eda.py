"""Etapa 1: comprension de los datos (CRISP-ML(Q) fase 1)."""
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score, precision_score
from sklearn.model_selection import cross_val_predict, StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("data/online_shoppers_intention.csv")
y = df.Revenue.astype(int)

print("filas, columnas:", df.shape)
print("faltantes:", int(df.isna().sum().sum()), "| duplicados:", int(df.duplicated().sum()))
print("tasa de compra: %.1f%%" % (100 * y.mean()))
print("\n-- numericas --")
print(df.describe().T[["min", "50%", "mean", "max"]].round(2).to_string())

print("\n-- tasa de compra por categoria --")
for c in ["VisitorType", "Month", "Weekend", "SpecialDay"]:
    print(df.groupby(c).Revenue.agg(["mean", "size"]).round(3).to_string(), "\n")

print("PageValues == 0 -> tasa de compra: %.3f (n=%d)" % (y[df.PageValues == 0].mean(), (df.PageValues == 0).sum()))
print("PageValues  > 0 -> tasa de compra: %.3f (n=%d)" % (y[df.PageValues > 0].mean(), (df.PageValues > 0).sum()))

num = df.select_dtypes("number").columns
print("\n-- correlacion con Revenue --")
print(df[num].corrwith(y).sort_values(ascending=False).round(3).to_string())

# Linea base solo para calibrar el criterio de exito (validacion cruzada, sin tocar un test final)
X = pd.get_dummies(df.drop(columns="Revenue"), drop_first=True).astype(float)
cv = StratifiedKFold(5, shuffle=True, random_state=42)
print("\n-- lineas base (CV 5 pliegues) --")
for nombre, m in [
    ("siempre 'no compra'", DummyClassifier(strategy="most_frequent")),
    ("regresion logistica", make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=42))),
    ("reg. logistica balanceada", make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42))),
]:
    p = cross_val_predict(m, X, y, cv=cv)
    print("%-26s acc=%.3f recall=%.3f precision=%.3f" % (nombre, (p == y).mean(), recall_score(y, p), precision_score(y, p, zero_division=0)))
