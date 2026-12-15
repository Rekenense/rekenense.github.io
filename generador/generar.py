#!/usr/bin/env python3
"""Genera la web estática de Nodo Estudio. Cambia DOMINIO y vuelve a ejecutar."""
import json, os, sys, shutil, datetime, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from escenas import escenario
from construye import seccion_construye
import legales
AQUI = os.path.dirname(os.path.abspath(__file__))

DOMINIO = "https://rekenense.github.io"   # <- cambiar por el dominio definitivo (p. ej. https://nodoestudio.es)
VISTA_PREVIA = True
# Google Analytics 4: pega aquí tu ID de medición (G-XXXXXXXXXX). Vacío = sin Analytics, sin cookies y sin aviso.
GA_ID = ""
# Proveedor de alojamiento (aparece en la política de privacidad). Al pasar a Dondominio: "Soluciones Corporativas IP, S.L. (Dondominio)"
ALOJAMIENTO = "GitHub, Inc. (GitHub Pages)"
# Datos del titular que exige la LSSI (art. 10) y el RGPD. Lo que quede vacío se marca como pendiente en las páginas legales.
TITULAR = {
    "nombre": "",      # nombre y apellidos
    "nif": "",         # para una persona física, el NIF es el DNI
    "domicilio": "",   # dirección postal
    "email": "",       # se añadirá al tener dominio
}   # <- poner en False al pasar al dominio definitivo: permite que Google indexe la web
TEL = "635502133"
TEL_INT = "+34" + TEL
TEL_VISIBLE = "635 502 133"
WA = f"https://wa.me/34{TEL}"
MARCA = "Nodo Estudio"
SALIDA = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # raíz del repositorio
HOY = datetime.date.today().isoformat()
VERSION = datetime.datetime.now().strftime("%Y%m%d%H%M")

def wa(texto="Hola, tengo un negocio de… y quería preguntaros por…"):
    from urllib.parse import quote
    return f"{WA}?text={quote(texto)}"

# ---------- Iconos (azulejos) ----------
IC = {
 "web": '<svg viewBox="0 0 100 100" aria-hidden="true"><rect x="10" y="18" width="80" height="60" rx="5" fill="none" stroke="#1B3A8C" stroke-width="5"/><path d="M10 32h80" stroke="#1B3A8C" stroke-width="5"/><rect x="20" y="42" width="30" height="8" fill="#F07F1B"/><rect x="20" y="56" width="50" height="5" fill="#1B3A8C" opacity=".4"/><rect x="20" y="65" width="38" height="5" fill="#1B3A8C" opacity=".4"/></svg>',
 "qr": '<svg viewBox="0 0 100 100" aria-hidden="true"><g fill="#1B3A8C"><rect x="14" y="14" width="28" height="28"/><rect x="58" y="14" width="28" height="28"/><rect x="14" y="58" width="28" height="28"/></g><g fill="#fff"><rect x="21" y="21" width="14" height="14"/><rect x="65" y="21" width="14" height="14"/><rect x="21" y="65" width="14" height="14"/></g><g fill="#F07F1B"><rect x="58" y="58" width="10" height="10"/><rect x="74" y="66" width="12" height="10"/><rect x="58" y="76" width="10" height="10"/></g></svg>',
 "gestion": '<svg viewBox="0 0 100 100" aria-hidden="true"><rect x="12" y="14" width="76" height="66" rx="5" fill="none" stroke="#1B3A8C" stroke-width="5"/><rect x="24" y="52" width="12" height="18" fill="#1B3A8C"/><rect x="44" y="38" width="12" height="32" fill="#F07F1B"/><rect x="64" y="26" width="12" height="44" fill="#2E7D5B"/></svg>',
 "tienda": '<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M22 34h56l-6 40H28z" fill="none" stroke="#1B3A8C" stroke-width="4" stroke-linejoin="round"/><path d="M38 34v-6a12 12 0 0 1 24 0v6" fill="none" stroke="#F07F1B" stroke-width="4"/></svg>',
 "google": '<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="44" cy="44" r="20" fill="none" stroke="#1B3A8C" stroke-width="5"/><path d="M58 58 80 80" stroke="#F07F1B" stroke-width="7" stroke-linecap="round"/></svg>',
 "rombo": '<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 8 92 50 50 92 8 50z" fill="none" stroke="#1B3A8C" stroke-width="3"/><circle cx="50" cy="50" r="14" fill="#F07F1B"/><path d="M50 8v84M8 50h84" stroke="#1B3A8C" stroke-width="1.5" opacity=".35"/></svg>',
 "rombo2": '<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 8 92 50 50 92 8 50z" fill="none" stroke="#1B3A8C" stroke-width="3"/><circle cx="50" cy="50" r="14" fill="#2E7D5B"/><path d="M50 8v84M8 50h84" stroke="#1B3A8C" stroke-width="1.5" opacity=".35"/></svg>',
 "centro": '<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 10 90 50 50 90 10 50z" fill="none" stroke="#fff" stroke-width="4"/><path d="M50 26 74 50 50 74 26 50z" fill="#F07F1B"/><circle cx="50" cy="50" r="7" fill="#fff"/></svg>',
}
WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.9s.7-2.1 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.4.6-.3.4c-.1.1-.2.3-.1.5.2.3.8 1.2 1.6 1.9 1.1 1 2 1.3 2.3 1.4.3.2.5.1.6 0l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.2.1.7-.1 1.2z"/></svg>'
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="5" fill="#1B3A8C"/><path d="M16 5l11 11-11 11L5 16z" fill="none" stroke="#fff" stroke-width="2.4"/><circle class="logo-ojo" cx="16" cy="16" r="3.6" fill="#F07F1B"/></svg>'

SERVICIOS = [
 ("/diseno-paginas-web/", "Diseño de páginas web", "Webs rápidas, a medida y preparadas para Google.", "web"),
 ("/carta-digital-qr-restaurantes/", "Cartas digitales con QR", "La carta de tu restaurante en el móvil del cliente.", "qr"),
 ("/programa-gestion-negocio/", "Programas de gestión", "Clientes, citas, pedidos y presupuestos en un solo sitio.", "gestion"),
]

NEGOCIO_ID = f"{DOMINIO}/#negocio"
NEGOCIO = {
  "@type": "ProfessionalService",
  "@id": NEGOCIO_ID,
  "name": MARCA,
  "url": f"{DOMINIO}/",
  "image": f"{DOMINIO}/img/og-inicio.png",
  "logo": f"{DOMINIO}/favicon.svg",
  "description": "Diseño de páginas web, cartas digitales con QR para restaurantes y programas de gestión a medida para negocios de toda España.",
  "telephone": TEL_INT,
  "priceRange": "€€",
  "address": {"@type": "PostalAddress", "addressLocality": "Castellón de la Plana", "addressRegion": "Castellón", "addressCountry": "ES"},
  "areaServed": [{"@type": "Country", "name": "España"}, {"@type": "City", "name": "Castellón de la Plana"}],
   "knowsLanguage": ["es", "ca"],
  "contactPoint": {"@type": "ContactPoint", "telephone": TEL_INT, "contactType": "customer service", "areaServed": "ES", "availableLanguage": ["es", "ca"]},
}

