(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const sinMovimiento = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const M = window.MODELO;

  /* entrada suave de los bloques al hacer scroll */
  const entrada = new IntersectionObserver((es) => es.forEach((e) => {
    if (e.isIntersecting) { e.target.classList.add("visto"); entrada.unobserve(e.target); }
  }), { threshold: 0.12 });
  $$(".reveal").forEach((el) => entrada.observe(el));

  /* barra superior: sombra, progreso de lectura y seccion activa */
  const barra = $("#barra"), progreso = $("#progreso");
  const alScroll = () => {
    const max = document.documentElement.scrollHeight - innerHeight;
    barra.classList.toggle("sombra", scrollY > 8);
    progreso.style.transform = `scaleX(${max > 0 ? scrollY / max : 0})`;
  };
  addEventListener("scroll", alScroll, { passive: true });
  alScroll();

  const enlaces = $$(".nav a");
  const activa = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    enlaces.forEach((a) => a.classList.toggle("activo", a.getAttribute("href") === "#" + e.target.id));
    const a = $(".nav a.activo");
    if (a) a.scrollIntoView({ inline: "center", block: "nearest" });
  }), { rootMargin: "-40% 0px -55% 0px" });
  $$("main > section").forEach((s) => activa.observe(s));

  /* lenguaje cotidiano para las preguntas del arbol (se usa en el arbol y en el recorrido) */
  const ETQ = {
    valor_pagina: "El valor de página", paginas_producto: "Las páginas de producto vistas|son",
    duracion_producto: "El tiempo en páginas de producto", paginas_admin: "Las páginas administrativas vistas|son",
    tasa_rebote: "La tasa de rebote", tasa_salida: "La tasa de salida", fin_de_semana: "La visita en fin de semana",
    mes: "El mes", tipo_visitante: "El tipo de visitante",
  };
  const num = (x) => x.toLocaleString("es-BO", { maximumFractionDigits: Math.abs(x) >= 100 ? 0 : 2 });
  const num2 = (x, f) => (f.startsWith("tasa_") ? num(x * 100) + " %" : num(x));
  const pct = (p) => Math.round(p * 100) + " %";

  const pregunta = (n) => {
    if (n.f === "fin_de_semana") return "¿La visita fue entre semana?";
    const [t, v = "es"] = ETQ[n.f].split("|");
    return n.k === "num"
      ? `¿${t} ${v} ${v === "son" ? "menores o iguales" : "menor o igual"} que ${num2(n.c, n.f)}?`
      : `¿${t} no ${v} «${n.c}»?`;
  };

  const nodo = (i) => {
    const n = M.nodos[i];
    if (n.p !== undefined) {
      const b = window.banda(n.p);
      return `<span class="hoja ${b}">${pct(n.p)} de compra · ${b}</span>`;
    }
    return `<span class="preg">${pregunta(n)}</span><ul><li><b class="si">Sí</b>${nodo(n.i)}</li><li><b class="no">No</b>${nodo(n.d)}</li></ul>`;
  };
  const arbol = $("#arbol");
  if (arbol && M) arbol.innerHTML = `<li>${nodo(0)}</li>`;

  /* ---------- Probar el modelo ---------- */
  const form = $("#formulario");
  if (!form || !M) return;

  // Tasas en el formulario van en %, el modelo las usa como proporcion (0 a 0,2).
  const LIMITES = {
    valor_pagina: [0, 400], paginas_producto: [0, 800, true], duracion_producto: [0, 70000],
    paginas_admin: [0, 30, true], tasa_rebote: [0, 20], tasa_salida: [0, 20],
  };
  const NOMBRES = {
    valor_pagina: "El valor de página debe", paginas_producto: "Las páginas de producto deben", duracion_producto: "El tiempo debe",
    paginas_admin: "Las páginas administrativas deben", tasa_rebote: "La tasa de rebote debe", tasa_salida: "La tasa de salida debe",
  };
  // Tasa real de compra por banda en las 2.441 sesiones de prueba (fase 4).
  const TASA_BANDA = { baja: "4,7", media: "48,1", alta: "78,6" };
  const RECO = {
    alta: ["No ofrezcas descuento: facilita el pago",
      "Es muy probable que esta persona compre de todos modos. Regalar un cupón sería dinero perdido: muestra el botón de finalizar compra y medios de pago rápidos.",
      "Comprará igual: un cupón sería dinero perdido."],
    media: ["Muestra un cupón o envío gratis ahora",
      "Esta persona está indecisa: es el caso donde un incentivo puede inclinar la balanza. Ofrece un cupón de descuento o envío gratis durante la sesión.",
      "Está indecisa: un incentivo puede inclinar la balanza."],
    baja: ["No inviertas en ofertas: pide su correo",
      "Es poco probable que compre en esta visita. No gastes descuentos; invita a dejar su correo para recordarle los productos después (remarketing).",
      "Poco probable que compre hoy: pide su correo."],
  };
  const CASOS = [
    { valores: { valor_pagina: 0, paginas_producto: 15, duracion_producto: 383.458, paginas_admin: 0, tasa_rebote: 0, tasa_salida: 2.9, mes: "diciembre", tipo_visitante: "recurrente", fin_de_semana: false },
      real: "no compró",
      txt: "Visitó 15 páginas de producto, pero ninguna de las que suelen visitar quienes compran (valor de página 0). Es la señal más fuerte del modelo: en los datos, las sesiones con valor 0 compran apenas el 3,9 %." },
    { valores: { valor_pagina: 14.624, paginas_producto: 61, duracion_producto: 1740.053, paginas_admin: 5, tasa_rebote: 0.7, tasa_salida: 2.4, mes: "noviembre", tipo_visitante: "recurrente", fin_de_semana: true },
      real: "no compró",
      txt: "Valor de página moderado (14,6), algo de rebote (0,7 %) y una visita en noviembre, el mes de más compras. Las señales se contradicen y el modelo da casi una moneda al aire; justo ahí un cupón puede cambiar el resultado." },
    { valores: { valor_pagina: 33.8, paginas_producto: 16, duracion_producto: 1331.75, paginas_admin: 1, tasa_rebote: 0, tasa_salida: 1.2, mes: "marzo", tipo_visitante: "nuevo", fin_de_semana: false },
      real: "sí compró",
      txt: "Valor de página alto (33,8) y cero rebote: señales claras de intención de compra. No hace falta incentivarla." },
  ];

  // Mismo paso del formulario al modelo: las tasas van en % y fin_de_semana como 0/1.
  const entradaDe = (v) => ({ ...v, tasa_rebote: v.tasa_rebote / 100, tasa_salida: v.tasa_salida / 100, fin_de_semana: v.fin_de_semana ? 1 : 0 });
  const mayus = (t) => t[0].toUpperCase() + t.slice(1);

  const contarA = (el, fin) => {
    cancelAnimationFrame(el._a);
    const t0 = performance.now();
    const paso = (t) => {
      const k = sinMovimiento ? 1 : Math.min(Math.max((t - t0) / 900, 0), 1);
      el.textContent = Math.round(fin * (1 - Math.pow(1 - k, 3))) + " %";
      if (k < 1) el._a = requestAnimationFrame(paso);
    };
    el._a = requestAnimationFrame(paso);
  };

  /* inicio: la demo recorre los tres casos reales con el propio modelo */
  const demo = $("#demo");
  if (demo) {
    const puntos = $$(".puntos button", demo);
    let actual = 0, reloj = null;
    const ver = (i) => {
      actual = i;
      const v = CASOS[i].valores, p = window.predecir(entradaDe(v)), b = window.banda(p);
      $("#dSesion").innerHTML = [["Valor de página", num(v.valor_pagina)], ["Páginas de producto", v.paginas_producto],
        ["Mes", mayus(v.mes)], ["Visitante", mayus(v.tipo_visitante)]].map(([k, x]) => `<div><dt>${k}</dt><dd>${x}</dd></div>`).join("");
      contarA($("#dProb"), Math.round(p * 100));
      $("#dPin").style.setProperty("--p", p * 100 + "%");
      const r = $("#dReco"); r.className = "demo-reco " + b;
      r.firstElementChild.textContent = RECO[b][0]; r.lastElementChild.textContent = RECO[b][2];
      puntos.forEach((x, k) => x.classList.toggle("activo", k === i));
    };
    const parar = () => { clearInterval(reloj); reloj = null; };
    const arrancar = () => { if (!sinMovimiento && !reloj) reloj = setInterval(() => ver((actual + 1) % CASOS.length), 5500); };
    puntos.forEach((x, k) => x.addEventListener("click", () => { parar(); ver(k); }));
    demo.addEventListener("pointerenter", parar);
    demo.addEventListener("focusin", parar);
    demo.addEventListener("pointerleave", arrancar);
    ver(0);
    arrancar();
  }

  const campos = (n) => form.elements[n];
  const poner = (v) => {
    Object.entries(v).forEach(([k, x]) => { const c = campos(k); if (c.type === "checkbox") c.checked = x; else c.value = String(x).replace(".", ","); });
  };

  // Solo dígitos y un separador decimal (punto o coma): sin letras, signos ni notación científica.
  const SOLO = (entero) => (entero ? "Solo se permiten números enteros (por ejemplo 12)." : "Solo se permiten números (por ejemplo 12 o 12,5).");
  const limpiar = (c, entero) => {
    if (entero) return c.value.split(/[.,]/)[0].replace(/\D/g, ""); // un decimal se descarta, no se junta con el entero
    const t = c.value.replace(/[^\d.,]/g, ""), s = t.search(/[.,]/);
    return s >= 0 ? t.slice(0, s + 1) + t.slice(s + 1).replace(/[.,]/g, "") : t;
  };
  const decir = (c, msg) => {
    c.setAttribute("aria-invalid", msg ? "true" : "false");
    c.closest(".campo").querySelector(".error").textContent = msg;
  };
  Object.entries(LIMITES).forEach(([k, [, , entero]]) => {
    const c = campos(k), er = c.closest(".campo").querySelector(".error");
    er.id = k + "-error"; c.setAttribute("aria-describedby", er.id);
    c.addEventListener("input", () => {
      const t = limpiar(c, entero);
      if (t !== c.value) { c.value = t; decir(c, SOLO(entero)); } else decir(c, "");
    });
  });

  const leer = () => {
    const e = {}; let ok = true;
    Object.entries(LIMITES).forEach(([k, [min, max, entero]]) => {
      const c = campos(k), t = c.value.trim().replace(",", ".");
      const x = (entero ? /^\d+$/ : /^\d+(\.\d+)?$/).test(t) ? Number(t) : NaN;
      const msg = Number.isNaN(x) ? (entero ? "Escribe un número entero, por ejemplo 12." : "Escribe un número, por ejemplo 12 o 12,5.")
        : x < min || x > max ? `${NOMBRES[k]} estar entre ${min} y ${max}.` : "";
      decir(c, msg);
      if (msg) ok = false;
      e[k] = k.startsWith("tasa_") ? x / 100 : x;
    });
    e.mes = campos("mes").value;
    e.tipo_visitante = campos("tipo_visitante").value;
    e.fin_de_semana = campos("fin_de_semana").checked ? 1 : 0;
    return ok ? e : null;
  };

  const mostrar = (e) => {
    const { p, pasos } = window.recorrido(e), b = window.banda(p);
    $("#vacio").hidden = true; $("#salida").hidden = false; $("#reco").hidden = false; $("#detCamino").hidden = false;
    $("#respuesta").classList.remove("viejo");

    contarA($("#probNum"), Math.round(p * 100));
    $("#pin").style.setProperty("--p", p * 100 + "%");
    $("#mCompra").textContent = Math.round(M.umbrales.compra * 100);
    $("#mAlta").textContent = Math.round(M.umbrales.alta * 100);
    const pa = $("#bandaPastilla"); pa.className = "pastilla " + b; pa.textContent = { alta: "Alta", media: "Media", baja: "Baja" }[b];
    $("#bandaTxt").textContent = `En la prueba, el ${TASA_BANDA[b]} % de las sesiones de esta banda terminó en compra.`;

    const reco = $("#reco"); reco.className = "tarjeta reco " + b;
    $("#recoTitulo").textContent = RECO[b][0]; $("#recoTxt").textContent = RECO[b][1];
    reco.classList.remove("pop"); void reco.offsetWidth; reco.classList.add("pop");

    $("#camino").innerHTML = pasos.map(({ nodo: n, izquierda }) => {
      const dato = n.k === "num" ? num2(e[n.f], n.f) : e[n.f];
      return `<li><span class="q">${pregunta(n)}</span> <b class="${izquierda ? "si" : "no"}">${izquierda ? "Sí" : "No"}</b> <small>(ingresado: ${dato})</small></li>`;
    }).join("") + `<li class="fin">Llega a una hoja con <strong>${pct(p)}</strong> de probabilidad de compra.</li>`;
  };

  form.addEventListener("submit", (ev) => {
    ev.preventDefault();
    $$(".caso").forEach((c) => c.classList.remove("activo"));
    $("#casoInfo").innerHTML = "";
    const e = leer();
    if (e) mostrar(e);
  });

  $$(".caso").forEach((btn) => btn.addEventListener("click", () => {
    const c = CASOS[+btn.dataset.caso];
    poner(c.valores);
    const e = leer();
    marcarViejo();
    $$(".caso").forEach((x) => x.classList.toggle("activo", x === btn));
    $("#casoInfo").innerHTML = `<p>${c.txt}</p><small>Es una sesión real del conjunto de prueba; en la realidad <strong>${c.real}</strong>.</small>`;
    if (e) mostrar(e);
  }));

  const salirDeCaso = () => { $$(".caso").forEach((x) => x.classList.remove("activo")); $("#casoInfo").innerHTML = ""; };
  $$(".chips button").forEach((b) => b.addEventListener("click", () => { campos("valor_pagina").value = b.dataset.v; decir(campos("valor_pagina"), ""); salirDeCaso(); marcarViejo(); }));
  const marcarViejo = () => {
    $("#respuesta").classList.add("viejo");
    $$(".chips button").forEach((b) => b.classList.toggle("activo", b.dataset.v === campos("valor_pagina").value));
  };
  form.addEventListener("input", () => { salirDeCaso(); marcarViejo(); });
  form.addEventListener("change", () => { salirDeCaso(); marcarViejo(); });
  marcarViejo();
})();
