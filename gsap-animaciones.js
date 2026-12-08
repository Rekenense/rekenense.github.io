/* digitalcrm: scroll suave (Lenis) y animaciones con GSAP + ScrollTrigger + SplitText.
   Todo se desactiva si el visitante pide reducir el movimiento. */
(function () {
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
        var partes = SplitText.create(h, { type: "lines,words", mask: "lines", linesClass: "linea-split" });
        g.from(partes.words, {
          yPercent: 115, rotate: 4, duration: .9, ease: "expo.out", stagger: .045,
          scrollTrigger: { trigger: h, start: "top 88%", once: true }
        });
      });

      /* El H1 de portada se pinta al instante (bueno para Google); solo se da un ligero desplazamiento a las letras */
      var h1 = d.querySelector(".portada h1");
      if (h1) {
        var t = SplitText.create(h1, { type: "chars,words" });
        g.from(t.chars, { y: 18, rotateX: -60, transformOrigin: "50% 100%", duration: .7, ease: "back.out(2)", stagger: .012, delay: .05 });
      }
    }

    /* Parallax de la portada: el escenario y el texto se separan al bajar */
    var portada = d.querySelector(".portada");
    if (portada) {
      var esc = portada.querySelector(".escenario-envoltura");
      if (esc) g.to(esc, { yPercent: -12, ease: "none", scrollTrigger: { trigger: portada, start: "top top", end: "bottom top", scrub: true } });
      var texto = portada.querySelector(".envoltura > div:first-child");
      if (texto) g.to(texto, { yPercent: 8, opacity: .35, ease: "none", scrollTrigger: { trigger: portada, start: "top top", end: "bottom top", scrub: true } });
    }

    /* Línea de cada servicio que se dibuja al llegar */
    d.querySelectorAll(".servicio").forEach(function (s) {
      g.fromTo(s, { "--linea": 0 }, { "--linea": 1, duration: 1.2, ease: "power3.inOut", scrollTrigger: { trigger: s, start: "top 85%", once: true } });
    });

    /* Bloque de contacto: crece suavemente al acercarse */
    var tc = d.querySelector(".tarjeta-contacto");
    if (tc) g.fromTo(tc, { scale: .92 }, { scale: 1, ease: "none", scrollTrigger: { trigger: tc, start: "top bottom", end: "top 55%", scrub: true } });

    ScrollTrigger.refresh();
  });
})();