def faq_schema(faqs, url):
    return {"@type": "FAQPage", "@id": url + "#preguntas", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def migas_schema(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMINIO + u} for i, (n, u) in enumerate(items)]}

def faq_html(faqs, titulo="Preguntas frecuentes"):
    d = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in faqs)
    return f'''<section id="preguntas" class="faq" aria-labelledby="t-faq"><div class="envoltura">
<div class="intro-seccion"><h2 id="t-faq">{titulo}</h2></div>{d}</div></section>'''

def contacto_html(titulo="Cuéntanos qué necesitas", texto="Escríbenos por WhatsApp con una idea de tu negocio y lo que buscas. Te respondemos con un presupuesto cerrado y sin compromiso.", mensaje="Hola, quiero un presupuesto"):
    return f'''<section id="contacto" class="contacto" aria-labelledby="t-contacto"><div class="envoltura"><div class="tarjeta-contacto">
<div><h2 id="t-contacto">{titulo}</h2><p>{texto}</p><p class="nota">Trabajamos en remoto con negocios de toda España, y en persona en la provincia de Castellón.</p></div>
<div class="vias"><a class="boton boton-principal" href="{wa(mensaje)}" rel="noopener">{WA_SVG} WhatsApp: {TEL_VISIBLE}</a></div>
</div></div></section>'''

def relacionados_html(excluir):
    items = "".join(f'<a class="relacionado" href="{u}">{IC[i]}<div><strong>{t}</strong><span>{d}</span></div></a>'
                    for u, t, d, i in SERVICIOS if u != excluir)
    return f'''<section aria-labelledby="t-rel"><div class="envoltura"><div class="intro-seccion"><h2 id="t-rel">Otros servicios</h2></div>
<div class="relacionados">{items}</div></div></section>'''

def migas_html(items):
    lis = []
    for i, (n, u) in enumerate(items):
        if i == len(items) - 1:
            lis.append(f'<li aria-current="page">{n}</li>')
        else:
            lis.append(f'<li><a href="{u}">{n}</a></li>')
    return f'<nav class="migas" aria-label="Migas de pan"><ol>{"".join(lis)}</ol></nav>'

SCRIPTS_GA = (f'\n<script>window.DCRM_GA="{GA_ID}";window.DCRM_EDITOR={json.dumps(MARCA + (" (" + TITULAR["nombre"] + ")" if TITULAR["nombre"] else ""))}</script>\n<script src="/consentimiento.js?v={VERSION}" defer></script>') if GA_ID else ""
ENLACE_COOKIES = ' <button type="button" class="boton-enlace" data-configurar-cookies>Configurar cookies</button>' if GA_ID else ""

def pagina(ruta, titulo, descripcion, cuerpo, schema_extra=(), og_img="og-inicio.png", og_titulo=None, indexar=True, mensaje_wa="Hola, quiero un presupuesto"):
    url = DOMINIO + ruta
    grafo = [NEGOCIO, {"@type": "WebSite", "@id": f"{DOMINIO}/#web", "url": f"{DOMINIO}/", "name": MARCA, "inLanguage": "es-ES", "publisher": {"@id": NEGOCIO_ID}},
             {"@type": "WebPage", "@id": url, "url": url, "name": titulo, "description": descripcion, "inLanguage": "es-ES",
              "isPartOf": {"@id": f"{DOMINIO}/#web"}, "about": {"@id": NEGOCIO_ID}, "dateModified": HOY}] + list(schema_extra)
    ld = json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False, indent=1)
    ogt = og_titulo or titulo.split(" | ")[0]
    robots = "index, follow, max-image-preview:large" if (indexar and not VISTA_PREVIA) else "noindex, follow"
    nav = "".join(f'<li><a href="{u}">{t.replace("Diseño de páginas web","Páginas web").replace("Cartas digitales con QR","Cartas QR")}</a></li>' for u, t, _, _ in SERVICIOS)
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(titulo)}</title>
<meta name="description" content="{html.escape(descripcion)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#1B3A8C">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="{MARCA}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{html.escape(ogt)}">
<meta property="og:description" content="{html.escape(descripcion)}">
<meta property="og:image" content="{DOMINIO}/img/{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(ogt)}">
<meta name="twitter:description" content="{html.escape(descripcion)}">
<meta name="twitter:image" content="{DOMINIO}/img/{og_img}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/big-shoulders-display-latin-900-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/onest-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.className+=" js"+(matchMedia("(prefers-reduced-motion: reduce)").matches?"":" mov")</script>
<link rel="stylesheet" href="/estilos.css?v={VERSION}">
<script src="/dinamico.js?v={VERSION}" defer></script>
<script src="/interactivo.js?v={VERSION}" defer></script>
<script src="/vendor/lenis.min.js?v=1.3.30" defer></script>
<script src="/vendor/gsap.min.js?v=3.15.1" defer></script>
<script src="/vendor/ScrollTrigger.min.js?v=3.15.1" defer></script>
<script src="/vendor/SplitText.min.js?v=3.15.1" defer></script>
<script src="/gsap-animaciones.js?v={VERSION}" defer></script>{SCRIPTS_GA}
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<a class="saltar" href="#contenido">Saltar al contenido</a>
<header class="cabecera"><div class="envoltura">
<a class="marca" href="/" aria-label="{MARCA}, inicio">{LOGO}{MARCA}</a>
<nav aria-label="Principal"><ul class="menu">{nav}<li><a href="/#trabajos">Trabajos</a></li></ul></nav>
<a class="boton boton-principal boton-cabecera" href="{wa()}" rel="noopener">Escríbenos</a>
<details class="menu-movil"><summary>Menú</summary><ul>{nav}<li><a href="/#trabajos">Trabajos</a></li><li><a href="{wa()}" rel="noopener">Escríbenos por WhatsApp</a></li></ul></details>
</div></header>
<main id="contenido">
{cuerpo}
</main>
<footer class="pie"><div class="envoltura">
<div><p style="font:800 1.3rem/1 var(--display);color:#fff;margin-bottom:.8rem">{MARCA}</p>
<p>Páginas web, cartas digitales con QR y programas de gestión a medida para negocios de toda España. Desarrollador web con base en Castellón de la Plana.</p></div>
<nav aria-label="Servicios"><h2>Servicios</h2><ul>{"".join(f'<li><a href="{u}">{t}</a></li>' for u, t, _, _ in SERVICIOS)}</ul></nav>
<nav aria-label="Contacto"><h2>Contacto</h2><ul><li><a href="{wa()}" rel="noopener">WhatsApp</a></li><li>{TEL_VISIBLE}</li></ul></nav>
<p class="legal"><span>© {datetime.date.today().year} {MARCA}</span> <a href="/aviso-legal/">Aviso legal</a> <a href="/privacidad/">Privacidad</a> <a href="/cookies/">Cookies</a>{ENLACE_COOKIES}</p>
</div></footer>
<a class="flotante" href="{wa(mensaje_wa)}" rel="noopener" aria-label="Escribir por WhatsApp" style="color:#fff">{WA_SVG}</a>
</body>
</html>
'''

def escribir(ruta, contenido):
    destino = os.path.join(SALIDA, ruta.strip("/"), "index.html") if ruta.endswith("/") else os.path.join(SALIDA, ruta.lstrip("/"))
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    with open(destino, "w", encoding="utf-8") as f:
        f.write(contenido)

ETIQUETAS = {
 "web": "Demostración animada de una página web que se construye, se adapta al móvil y aparece en Google",
 "qr": "Demostración animada de una carta digital que se abre al escanear el código QR de la mesa",
 "gestion": "Demostración animada de un programa de gestión con citas, clientes y ventas",
}

def portada_servicio(migas, h1, entradilla, icono, mensaje, garantias):
    g = "".join(f"<li>{x}</li>" for x in garantias)
    return f'''<section class="portada portada-servicio" aria-labelledby="titulo"><div class="envoltura">
