"""Escenas animadas tipo vídeo (HTML + CSS, sin archivos de vídeo)."""

QR_SVG = '''<svg viewBox="0 0 29 29" class="qr-codigo" aria-hidden="true" shape-rendering="crispEdges"><path fill="#0F2456" d="M0 0h7v7H0zM22 0h7v7h-7zM0 22h7v7H0z"/><path fill="#fff" d="M1 1h5v5H1zM23 1h5v5h-5zM1 23h5v5H1z"/><path fill="#0F2456" d="M2 2h3v3H2zM24 2h3v3h-3zM2 24h3v3H2zM9 0h2v2H9zm3 1h2v3h-2zm3-1h3v2h-3zm4 2h2v2h-2zM9 4h2v3H9zm6 3h2v2h-2zm-3 2h2v2h-2zM8 9h3v2H8zm-8 0h2v2H0zm3 1h3v2H3zm16-1h3v3h-3zm4 0h2v2h-2zm3 1h3v2h-3zM9 13h2v3H9zm4 0h4v2h-4zm6 1h2v2h-2zm4 0h3v3h-3zM0 14h3v2H0zm4 1h3v2H4zm7 4h3v2h-3zm5-2h2v4h-2zm3 2h3v2h-3zm5 0h2v3h-2zM9 22h2v3H9zm4 0h3v2h-3zm5 1h2v2h-2zm4 0h3v2h-3zm4 3h3v3h-3zM12 26h3v3h-3zm5 0h2v3h-2zm4 1h3v2h-3z"/><rect x="11" y="11" width="7" height="7" fill="#F07F1B"/></svg>'''

LUPA = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10" cy="10" r="6.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="m15 15 6 6" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def escena_web():
    return f'''<div class="escena escena-web" data-escena="web" aria-hidden="true">
 <div class="navegador">
  <div class="nav-barra"><i></i><i></i><i></i><span class="url"><b>https://</b>tunegocio.es</span></div>
  <div class="nav-lienzo">
   <div class="w-cab"><span class="w-logo"></span><span class="w-menu"></span><span class="w-menu"></span><span class="w-menu"></span><span class="w-cta"></span></div>
   <div class="w-hero"><div><span class="w-tit"></span><span class="w-tit corto"></span><span class="w-txt"></span><span class="w-txt corto"></span><span class="w-btn"></span></div><span class="w-foto"></span></div>
   <div class="w-tarjetas"><span></span><span></span><span></span></div>
  </div>
  <span class="cursor"></span>
 </div>
 <div class="movil-mini"><span class="mm-cab"></span><span class="mm-foto"></span><span class="mm-tit"></span><span class="mm-txt"></span><span class="mm-btn"></span></div>
 <div class="buscador">
  <div class="b-caja">{LUPA}<span class="b-texto">peluquería cerca de mí</span></div>
  <div class="b-resultado b-otro"><span class="b-url"></span><span class="b-tit"></span></div>
  <div class="b-resultado b-tuyo"><span class="b-url-t">tunegocio.es</span><span class="b-tit-t">Tu peluquería · Pide cita por WhatsApp</span></div>
 </div>
 <div class="etiqueta-escena e-web"><span>Rápida</span><span>En el móvil</span><span>En Google</span></div>
</div>'''


