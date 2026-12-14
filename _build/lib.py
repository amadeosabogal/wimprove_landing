# -*- coding: utf-8 -*-
from content import *

ARR = '<span class="arr"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 5l7 7-7 7"/></svg></span>'
ARR2 = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 5l7 7-7 7"/></svg>'
CHEV = '<svg class="chev" viewBox="0 0 12 8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M1 1.5l5 5 5-5"/></svg>'
WA = 'https://api.whatsapp.com/send?phone=51987696019&text=Hola%21%20Estoy%20interesado%20en%20sus%20productos'


ICONS = {
 'smile':'<circle cx="12" cy="12" r="10"/><path d="M8 14s1.5 2 4 2 4-2 4-2M9 9h.01M15 9h.01"/>',
 'coins':'<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v6c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 11v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/>',
 'database':'<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
 'process':'<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/><path d="M10 6.5h2.5a3.5 3.5 0 0 1 3.5 3.5v4"/>',
 'star':'<path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
 'route':'<circle cx="6" cy="19" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/><circle cx="18" cy="5" r="3"/>',
 'trending':'<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>',
 'file':'<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
 'bot':'<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 8V5M9 14v1.5M15 14v1.5"/><circle cx="12" cy="3.5" r="1.2"/>',
 'heart':'<path d="M20.8 5.6a5.5 5.5 0 0 0-7.8 0L12 6.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8L12 22l8.8-8.6a5.5 5.5 0 0 0 0-7.8z"/>',
 'zap':'<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 'clipboard':'<rect x="6" y="4" width="12" height="17" rx="2"/><path d="M9 4V3h6v1M9 13l2 2 4-4"/>',
 'gauge':'<path d="M4 17a8 8 0 1 1 16 0"/><path d="M12 17l4-5"/><circle cx="12" cy="17" r="1"/>',
 'target':'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
 'users':'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14.3c2.2.6 3.5 2.4 3.5 5.7"/>',
 'plug':'<path d="M9 2v5M15 2v5M6 7h12v4a6 6 0 0 1-12 0z"/><path d="M12 17v5"/>',
 'video':'<rect x="2" y="6" width="14" height="12" rx="3"/><path d="M16 10l6-3v10l-6-3"/>',
 'chat':'<path d="M21 12a8 8 0 0 1-11.5 7.2L4 20.5l1.4-4.6A8 8 0 1 1 21 12z"/>',
 'layers':'<path d="M12 2l10 5-10 5L2 7z"/><path d="M2 12l10 5 10-5M2 17l10 5 10-5"/>',
 'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'chart':'<path d="M4 20V10M10 20V4M16 20v-8M22 20H2"/>',
 'headset':'<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/><path d="M19 20a4 4 0 0 1-4 2h-2"/>',
 'cap':'<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/>',
 'code':'<path d="M8 8l-5 4 5 4M16 8l5 4-5 4M14 4l-4 16"/>',
 'lifebuoy':'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/><path d="M5.6 5.6l3.9 3.9M14.5 14.5l3.9 3.9M18.4 5.6l-3.9 3.9M9.5 14.5l-3.9 3.9"/>',
 'calendar':'<rect x="3" y="4" width="18" height="17" rx="2"/><path d="M3 9h18M8 2v4M16 2v4"/>',
 'repeat':'<path d="M17 2l4 4-4 4"/><path d="M3 11V9a3 3 0 0 1 3-3h15M7 22l-4-4 4-4"/><path d="M21 13v2a3 3 0 0 1-3 3H3"/>',
}
def ico(name, cls=''):
    return f'<svg class="i {cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'

def btn(label, href, cls='', extra=''):
    return f'<a class="btn {cls}" href="{href}" {extra}>{label}{ARR}</a>'

def purl(slug): return f'producto-{slug}.html'
def surl(slug): return f'solucion-{slug}.html'