<div>{migas_html(migas)}<h1 id="titulo">{h1}</h1><p class="entradilla">{entradilla}</p>
<div class="acciones"><a class="boton boton-principal" href="{wa(mensaje)}" rel="noopener">{WA_SVG} Escríbenos por WhatsApp</a></div>
<ul class="garantias">{g}</ul></div>
{escenario([icono], ETIQUETAS[icono])}
</div></section>'''

def servicio_schema(nombre, tipo, desc, url):
    return {"@type": "Service", "@id": url + "#servicio", "name": nombre, "serviceType": tipo, "description": desc,
            "provider": {"@id": NEGOCIO_ID}, "areaServed": {"@type": "Country", "name": "España"}, "url": url}

# =====================================================================
# INICIO
# =====================================================================
FAQ_INICIO = [
 ("¿Cuánto me va a costar?", "Depende de lo que necesites. Antes de empezar te pasamos un precio cerrado por escrito y no se mueve."),
 ("¿Tendré que pagar algo cada mes?", "Solo el dominio y el alojamiento, que te decimos al céntimo antes de empezar. El mantenimiento es opcional."),
 ("¿Qué tengo que aportar yo?", "Tu logo si lo tienes, unas fotos y diez minutos para contarnos qué haces. Los textos los escribimos contigo."),
 ("¿Y si no me gusta?", "La ves terminada antes de publicarla y la ajustamos hasta que te convenza."),
 ("¿La web es mía?", "Sí. El dominio va a tu nombre, no hay permanencia y si un día te vas te lo llevas todo."),
]

def mural():
    celdas = [("rombo", None, False), ("web", "Página web", False), ("rombo2", None, False),
              ("qr", "Carta QR", False), ("centro", None, True), ("gestion", "Gestión", False),
              ("tienda", "Tienda online", False), ("google", "Google", False), ("rombo", None, False)]
    out = []
    for ic, et, lleno in celdas:
        svg = IC[ic].replace('viewBox="0 0 100 100"', 'viewBox="0 0 100 100"')
        span = f"<span>{et}</span>" if et else ""
        out.append(f'<div class="azulejo{" lleno" if lleno else ""}">{svg}{span}</div>')
    return "".join(out)

servicios_inicio = "".join(f'''<article class="servicio"><div class="icono">{IC[i]}</div><div>
<h3><a href="{u}" style="color:inherit;text-decoration:none">{t}</a></h3><p>{txt}</p><ul>{"".join(f"<li>{x}</li>" for x in lst)}</ul>
<a class="enlace" href="{u}">Más sobre {t[0].lower() + t[1:]}</a></div></article>''' for u, t, i, txt, lst in [
 ("/diseno-paginas-web/", "Diseño de páginas web", "web", "Una web propia, rápida y clara que funciona perfecta en el móvil y está preparada desde el primer día para aparecer en Google cuando alguien busca lo que ofreces.",
  ["Diseño a medida, sin plantillas repetidas", "Adaptada a móvil y muy rápida", "SEO técnico incluido", "Botones directos a WhatsApp y llamada"]),
 ("/carta-digital-qr-restaurantes/", "Cartas digitales con QR", "qr", "Tus clientes escanean el código de la mesa y ven la carta en su móvil, con fotos, precios y alérgenos. Cambias un precio y se actualiza al momento, sin reimprimir nada.",
  ["Carta en varios idiomas", "Alérgenos en cada plato", "Menú del día editable", "QR listos para imprimir"]),
 ("/programa-gestion-negocio/", "Programas de gestión", "gestion", "Un programa hecho a la medida de cómo trabajas, en vez de adaptarte tú a uno genérico. Todo en un solo sitio, desde el ordenador, la tablet o el móvil.",
  ["Clientes e historial", "Agenda de citas y reservas", "Pedidos, stock y proveedores", "Presupuestos"]),
])

ROMBO_GRANDE = '<svg viewBox="0 0 200 200" aria-hidden="true"><path d="M100 6 194 100 100 194 6 100z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M100 40 160 100 100 160 40 100z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M100 6v188M6 100h188" stroke="currentColor" stroke-width="1" opacity=".5"/><circle cx="100" cy="100" r="7" fill="#FF7A1A"/></svg>'
ROMBO_MINI = '<svg class="rombo-mini" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2 22 12 12 22 2 12z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="3" fill="currentColor"/></svg>'

DEMOS = [
 ("web", "Página web", "Rápida, clara en el móvil y pensada para que te encuentren.", "/diseno-paginas-web/"),
 ("qr", "Carta QR", "Escanean la mesa y tienen tu carta. Cambias un precio y ya está.", "/carta-digital-qr-restaurantes/"),
 ("gestion", "Programa de gestión", "Clientes, citas y presupuestos juntos, hecho a tu manera.", "/programa-gestion-negocio/"),
]
demos_html = "".join(f"""<article class="demo">
{escenario([k], ETIQUETAS[k])}
<div class="demo-pie"><h3>{t}</h3><p>{d}</p><a class="demo-enlace" href="{u}">{ROMBO_MINI}<span>Cómo lo hacemos</span></a></div>
</article>""" for k, t, d, u in DEMOS)

indice_html = "".join(f"""<li><a class="fila-servicio" href="{u}" data-icono="{i}">
<span class="fs-nombre">{t}</span><span class="fs-desc">{d}</span>{ROMBO_MINI}</a></li>""" for u, t, d, i in [
 ("/diseno-paginas-web/", "Páginas web", "A medida, sin plantillas. Tuya de verdad.", "web"),
 ("/carta-digital-qr-restaurantes/", "Cartas QR", "Para bares y restaurantes, con alérgenos e idiomas.", "qr"),
 ("/programa-gestion-negocio/", "Programas de gestión", "Lo que hoy llevas en libretas y Excel, en un sitio.", "gestion"),
])
ICONOS_OCULTOS = "".join(f'<template id="icono-{k}">{IC[k]}</template>' for k in ("web", "qr", "gestion"))

TRABAJOS = [
 ("entrenadores-panel", "entrenadores-movil-alumno-hoy", "Entrenadores personales", "App de entrenamiento con marca propia", "El entrenador gestiona alumnos, rutinas y dietas, y cada alumno tiene su app en el móvil."),
 ("hosteleria-panel", "hosteleria-movil", "Restaurante", "Control de gastos y proveedores", "Facturas de proveedores, gastos fijos e ingresos, con lo que queda por pagar siempre a la vista."),
 ("suscripciones-panel", "", "Servicio por suscripción", "Control de suscripciones", "Clientes, fechas de renovación y avisos antes de que caduque nada, con las cuentas del año."),
]
SELLO = '<svg class="sello-aro" viewBox="0 0 200 200" aria-hidden="true"><defs><path id="circ-sello" d="M100 100m-74 0a74 74 0 1 1 148 0a74 74 0 1 1-148 0"/></defs><text><textPath href="#circ-sello">CAPTURA REAL ✦ PROGRAMA EN USO ✦ CAPTURA REAL ✦ PROGRAMA EN USO ✦ </textPath></text></svg>'
trabajos_html = "".join(f"""<article class="trabajo">
 <div class="tr-visual">
  <figure class="tr-pantalla"><img src="/img/trabajos/{img}.webp" width="1440" height="900" loading="lazy" decoding="async" alt="Captura real del programa {t.lower()}, con datos de ejemplo"></figure>
  {f'<figure class="tr-movil"><img src="/img/trabajos/{mov}.webp" width="520" height="1125" loading="lazy" decoding="async" alt="Versión móvil del programa {t.lower()}"></figure>' if mov else ''}
  <div class="sello" aria-hidden="true">{SELLO}<span>{ROMBO_MINI}</span></div>
 </div>
 <div class="tr-texto"><p class="tr-sector">{sec}</p><h3>{t}</h3><p>{d}</p></div>
</article>""" for img, mov, sec, t, d in TRABAJOS)

cuerpo_inicio = f"""
<section class="hp" aria-labelledby="titulo">
 <div class="hp-azulejo" aria-hidden="true">{ROMBO_GRANDE}</div>
 <div class="envoltura hp-rejilla">
  <h1 id="titulo" class="hp-titulo"><span class="hp-l" data-prof="1">Páginas web,</span> <span class="hp-l hp-sangria" data-prof="-1.4">cartas QR</span> <span class="hp-l" data-prof=".8">y programas</span> <span class="hp-l hp-sangria2" data-prof="-.6">de gestión</span></h1>
  <div class="hp-lado">
   <p class="hp-gancho">Nos has encontrado. Así te encontrarán a ti.</p>
   <p>Esta web podría ser la tuya: rápida, clara y hecha para que tus clientes te escriban. Webs, cartas QR y programas para negocios de toda España.</p>
   <a class="boton boton-principal boton-grande" href="{wa()}" rel="noopener">{WA_SVG} Escríbenos por WhatsApp</a>
   <p class="hp-nota">Presupuesto cerrado. Sin permanencia. El dominio, a tu nombre.</p>
  </div>
 </div>
 <div class="hp-scroll" aria-hidden="true"><span></span></div>
</section>

<section class="sectores-cinta" aria-label="Negocios con los que trabajo">
<ul class="sectores"><li>Restaurantes</li><li>Bares y cafeterías</li><li>Peluquerías y estética</li><li>Talleres</li><li>Tapicerías</li><li>Clínicas y fisioterapia</li><li>Tiendas</li><li>Academias</li><li>Gimnasios</li><li>Inmobiliarias</li><li>Reformas</li><li>Autónomos</li></ul>
</section>

<section class="demos" id="servicios" aria-labelledby="t-demos">
 <div class="demos-pin">
  <div class="envoltura demos-cabecera"><h2 id="t-demos">Míralo funcionando</h2><p class="demos-pista-txt" aria-hidden="true">Sigue bajando</p></div>
  <div class="demos-pista">{demos_html}</div>
 </div>
</section>

<section class="indice" aria-labelledby="t-indice"><div class="envoltura">
 <h2 id="t-indice">Lo que hacemos</h2>
 <ul class="indice-lista">{indice_html}</ul>
 {ICONOS_OCULTOS}
</div></section>

<section class="trabajos" id="trabajos" aria-labelledby="t-trabajos">
 <div class="envoltura">
  <div class="trabajos-cabecera"><h2 id="t-trabajos">Hecho para nuestros clientes</h2>
  <p class="trabajos-nota">Capturas reales de programas en uso. Los datos que se ven son de ejemplo, para proteger a cada cliente.</p></div>
  {trabajos_html}
 </div>
</section>

{seccion_construye()}

{faq_html(FAQ_INICIO)}

<section id="contacto" class="cierre" aria-labelledby="t-cierre">
 <div class="envoltura">
  <h2 id="t-cierre" class="cierre-titulo">¿Hablamos?</h2>
  <div class="cierre-fila">
   <p>Cuéntanos tu negocio en un mensaje. Te respondemos con una idea clara y un precio cerrado.</p>
   <a class="cierre-boton" href="{wa()}" rel="noopener" aria-label="Escríbenos por WhatsApp al {TEL_VISIBLE}">
    <svg class="cierre-aro" viewBox="0 0 200 200" aria-hidden="true"><defs><path id="circulo" d="M100 100m-78 0a78 78 0 1 1 156 0a78 78 0 1 1-156 0"/></defs><text><textPath href="#circulo">ESCRÍBENOS POR WHATSAPP ✦ ESCRÍBENOS POR WHATSAPP ✦ </textPath></text></svg>
    <span class="cierre-icono">{WA_SVG}</span>
   </a>
  </div>
  <p class="cierre-tel">WhatsApp {TEL_VISIBLE}</p>
 </div>
</section>
"""
escribir("/", pagina("/", "Diseño web, carta QR y programas de gestión | Nodo Estudio",
    "Páginas web, cartas QR para restaurantes y programas de gestión a medida. Desde Castellón para toda España. Presupuesto cerrado y sin permanencia.",
    cuerpo_inicio, [faq_schema(FAQ_INICIO, DOMINIO + "/")], og_img="og-inicio.png",
    og_titulo="Páginas web, cartas QR y programas de gestión"))

# =====================================================================
# DISEÑO DE PÁGINAS WEB
# =====================================================================
R = "/diseno-paginas-web/"
FAQ_WEB = [
 ("¿Cuánto cuesta una página web profesional?", "Depende del número de secciones, de si necesitas tienda, reservas o varios idiomas. Te enviamos un presupuesto cerrado con todo lo que incluye antes de empezar."),
 ("¿Cuánto tiempo tarda en estar lista?", "Una web de presentación suele estar publicada en una o dos semanas desde que tengo los textos y las fotos. Si no tienes textos, te ayudo a redactarlos."),
 ("¿Usas WordPress o plantillas?", "Programamos cada web a medida. Así carga más rápido, es más segura y no depende de plugins que haya que actualizar constantemente."),
 ("¿La web aparecerá en Google?", "Sale preparada con todo lo técnico que Google valora: velocidad, estructura, datos estructurados y adaptación a móvil. El posicionamiento depende también de la competencia y del contenido, y te explicamos qué hacer para mejorarlo con el tiempo."),
 ("¿Puedo hacer cambios después?", "Sí. Puedes pedirnos cambios cuando los necesites o contratar un mantenimiento mensual si prefieres olvidarte."),
 ("¿Trabajas con negocios de otras provincias?", "Sí, trabajamos en remoto con toda España. Todo se gestiona por WhatsApp."),
]
cuerpo_web = portada_servicio([("Inicio", "/"), ("Diseño de páginas web", R)],
  "Diseño de páginas web profesionales para negocios",
  "Webs a medida, rápidas y adaptadas al móvil, preparadas para que te encuentren en Google. Para negocios, autónomos y profesionales de toda España.",
  "web", "Hola, quiero presupuesto para una página web", ["Presupuesto cerrado", "Diseño a medida", "Dominio a tu nombre"]) + f'''
