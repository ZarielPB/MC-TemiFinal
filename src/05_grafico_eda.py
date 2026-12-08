"""Etapa 5c: grafico exploratorio en espanol y con la paleta del sitio."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from preparacion import OBJETIVO, cargar

TERRACOTA, ARENA, TEXTO = "#C9693F", "#D9C9B8", "#3A2E2A"
MESES = ["febrero", "marzo", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": TEXTO, "axes.labelcolor": TEXTO,
                     "xtick.color": TEXTO, "ytick.color": TEXTO, "axes.edgecolor": ARENA})

df = cargar()
fig, ax = plt.subplots(1, 3, figsize=(13.5, 3.9))
conteo = df[OBJETIVO].value_counts().sort_index()
ax[0].bar(["No compra", "Compra"], conteo.values, color=[ARENA, TERRACOTA])
for i, v in enumerate(conteo.values):
    ax[0].text(i, v, f"{v:,}".replace(",", " "), ha="center", va="bottom")
ax[0].set_title("Balance de clases")

tasa = df.groupby("mes")[OBJETIVO].mean().reindex(MESES) * 100
ax[1].bar([m[:3] for m in MESES], tasa.values, color=TERRACOTA)
ax[1].set_title("Tasa de compra por mes (%)")

ax[2].boxplot([df.loc[df[OBJETIVO] == k, "valor_pagina"] for k in (0, 1)], tick_labels=["No compra", "Compra"],
              showfliers=False, patch_artist=True, medianprops={"color": TEXTO},
              boxprops={"facecolor": "#F7D9C4", "edgecolor": TERRACOTA})
ax[2].set_title("valor_pagina según compra")

for a in ax:
    a.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig("docs/eda.png", dpi=140, transparent=False, facecolor="#FFFDF9")