def head(eyebrow, title, lead='', center=False, right=''):
    c = ' c' if center else ''
    lead_h = f'<p class="lead">{lead}</p>' if lead else ''
    return f'''<div class="head{c} rv"><div class="t"><span class="eyebrow">{eyebrow}</span><h2 class="h2">{title}</h2>{lead_h}</div>{right}</div>'''

def section(inner, cls='', id=''):
    i = f' id="{id}"' if id else ''
    return f'<section class="sec {cls}"{i}><div class="wrap">{inner}</div></section>'

def header(active=''):
    def a(k, label, href):
        return f'<a href="{href}" class="{"on" if active==k else ""}">{label}</a>'
    prods = ''.join(f'<a href="{purl(p["slug"])}"><img src="{m(p["img"])}" alt="" loading="lazy"><span><b>{p["name"]}</b><small>{p["short"][:58]}{"…" if len(p["short"])>58 else ""}</small></span></a>' for p in PRODUCTS)
    sols = ''.join(f'<a href="{surl(s["slug"])}"><img src="{m(s["img"])}" alt="" loading="lazy"><span><b>{s["name"]}</b><small>{s["short"][:58]}{"…" if len(s["short"])>58 else ""}</small></span></a>' for s in SOLUTIONS)
    return f'''<header class="hdr" id="top"><div class="wrap">
<a class="logo" href="index.html" aria-label="Wimprove — inicio"><img class="l-light" src="{m("2021/08/logo-footer.svg")}" alt="Wimprove"><img class="l-dark" src="{m("2021/08/logo-wimprove.svg")}" alt=""></a>
<button class="burger" aria-label="Menú"><i></i><i></i></button>
<ul class="nav">
<li>{a("productos", "Productos"+CHEV, "productos.html")}<div class="mega">{prods}<a class="all" href="productos.html">Ver todos los productos {ARR2}</a></div></li>
<li>{a("soluciones", "Soluciones"+CHEV, "soluciones.html")}<div class="mega sm">{sols}<a class="all" href="soluciones.html">Ver todas las soluciones {ARR2}</a></div></li>
<li>{a("nosotros", "Nosotros", "nosotros.html")}</li>
<li>{a("servicios", "Servicios", "servicios.html")}</li>
<li class="navcta">{a("contacto", "Contáctanos", "contacto.html")}</li>
</ul></div></header>'''

def modal():
    return f'''<div class="modal" role="dialog" aria-modal="true" aria-label="Solicita información"><div class="box"><div class="form">
<button class="x" aria-label="Cerrar">×</button>
<img class="ico" src="{m("2021/08/caracteristica-1-f.svg")}" alt="">
<h4>Ingresa tus datos</h4><p class="sub">Un especialista de Wimprove se pondrá en contacto contigo.</p>
<form novalidate data-mailto="juan.gonzalez@mdybpo.com" data-subject="Solicitud de información — Wimprove">
<div class="fld"><input id="m-n" name="Nombre" placeholder=" " required><label for="m-n">Nombre *</label></div>
<div class="fld"><input id="m-t" name="Teléfono" type="tel" placeholder=" " required><label for="m-t">Número de teléfono *</label></div>
<div class="fld"><input id="m-e" name="Correo" type="email" placeholder=" " required><label for="m-e">Correo electrónico *</label></div>
<label class="chk"><input type="checkbox" name="acepto" required><span>Sí, acepto la <a href="privacidad.html">política de privacidad</a></span></label>
<button class="btn" type="submit">EMPECEMOS{ARR}</button>
<p class="note">* Para fines de calidad y por su seguridad la llamada puede ser grabada (voz)</p>
<div class="ok"><svg class="tick" viewBox="0 0 52 52"><circle cx="26" cy="26" r="24"/><path d="M15 27l8 8 14-16"/></svg><b>¡Gracias!</b><span>Se abrirá tu cliente de correo para enviar tu mensaje.</span></div>
</form></div></div></div>'''