<section aria-labelledby="t-incluye"><div class="envoltura dos-columnas">
<div class="texto"><h2 id="t-incluye">Una web que trabaja para tu negocio</h2>
<p>Tu página web es lo primero que ve un cliente cuando te busca. Si tarda en cargar, no se ve bien en el móvil o no explica claramente lo que haces, ese cliente se va a la competencia en segundos.</p>
<p>Diseñamos cada web desde cero pensando en tu negocio y en quien te busca: qué necesita saber, qué le da confianza y cómo puede contactarte con un solo toque. El resultado es una web clara, rápida y fácil de mantener.</p>
<p>No usamos plantillas genéricas ni constructores pesados. Programamos cada página a medida, lo que se traduce en tiempos de carga muy bajos, mejor posición en Google y menos problemas de seguridad.</p></div>
<div><h2>Qué incluye</h2><ul class="lista-marcas">
<li>Diseño a medida con tu logo, colores y fotos</li>
<li>Adaptación completa a móvil y tablet</li>
<li>Optimización de velocidad de carga</li>
<li>SEO técnico: títulos, descripciones, datos estructurados y sitemap</li>
<li>Botones de WhatsApp, llamada y cómo llegar</li>
<li>Configuración de dominio y hosting</li>
<li>Alta en Google Search Console</li>
<li>Textos legales básicos de la web</li>
<li>Formación para que sepas cómo funciona</li>
</ul></div></div></section>

