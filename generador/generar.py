#!/usr/bin/env python3
"""Genera la web estática de digitalcrm. Cambia DOMINIO y vuelve a ejecutar."""
import json, os, sys, shutil, datetime, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from escenas import escenario
from construye import seccion_construye
AQUI = os.path.dirname(os.path.abspath(__file__))

DOMINIO = "https://rekenense.github.io"   # <- cambiar por el dominio definitivo (p. ej. https://digitalcrm.es)
VISTA_PREVIA = True   # <- poner en False al pasar al dominio definitivo: permite que Google indexe la web
TEL = "635502133"
TEL_INT = "+34" + TEL
TEL_VISIBLE = "635 502 133"
WA = f"https://wa.me/34{TEL}"
MARCA = "digitalcrm"
SALIDA = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # raíz del repositorio
HOY = datetime.date.today().isoformat()
VERSION = datetime.datetime.now().strftime("%Y%m%d%H%M")

def wa(texto="Hola Jorge, quiero un presupuesto"):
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
 ("/programa-gestion-negocio/", "Programas de gestión", "Clientes, citas, pedidos y facturas en un solo sitio.", "gestion"),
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
  "founder": {"@type": "Person", "name": "Jorge", "jobTitle": "Desarrollador web"},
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

def contacto_html(titulo="Cuéntame qué necesitas", texto="Escríbeme por WhatsApp con una idea de tu negocio y lo que buscas. Te respondo con un presupuesto cerrado y sin compromiso.", mensaje="Hola Jorge, quiero un presupuesto"):
    return f'''<section id="contacto" class="contacto" aria-labelledby="t-contacto"><div class="envoltura"><div class="tarjeta-contacto">
<div><h2 id="t-contacto">{titulo}</h2><p>{texto}</p><p class="nota">Trabajo en remoto con negocios de toda España, y en persona en la provincia de Castellón.</p></div>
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

def pagina(ruta, titulo, descripcion, cuerpo, schema_extra=(), og_img="og-inicio.png", og_titulo=None, indexar=True, mensaje_wa="Hola Jorge, quiero un presupuesto"):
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
<link rel="preload" href="/fonts/bricolage-grotesque-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/public-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.className+=" js"+(matchMedia("(prefers-reduced-motion: reduce)").matches?"":" mov")</script>
<link rel="stylesheet" href="/estilos.css?v={VERSION}">
<script src="/dinamico.js?v={VERSION}" defer></script>
<script src="/interactivo.js?v={VERSION}" defer></script>
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<a class="saltar" href="#contenido">Saltar al contenido</a>
<header class="cabecera"><div class="envoltura">
<a class="marca" href="/" aria-label="{MARCA}, inicio">{LOGO}{MARCA}</a>
<nav aria-label="Principal"><ul class="menu">{nav}<li><a href="/#como-trabajo">Cómo trabajo</a></li></ul></nav>
<a class="boton boton-principal boton-cabecera" href="#contacto">Pedir presupuesto</a>
<details class="menu-movil"><summary>Menú</summary><ul>{nav}<li><a href="/#como-trabajo">Cómo trabajo</a></li><li><a href="#contacto">Pedir presupuesto</a></li></ul></details>
</div></header>
<main id="contenido">
{cuerpo}
</main>
<footer class="pie"><div class="envoltura">
<div><p style="font:800 1.3rem/1 var(--display);color:#fff;margin-bottom:.8rem">{MARCA}</p>
<p>Páginas web, cartas digitales con QR y programas de gestión a medida para negocios de toda España. Desarrollador web con base en Castellón de la Plana.</p></div>
<nav aria-label="Servicios"><h2>Servicios</h2><ul>{"".join(f'<li><a href="{u}">{t}</a></li>' for u, t, _, _ in SERVICIOS)}</ul></nav>
<nav aria-label="Contacto"><h2>Contacto</h2><ul><li><a href="{wa()}" rel="noopener">WhatsApp</a></li><li>{TEL_VISIBLE}</li></ul></nav>
<p class="legal">© {datetime.date.today().year} {MARCA} · <a href="/aviso-legal/">Aviso legal</a> · <a href="/privacidad/">Privacidad</a> · <a href="/cookies/">Cookies</a></p>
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
<div class="acciones"><a class="boton boton-principal" href="{wa(mensaje)}" rel="noopener">{WA_SVG} Pedir presupuesto por WhatsApp</a></div>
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
 ("¿Cuánto cuesta una página web?", "Depende de las secciones y funciones que necesites. Te doy un presupuesto cerrado antes de empezar, sin sorpresas ni cuotas escondidas."),
 ("¿Trabajas con negocios de fuera de Castellón?", "Sí. Trabajo en remoto con negocios de toda España: hablamos por WhatsApp y todo el proyecto se gestiona a distancia. En la provincia de Castellón también puedo reunirme en persona."),
 ("¿Cuánto se tarda en tener la web lista?", "Una web sencilla suele estar publicada en una o dos semanas desde que tengo textos y fotos. Un programa de gestión depende de su tamaño y lo planificamos por fases."),
 ("¿Puedo cambiar los platos y precios de la carta QR yo mismo?", "Sí. Los cambios se ven al momento y el código QR impreso en las mesas sigue siendo el mismo, así que no hay que volver a imprimir nada."),
 ("¿El dominio y la web son míos?", "Sí. El dominio se registra a tu nombre y la web es tuya. No hay permanencia: si un día quieres llevártela, te entrego todo."),
 ("¿La web recoge datos de mis clientes?", "Solo si tú lo necesitas. Mis webs pueden funcionar sin formularios ni cookies de seguimiento: el cliente te contacta directamente por WhatsApp o teléfono, lo que simplifica mucho la parte legal."),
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
  ["Clientes e historial", "Agenda de citas y reservas", "Pedidos, stock y proveedores", "Presupuestos y facturas"]),
])

cuerpo_inicio = f'''
<section class="portada" aria-labelledby="titulo"><div class="envoltura">
<div>
<p class="lugar"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z" fill="currentColor"/></svg>Desde Castellón para toda España</p>
<h1 id="titulo">Páginas web, cartas digitales y programas de gestión para tu negocio</h1>
<p class="entradilla">Hago webs que aparecen en Google, cartas con código QR para restaurantes y programas a medida para llevar clientes, citas, pedidos y facturas. Hablas siempre conmigo, de principio a fin.</p>
<div class="acciones"><a class="boton boton-principal" href="{wa()}" rel="noopener">{WA_SVG} Escríbeme por WhatsApp</a>
<a class="boton boton-secundario" href="#servicios">Ver servicios</a></div>
<ul class="garantias"><li>Presupuesto cerrado</li><li>Sin permanencia</li><li>Dominio a tu nombre</li></ul>
</div>
{escenario(["web","qr","gestion"], "Demostración animada: una página web que se construye y aparece en Google, una carta digital que se abre al escanear el QR y un programa de gestión con citas y ventas")}
</div></section>