def dock():
    return f'''<div class="dock"><div class="items">
<a class="it" href="{WA}" target="_blank" rel="noopener"><img src="{m("2021/10/Whatsapp-icon.svg")}" alt=""><span>WhatsApp</span></a>
<a class="it" href="https://api.whatsapp.com/send?phone=51989055238&text=Hola%21%20Estoy%20interesado%20en%20sus%20productos" target="_blank" rel="noopener"><img src="{m("2021/10/Whatsapp-icon.svg")}" alt=""><span>WhatsApp ventas</span></a>
<a class="it" href="#" data-modal><img src="{m("2021/10/Videollamada-icon.svg")}" alt=""><span>Videollamada</span></a>
<a class="it" href="#" data-modal><img src="{m("2021/10/Chat-web-icon.svg")}" alt=""><span>Chat web</span></a>
</div><button class="main" aria-label="Contacto rápido"><svg viewBox="0 0 24 24"><path d="M21 12a8 8 0 0 1-11.5 7.2L4 20.5l1.4-4.6A8 8 0 1 1 21 12z"/></svg></button></div>'''

def footer():
    pl = ''.join(f'<li><a href="{purl(p["slug"])}">{p["name"]}</a></li>' for p in PRODUCTS)
    sl = ''.join(f'<li><a href="{surl(s["slug"])}">{s["name"]}</a></li>' for s in SOLUTIONS)
    sv = ''.join(f'<li><a href="servicios.html#{s["id"]}">{s["name"]}</a></li>' for s in SERVICES)
    ppl = ''.join(f'<div><b>{n}</b>{t}<br><a href="mailto:{e}">{e}</a></div>' for n, t, e in OFFICES)
    fb = '<svg viewBox="0 0 24 24"><path d="M13.5 22v-8.2h2.8l.5-3.3h-3.3V8.4c0-.9.4-1.7 1.8-1.7h1.6V3.8S15.6 3.5 14.3 3.5c-2.7 0-4.4 1.6-4.4 4.5v2.5H7v3.3h2.9V22h3.6z"/></svg>'
    li = '<svg viewBox="0 0 24 24"><path d="M5.4 8.6H2v12.9h3.4V8.6zM3.7 2.9a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM21.9 14.4c0-3.5-1.9-5.1-4.4-5.1-2 0-2.9 1.1-3.4 1.9V8.6h-3.4c0 .9 0 12.9 0 12.9h3.4v-7.2c0-.4 0-.8.1-1.1.3-.8 1-1.6 2.2-1.6 1.5 0 2.1 1.2 2.1 2.9v7h3.4v-7.1z"/></svg>'
    return f'''<footer class="ftr"><div class="wrap">
<div class="top">
<div><img class="logo" src="{m("2021/08/logo-footer.svg")}" alt="Wimprove" loading="lazy"><p class="about-t">Soluciones BPO y Contact Center.</p>
<div class="soc"><a href="https://www.facebook.com/wimprove.oficial" target="_blank" rel="noopener" aria-label="Facebook">{fb}</a><a href="https://www.linkedin.com/company/wimprove-contact-center/?viewAsMember=true" target="_blank" rel="noopener" aria-label="LinkedIn">{li}</a></div>
<p style="margin-top:1.8em">{btn("SOLICITAR INFORMACIÓN", "#", "", "data-modal")}</p></div>
<div><h4>Productos</h4><ul>{pl}</ul></div>
<div><h4>Soluciones</h4><ul>{sl}</ul><h4 style="margin-top:2.2em">Servicios</h4><ul>{sv}</ul></div>
<div><h4>Nosotros</h4><ul><li><a href="nosotros.html">Quiénes somos</a></li><li><a href="nosotros.html">Casos de éxito</a></li><li><a href="contacto.html">Bolsa de trabajo</a></li><li><a href="privacidad.html">Política de Privacidad y Protección de Datos Personales</a></li></ul></div>
<div><h4>Contáctanos</h4><div class="ppl">{ppl}</div></div>
</div>
<div class="bot"><span>Copyright 2026 © Wimprove — Todos los derechos reservados.</span><a href="#top">Volver arriba ↑</a></div>
<div class="giant" aria-hidden="true">wimprove</div>
</div></footer>'''