<section class="extras" aria-labelledby="t-tipos"><div class="envoltura">
<div class="intro-seccion"><h2 id="t-tipos">Tipos de web que hacemos</h2></div>
<div class="lista-extras">
<div class="extra"><h3>Web de presentación</h3><p>Para mostrar tus servicios, horarios, ubicación y que te contacten. Ideal para comercios, oficios y profesionales.</p></div>
<div class="extra"><h3>Web para restaurantes</h3><p>Con carta digital, fotos del local, horarios y botón para reservar por teléfono o WhatsApp.</p></div>
<div class="extra"><h3>Tienda online</h3><p>Catálogo de productos, carrito y pago con tarjeta o Bizum, con gestión de pedidos sencilla.</p></div>
<div class="extra"><h3>Landing page</h3><p>Una página enfocada en un solo servicio o campaña, pensada para convertir visitas en clientes.</p></div>
<div class="extra"><h3>Web multidioma</h3><p>Tu web en español, valenciano, inglés u otros idiomas, bien configurada para Google.</p></div>
<div class="extra"><h3>Rediseño de web</h3><p>Renuevo tu web antigua manteniendo las direcciones que ya posicionan para no perder visitas.</p></div>
</div></div></section>

<section aria-labelledby="t-comp"><div class="envoltura">
<div class="intro-seccion"><h2 id="t-comp">Web a medida o constructor de webs</h2><p>Los constructores tipo "hazlo tú mismo" parecen más baratos, pero tienen costes que no se ven al principio.</p></div>
<div class="tabla-envoltura"><table>
<thead><tr><th scope="col"></th><th scope="col">Web a medida</th><th scope="col">Constructor de webs</th></tr></thead>
<tbody>
<tr><th scope="row">Velocidad de carga</th><td class="si">Muy rápida</td><td>Suele ser lenta</td></tr>
<tr><th scope="row">Posicionamiento en Google</th><td class="si">Preparada desde el inicio</td><td>Limitado por la plataforma</td></tr>
<tr><th scope="row">Diseño</th><td class="si">Único para tu negocio</td><td>Plantillas que usan miles de webs</td></tr>
<tr><th scope="row">Propiedad</th><td class="si">La web es tuya y te la llevas</td><td>Depende de la plataforma y su cuota</td></tr>
<tr><th scope="row">Tu tiempo</th><td class="si">Nos encargamos nosotros</td><td>Lo haces tú</td></tr>
</tbody></table></div>
</div></section>

<section class="extras" aria-labelledby="t-pasos"><div class="envoltura">
<div class="intro-seccion"><h2 id="t-pasos">Cómo hacemos tu web</h2></div>
<ol class="pasos">
<li><h3>Nos cuentas tu negocio</h3><p>Qué ofreces, a quién y qué quieres que haga la web.</p></li>
<li><h3>Presupuesto y estructura</h3><p>Te proponemos las secciones y te damos precio y plazo cerrados.</p></li>
<li><h3>Diseño y revisiones</h3><p>Ves la web en construcción y pides los cambios que quieras.</p></li>
<li><h3>Publicación</h3><p>La subimos a tu dominio, la damos de alta en Google y te explicamos cómo va.</p></li>
</ol></div></section>

