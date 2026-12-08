/* digitalcrm: scroll suave (Lenis) y animaciones con GSAP + ScrollTrigger + SplitText.
   Todo se desactiva si el visitante pide reducir el movimiento. */
(function () {
  function arrancar() {
  if (!window.gsap || !window.ScrollTrigger) return;
  if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var g = window.gsap, d = document;
  g.registerPlugin(ScrollTrigger);
  if (window.SplitText) g.registerPlugin(SplitText);

  /* Scroll suave sincronizado con ScrollTrigger */
  if (window.Lenis) {
    var lenis = new Lenis({ lerp: 0.11, anchors: { offset: -80 }, autoRaf: false });
    lenis.on("scroll", ScrollTrigger.update);
    g.ticker.add(function (t) { lenis.raf(t * 1000); });
    g.ticker.lagSmoothing(0);
    window.dcrmLenis = lenis;
  }

  function alCargarFuentes(fn) {
    if (d.fonts && d.fonts.ready) d.fonts.ready.then(fn); else fn();
  }

  alCargarFuentes(function () {
    /* Titulares de sección que suben palabra a palabra desde una máscara */
    if (window.SplitText) {
      d.querySelectorAll("main h2").forEach(function (h) {
        if (h.closest(".aviso-cookies")) return;
        if (h.classList.contains("cierre-titulo")) {
          var c = SplitText.create(h, { type: "chars" });
          g.from(c.chars, { yPercent: 60, opacity: 0, rotate: 6, duration: 1, ease: "expo.out", stagger: .05, scrollTrigger: { trigger: h, start: "top 85%", once: true } });
          return;
        }
        var partes = SplitText.create(h, { type: "lines,words", mask: "lines", linesClass: "linea-split" });
        g.from(partes.words, {
          yPercent: 115, rotate: 4, duration: .9, ease: "expo.out", stagger: .045,
          scrollTrigger: { trigger: h, start: "top 88%", once: true }
        });
      });

      /* El H1 de portada se pinta al instante y quieto (mejor para Google); se mueve con el ratón y con el scroll */
    }

    /* Parallax de la portada: el escenario y el texto se separan al bajar */
    var portada = d.querySelector(".portada");
    if (portada) {
      var esc = portada.querySelector(".escenario-envoltura");
      if (esc) g.to(esc, { yPercent: -12, ease: "none", scrollTrigger: { trigger: portada, start: "top top", end: "bottom top", scrub: true } });
      var texto = portada.querySelector(".envoltura > div:first-child");
      if (texto) g.to(texto, { yPercent: 8, opacity: .35, ease: "none", scrollTrigger: { trigger: portada, start: "top top", end: "bottom top", scrub: true } });
    }

    /* Portada nueva: las líneas del titular se separan al bajar y el azulejo gira */
    var hp = d.querySelector(".hp");
    if (hp) {
      hp.querySelectorAll(".hp-l").forEach(function (l, i) {
        g.to(l, { xPercent: (i % 2 ? 1 : -1) * (10 + i * 4), ease: "none", scrollTrigger: { trigger: hp, start: "top top", end: "bottom top", scrub: true } });
      });
      var az = hp.querySelector(".hp-azulejo svg");
      if (az) g.to(az, { rotate: 135, scale: .7, ease: "none", scrollTrigger: { trigger: hp, start: "top top", end: "bottom top", scrub: true } });
      g.to(hp.querySelector(".hp-lado"), { yPercent: -30, opacity: 0, ease: "none", scrollTrigger: { trigger: hp, start: "35% top", end: "bottom top", scrub: true } });
    }

    /* Demos en horizontal: la sección se fija y las tres demos pasan de lado */
    var mm = g.matchMedia();
    mm.add("(min-width: 900px)", function () {
      var demos = d.querySelector(".demos"), pista = demos && demos.querySelector(".demos-pista");
      if (!pista) return;
      var dist = function () { return Math.max(0, pista.scrollWidth - innerWidth); };
      g.to(pista, { x: function () { return -dist(); }, ease: "none",
        scrollTrigger: { trigger: demos, pin: true, start: "top top", end: function () { return "+=" + dist(); }, scrub: .6, invalidateOnRefresh: true } });
    });

    /* Cierre: el "¿Hablamos?" gigante cruza la pantalla al bajar */
    var ct = d.querySelector(".cierre-titulo");
    if (ct) g.fromTo(ct, { xPercent: 18 }, { xPercent: -6, ease: "none", scrollTrigger: { trigger: ".cierre", start: "top bottom", end: "bottom bottom", scrub: true } });

    /* Filas del índice: entran desde la izquierda con la línea */
    d.querySelectorAll(".fila-servicio").forEach(function (f) {
      g.from(f.querySelector(".fs-nombre"), { xPercent: -8, opacity: 0, duration: 1, ease: "expo.out", scrollTrigger: { trigger: f, start: "top 90%", once: true } });
    });

    /* Línea de cada servicio que se dibuja al llegar */
    d.querySelectorAll(".servicio").forEach(function (s) {
      g.fromTo(s, { "--linea": 0 }, { "--linea": 1, duration: 1.2, ease: "power3.inOut", scrollTrigger: { trigger: s, start: "top 85%", once: true } });
    });

    /* Bloque de contacto: crece suavemente al acercarse */
    var tc = d.querySelector(".tarjeta-contacto");
    if (tc) g.fromTo(tc, { scale: .92 }, { scale: 1, ease: "none", scrollTrigger: { trigger: tc, start: "top bottom", end: "top 55%", scrub: true } });

    ScrollTrigger.refresh();
  });
  }
  function enReposo() { (window.requestIdleCallback || function (f) { setTimeout(f, 200); })(arrancar, { timeout: 1500 }); }
  if (document.readyState === "complete") enReposo(); else window.addEventListener("load", enReposo);
})();
