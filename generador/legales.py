"""Textos legales: aviso legal (LSSI art. 10), privacidad (RGPD arts. 13-14 y LOPDGDD) y cookies (LSSI art. 22.2 y guía AEPD 2023).

Este archivo es una plantilla de trabajo, no asesoramiento jurídico: conviene que la revise un profesional antes de publicar en el dominio definitivo.
"""
import html


def _dato(valor, etiqueta):
    """Muestra el dato o un aviso visible si falta."""
    if valor:
        return html.escape(valor)
    return f'<span class="aviso-pendiente">[{etiqueta}: pendiente]</span>'


def aviso_legal(T, tel_visible, dominio):
    return f'''
<h2>Datos identificativos del titular</h2>
<p>En cumplimiento del artículo 10 de la Ley 34/2002, de Servicios de la Sociedad de la Información y de Comercio Electrónico (LSSI-CE), se informa de los datos del titular de este sitio web:</p>
<ul>
<li><strong>Titular:</strong> {_dato(T.get("nombre"), "nombre y apellidos")}, persona física.</li>
<li><strong>NIF:</strong> {_dato(T.get("nif"), "NIF")}</li>
<li><strong>Domicilio:</strong> {_dato(T.get("domicilio"), "dirección postal")}</li>
<li><strong>Correo electrónico:</strong> {_dato(T.get("email"), "correo electrónico")}</li>
<li><strong>WhatsApp:</strong> {tel_visible}</li>
<li><strong>Sitio web:</strong> {html.escape(dominio)}</li>
</ul>

<h2>Objeto</h2>
<p>Este sitio web informa sobre servicios de diseño de páginas web, cartas digitales con código QR y programas de gestión a medida. No incluye formularios, registro de usuarios, venta online ni pasarela de pago. La contratación de cualquier servicio se acuerda de forma individual, previo presupuesto.</p>

<h2>Condiciones de uso</h2>
<p>El acceso a esta web es gratuito y no exige registro. Quien la visita se compromete a usarla de forma lícita y a no dañar su funcionamiento.</p>

<h2>Propiedad intelectual e industrial</h2>
<p>Los textos, diseños, ilustraciones, animaciones y código de este sitio pertenecen a su titular, salvo indicación en contrario. No se permite su reproducción, distribución o transformación sin autorización.</p>

<h2>Responsabilidad</h2>
<p>El titular procura que la información publicada sea correcta y esté actualizada, pero no garantiza la ausencia de errores puntuales. Los enlaces a servicios externos, como WhatsApp, se rigen por las condiciones de dichos servicios.</p>

<h2>Legislación aplicable</h2>
<p>Este aviso legal se rige por la legislación española. Si quien contrata es un consumidor, serán competentes los juzgados de su domicilio.</p>'''