{faq_html(FAQ_WEB, "Preguntas sobre páginas web")}
{contacto_html("Pide presupuesto para tu web", "Cuéntanos a qué se dedica tu negocio y qué te gustaría tener en la web. Te respondemos con un presupuesto cerrado y sin compromiso.", "Hola, quiero presupuesto para una página web")}
{relacionados_html(R)}
'''
escribir(R, pagina(R, "Diseño web para negocios y autónomos | Nodo Estudio",
  "Páginas web a medida, rápidas en el móvil y preparadas para Google. Para negocios y autónomos de toda España. Presupuesto cerrado.",
  cuerpo_web, [servicio_schema("Diseño de páginas web", "Diseño y desarrollo web", "Diseño de páginas web a medida, rápidas, adaptadas a móvil y preparadas para Google.", DOMINIO + R),
               migas_schema([("Inicio", "/"), ("Diseño de páginas web", R)]), faq_schema(FAQ_WEB, DOMINIO + R)],
  og_img="og-web.png", mensaje_wa="Hola, quiero presupuesto para una página web"))

# =====================================================================
# CARTA DIGITAL QR
# =====================================================================
R = "/carta-digital-qr-restaurantes/"
FAQ_QR = [
 ("¿Qué es una carta digital con QR?", "Es la carta de tu restaurante en formato web. El cliente escanea con la cámara del móvil un código QR que tienes en la mesa y la carta se abre al momento, sin descargar ninguna aplicación."),
 ("¿Puedo cambiar platos y precios yo mismo?", "Sí. Desde un panel sencillo cambias platos, precios, fotos o el menú del día, y los cambios se ven al instante. El QR de las mesas no cambia, y la versión para imprimir se actualiza sola."),
 ("¿Es obligatorio mostrar los alérgenos?", "Los establecimientos de hostelería tienen que informar de los alérgenos de sus platos. En la carta digital cada plato muestra sus alérgenos con iconos claros, lo que facilita cumplir con esa información."),
 ("¿Puedo tener la carta en varios idiomas?", "Sí. El cliente elige el idioma y ve la carta traducida. Es muy útil en zonas turísticas."),
 ("¿La carta QR sustituye a la carta en papel?", "Mejor que no: la normativa de consumo pide que la carta esté a la vista. Por eso la carta QR viene con una versión lista para imprimir que se actualiza con cada cambio."),
 ("¿Necesito una página web para tener la carta QR?", "No. La carta puede funcionar por sí sola, aunque si quieres también la integro en tu página web para que aparezca en Google."),
 ("¿Sirve para bares, cafeterías y hoteles?", "Sí. Sirve para cualquier negocio de hostelería: restaurantes, bares, cafeterías, heladerías, chiringuitos, hoteles o food trucks, en cualquier parte de España."),
]
cuerpo_qr = portada_servicio([("Inicio", "/"), ("Carta digital con QR", R)],
  "Carta digital con QR para restaurantes y bares",
  "Tus clientes escanean el código de la mesa y ven tu carta en el móvil, con fotos, precios y alérgenos. La cambias desde el móvil y sale también lista para imprimir.",
  "qr", "Hola, quiero información sobre la carta digital con QR", ["Sin aplicaciones", "Varios idiomas", "Cambios al momento"]) + f'''
<section aria-labelledby="t-porque"><div class="envoltura dos-columnas">
<div class="texto"><h2 id="t-porque">Tu carta, siempre al día</h2>
<p>Cambiar un precio en una carta impresa significa volver a imprimir todas. Con una carta digital con QR, cambias el precio desde el móvil y en ese mismo segundo lo ven todos tus clientes.</p>
<p>La carta se abre en el navegador del móvil, sin descargar nada. Se ve bien en cualquier teléfono, carga rápido incluso con mala cobertura y tiene el aspecto de tu restaurante: tu logo, tus colores y tus fotos.</p>
<p>Además, cada plato puede mostrar sus alérgenos, una descripción y una foto, lo que ayuda al cliente a decidir y reduce las preguntas al personal de sala.</p></div>
<div><h2>Qué incluye</h2><ul class="lista-marcas">
<li>Carta con tu logo, colores y fotos</li>
<li>Categorías: entrantes, principales, postres, bebidas…</li>
<li>Alérgenos con iconos en cada plato</li>
<li>Varios idiomas a elegir por el cliente</li>
<li>Menú del día y sugerencias del chef</li>
<li>Panel sencillo para editar platos y precios</li>
<li>Marcar platos como agotados</li>
<li>Códigos QR listos para imprimir en mesas</li>
<li>Versión de la carta lista para imprimir</li>
<li>Botón de llamada y cómo llegar</li>
</ul></div></div></section>

<section class="extras" aria-labelledby="t-comp"><div class="envoltura">
<div class="intro-seccion"><h2 id="t-comp">Carta digital frente a carta en PDF o impresa</h2></div>
<div class="tabla-envoltura"><table>
<thead><tr><th scope="col"></th><th scope="col">Carta digital QR</th><th scope="col">Carta en PDF</th><th scope="col">Carta impresa</th></tr></thead>
<tbody>
<tr><th scope="row">Cambiar un precio</th><td class="si">Al momento, desde el móvil</td><td>Rehacer y subir el PDF</td><td>Reimprimir todas</td></tr>
<tr><th scope="row">Lectura en el móvil</th><td class="si">Adaptada a la pantalla</td><td>Hay que hacer zoom</td><td>No aplica</td></tr>
<tr><th scope="row">Idiomas</th><td class="si">El cliente elige</td><td>Un PDF por idioma</td><td>Una carta por idioma</td></tr>
<tr><th scope="row">Alérgenos</th><td class="si">Iconos en cada plato</td><td>Según el diseño</td><td>Según el diseño</td></tr>
<tr><th scope="row">Platos agotados</th><td class="si">Se ocultan con un toque</td><td>No</td><td>No</td></tr>
</tbody></table></div>
</div></section>

<section aria-labelledby="t-para"><div class="envoltura">
<div class="intro-seccion"><h2 id="t-para">Para qué negocios es</h2><p>Para cualquier negocio de hostelería de España que quiera una carta clara, moderna y fácil de mantener.</p></div>
<ul class="sectores"><li>Restaurantes</li><li>Bares de tapas</li><li>Cafeterías</li><li>Pizzerías</li><li>Heladerías</li><li>Chiringuitos</li><li>Hoteles</li><li>Cervecerías</li><li>Food trucks</li><li>Pastelerías</li></ul>
</div></section>

<section class="extras" aria-labelledby="t-pasos"><div class="envoltura">
<div class="intro-seccion"><h2 id="t-pasos">Cómo la ponemos en marcha</h2></div>
<ol class="pasos">
<li><h3>Nos envías la carta</h3><p>Una foto de tu carta actual, un PDF o una lista de platos y precios.</p></li>
<li><h3>La diseñamos</h3><p>Con tu imagen, los alérgenos de cada plato y los idiomas que necesites.</p></li>
<li><h3>La revisas</h3><p>Pruebas la carta en tu móvil y ajustamos lo que haga falta.</p></li>
<li><h3>Imprimes los QR</h3><p>Te entregamos los códigos listos para mesas, barra o escaparate.</p></li>
</ol></div></section>