<section id="servicios" aria-labelledby="t-servicios"><div class="envoltura">
<div class="intro-seccion"><h2 id="t-servicios">Servicios digitales para pequeños negocios</h2>
<p>Tres cosas que hago cada día, pensadas para negocios que quieren más clientes y menos papeleo, estén donde estén.</p></div>
<div class="servicios-principales">{servicios_inicio}</div>
</div></section>

{seccion_construye()}
<section class="extras" aria-labelledby="t-extras"><div class="envoltura">
<div class="intro-seccion"><h2 id="t-extras">Y todo lo que lo rodea</h2></div>
<div class="lista-extras">
<div class="extra"><h3>Tiendas online</h3><p>Vende tus productos por internet con pago con tarjeta o Bizum y gestión de pedidos sencilla.</p></div>
<div class="extra"><h3>Posicionamiento en Google</h3><p>SEO para aparecer en tu ciudad o en toda España, y ficha de Google Business Profile bien configurada.</p></div>
<div class="extra"><h3>Mantenimiento y hosting</h3><p>Copias de seguridad, actualizaciones y cambios cuando los necesites.</p></div>
<div class="extra"><h3>Renovación de webs antiguas</h3><p>Si tu web es lenta o no se ve bien en el móvil, la rehago conservando lo que ya posiciona.</p></div>
<div class="extra"><h3>Reservas y citas</h3><p>Sistema de reservas conectado a tu agenda para dejar de apuntarlo todo a mano.</p></div>
<div class="extra"><h3>Correo profesional</h3><p>Direcciones con tu dominio, configuradas en tu móvil y ordenador.</p></div>
</div></div></section>

