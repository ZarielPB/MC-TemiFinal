// Recorre el arbol exportado (modelo.js). Sin DOM: se usa igual en el navegador y en Node para verificar.
(function (g) {
  const M = g.MODELO;

  // Devuelve la probabilidad y las preguntas que se respondieron para llegar a ella.
  g.recorrido = function (entrada) {
    const pasos = [];
    let n = M.nodos[0];
    while (n.p === undefined) {
      const izquierda = n.k === "num" ? entrada[n.f] <= n.c : entrada[n.f] !== n.c;
      pasos.push({ nodo: n, izquierda });
      n = M.nodos[izquierda ? n.i : n.d];
    }
    return { p: n.p, pasos };
  };

  g.predecir = (entrada) => g.recorrido(entrada).p;

  g.banda = function (p) {
    return p >= M.umbrales.alta ? "alta" : p >= M.umbrales.compra ? "media" : "baja";
  };
})(typeof window !== "undefined" ? window : globalThis);