def escena_qr():
    platos = [("Bravas", "6,50 €", "a1 a3"), ("Croquetas", "8,00 €", "a1 a2"),
              ("Arroz a banda", None, "a4"), ("Tarta de queso", "5,50 €", "a2 a1")]
    filas = []
    for i, (n, p, al) in enumerate(platos):
        ics = "".join(f'<i class="{a}"></i>' for a in al.split())
        precio = f'<span class="m-pre">{p}</span>' if p else '<span class="m-pre cambia"><s>14,50 €</s><b>15,00 €</b></span>'
        filas.append(f'<div class="m-plato" style="--i:{i}"><span class="m-foto f{i}"></span><span class="m-info"><span class="m-nom">{n}</span><span class="m-al">{ics}</span></span>{precio}</div>')
    return f'''<div class="escena escena-qr" data-escena="qr" aria-hidden="true">
 <div class="mesa">
  <span class="mesa-num">Mesa 7</span>
  <div class="qr-marco">{QR_SVG}<span class="escaner"></span></div>
  <span class="mesa-txt">Escanea y mira la carta</span>
 </div>
 <div class="telefono">
  <span class="t-isla"></span>
  <div class="t-pantalla">
   <div class="m-cab"><b>La Taberna</b><span class="m-idiomas"><span class="on">ES</span><span>EN</span><span>FR</span></span></div>
   <div class="m-cats"><span class="on">Para picar</span><span>Arroces</span><span>Postres</span></div>
   {"".join(filas)}
  </div>
  <div class="aviso-precio">{CHECK}Precio actualizado</div>
 </div>
 <div class="etiqueta-escena e-qr"><span>Sin apps</span><span>Alérgenos</span><span>Varios idiomas</span></div>
</div>'''


def escena_gestion():
    barras = [38, 52, 45, 70, 62, 84, 76]
    dias = ["L", "M", "X", "J", "V", "S", "D"]
    b = "".join(f'<span class="barra" style="--h:{h}%;--i:{i}"><em>{d}</em></span>' for i, (h, d) in enumerate(zip(barras, dias)))
    agenda = [("10:00", "Corte y color", "Laura"), ("11:30", "Revisión", "Pedro"), ("13:00", "Presupuesto", "Marta"), ("17:30", "Entrega", "Andrés")]
    a = "".join(f'<div class="cita" style="--i:{i}"><b>{h}</b><span>{s}</span><em>{c}</em></div>' for i, (h, s, c) in enumerate(agenda))
    return f'''<div class="escena escena-gestion" data-escena="gestion" aria-hidden="true">
 <div class="panel">
  <aside class="p-lado"><span class="p-logo"></span><span class="on"></span><span></span><span></span><span></span><span></span></aside>
  <div class="p-main">
   <div class="p-kpis">
    <div class="kpi"><small>Citas hoy</small><b data-cuenta="12">12</b></div>
    <div class="kpi"><small>Clientes</small><b data-cuenta="248">248</b></div>
    <div class="kpi"><small>Ventas del mes</small><b data-cuenta="4820" data-sufijo=" €">4.820 €</b></div>
   </div>
   <div class="p-fila">
    <div class="p-graf"><small>Ventas por día</small><div class="barras">{b}</div></div>
    <div class="p-agenda"><small>Agenda</small>{a}</div>
   </div>
  </div>
 </div>
 <div class="aviso-cita">{CHECK}<span><b>Nueva cita</b> Viernes 17:00</span></div>
 <div class="etiqueta-escena e-ges"><span>Clientes</span><span>Citas</span><span>Presupuestos</span></div>
</div>'''


ESCENAS = {"web": ("Página web", escena_web), "qr": ("Carta QR", escena_qr), "gestion": ("Gestión", escena_gestion)}


def escenario(claves, etiqueta):
    """Escenario con una o varias escenas. Con varias, se reproducen en bucle con selector."""
    pantallas = "".join(ESCENAS[k][1]() for k in claves).replace('class="escena ', 'class="escena activa ', 1)
    selector = ""
    if len(claves) > 1:
        botones = "".join(
            f'<button type="button" class="sel{" activo" if i == 0 else ""}" data-ir="{k}" aria-pressed="{"true" if i == 0 else "false"}">'
            f'<span>{ESCENAS[k][0]}</span><i class="progreso"></i></button>' for i, k in enumerate(claves))
        selector = f'<div class="selector" aria-label="Elegir demostración">{botones}</div>'
    modo = "carrusel" if len(claves) > 1 else "bucle"
    return f'''<div class="escenario-envoltura" data-modo="{modo}">
<div class="escenario" role="img" aria-label="{etiqueta}"><span class="escenario-fondo"></span>{pantallas}</div>
{selector}</div>'''