<section aria-labelledby="t-sectores"><div class="envoltura">
<div class="intro-seccion"><h2 id="t-sectores">Negocios con los que trabajo</h2>
<p>Cada sector tiene sus necesidades. Estos son algunos de los negocios para los que tiene sentido lo que hago.</p></div>
<ul class="sectores"><li>Restaurantes</li><li>Bares y cafeterías</li><li>Tiendas y comercios</li><li>Peluquerías y estética</li><li>Talleres</li><li>Clínicas y fisioterapia</li><li>Academias</li><li>Gimnasios</li><li>Inmobiliarias</li><li>Reformas y construcción</li><li>Tapicerías y oficios</li><li>Autónomos y profesionales</li></ul>
</div></section>

<section id="como-trabajo" class="extras" aria-labelledby="t-proceso"><div class="envoltura">
<div class="intro-seccion"><h2 id="t-proceso">Cómo trabajo</h2><p>Un proceso corto y claro, estés en Castellón o en cualquier punto de España.</p></div>
<ol class="pasos">
<li><h3>Hablamos</h3><p>Me cuentas tu negocio y qué necesitas por WhatsApp.</p></li>
<li><h3>Presupuesto cerrado</h3><p>Te envío qué incluye, el precio final y el plazo. Sin letra pequeña.</p></li>
<li><h3>Diseño y desarrollo</h3><p>Ves avances reales y pides cambios antes de publicar.</p></li>
<li><h3>Publicación y soporte</h3><p>Lo pongo en marcha, te enseño a usarlo y sigo a tu lado para lo que necesites.</p></li>
</ol></div></section>

<section class="motivos" aria-labelledby="t-motivos"><div class="envoltura">
<div class="intro-seccion"><h2 id="t-motivos">Por qué trabajar conmigo</h2>
<p>No soy una agencia con intermediarios. Soy Jorge, desarrollador web, y la persona que te atiende es la que hace el trabajo.</p></div>
<div class="lista-motivos">
<div><h3>Trato directo</h3><p>Un solo interlocutor que conoce tu proyecto y responde rápido.</p></div>
<div><h3>Hecho a medida</h3><p>Programo cada proyecto, así que se adapta a ti y no al revés.</p></div>
<div><h3>Pensado para Google</h3><p>Velocidad, estructura y datos para buscadores desde el primer día.</p></div>
<div><h3>Todo es tuyo</h3><p>Dominio a tu nombre y sin permanencia. Si te vas, te lo llevas.</p></div>
<div><h3>En toda España</h3><p>Trabajo en remoto con cualquier provincia y en persona en Castellón.</p></div>
<div><h3>Sin datos innecesarios</h3><p>Webs sin formularios ni cookies de seguimiento si no te hacen falta.</p></div>
</div></div></section>

{faq_html(FAQ_INICIO)}
{contacto_html()}
'''
escribir("/", pagina("/", "Diseño de páginas web, cartas QR y programas de gestión | digitalcrm",
    "Diseño de páginas web, cartas digitales con QR para restaurantes y programas a medida para gestionar tu negocio. Trabajo en toda España desde Castellón. Presupuesto cerrado y sin compromiso.",
    cuerpo_inicio, [faq_schema(FAQ_INICIO, DOMINIO + "/")], og_img="og-inicio.png",
    og_titulo="Páginas web, cartas QR y programas de gestión"))

# =====================================================================
# DISEÑO DE PÁGINAS WEB
# =====================================================================
R = "/diseno-paginas-web/"
FAQ_WEB = [
 ("¿Cuánto cuesta una página web profesional?", "Depende del número de secciones, de si necesitas tienda, reservas o varios idiomas. Te envío un presupuesto cerrado con todo lo que incluye antes de empezar."),
 ("¿Cuánto tiempo tarda en estar lista?", "Una web de presentación suele estar publicada en una o dos semanas desde que tengo los textos y las fotos. Si no tienes textos, te ayudo a redactarlos."),
 ("¿Usas WordPress o plantillas?", "Programo cada web a medida. Así carga más rápido, es más segura y no depende de plugins que haya que actualizar constantemente."),
 ("¿La web aparecerá en Google?", "Sale preparada con todo lo técnico que Google valora: velocidad, estructura, datos estructurados y adaptación a móvil. El posicionamiento depende también de la competencia y del contenido, y te explico qué hacer para mejorarlo con el tiempo."),
 ("¿Puedo hacer cambios después?", "Sí. Puedes pedirme cambios cuando los necesites o contratar un mantenimiento mensual si prefieres olvidarte."),
 ("¿Trabajas con negocios de otras provincias?", "Sí, trabajo en remoto con toda España. Todo se gestiona por WhatsApp."),
]
cuerpo_web = portada_servicio([("Inicio", "/"), ("Diseño de páginas web", R)],
  "Diseño de páginas web profesionales para negocios",
  "Webs a medida, rápidas y adaptadas al móvil, preparadas para que te encuentren en Google. Para negocios, autónomos y profesionales de toda España.",
  "web", "Hola Jorge, quiero presupuesto para una página web", ["Presupuesto cerrado", "Diseño a medida", "Dominio a tu nombre"]) + f'''