def privacidad(T, tel_visible, ga_id, alojamiento):
    analitica = ""
    if ga_id:
        analitica = '''
<h3>2. Estadísticas de visitas (solo si las aceptas)</h3>
<ul>
<li><strong>Qué datos:</strong> identificadores de la cookie de Google Analytics, páginas vistas, tipo de dispositivo y navegador, y ubicación aproximada. Google Analytics 4 no registra ni almacena la dirección IP completa.</li>
<li><strong>Para qué:</strong> saber cuántas personas visitan la web y qué páginas funcionan mejor, para mejorarla.</li>
<li><strong>Base legal:</strong> tu consentimiento (art. 6.1.a RGPD y art. 22.2 LSSI). Puedes retirarlo cuando quieras en «Configurar cookies», al pie de cada página, sin que afecte a la licitud del tratamiento anterior.</li>
<li><strong>Quién interviene:</strong> Google Ireland Limited, como encargado del tratamiento.</li>
<li><strong>Transferencias internacionales:</strong> Google puede tratar datos en Estados Unidos. Google LLC está adherida al Marco de Privacidad de Datos UE-EE. UU. (Data Privacy Framework), reconocido por la Comisión Europea mediante decisión de adecuación de 10 de julio de 2023.</li>
<li><strong>Conservación:</strong> 14 meses para los datos a nivel de usuario y de evento (plazo configurado en Google Analytics). Los informes agregados de visitas no contienen datos personales.</li>
<li><strong>Configuración:</strong> el uso compartido de datos con Google, Google Signals y la ubicación detallada están desactivados.</li>
</ul>'''
    return f'''
<p>Esta política explica qué datos personales se tratan en esta web, para qué y qué derechos tienes, conforme al Reglamento (UE) 2016/679 (RGPD) y a la Ley Orgánica 3/2018 de Protección de Datos Personales y garantía de los derechos digitales (LOPDGDD).</p>

<h2>Responsable del tratamiento</h2>
<ul>
<li><strong>Responsable:</strong> {_dato(T.get("nombre"), "nombre y apellidos")}</li>
<li><strong>NIF:</strong> {_dato(T.get("nif"), "NIF")}</li>
<li><strong>Domicilio:</strong> {_dato(T.get("domicilio"), "dirección postal")}</li>
<li><strong>Contacto:</strong> {_dato(T.get("email"), "correo electrónico")} · WhatsApp {tel_visible}</li>
</ul>

<h2>Qué datos se tratan y por qué</h2>
<p>Esta web no tiene formularios, registro ni boletines: no te pide que escribas ningún dato.</p>

<h3>1. Contacto por WhatsApp</h3>
<ul>
<li><strong>Qué datos:</strong> tu número de teléfono, tu nombre de perfil y lo que escribas en la conversación.</li>
<li><strong>Para qué:</strong> responder a tu consulta y, si lo pides, prepararte un presupuesto.</li>
<li><strong>Base legal:</strong> la aplicación de medidas precontractuales a petición tuya (art. 6.1.b RGPD).</li>
<li><strong>Conservación:</strong> mientras dure la conversación y, si no llega a contratarse nada, como máximo un año. Si contratas un servicio, durante la relación y los plazos que exija la ley.</li>
<li><strong>Destinatarios:</strong> no se ceden a terceros salvo obligación legal. WhatsApp (Meta Platforms Ireland Ltd.) trata los datos de su servicio conforme a su propia política de privacidad y puede transferirlos a Estados Unidos, al amparo del Marco de Privacidad de Datos UE-EE. UU.</li>
</ul>
{analitica}
<h3>{"3" if ga_id else "2"}. Datos técnicos del alojamiento</h3>
<ul>
<li><strong>Qué datos:</strong> datos técnicos de cada visita, como la dirección IP, el navegador y la página solicitada, que el servidor registra automáticamente.</li>
<li><strong>Para qué:</strong> servir la web y mantenerla segura.</li>
<li><strong>Base legal:</strong> el interés legítimo en que el servicio funcione de forma segura (art. 6.1.f RGPD).</li>
<li><strong>Quién interviene:</strong> {alojamiento}, como encargado del tratamiento.{" Puede tratar los datos en Estados Unidos al amparo del Marco de Privacidad de Datos UE-EE. UU." if "GitHub" in alojamiento else ""}</li>
<li><strong>Conservación:</strong> el tiempo que fije el proveedor para sus registros de seguridad, generalmente breve.</li>
</ul>

<h2>Otras cuestiones</h2>
<ul>
<li><strong>¿Es obligatorio darme tus datos?</strong> No. Solo los tratas si decides escribir por WhatsApp o aceptar las cookies de estadísticas. Sin ellos no puedo responderte, pero la web funciona igual.</li>
<li><strong>Decisiones automatizadas:</strong> no se toman decisiones automatizadas ni se elaboran perfiles con tus datos.</li>
</ul>

<h2>Tus derechos</h2>
<p>Puedes ejercer tus derechos de acceso, rectificación, supresión, oposición, limitación y portabilidad escribiendo a {_dato(T.get("email"), "correo electrónico")} o por WhatsApp al {tel_visible}, indicando qué derecho quieres ejercer. Si consideras que no se han atendido correctamente, puedes reclamar ante la Agencia Española de Protección de Datos (www.aepd.es).</p>

<h2>Menores</h2>
<p>Los servicios de esta web se dirigen a negocios y profesionales. No se tratan conscientemente datos de menores de 14 años.</p>'''


