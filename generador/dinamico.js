/* digitalcrm: animaciones ligeras (sin librerías) */
(function () {
  var d = document;
  var sinMovimiento = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var hayIO = "IntersectionObserver" in window;

  /* Sombra de la cabecera al bajar */
  var cab = d.querySelector(".cabecera");
  function sombra() { if (cab) cab.classList.toggle("con-sombra", window.scrollY > 10); }
  window.addEventListener("scroll", sombra, { passive: true });
  sombra();

  /* Aparición de bloques al hacer scroll */
  var sel = ".intro-seccion,.servicio,.extra,.lista-motivos>div,.pasos li,.faq details,.tarjeta-contacto,.relacionado,.tabla-envoltura,.dos-columnas>div";
  if (!sinMovimiento && hayIO) {
    var io = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("visible"); io.unobserve(e.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    Array.prototype.forEach.call(d.querySelectorAll(sel), function (el) {
      var hermanos = Array.prototype.filter.call(el.parentElement.children, function (x) { return x.matches(sel); });
      el.style.setProperty("--r", Math.min(hermanos.indexOf(el), 6));
      el.classList.add("revelar");
      io.observe(el);
    });
    Array.prototype.forEach.call(d.querySelectorAll(".pasos"), function (p) { io.observe(p); });
  }

  /* Cinta de sectores en bucle */
  if (!sinMovimiento) {
    Array.prototype.forEach.call(d.querySelectorAll(".sectores"), function (ul) {
      var cinta = d.createElement("div"); cinta.className = "cinta";
      var pista = d.createElement("div"); pista.className = "cinta-pista";
      ul.parentNode.insertBefore(cinta, ul);
      pista.appendChild(ul);
      var copia = ul.cloneNode(true); copia.setAttribute("aria-hidden", "true");
      pista.appendChild(copia);
      cinta.appendChild(pista);
    });
  }

  /* Contadores de las escenas */
  function formato(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, "."); }
  function cuentas(escena) {
    Array.prototype.forEach.call(escena.querySelectorAll("[data-cuenta]"), function (b) {
      var fin = +b.getAttribute("data-cuenta"), suf = b.getAttribute("data-sufijo") || "";
      if (sinMovimiento) { b.textContent = formato(fin) + suf; return; }
      var inicio = performance.now() + 700, dur = 1300;
      b.textContent = "0" + suf;
      (function paso(t) {
        var k = Math.min(Math.max((t - inicio) / dur, 0), 1);
        b.textContent = formato(Math.round(fin * (1 - Math.pow(1 - k, 3)))) + suf;
        if (k < 1) requestAnimationFrame(paso);
      })(performance.now());
    });
  }
  function activar(escena) {
    escena.classList.remove("activa");
    void escena.offsetWidth;          // reinicia las animaciones CSS
    escena.classList.add("activa");
    cuentas(escena);
  }

  /* Escenarios tipo vídeo */
  Array.prototype.forEach.call(d.querySelectorAll(".escenario-envoltura"), function (env) {
    var escenas = env.querySelectorAll(".escena");
    var botones = env.querySelectorAll(".sel");
    var actual = 0, visible = true;

    function ir(i) {
      actual = (i + escenas.length) % escenas.length;
      Array.prototype.forEach.call(escenas, function (e, j) { if (j === actual) activar(e); else e.classList.remove("activa"); });
      Array.prototype.forEach.call(botones, function (b, j) {
        b.classList.remove("activo");
        b.setAttribute("aria-pressed", j === actual ? "true" : "false");
      });
      if (botones[actual]) { void botones[actual].offsetWidth; botones[actual].classList.add("activo"); }
    }

    if (env.getAttribute("data-modo") === "carrusel") {
      Array.prototype.forEach.call(botones, function (b, j) {
        b.addEventListener("click", function () { ir(j); });
        b.querySelector(".progreso").addEventListener("animationend", function () { ir(actual + 1); });
      });
      env.addEventListener("mouseenter", function () { env.classList.add("pausa"); });
      env.addEventListener("mouseleave", function () { env.classList.remove("pausa"); });
    } else if (!sinMovimiento) {
      setInterval(function () { if (visible && !d.hidden) activar(escenas[0]); }, 9000);
    }

    if (hayIO) {
      new IntersectionObserver(function (entradas) {
        entradas.forEach(function (e) {
          var antes = visible;
          visible = e.isIntersecting;
          env.classList.toggle("fuera", !visible);
          if (visible && !antes && !sinMovimiento) activar(escenas[actual]);
        });
      }, { threshold: 0.25 }).observe(env);
    }
    cuentas(escenas[0]);
  });
})();