<section aria-labelledby="t-incluye"><div class="envoltura dos-columnas">
<div class="texto"><h2 id="t-incluye">Una web que trabaja para tu negocio</h2>
<p>Tu página web es lo primero que ve un cliente cuando te busca. Si tarda en cargar, no se ve bien en el móvil o no explica claramente lo que haces, ese cliente se va a la competencia en segundos.</p>
<p>Diseño cada web desde cero pensando en tu negocio y en quien te busca: qué necesita saber, qué le da confianza y cómo puede contactarte con un solo toque. El resultado es una web clara, rápida y fácil de mantener.</p>
<p>No uso plantillas genéricas ni constructores pesados. Programo cada página a medida, lo que se traduce en tiempos de carga muy bajos, mejor posición en Google y menos problemas de seguridad.</p></div>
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
<div class="intro-seccion"><h2 id="t-tipos">Tipos de web que hago</h2></div>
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
<tr><th scope="row">Tu tiempo</th><td class="si">Me encargo yo</td><td>Lo haces tú</td></tr>
</tbody></table></div>
</div></section>

<section class="extras" aria-labelledby="t-pasos"><div class="envoltura">
<div class="intro-seccion"><h2 id="t-pasos">Cómo hacemos tu web</h2></div>
<ol class="pasos">
<li><h3>Me cuentas tu negocio</h3><p>Qué ofreces, a quién y qué quieres que haga la web.</p></li>
<li><h3>Presupuesto y estructura</h3><p>Te propongo las secciones y te doy precio y plazo cerrados.</p></li>
<li><h3>Diseño y revisiones</h3><p>Ves la web en construcción y pides los cambios que quieras.</p></li>
<li><h3>Publicación</h3><p>La subo a tu dominio, la doy de alta en Google y te explico cómo va.</p></li>
</ol></div></section>