{faq_html(FAQ_QR, "Preguntas sobre la carta digital")}
{contacto_html("Pide tu carta digital", "Envíanos por WhatsApp una foto de tu carta actual y te preparamos un presupuesto cerrado para pasarla a digital.", "Hola, quiero información sobre la carta digital con QR")}
{relacionados_html(R)}
'''
escribir(R, pagina(R, "Carta digital con QR para restaurantes y bares | Nodo Estudio",
  "Carta QR para bares y restaurantes con los 14 alérgenos, varios idiomas y versión para imprimir. Cambias precios desde el móvil. Toda España.",
  cuerpo_qr, [servicio_schema("Carta digital con QR para restaurantes", "Carta digital para hostelería", "Carta online con código QR, alérgenos, varios idiomas y edición al momento.", DOMINIO + R),
              migas_schema([("Inicio", "/"), ("Carta digital con QR", R)]), faq_schema(FAQ_QR, DOMINIO + R)],
  og_img="og-qr.png", mensaje_wa="Hola, quiero información sobre la carta digital con QR"))

# =====================================================================
# PROGRAMA DE GESTIÓN
# =====================================================================
R = "/programa-gestion-negocio/"
FAQ_GES = [
 ("¿Y las facturas y Verifactu?", "El programa prepara presupuestos y órdenes de trabajo y conecta con un programa de facturación ya certificado para Verifactu, así cumples la normativa sin cambiar tu forma de trabajar."),
 ("¿Qué es un programa de gestión a medida?", "Es una aplicación hecha para tu forma de trabajar: clientes, citas, pedidos, stock o presupuestos en un solo sitio. En lugar de adaptarte tú a un programa genérico, el programa se adapta a ti. Algunos lo llaman CRM."),
 ("¿Necesito instalar algo?", "No. Funciona desde el navegador del ordenador, la tablet o el móvil, así que puedes consultarlo estés donde estés."),
 ("¿Qué pasa con mis hojas de Excel actuales?", "Podemos importar los datos que ya tienes en Excel o en otros programas para que no empieces de cero."),
 ("¿Pueden usarlo varias personas?", "Sí. Cada persona tiene su usuario y puedes decidir qué puede ver o modificar cada una."),
 ("¿Cuánto cuesta un programa a medida?", "Depende de las funciones que necesites. Lo normal es empezar con lo imprescindible y ampliarlo por fases, con un presupuesto cerrado para cada una."),
 ("¿Es mejor que un programa de suscripción?", "Depende del negocio. Un programa a medida tiene sentido cuando los programas genéricos te obligan a trabajar de una forma que no encaja, te cobran por funciones que no usas o te falta algo concreto. Te lo diremos con sinceridad cuando hablemos."),
]
cuerpo_ges = portada_servicio([("Inicio", "/"), ("Programa de gestión", R)],
  "Programa para gestionar tu negocio, hecho a tu medida",
  "Clientes, citas, pedidos, stock y presupuestos en un solo sitio. Un programa que se adapta a cómo trabajas, desde el ordenador o el móvil.",
  "gestion", "Hola, quiero información sobre un programa de gestión", ["Sin instalar nada", "Datos importados", "Por fases"]) + f'''
<section aria-labelledby="t-problema"><div class="envoltura dos-columnas">
<div class="texto"><h2 id="t-problema">Deja de perseguir papeles y hojas de Excel</h2>
<p>Muchos negocios llevan los clientes en una libreta, las citas en el móvil, los pedidos en un Excel y las facturas en otro programa. Cuando algo se pierde, se pierde tiempo y a veces dinero.</p>
<p>Un programa de gestión a medida reúne todo eso en un solo lugar, con las pantallas y los botones que tu negocio necesita, y nada más. Sin menús eternos ni funciones que nunca vas a usar.</p>
<p>Lo desarrollamos contigo, empezando por lo más urgente, para que lo estés usando pronto y lo vayamos mejorando con lo que aprendas en el día a día.</p></div>
<div><h2>Qué puede hacer</h2><ul class="lista-marcas">
<li>Fichas de clientes con historial completo</li>
<li>Agenda de citas y reservas</li>
<li>Pedidos y seguimiento de trabajos</li>
<li>Control de stock y proveedores</li>
<li>Presupuestos, albaranes y órdenes de trabajo</li>
<li>Facturas con un programa certificado para Verifactu</li>
<li>Recordatorios y avisos por WhatsApp</li>
<li>Usuarios con distintos permisos</li>
<li>Informes de ventas y actividad</li>
<li>Importación de tus datos actuales</li>
</ul></div></div></section>

<section class="extras" aria-labelledby="t-ejemplos"><div class="envoltura">
<div class="intro-seccion"><h2 id="t-ejemplos">Ejemplos según el tipo de negocio</h2></div>
<div class="lista-extras">
<div class="extra"><h3>Talleres y tapicerías</h3><p>Órdenes de trabajo, estado de cada encargo, presupuestos y aviso al cliente cuando está listo.</p></div>
<div class="extra"><h3>Peluquerías y estética</h3><p>Agenda de citas por profesional, fichas de clientes y servicios realizados.</p></div>
<div class="extra"><h3>Clínicas y fisioterapia</h3><p>Citas, bonos de sesiones y seguimiento de cada paciente.</p></div>
<div class="extra"><h3>Tiendas y distribuidores</h3><p>Stock, pedidos a proveedores, ventas y clientes habituales.</p></div>
<div class="extra"><h3>Academias</h3><p>Alumnos, grupos, horarios, asistencia y cobro de mensualidades.</p></div>
<div class="extra"><h3>Restaurantes</h3><p>Reservas, proveedores, escandallos y control de costes de la carta.</p></div>
</div></div></section>

<section aria-labelledby="t-comp"><div class="envoltura">
<div class="intro-seccion"><h2 id="t-comp">A medida o programa genérico</h2></div>
<div class="tabla-envoltura"><table>
<thead><tr><th scope="col"></th><th scope="col">Programa a medida</th><th scope="col">Programa genérico</th></tr></thead>
<tbody>
<tr><th scope="row">Funciones</th><td class="si">Solo las que necesitas</td><td>Muchas que no usarás</td></tr>
<tr><th scope="row">Forma de trabajar</th><td class="si">Se adapta a tu negocio</td><td>Te adaptas tú al programa</td></tr>
<tr><th scope="row">Cambios y mejoras</th><td class="si">Los pides y se hacen</td><td>Dependes del fabricante</td></tr>
<tr><th scope="row">Facilidad de uso</th><td class="si">Pantallas pensadas para tu equipo</td><td>Curva de aprendizaje mayor</td></tr>
</tbody></table></div>
</div></section>