def cookies(ga_id, dominio_host):
    if not ga_id:
        return '''
<h2>Esta web no usa cookies</h2>
<p>Este sitio no instala cookies propias ni de terceros: no hay analítica, publicidad, redes sociales incrustadas ni mapas externos. Las fuentes tipográficas se sirven desde el propio servidor.</p>
<p>Por eso no se muestra ningún aviso de cookies. Si en el futuro se añadiera alguna que lo requiera, esta página se actualizará y se pedirá tu consentimiento antes de instalarla.</p>'''
    sufijo = ga_id.replace("G-", "")
    return f'''
<p>Esta política explica qué cookies y tecnologías similares usa esta web, conforme al artículo 22.2 de la LSSI-CE y a la Guía sobre el uso de las cookies de la Agencia Española de Protección de Datos.</p>

<h2>Qué son las cookies</h2>
<p>Son pequeños archivos que una web guarda en tu navegador para recordar información sobre tu visita.</p>

<h2>Qué cookies usa esta web</h2>
<div class="tabla-envoltura"><table>
<thead><tr><th scope="col">Nombre</th><th scope="col">Titular</th><th scope="col">Finalidad</th><th scope="col">Duración</th><th scope="col">¿Necesita consentimiento?</th></tr></thead>
<tbody>
<tr><th scope="row">dcrm_consentimiento (almacenamiento local)</th><td>Propia</td><td>Recordar si has aceptado o rechazado las cookies, para no volver a preguntarte.</td><td>12 meses</td><td>No: es técnica y necesaria</td></tr>
<tr><th scope="row">_ga</th><td>Google (Google Analytics)</td><td>Distinguir visitantes de forma estadística.</td><td>2 años</td><td>Sí</td></tr>
<tr><th scope="row">_ga_{html.escape(sufijo)}</th><td>Google (Google Analytics)</td><td>Mantener el estado de la sesión de estadísticas.</td><td>2 años</td><td>Sí</td></tr>
</tbody></table></div>
<p>Las cookies de Google Analytics <strong>solo se instalan si pulsas «Aceptar»</strong> o las activas en «Configurar». Mientras no elijas, o si pulsas «Rechazar», no se instalan y la web funciona exactamente igual.</p>

<h2>Cómo cambiar o retirar tu consentimiento</h2>
<p>En cualquier momento puedes pulsar «Configurar cookies» al pie de cualquier página y cambiar tu elección. Si las retiras, se borran las cookies de Google Analytics de este sitio. También puedes borrarlas o bloquearlas desde tu navegador:</p>
<ul>
<li><a href="https://support.google.com/chrome/answer/95647?hl=es" rel="noopener">Google Chrome</a></li>
<li><a href="https://support.mozilla.org/es/kb/Borrar%20cookies" rel="noopener">Mozilla Firefox</a></li>
<li><a href="https://support.apple.com/es-es/guide/safari/sfri11471/mac" rel="noopener">Safari</a></li>
<li><a href="https://support.microsoft.com/es-es/microsoft-edge/eliminar-las-cookies-en-microsoft-edge-63947406-40ac-c3b8-57b9-2a946a29ae09" rel="noopener">Microsoft Edge</a></li>
</ul>

<h2>Transferencias internacionales</h2>
<p>Google puede tratar los datos de Analytics en Estados Unidos, al amparo del Marco de Privacidad de Datos UE-EE. UU. Tienes más detalles en la <a href="/privacidad/">política de privacidad</a> y en la información de Google sobre cómo usa los datos de los sitios que usan sus servicios (policies.google.com/technologies/partner-sites).</p>'''