{faq_html(FAQ_WEB, "Preguntas sobre páginas web")}
{contacto_html("Pide presupuesto para tu web", "Cuéntame a qué se dedica tu negocio y qué te gustaría tener en la web. Te respondo con un presupuesto cerrado y sin compromiso.", "Hola Jorge, quiero presupuesto para una página web")}
{relacionados_html(R)}
'''
escribir(R, pagina(R, "Diseño de páginas web profesionales a medida para negocios | digitalcrm",
  "Diseño de páginas web a medida, rápidas y preparadas para Google. Webs para negocios, restaurantes y autónomos en toda España. Presupuesto cerrado y sin permanencia.",
  cuerpo_web, [servicio_schema("Diseño de páginas web", "Diseño y desarrollo web", "Diseño de páginas web a medida, rápidas, adaptadas a móvil y preparadas para Google.", DOMINIO + R),
               migas_schema([("Inicio", "/"), ("Diseño de páginas web", R)]), faq_schema(FAQ_WEB, DOMINIO + R)],
  og_img="og-web.png", mensaje_wa="Hola Jorge, quiero presupuesto para una página web"))

# =====================================================================
# CARTA DIGITAL QR
# =====================================================================
R = "/carta-digital-qr-restaurantes/"
FAQ_QR = [
 ("¿Qué es una carta digital con QR?", "Es la carta de tu restaurante en formato web. El cliente escanea con la cámara del móvil un código QR que tienes en la mesa y la carta se abre al momento, sin descargar ninguna aplicación."),
 ("¿Puedo cambiar platos y precios yo mismo?", "Sí. Desde un panel sencillo cambias platos, precios, fotos o el menú del día, y los cambios se ven al instante. El QR de las mesas no cambia, así que no hay que volver a imprimir nada."),
 ("¿Es obligatorio mostrar los alérgenos?", "Los establecimientos de hostelería tienen que informar de los alérgenos de sus platos. En la carta digital cada plato muestra sus alérgenos con iconos claros, lo que facilita cumplir con esa información."),
 ("¿Puedo tener la carta en varios idiomas?", "Sí. El cliente elige el idioma y ve la carta traducida. Es muy útil en zonas turísticas."),
 ("¿Necesito una página web para tener la carta QR?", "No. La carta puede funcionar por sí sola, aunque si quieres también la integro en tu página web para que aparezca en Google."),
 ("¿Sirve para bares, cafeterías y hoteles?", "Sí. Sirve para cualquier negocio de hostelería: restaurantes, bares, cafeterías, heladerías, chiringuitos, hoteles o food trucks, en cualquier parte de España."),
]
cuerpo_qr = portada_servicio([("Inicio", "/"), ("Carta digital con QR", R)],
  "Carta digital con QR para restaurantes y bares",
  "Tus clientes escanean el código de la mesa y ven tu carta en el móvil, con fotos, precios y alérgenos. Tú la actualizas cuando quieras, sin reimprimir nada.",
  "qr", "Hola Jorge, quiero información sobre la carta digital con QR", ["Sin aplicaciones", "Varios idiomas", "Cambios al momento"]) + f'''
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
<li><h3>Me envías la carta</h3><p>Una foto de tu carta actual, un PDF o una lista de platos y precios.</p></li>
<li><h3>La diseño</h3><p>Con tu imagen, los alérgenos de cada plato y los idiomas que necesites.</p></li>
<li><h3>La revisas</h3><p>Pruebas la carta en tu móvil y ajustamos lo que haga falta.</p></li>
<li><h3>Imprimes los QR</h3><p>Te entrego los códigos listos para mesas, barra o escaparate.</p></li>
</ol></div></section>

{faq_html(FAQ_QR, "Preguntas sobre la carta digital")}
{contacto_html("Pide tu carta digital", "Envíame por WhatsApp una foto de tu carta actual y te preparo un presupuesto cerrado para pasarla a digital.", "Hola Jorge, quiero información sobre la carta digital con QR")}
{relacionados_html(R)}
'''
escribir(R, pagina(R, "Carta digital con QR para restaurantes y bares | digitalcrm",
  "Carta digital con código QR para restaurantes, bares y cafeterías de toda España. Con alérgenos, varios idiomas y cambios de precios al momento, sin reimprimir.",
  cuerpo_qr, [servicio_schema("Carta digital con QR para restaurantes", "Carta digital para hostelería", "Carta online con código QR, alérgenos, varios idiomas y edición al momento.", DOMINIO + R),
              migas_schema([("Inicio", "/"), ("Carta digital con QR", R)]), faq_schema(FAQ_QR, DOMINIO + R)],
  og_img="og-qr.png", mensaje_wa="Hola Jorge, quiero información sobre la carta digital con QR"))

# =====================================================================
# PROGRAMA DE GESTIÓN
# =====================================================================
R = "/programa-gestion-negocio/"
FAQ_GES = [
 ("¿Qué es un programa de gestión a medida?", "Es una aplicación hecha para tu forma de trabajar: clientes, citas, pedidos, stock, presupuestos o facturas en un solo sitio. En lugar de adaptarte tú a un programa genérico, el programa se adapta a ti. Algunos lo llaman CRM."),
 ("¿Necesito instalar algo?", "No. Funciona desde el navegador del ordenador, la tablet o el móvil, así que puedes consultarlo estés donde estés."),
 ("¿Qué pasa con mis hojas de Excel actuales?", "Puedo importar los datos que ya tienes en Excel o en otros programas para que no empieces de cero."),
 ("¿Pueden usarlo varias personas?", "Sí. Cada persona tiene su usuario y puedes decidir qué puede ver o modificar cada una."),
 ("¿Cuánto cuesta un programa a medida?", "Depende de las funciones que necesites. Lo normal es empezar con lo imprescindible y ampliarlo por fases, con un presupuesto cerrado para cada una."),
 ("¿Es mejor que un programa de suscripción?", "Depende del negocio. Un programa a medida tiene sentido cuando los programas genéricos te obligan a trabajar de una forma que no encaja, te cobran por funciones que no usas o te falta algo concreto. Te lo digo con sinceridad cuando hablemos."),
]
cuerpo_ges = portada_servicio([("Inicio", "/"), ("Programa de gestión", R)],
  "Programa para gestionar tu negocio, hecho a tu medida",
  "Clientes, citas, pedidos, stock, presupuestos y facturas en un solo sitio. Un programa que se adapta a cómo trabajas, desde el ordenador o el móvil.",
  "gestion", "Hola Jorge, quiero información sobre un programa de gestión", ["Sin instalar nada", "Datos importados", "Por fases"]) + f'''