<section class="extras" aria-labelledby="t-pasos"><div class="envoltura">
<div class="intro-seccion"><h2 id="t-pasos">Cómo lo desarrollamos</h2></div>
<ol class="pasos">
<li><h3>Analizamos tu día a día</h3><p>Nos explicas cómo trabajas ahora y qué te hace perder más tiempo.</p></li>
<li><h3>Primera fase</h3><p>Definimos lo imprescindible, con precio y plazo cerrados.</p></li>
<li><h3>Pruebas reales</h3><p>Lo usas con datos de verdad y ajustamos lo que haga falta.</p></li>
<li><h3>Ampliaciones</h3><p>Añadimos nuevas funciones cuando las necesites.</p></li>
</ol></div></section>

{faq_html(FAQ_GES, "Preguntas sobre programas de gestión")}
{contacto_html("Cuéntanos cómo trabajas", "Explícanos por WhatsApp a qué se dedica tu negocio y qué te gustaría controlar mejor. Te decimos con sinceridad si un programa a medida tiene sentido para ti.", "Hola, quiero información sobre un programa de gestión")}
{relacionados_html(R)}
'''
escribir(R, pagina(R, "Programa de gestión a medida para pymes | Nodo Estudio",
  "Programa de gestión a medida: clientes, citas, pedidos y stock en un solo sitio, desde el móvil. Sin cuotas por usuario. Para pymes de toda España.",
  cuerpo_ges, [servicio_schema("Programa de gestión a medida", "Desarrollo de software de gestión", "Programa para gestionar clientes, citas, pedidos, stock y presupuestos, hecho a medida.", DOMINIO + R),
               migas_schema([("Inicio", "/"), ("Programa de gestión", R)]), faq_schema(FAQ_GES, DOMINIO + R)],
  og_img="og-gestion.png", mensaje_wa="Hola, quiero información sobre un programa de gestión"))

# =====================================================================
# LEGALES
# =====================================================================
def legal(ruta, h1, contenido, desc):
    c = f'<section class="legal-pagina"><div class="envoltura texto">{migas_html([("Inicio", "/"), (h1, ruta)])}<h1>{h1}</h1>{contenido}<p><em>Última actualización: {HOY}</em></p></div></section>'
    escribir(ruta, pagina(ruta, f"{h1} | {MARCA}", desc, c, indexar=False))

legal("/aviso-legal/", "Aviso legal", legales.aviso_legal(TITULAR, TEL_VISIBLE, DOMINIO),
 "Aviso legal del sitio web: datos del titular, condiciones de uso y propiedad intelectual.")
legal("/privacidad/", "Política de privacidad", legales.privacidad(TITULAR, TEL_VISIBLE, GA_ID, ALOJAMIENTO),
 "Política de privacidad: qué datos se tratan, para qué, durante cuánto tiempo y cómo ejercer tus derechos.")
legal("/cookies/", "Política de cookies", legales.cookies(GA_ID, DOMINIO),
 "Política de cookies: qué cookies usa la web y cómo aceptarlas, rechazarlas o retirar el consentimiento.")

# 404
c404 = f'''<section class="legal-pagina"><div class="envoltura texto"><h1>Esta página no existe</h1>
<p>Puede que la dirección haya cambiado o que esté mal escrita. Desde aquí puedes ir a lo que buscabas:</p>
<ul class="lista-marcas">{"".join(f'<li><a href="{u}">{t}</a></li>' for u, t, _, _ in SERVICIOS)}<li><a href="/">Página de inicio</a></li></ul></div></section>'''
escribir("/404.html", pagina("/404.html", f"Página no encontrada | {MARCA}", "La página que buscas no existe.", c404, indexar=False))

# =====================================================================
# SITEMAP, ROBOTS, HTACCESS
# =====================================================================
urls = [("/", "1.0"), ("/diseno-paginas-web/", "0.9"), ("/carta-digital-qr-restaurantes/", "0.9"), ("/programa-gestion-negocio/", "0.9")]
with open(f"{SALIDA}/sitemap.xml", "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u, p in urls:
        f.write(f"  <url><loc>{DOMINIO}{u}</loc><lastmod>{HOY}</lastmod><priority>{p}</priority></url>\n")
    f.write("</urlset>\n")
with open(f"{SALIDA}/robots.txt", "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {DOMINIO}/sitemap.xml\n")
host = DOMINIO.split("//")[1]
with open(f"{SALIDA}/.htaccess", "w") as f:
    f.write(f'''# Nodo Estudio - Apache (Dondominio)
ErrorDocument 404 /404.html
DirectoryIndex index.html

RewriteEngine On
# HTTPS y sin www
RewriteCond %{{HTTPS}} off [OR]
RewriteCond %{{HTTP_HOST}} ^www\\. [NC]
RewriteRule ^ https://{host}%{{REQUEST_URI}} [L,R=301]
# /index.html -> /
RewriteCond %{{THE_REQUEST}} \\s/+(.*/)?index\\.html[\\s?] [NC]
RewriteRule ^(.*/)?index\\.html$ /$1 [L,R=301]

<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css application/javascript image/svg+xml application/xml text/plain application/ld+json
</IfModule>
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType font/woff2 "access plus 1 year"
  ExpiresByType image/png "access plus 1 month"
  ExpiresByType image/svg+xml "access plus 1 month"
  ExpiresByType text/css "access plus 1 month"
  ExpiresByType application/javascript "access plus 1 month"
  ExpiresByType text/javascript "access plus 1 month"
  ExpiresByType text/html "access plus 0 seconds"
</IfModule>
<IfModule mod_headers.c>
  Header set X-Content-Type-Options "nosniff"
  Header set Referrer-Policy "strict-origin-when-cross-origin"
  Header set X-Frame-Options "SAMEORIGIN"
</IfModule>
AddType font/woff2 .woff2
''')
with open(f"{SALIDA}/estilos.css", "w", encoding="utf-8") as f:
    f.write(open(os.path.join(AQUI, "base.css"), encoding="utf-8").read() + open(os.path.join(AQUI, "dinamico.css"), encoding="utf-8").read() + open(os.path.join(AQUI, "interactivo.css"), encoding="utf-8").read() + open(os.path.join(AQUI, "consentimiento.css"), encoding="utf-8").read() + open(os.path.join(AQUI, "lenis.css"), encoding="utf-8").read() + open(os.path.join(AQUI, "v2.css"), encoding="utf-8").read())
shutil.copy(os.path.join(AQUI, "dinamico.js"), f"{SALIDA}/dinamico.js")
shutil.copy(os.path.join(AQUI, "interactivo.js"), f"{SALIDA}/interactivo.js")
shutil.copy(os.path.join(AQUI, "consentimiento.js"), f"{SALIDA}/consentimiento.js")
shutil.copy(os.path.join(AQUI, "gsap-animaciones.js"), f"{SALIDA}/gsap-animaciones.js")
print("Generado en", SALIDA)
