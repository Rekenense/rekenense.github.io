"""Sección 'Así se construye tu web': una web que se monta pieza a pieza al hacer scroll."""


def pieza(clase, a, b, estilo="", contenido=""):
    return f'<div class="pieza {clase}" data-a="{a}" data-b="{b}" style="{estilo}">{contenido}</div>'


def seccion_construye():
    pasos = [
        ("Estructura", "Ordenamos lo que necesita saber tu cliente: qué haces, dónde estás y cómo contactarte. Nada sobra."),
        ("Diseño", "Tu logo, tus colores y una tipografía con carácter. Una imagen propia, no una plantilla repetida."),
        ("Contenido", "Textos claros, fotos de tu negocio y un botón de WhatsApp siempre a mano."),
        ("Móvil y Google", "Se adapta a cualquier pantalla, carga rápido y sale preparada para aparecer en las búsquedas."),
    ]
    lis = "".join(f'<li data-paso="{i}"><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(pasos))

    lienzo = "".join([
        pieza("p-cab", .10, .22, "--dy:-60px", '<span class="pc-logo"></span><span class="pc-m"></span><span class="pc-m"></span><span class="pc-m"></span><span class="pc-cta"></span>'),
        pieza("p-tit", .22, .32, "--dx:-180px;--rot:-6deg", '<span></span><span class="corto"></span>'),
        pieza("p-txt", .28, .38, "--dx:-120px", '<span></span><span></span><span class="corto"></span>'),
        pieza("p-btn", .36, .44, "--s0:0;--dy:0px", 'Pedir cita'),
        pieza("p-foto", .32, .48, "--dx:220px;--rot:10deg;--s0:.7"),
        pieza("p-tarj t1", .48, .58, "--dy:160px;--rot:-8deg"),
        pieza("p-tarj t2", .52, .62, "--dy:180px"),
        pieza("p-tarj t3", .56, .66, "--dy:200px;--rot:8deg"),
    ])
    return f'''
<section class="construye" id="como-se-hace" aria-labelledby="t-construye">
<div class="construye-pista">
<div class="construye-fijo envoltura">
 <div class="construye-texto">
  <h2 id="t-construye">Así se construye tu web</h2>
  <ol class="construye-pasos">{lis}</ol>
 </div>
 <div class="obra" aria-hidden="true">
  {pieza("obra-marco", 0, .12, "--s0:.55;--dy:120px;--rot:-4deg", '<div class="om-barra"><i></i><i></i><i></i><span>tunegocio.es</span></div><div class="om-lienzo">' + lienzo + '</div>')}
  {pieza("obra-wa", .62, .70, "--s0:0;--dy:40px", '<svg viewBox="0 0 24 24"><path fill="#fff" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2z"/></svg>')}
  {pieza("obra-movil", .72, .86, "--dx:260px;--rot:14deg", '<span class="omv-cab"></span><span class="omv-foto"></span><span class="omv-tit"></span><span class="omv-txt"></span><span class="omv-txt corto"></span><span class="omv-btn"></span>')}
  {pieza("obra-google", .86, .96, "--s0:.4;--dy:-50px", '<svg viewBox="0 0 24 24"><circle cx="10" cy="10" r="6.5" fill="none" stroke="currentColor" stroke-width="2.6"/><path d="m15 15 6 6" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"/></svg><span><b>tunegocio.es</b> Lista para Google</span>')}
  <div class="obra-contador"><span class="oc-num">100</span>%</div>
 </div>
</div>
</div>
</section>'''