<section aria-labelledby="t-problema"><div class="envoltura dos-columnas">
<div class="texto"><h2 id="t-problema">Deja de perseguir papeles y hojas de Excel</h2>
<p>Muchos negocios llevan los clientes en una libreta, las citas en el móvil, los pedidos en un Excel y las facturas en otro programa. Cuando algo se pierde, se pierde tiempo y a veces dinero.</p>
<p>Un programa de gestión a medida reúne todo eso en un solo lugar, con las pantallas y los botones que tu negocio necesita, y nada más. Sin menús eternos ni funciones que nunca vas a usar.</p>
<p>Lo desarrollo contigo, empezando por lo más urgente, para que lo estés usando pronto y lo vayamos mejorando con lo que aprendas en el día a día.</p></div>
<div><h2>Qué puede hacer</h2><ul class="lista-marcas">
<li>Fichas de clientes con historial completo</li>
<li>Agenda de citas y reservas</li>
<li>Pedidos y seguimiento de trabajos</li>
<li>Control de stock y proveedores</li>
<li>Presupuestos y facturas</li>
<li>Recordatorios y avisos</li>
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
<li><h3>Analizamos tu día a día</h3><p>Me explicas cómo trabajas ahora y qué te hace perder más tiempo.</p></li>
<li><h3>Primera fase</h3><p>Definimos lo imprescindible, con precio y plazo cerrados.</p></li>
<li><h3>Pruebas reales</h3><p>Lo usas con datos de verdad y ajustamos lo que haga falta.</p></li>
<li><h3>Ampliaciones</h3><p>Añadimos nuevas funciones cuando las necesites.</p></li>
</ol></div></section>