def page(file, title, body, active='', hero='', desc=''):
    solid = '' if hero else ' solid'
    h = header(active).replace('class="hdr"', f'class="hdr{solid}"', 1)
    return f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} — Wimprove | Soluciones BPO y Contact Center</title>
<meta name="description" content="{desc or "Wimprove — Soluciones BPO y Contact Center. Soluciones tecnológicas estratégicas que operan en Latinoamérica."}">
<meta name="theme-color" content="#00212b">
<link rel="icon" href="{m("2021/09/favicon.png")}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@400;500;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
</head><body>
<div class="progress"></div>
<div class="wipe" aria-hidden="true"><img src="{m("2021/08/logo-footer.svg")}" alt=""></div>
{h}
<main>{body}</main>
{footer()}
{dock()}
{modal()}
<script src="assets/js/main.js"></script>
</body></html>'''

# ---------- reusable components ----------
def phero(crumbs, kicker, title, lead='', btns='', media='', one=False):
    cr = ' <span>/</span> '.join(f'<a href="{h}">{t}</a>' if h else f'<b style="color:#fff;font-weight:700">{t}</b>' for t, h in crumbs)
    lead_h = f'<p class="lead">{lead}</p>' if lead else ''
    btn_h = f'<div class="btns">{btns}</div>' if btns else ''
    med = f'<div class="media rv zoom">{media}</div>' if media else ''
    cls = ' one' if (one or not media) else ''
    return f'''<section class="phero dark"><div class="grid-bg"></div><i class="rh a"></i><i class="rh b"></i><div class="wrap"><div class="pin{cls}">
<div class="rv"><nav class="crumbs">{cr}</nav><h1>{title}</h1>{lead_h}{btn_h}</div>{med}</div></div></section>'''

def fgrid(items, cols='', icon=True, num=False, dark=False, plain=False):
    if plain: cols += ' plain'
    out = []
    for i, it in enumerate(items):
        ic = ''
        if icon and it[0]:
            ic = f'<div class="ic">{ico(it[0])}</div>' if '/' not in it[0] else f'<div class="ic"><img src="{m(it[0])}" alt="" loading="lazy"></div>'
        k = f'<span class="k">{i+1:02d}</span>' if num else ''
        out.append(f'<div class="fcard rv" style="--d:{(i%3)*.08:.2f}s">{ic}{k}<h3>{it[1]}</h3><p>{it[2]}</p></div>')
    return f'<div class="fgrid {cols}">{"".join(out)}</div>'

def faq(items):
    return '<div class="faq">' + ''.join(f'<div class="q rv"><button aria-expanded="false">{q}<i></i></button><div class="a"><p>{a}</p></div></div>' for q, a in items) + '</div>'

def stats(items, light=False):
    h = ''
    for v, suf, lbl in items:
        try:
            float(v); num = f'<span data-to="{v}">0</span>'
        except ValueError:
            num = v
        h += f'<div class="stat"><b>{num}<sup>{suf}</sup></b><span>{lbl}</span></div>'
    return f'<div class="stats{" l" if light else ""} rv">{h}</div>'

def form_block(title, sub, subject, mailto='juan.gonzalez@mdybpo.com', dark=False, msg=True, ident='f'):
    mg = f'<div class="fld"><textarea id="{ident}-m" name="Mensaje" placeholder=" "></textarea><label for="{ident}-m">Mensaje</label></div>' if msg else ''
    return f'''<div class="form rv"><h3>{title}</h3><p class="sub">{sub}</p>
