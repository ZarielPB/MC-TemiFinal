# Intención de compra en línea · Proyecto final TEMI I

Modelo de Machine Learning (árbol de decisión) que estima la probabilidad de compra de un visitante de una tienda en línea y recomienda una acción comercial. Sigue CRISP-ML(Q).

- **Sitio publicado:** carpeta `docs/` (GitHub Pages). Funciona sin internet: abrir `docs/index.html`.
- **Datos:** [Online Shoppers Purchasing Intention (UCI, id 468)](https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset), en `data/`.
- **Equipo:** Rassiel Poma Baqueata · Jeysi Mishel Sinani Quispe

## Reproducir el entrenamiento

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python src/preparacion.py      # limpia y divide 80/20
.venv/bin/python src/03_entrenar.py      # elige y guarda el árbol
.venv/bin/python src/04_evaluar.py       # umbrales y evaluación en prueba
.venv/bin/python src/05_exportar.py      # árbol -> docs/modelo.js
.venv/bin/python src/05_verificar_js.py  # JavaScript == Python (requiere node)
.venv/bin/python src/07_monitoreo.py     # indicador de monitoreo
```

`exposicion/guion.md` contiene el guion de la exposición.
