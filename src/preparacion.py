"""Etapa 2: preparacion de los datos (CRISP-ML(Q) fase 2). Lo importan las etapas siguientes."""
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler

SEMILLA = 42
OBJETIVO = "compra"

COLUMNAS = {
    "Administrative": "paginas_admin",
    "Administrative_Duration": "duracion_admin",
    "Informational": "paginas_info",
    "Informational_Duration": "duracion_info",
    "ProductRelated": "paginas_producto",
    "ProductRelated_Duration": "duracion_producto",
    "BounceRates": "tasa_rebote",
    "ExitRates": "tasa_salida",
    "PageValues": "valor_pagina",
    "SpecialDay": "dia_especial",
    "Month": "mes",
    "OperatingSystems": "sistema_operativo",
    "Browser": "navegador",
    "Region": "region",
    "TrafficType": "tipo_trafico",
    "VisitorType": "tipo_visitante",
    "Weekend": "fin_de_semana",
    "Revenue": OBJETIVO,
}
MESES = {"Feb": "febrero", "Mar": "marzo", "May": "mayo", "June": "junio", "Jul": "julio",
         "Aug": "agosto", "Sep": "septiembre", "Oct": "octubre", "Nov": "noviembre", "Dec": "diciembre"}
VISITANTES = {"New_Visitor": "nuevo", "Returning_Visitor": "recurrente", "Other": "otro"}

# Los codigos son etiquetas anonimas, no cantidades: van como categorias.
CATEGORICAS = ["mes", "tipo_visitante", "sistema_operativo", "navegador", "region", "tipo_trafico"]


def cargar(ruta="data/online_shoppers_intention.csv"):
    """Lee el CSV original, lo traduce al espanol y elimina duplicados exactos."""
    df = pd.read_csv(ruta).rename(columns=COLUMNAS)
    df["mes"] = df["mes"].map(MESES)
    df["tipo_visitante"] = df["tipo_visitante"].map(VISITANTES)
    df["fin_de_semana"] = df["fin_de_semana"].astype(int)
    df[OBJETIVO] = df[OBJETIVO].astype(int)
    return df.drop_duplicates().reset_index(drop=True)


def dividir(df):
    """80 % entrenamiento / 20 % prueba, conservando la proporcion de compras."""
    X, y = df.drop(columns=OBJETIVO), df[OBJETIVO]
    return train_test_split(X, y, test_size=0.2, stratify=y, random_state=SEMILLA)


def preprocesador(X):
    """Escala lo numerico y codifica lo categorico; se ajusta solo con entrenamiento."""
    categoricas = [c for c in CATEGORICAS if c in X.columns]
    numericas = [c for c in X.columns if c not in CATEGORICAS]
    return ColumnTransformer([
        ("num", StandardScaler(), numericas),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categoricas),
    ])


if __name__ == "__main__":
    bruto = pd.read_csv("data/online_shoppers_intention.csv")
    df = cargar()
    X_ent, X_pru, y_ent, y_pru = dividir(df)

    # Controles de calidad de la fase 2
    assert df.isna().sum().sum() == 0, "quedan datos faltantes"
    assert OBJETIVO not in X_ent.columns, "la variable objetivo esta en las entradas"
    assert len(X_ent) + len(X_pru) == len(df)
    assert not pd.concat([X_ent, y_ent], axis=1).merge(pd.concat([X_pru, y_pru], axis=1)).shape[0], "filas repetidas entre entrenamiento y prueba"
    Xt = preprocesador(X_ent).fit(X_ent).transform(X_pru)
    assert not pd.isna(Xt.toarray() if hasattr(Xt, "toarray") else Xt).any(), "NaN tras transformar"

    pd.concat([X_ent, y_ent], axis=1).to_csv("data/entrenamiento.csv", index=False)
    pd.concat([X_pru, y_pru], axis=1).to_csv("data/prueba.csv", index=False)

    print("original:", bruto.shape, "-> sin duplicados:", df.shape)
    print("entrenamiento:", X_ent.shape, "tasa de compra %.3f" % y_ent.mean())
    print("prueba:       ", X_pru.shape, "tasa de compra %.3f" % y_pru.mean())
    print("columnas tras transformar:", Xt.shape[1])
    print("\ncolumnas:", list(df.columns))
    print("meses:", sorted(df.mes.unique()), "| visitantes:", sorted(df.tipo_visitante.unique()))
    print("todos los controles de calidad pasaron")