{faq_html(FAQ_GES, "Preguntas sobre programas de gestión")}
{contacto_html("Cuéntame cómo trabajas", "Explícame por WhatsApp a qué se dedica tu negocio y qué te gustaría controlar mejor. Te digo con sinceridad si un programa a medida tiene sentido para ti.", "Hola Jorge, quiero información sobre un programa de gestión")}
{relacionados_html(R)}
'''
escribir(R, pagina(R, "Programa de gestión a medida para tu negocio | digitalcrm",
  "Programa para gestionar tu negocio hecho a medida: clientes, citas, pedidos, stock y facturas en un solo sitio, desde el ordenador o el móvil. Para negocios de toda España.",
  cuerpo_ges, [servicio_schema("Programa de gestión a medida", "Desarrollo de software de gestión", "Programa para gestionar clientes, citas, pedidos, stock, presupuestos y facturas, hecho a medida.", DOMINIO + R),
               migas_schema([("Inicio", "/"), ("Programa de gestión", R)]), faq_schema(FAQ_GES, DOMINIO + R)],
  og_img="og-gestion.png", mensaje_wa="Hola Jorge, quiero información sobre un programa de gestión"))

# =====================================================================
# LEGALES (sin formularios, sin cookies, sin analítica)
# =====================================================================
def legal(ruta, h1, contenido, desc):
    c = f'<section class="legal-pagina"><div class="envoltura texto">{migas_html([("Inicio", "/"), (h1, ruta)])}<h1>{h1}</h1>{contenido}<p><em>Última actualización: {HOY}</em></p></div></section>'
    escribir(ruta, pagina(ruta, f"{h1} | {MARCA}", desc, c, indexar=False))

legal("/aviso-legal/", "Aviso legal", f'''
<!-- PENDIENTE: la LSSI (art. 10) pide nombre completo, NIF y dirección del titular. Completar o consultar con un asesor. -->
<h2>Titular del sitio web</h2>
<p>Este sitio web es propiedad de Jorge <span class="aviso-pendiente">[apellidos]</span>, persona física que actúa a título particular, con residencia en Castellón de la Plana (España).</p>
<p>Contacto: WhatsApp {TEL_VISIBLE}.</p>
<h2>Objeto</h2>
<p>Este sitio web tiene como finalidad informar sobre servicios de diseño de páginas web, cartas digitales y programas de gestión. El sitio no incluye formularios, registro de usuarios, venta online ni pasarela de pago.</p>
<h2>Propiedad intelectual</h2>
<p>Los textos, diseños, imágenes y código de este sitio web pertenecen a su titular, salvo que se indique lo contrario. No está permitida su reproducción sin autorización.</p>
<h2>Responsabilidad</h2>
<p>El titular procura que la información publicada sea correcta y esté actualizada, pero no se hace responsable de errores puntuales ni del uso que terceros hagan de ella. Los enlaces a sitios externos, como WhatsApp, se rigen por las condiciones de esos servicios.</p>
<h2>Legislación aplicable</h2>
<p>Este aviso legal se rige por la legislación española.</p>''',
 "Aviso legal del sitio web: titular, objeto, propiedad intelectual y responsabilidad.")

legal("/privacidad/", "Política de privacidad", f'''
<h2>Este sitio web no recoge datos personales</h2>
<p>Esta web no tiene formularios de contacto, registro de usuarios, boletines ni herramientas de analítica. No solicita ni almacena datos personales de quienes la visitan.</p>
<h2>Contacto por WhatsApp</h2>
<p>Si decides escribir por WhatsApp, lo haces por iniciativa propia a través de ese servicio. Los datos que compartas (tu número y el contenido de la conversación) se usarán únicamente para responder a tu consulta y no se cederán a terceros. WhatsApp trata los datos según su propia política de privacidad.</p>
<h2>Registros del servidor</h2>
<p>Como cualquier web, el proveedor de alojamiento puede registrar de forma automática datos técnicos como la dirección IP o el navegador, con fines de seguridad y funcionamiento del servidor.</p>
<h2>Tus derechos</h2>
<p>Puedes pedir el acceso, rectificación o supresión de los datos que hayas facilitado escribiendo por WhatsApp al {TEL_VISIBLE}. También puedes presentar una reclamación ante la Agencia Española de Protección de Datos (aepd.es).</p>''',
 "Política de privacidad: esta web no tiene formularios ni analítica y no almacena datos de sus visitantes.")

legal("/cookies/", "Política de cookies", '''
<h2>Esta web no usa cookies</h2>
<p>Este sitio no instala cookies propias ni de terceros: no hay analítica, publicidad, redes sociales incrustadas ni mapas externos. Las fuentes tipográficas se sirven desde el propio servidor, sin conexiones a servicios de terceros.</p>
<p>Por ese motivo no se muestra ningún aviso de cookies. Si en el futuro se añadiera alguna, esta página se actualizará y se pedirá tu consentimiento antes de instalarla.</p>''',
 "Política de cookies: este sitio web no utiliza cookies.")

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
    f.write(f'''# digitalcrm - Apache (Dondominio)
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
    f.write(open(os.path.join(AQUI, "base.css"), encoding="utf-8").read() + open(os.path.join(AQUI, "dinamico.css"), encoding="utf-8").read() + open(os.path.join(AQUI, "interactivo.css"), encoding="utf-8").read())
shutil.copy(os.path.join(AQUI, "dinamico.js"), f"{SALIDA}/dinamico.js")
shutil.copy(os.path.join(AQUI, "interactivo.js"), f"{SALIDA}/interactivo.js")
print("Generado en", SALIDA)