<form novalidate data-mailto="{mailto}" data-subject="{subject}">
<div class="f2"><div class="fld"><input id="{ident}-n" name="Nombre" placeholder=" " required><label for="{ident}-n">Nombre *</label></div>
<div class="fld"><input id="{ident}-t" name="Teléfono" type="tel" placeholder=" " required><label for="{ident}-t">Número de teléfono *</label></div></div>
<div class="fld"><input id="{ident}-e" name="Correo" type="email" placeholder=" " required><label for="{ident}-e">Correo electrónico *</label></div>
{mg}
<label class="chk"><input type="checkbox" name="acepto" required><span>He leído y acepto la <a href="privacidad.html">Política de privacidad</a> de Wimprove</span></label>
<button class="btn" type="submit">Enviar{ARR}</button>
<div class="ok"><svg class="tick" viewBox="0 0 52 52"><circle cx="26" cy="26" r="24"/><path d="M15 27l8 8 14-16"/></svg><b>¡Gracias!</b><span>Se abrirá tu cliente de correo para enviar tu mensaje.</span></div></form></div>'''

def cta(title, text='', label='Contáctanos', href='contacto.html', modal=False):
    ex = 'data-modal' if modal else ''
    return f'''<section class="sec tight"><div class="wrap"><div class="cta rv"><i class="rh"></i><span class="eyebrow" style="color:var(--aqua)">Hablemos</span><h2>{title}</h2><p>{text}</p><div style="margin-top:2em">{btn(label, href, "", ex)}</div></div></div></section>'''

def other_products(exclude):
    cards = ''.join(f'''<a class="pcard rv" href="{purl(p["slug"])}"><div class="im"><img src="{m(p["img"])}" alt="{p["name"]}" loading="lazy"></div><div class="bd"><h3>{p["name"]}</h3><p>{p["short"]}</p><div class="go"><span>Conoce más</span><i>{ARR2}</i></div></div></a>''' for p in PRODUCTS if p['slug'] != exclude)
    return section(head('Otros productos', 'Te pueden interesar', right=f'<a class="link" href="productos.html">Ver todos {ARR2}</a>') + f'<div class="bento" style="grid-template-columns:repeat(4,1fr)">{cards}</div>', 'paper')

def other_solutions(exclude):
    cards = ''.join(f'''<a class="pcard rv" href="{surl(s["slug"])}"><div class="im"><img src="{m(s["img"])}" alt="{s["name"]}" loading="lazy"></div><div class="bd"><h3>{s["name"]}</h3><p>{s["short"]}</p><div class="go"><span>Conoce más</span><i>{ARR2}</i></div></div></a>''' for s in SOLUTIONS if s['slug'] != exclude)
    return section(head('Soluciones', 'Impulsamos tu negocio de manera eficaz', right=f'<a class="link" href="soluciones.html">Ver soluciones {ARR2}</a>') + f'<div class="bento">{cards}</div>', 'paper')

def yt(id, cap='Ver video'):
    return f'<div class="yt rv zoom" data-id="{id}"><img src="https://i.ytimg.com/vi/{id}/hqdefault.jpg" alt="Video" loading="lazy"><div class="play"><svg viewBox="0 0 24 24"><path d="M6 4l14 8-14 8z"/></svg></div><span class="cap">{cap}</span></div>'

def iaudit_promo():
    return f'''<section class="sec tight"><div class="wrap"><div class="promo rv"><img src="{m("2021/08/video.jpg")}" alt="" loading="lazy"><h3>Wi IAudit</h3>
<h2>¿Quieres mejorar cómo analizas la calidad de las llamadas en el call center?</h2><p style="color:rgba(255,255,255,.8);max-width:46ch;margin-bottom:2em">Convertirás la información de tus llamadas en una fuente de eficiencia y productividad.</p>{btn("Conoce Wi IAudit", purl("wi-iaudit"))}</div></div></section>'''
