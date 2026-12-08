/* digitalcrm: efectos de ratón y scroll (sin librerías) */
(function () {
  var d = document, H = d.documentElement;
  var mov = !(window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches);
  var raton = window.matchMedia && matchMedia("(hover: hover) and (pointer: fine)").matches;
  if (!mov) return;

  var mx = innerWidth / 2, my = innerHeight / 2, hayRaton = false;
  function lerp(a, b, k) { return a + (b - a) * k; }
  function limitar(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function crear(cls, html) { var e = d.createElement("div"); e.className = cls; if (html) e.innerHTML = html; return e; }

  /* Barra de progreso de lectura */
  var barra = crear("progreso-lectura"); d.body.appendChild(barra);

  /* Banda de texto que se mueve con el scroll, después de la portada */
  var portada = d.querySelector(".portada");
  var bandaPista = null;
  if (portada) {
    var palabras = ["Páginas web", "Cartas QR", "Programas de gestión", "Tiendas online"];
    var h = "";
    for (var r = 0; r < 4; r++) palabras.forEach(function (p) { h += "<span>" + p + "</span><i></i>"; });
    var banda = crear("banda", '<div class="banda-pista">' + h + "</div>");
    banda.setAttribute("aria-hidden", "true");
    portada.parentNode.insertBefore(banda, portada.nextSibling);
    bandaPista = banda.firstChild;
  }

  /* Azulejos flotantes en la portada */
  var fichas = [];
  if (portada) {
    var capa = crear("fichas"); capa.setAttribute("aria-hidden", "true");
    var colores = ["#F07F1B", "#2E7D5B", "#1B3A8C", "#F07F1B", "#2E7D5B", "#1B3A8C"];
    var pos = [[4, 14, 54, .6], [44, 8, 38, 1.2], [90, 12, 64, .8], [52, 82, 46, 1.5], [8, 78, 34, 1.8], [94, 72, 42, 1]];
    pos.forEach(function (p, i) {
      var f = crear("ficha", '<span><svg viewBox="0 0 60 60"><rect x="4" y="4" width="52" height="52" rx="8" fill="#fff"/><path d="M30 10 50 30 30 50 10 30z" fill="none" stroke="#1B3A8C" stroke-width="3"/><circle cx="30" cy="30" r="7" fill="' + colores[i] + '"/></svg></span>');
      f.style.left = p[0] + "%"; f.style.top = p[1] + "%";
      f.style.setProperty("--t", p[2] + "px"); f.firstChild.style.setProperty("--d", (6 + i) + "s");
      f._prof = p[3]; f._x = 0; f._y = 0;
      capa.appendChild(f); fichas.push(f);
    });
    portada.insertBefore(capa, portada.firstChild);
  }

  /* Sección que se construye */
  var cons = d.querySelector(".construye");
  var piezas = cons ? Array.prototype.slice.call(cons.querySelectorAll(".pieza")) : [];
  var pasos = cons ? cons.querySelectorAll(".construye-pasos li") : [];
  var contador = cons ? cons.querySelector(".oc-num") : null;
  var pista = cons ? cons.querySelector(".construye-pista") : null;
  var cortes = [0, .25, .48, .72];

  function scroll() {
    var y = scrollY, max = d.documentElement.scrollHeight - innerHeight;
    barra.style.transform = "scaleX(" + (max > 0 ? y / max : 0) + ")";
    if (bandaPista) bandaPista.style.transform = "translate3d(" + (-(y * .45) % (bandaPista.scrollWidth / 2)) + "px,0,0)";
    if (pista) {
      var rc = pista.getBoundingClientRect(), total = pista.offsetHeight - innerHeight;
      var p = total > 0 ? limitar(-rc.top / total, 0, 1) : 1;
      piezas.forEach(function (el) {
        var a = +el.getAttribute("data-a"), b = +el.getAttribute("data-b");
        var t = limitar((p - a) / (b - a), 0, 1);
        t = 1 - Math.pow(1 - t, 3);
        el.style.setProperty("--t", t.toFixed(3));
      });
      var activo = 0;
      cortes.forEach(function (c, i) { if (p >= c) activo = i; });
      Array.prototype.forEach.call(pasos, function (li, i) {
        li.classList.toggle("activo", i === activo);
        li.classList.toggle("hecho", i < activo);
      });
      if (contador) contador.textContent = Math.round(p * 100);
    }
  }
  addEventListener("scroll", scroll, { passive: true });
  addEventListener("resize", scroll);
  scroll();

  if (!raton) return;

  /* ---- A partir de aquí, solo con ratón ---- */
  var aro = crear("cursor-aro"), punto = crear("cursor-punto");
  d.body.appendChild(aro); d.body.appendChild(punto);
  var ax = mx, ay = my;

  var vista = crear("vista-cursor", '<div class="vc-azulejo"></div><span class="vc-txt"></span>');
  vista.setAttribute("aria-hidden", "true");
  d.body.appendChild(vista);
  var vx = mx, vy = my, vrot = 0;

  addEventListener("mousemove", function (e) {
    mx = e.clientX; my = e.clientY;
    if (!hayRaton) { hayRaton = true; H.classList.add("con-cursor"); ax = mx; ay = my; vx = mx; vy = my; }
    var t = e.target;
    H.classList.toggle("cursor-activo", !!(t.closest && t.closest("a,button,summary,.sel")));
    H.classList.toggle("cursor-oscuro", !!(t.closest && t.closest(".motivos,.construye,.banda,.escenario,.pie")));
  }, { passive: true });
  d.addEventListener("mouseleave", function () { H.classList.remove("con-cursor"); hayRaton = false; });

  /* Imagen que sigue al ratón al pasar por cada servicio */
  Array.prototype.forEach.call(d.querySelectorAll(".servicio"), function (s) {
    s.addEventListener("mouseenter", function () {
      var ic = s.querySelector(".icono svg"), h3 = s.querySelector("h3");
      vista.firstChild.innerHTML = ic ? ic.outerHTML : "";
      vista.lastChild.textContent = h3 ? h3.textContent : "";
      vista.classList.add("visible");
    });
    s.addEventListener("mouseleave", function () { vista.classList.remove("visible"); });
  });

  /* Botones magnéticos */
  Array.prototype.forEach.call(d.querySelectorAll(".boton,.sel,.flotante,.relacionado"), function (b) {
    var fuerza = b.classList.contains("relacionado") ? .06 : .28;
    b.addEventListener("mousemove", function (e) {
      var r = b.getBoundingClientRect();
      var x = e.clientX - (r.left + r.width / 2), y = e.clientY - (r.top + r.height / 2);
      b.style.transform = "translate(" + (x * fuerza) + "px," + (y * fuerza) + "px)";
    });
    b.addEventListener("mouseleave", function () { b.style.transform = ""; });
  });

  /* Inclinación 3D en tarjetas */
  Array.prototype.forEach.call(d.querySelectorAll(".servicio .icono,.tarjeta-contacto,.extra"), function (el) {
    var grados = el.classList.contains("icono") ? 18 : 5;
    el.style.transition = "transform .35s cubic-bezier(.2,.8,.2,1)";
    el.addEventListener("mousemove", function (e) {
      var r = el.getBoundingClientRect();
      var x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      el.style.transform = "perspective(700px) rotateY(" + (x * grados) + "deg) rotateX(" + (-y * grados) + "deg) translateY(-3px)";
    });
    el.addEventListener("mouseleave", function () { el.style.transform = ""; });
  });

  var ojo = d.querySelector(".marca .logo-ojo"), logo = d.querySelector(".marca svg");
  var escenario = d.querySelector(".portada .escenario");

  (function bucle() {
    /* cursor */
    ax = lerp(ax, mx, .18); ay = lerp(ay, my, .18);
    aro.style.transform = "translate3d(" + ax + "px," + ay + "px,0)";
    punto.style.transform = "translate3d(" + mx + "px," + my + "px,0)";

    /* imagen que sigue al ratón, con inercia y giro según la velocidad */
    var nvx = lerp(vx, mx, .12), nvy = lerp(vy, my, .12);
    vrot = lerp(vrot, limitar((nvx - vx) * .9, -14, 14), .2);
    vx = nvx; vy = nvy;
    vista.style.transform = "translate3d(" + (vx + 40) + "px," + (vy - 20) + "px,0) rotate(" + vrot + "deg)";

    /* logo: el punto naranja mira al ratón */
    if (ojo && logo) {
      var lr = logo.getBoundingClientRect();
      var ang = Math.atan2(my - (lr.top + lr.height / 2), mx - (lr.left + lr.width / 2));
      var dist = Math.min(Math.hypot(mx - lr.left, my - lr.top) / 120, 1) * 3.2;
      ojo.style.transform = "translate(" + (Math.cos(ang) * dist).toFixed(2) + "px," + (Math.sin(ang) * dist).toFixed(2) + "px)";
    }

    /* portada: foco, azulejos con profundidad y escenario inclinado */
    if (portada) {
      var pr = portada.getBoundingClientRect();
      if (pr.bottom > 0) {
        var nx = (mx / innerWidth) - .5, ny = (my / innerHeight) - .5;
        portada.style.setProperty("--mx", (mx - pr.left) + "px");
        portada.style.setProperty("--my", (my - pr.top) + "px");
        fichas.forEach(function (f) {
          f._x = lerp(f._x, -nx * 70 * f._prof, .08); f._y = lerp(f._y, -ny * 70 * f._prof + scrollY * .25 * f._prof, .08);
          f.style.transform = "translate3d(" + f._x.toFixed(1) + "px," + f._y.toFixed(1) + "px,0)";
        });
        if (escenario && hayRaton) escenario.style.transform = "rotateY(" + (nx * 10).toFixed(2) + "deg) rotateX(" + (-ny * 8).toFixed(2) + "deg)";
      }
    }
    requestAnimationFrame(bucle);
  })();
})();
