/* Aviso de cookies conforme a la guía de la AEPD (2023):
   - "Aceptar" y "Rechazar" en la primera capa, con el mismo diseño.
   - Google Analytics NO se carga hasta que se acepta.
   - Se puede cambiar o retirar en cualquier momento desde "Configurar cookies".
   - La elección se recuerda 12 meses. */
(function () {
  var GA = window.DCRM_GA;
  if (!GA) return;
  var CLAVE = "dcrm_consentimiento", DOCE_MESES = 365 * 24 * 3600 * 1000;
  var d = document;

  function leer() {
    try {
      var v = JSON.parse(localStorage.getItem(CLAVE) || "null");
      if (v && Date.now() - v.fecha < DOCE_MESES) return v;
    } catch (e) {}
    return null;
  }
  function guardar(analiticas) {
    try { localStorage.setItem(CLAVE, JSON.stringify({ analiticas: !!analiticas, fecha: Date.now(), v: 1 })); } catch (e) {}
  }

  var cargado = false;
  function cargarGA() {
    if (cargado) return; cargado = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { dataLayer.push(arguments); };
    gtag("js", new Date());
    gtag("config", GA);
    var s = d.createElement("script"); s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(GA);
    d.head.appendChild(s);
  }
  function borrarGA() {
    var partes = location.hostname.split("."), dominios = [location.hostname, ""];
    for (var i = 0; i < partes.length - 1; i++) dominios.push("." + partes.slice(i).join("."));
    d.cookie.split(";").forEach(function (c) {
      var n = c.split("=")[0].trim();
      if (n === "_ga" || n.indexOf("_ga_") === 0 || n === "_gid" || n === "_gat") {
        dominios.forEach(function (dm) {
          d.cookie = n + "=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/" + (dm ? "; domain=" + dm : "");
        });
      }
    });
  }

  /* ---- Interfaz ---- */
  var caja = d.createElement("div");
  caja.className = "aviso-cookies";
  caja.setAttribute("role", "dialog");
  caja.setAttribute("aria-labelledby", "ac-titulo");
  caja.setAttribute("aria-describedby", "ac-texto");
  caja.innerHTML =
    '<div class="ac-capa1">' +
      '<p class="ac-titulo" id="ac-titulo">Cookies</p>' +
      '<p id="ac-texto">' + (window.DCRM_EDITOR || 'Esta web') + ' usa cookies de terceros (Google Analytics) para contar las visitas y mejorar la web, solo si las aceptas. Si las rechazas, la web funciona igual. <a href="/cookies/">Más información</a></p>' +
      '<div class="ac-botones">' +
        '<button type="button" class="ac-boton" data-accion="rechazar">Rechazar</button>' +
        '<button type="button" class="ac-boton" data-accion="aceptar">Aceptar</button>' +
        '<button type="button" class="ac-boton ac-config" data-accion="configurar">Configurar</button>' +
      '</div>' +
    '</div>' +
    '<div class="ac-capa2" hidden>' +
      '<p class="ac-titulo">Configurar cookies</p>' +
      '<label class="ac-opcion"><input type="checkbox" checked disabled> <span><strong>Técnicas</strong> Guardan tu elección sobre las cookies. Siempre activas.</span></label>' +
      '<label class="ac-opcion"><input type="checkbox" id="ac-analiticas"> <span><strong>Estadísticas (Google Analytics)</strong> Cuentan visitas y páginas vistas de forma agregada.</span></label>' +
      '<div class="ac-botones">' +
        '<button type="button" class="ac-boton" data-accion="rechazar">Rechazar todas</button>' +
        '<button type="button" class="ac-boton" data-accion="guardar">Guardar mi elección</button>' +
        '<button type="button" class="ac-boton" data-accion="aceptar">Aceptar todas</button>' +
      '</div>' +
    '</div>';

  function mostrar(capa2) {
    caja.querySelector(".ac-capa1").hidden = !!capa2;
    caja.querySelector(".ac-capa2").hidden = !capa2;
    var actual = leer();
    caja.querySelector("#ac-analiticas").checked = !!(actual && actual.analiticas);
    if (!caja.parentNode) d.body.appendChild(caja);
    requestAnimationFrame(function () { caja.classList.add("visible"); });
    var primero = caja.querySelector((capa2 ? ".ac-capa2" : ".ac-capa1") + " button");
    if (primero) primero.focus({ preventScroll: true });
  }
  function ocultar() { caja.classList.remove("visible"); setTimeout(function () { if (caja.parentNode) caja.parentNode.removeChild(caja); }, 300); }

  function decidir(analiticas) {
    var antes = leer();
    guardar(analiticas);
    ocultar();
    if (analiticas) cargarGA();
    else if (antes && antes.analiticas) { borrarGA(); location.reload(); }
  }

  caja.addEventListener("click", function (e) {
    var b = e.target.closest("[data-accion]"); if (!b) return;
    var a = b.getAttribute("data-accion");
    if (a === "aceptar") decidir(true);
    else if (a === "rechazar") decidir(false);
    else if (a === "configurar") mostrar(true);
    else if (a === "guardar") decidir(caja.querySelector("#ac-analiticas").checked);
  });

  /* Enlace "Configurar cookies" del pie */
  d.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-configurar-cookies]");
    if (b) { e.preventDefault(); mostrar(true); }
  });

  var actual = leer();
  if (actual) { if (actual.analiticas) cargarGA(); }
  else if (document.readyState === "loading") d.addEventListener("DOMContentLoaded", function () { mostrar(false); });
  else mostrar(false);
})();
