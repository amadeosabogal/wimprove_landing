# -*- coding: utf-8 -*-
import re, html
from lib import *

ICO_VIDEO = '<svg viewBox="0 0 24 24"><rect x="2" y="6" width="14" height="12" rx="3"/><path d="M16 10l6-3v10l-6-3"/></svg>'
ICO_CHAT = '<svg viewBox="0 0 24 24"><path d="M21 12a8 8 0 0 1-11.5 7.2L4 20.5l1.4-4.6A8 8 0 1 1 21 12z"/></svg>'

def home():
    # ---- hero
    sl = ''
    for i, s in enumerate(HERO_SLIDES):
        if s['video']:
            media = f'<div class="frame dk"><video muted loop playsinline preload="metadata" poster="{m(s["poster"])}"><source src="{m(s["video"])}" type="video/mp4"></video></div>'
        else:
            media = f'<div class="frame"><img src="{m(s["poster"])}" alt="{s["title"]}"></div>'
        c1, c2 = s['chip1'], s['chip2']
        sl += f'''<div class="slide{" on" if i==0 else ""}"><div class="txt"><span class="eyebrow" style="color:var(--aqua)">{s["kicker"]}</span><h1>{s["title"]}</h1><p>{s["text"]}</p>
<div class="btns">{btn("Conoce más", s["href"])}{btn("Hablar con un asesor", "#", "ghost", "data-modal")}</div></div>
<div class="media">{media}<div class="chip c1"><i>{ICO_VIDEO}</i><div><b>{c1[0]}</b>{c1[1]}</div></div><div class="chip c2"><i>{ICO_CHAT}</i><div><b>{c2[0]}</b>{c2[1]}</div></div></div></div>'''
    dots = ''.join('<button aria-label="Slide %d"><i></i></button>' % (i+1) for i in range(len(HERO_SLIDES)))
    hero = f'''<section class="hero"><div class="grid-bg"></div><i class="rh a"></i><i class="rh b"></i><i class="rh c"></i>
<div class="wrap"><div class="slides">{sl}</div></div>
<div class="hero-ui"><div class="wrap"><div class="dots">{dots}</div><div class="scroll"><i></i>Scroll</div></div></div></section>'''

    # ---- trust marquee
    logos = ''.join(f'<img src="{m("2024/07/"+b+".webp")}" alt="Cliente Wimprove" loading="lazy">' for b in BRANDS)
    trust = f'<div class="trust"><div class="lbl">Casos de éxito · Confían en Wimprove</div><div class="mq"><div class="tr">{logos*3}</div><div class="tr" aria-hidden="true">{logos*3}</div></div></div>'

    # ---- products bento
    cards = ''
    for i, p in enumerate(PRODUCTS):
        wide = i in (0, 1, 6, 7)
        cls = 'pcard rv' + (' wide h' if wide else '') + (' feat' if i == 0 else '')
        cards += f'''<a class="{cls}" href="{purl(p["slug"])}" style="--d:{(i%4)*.07:.2f}s"><div class="im"><span class="tag">{p["tag"]}</span><img src="{m(p["img"])}" alt="{p["name"]}" loading="lazy"></div>
<div class="bd"><h3>{p["name"]}</h3><p>{p["short"]}</p><div class="go"><span>Conoce más</span><i>{ARR2}</i></div></div></a>'''
    prods = section(head('Productos', 'Herramientas <span class="grad">tecnológicas</span>', 'Un ecosistema de software para operar, medir y automatizar tu centro de contacto.', right=btn('Ver todos', 'productos.html', 'line')) + f'<div class="bento">{cards}</div>', '', 'productos')

    # ---- solutions panels
    pn = ''
    for i, s in enumerate(SOLUTIONS):
        pn += f'''<a class="panel{" on" if i==0 else ""}" href="{surl(s["slug"])}"><img src="{m(s["img"])}" alt="{s["name"]}" loading="lazy"><span class="num">{i+1:02d}</span><span class="vt">{s["name"]}</span>
<div class="cnt"><h3>{s["name"]}</h3><p>{s["long"]}</p><span class="arrow-btn"><i>{ARR2}</i>Conoce más</span></div></a>'''
    sols = f'''<section class="sec dark mesh" id="soluciones"><div class="wrap">{head("Soluciones", "Impulsamos tu negocio de <span class='grad'>manera eficaz</span>", right=btn("Ver soluciones", "soluciones.html", "ghost"))}<div class="panels rv">{pn}</div></div></section>'''

    # ---- about
    flags = ''.join(f'<span class="flag"><img src="{m("2021/08/"+f+".svg")}" alt="">{n}</span>' for f, n in (('mexico', 'México'), ('colombia', 'Colombia'), ('peru', 'Perú')))
    about = section(f'''<div class="about"><div class="vis rv left"><div class="blob"></div><img src="{m("2021/08/Recurso-18-100.jpg")}" alt="Equipo Wimprove" loading="lazy"></div>
<div class="rv right"><span class="eyebrow">Nosotros</span><h2 class="h2" style="margin:.35em 0 .5em">Soluciones que operan en <span class="grad">Latinoamérica</span></h2>
<p class="lead">Nos dedicamos a generar servicios y soluciones tecnológicas estratégicas, generadoras de valor, mayores ingresos y una excelente experiencia para nuestros aliados. Nuestras soluciones operan en Latinoamérica, probadas con la rigurosidad de clientes de telecomunicaciones, banca, retail, etc.</p>
<div class="flags">{flags}</div>{btn("Conócenos", "nosotros.html", "dark")}</div></div>''', '')

    st = f'''<section class="sec tight dark"><div class="wrap">{stats([("2014","","Año en que iniciamos Wimprove"),("10","+","Años en desarrollo de software omnicanal"),("3","","Países con operaciones: Perú, Colombia y México"),("200,000","+","Videollamadas atendidas desde 2018")])}</div></section>'''.replace('data-to="200,000"', 'data-to="200000"')
    st = st.replace('<b>200,000<sup>', '<b><span data-to="200000">0</span><sup>').replace('<b>2014<sup>', '<b><span data-to="2014">0</span><sup>')

    # ---- services
    sv = ''.join(f'''<a class="scard rv" href="servicios.html#{s["id"]}" style="--d:{i*.1:.1f}s"><span class="n">0{i+1}</span><div class="ic">{ico(s["ico"])}</div><h3>{s["name"]}</h3><p>{s["text"]}</p><span class="link" style="margin-top:auto;position:relative">Ver más {ARR2}</span></a>''' for i, s in enumerate(SERVICES))
    svc = section(head('Servicios', 'Te acompañamos en <span class="grad">cada etapa</span>', center=True) + f'<div class="svc">{sv}</div>', 'paper', 'servicios')

    contact = f'''<section class="sec dark mesh"><div class="wrap"><div class="contact"><div class="rv"><span class="eyebrow">Contáctanos</span><h2 class="h2" style="margin:.35em 0 .5em;color:#fff">Contamos con todas las herramientas para hacer crecer tu empresa.</h2>
<p class="lead">Déjanos un mensaje y un especialista de Wimprove te contactará.</p></div>{form_block("¿Tienes dudas?", "Déjanos un mensaje", "Contacto desde wimprove.com", ident="h")}</div></div></section>'''

    return page('index.html', 'Inicio', hero + trust + prods + sols + about + st + svc + contact, active='', hero='1',
                desc='Wimprove — Soluciones BPO y Contact Center. Wi IAudit, WIXperiences, Wi Contact, chatbots y voicebots para Latinoamérica.')

def productos():
    cards = ''.join(f'''<a class="pcard rv" href="{purl(p["slug"])}" style="--d:{(i%4)*.07:.2f}s"><div class="im"><span class="tag">{p["tag"]}</span><img src="{m(p["img"])}" alt="{p["name"]}" loading="lazy"></div><div class="bd"><h3>{p["name"]}</h3><p>{p["short"]}</p><div class="go"><span>Conoce más</span><i>{ARR2}</i></div></div></a>''' for i, p in enumerate(PRODUCTS))
    body = phero([('Inicio', 'index.html'), ('Productos', '')], 'Productos', 'Herramientas <span class="grad">tecnológicas</span>', 'Un ecosistema de software para operar, medir y automatizar tu centro de contacto.') + section(f'<div class="bento" style="grid-template-columns:repeat(4,1fr)">{cards}</div>', 'paper') + cta('Contamos con todas las herramientas para hacer crecer tu empresa.')
    return page('productos.html', 'Productos', body, 'productos')

def soluciones():
    cards = ''.join(f'''<a class="pcard rv" href="{surl(s["slug"])}" style="--d:{(i%3)*.07:.2f}s"><div class="im"><img src="{m(s["img"])}" alt="{s["name"]}" loading="lazy"></div><div class="bd"><h3>{s["name"]}</h3><p>{s["short"]}</p><div class="go"><span>Conoce más</span><i>{ARR2}</i></div></div></a>''' for i, s in enumerate(SOLUTIONS))
    body = phero([('Inicio', 'index.html'), ('Soluciones', '')], 'Soluciones', 'Impulsamos tu negocio de <span class="grad">manera eficaz</span>') + section(f'<div class="bento" style="grid-template-columns:repeat(3,1fr)">{cards}</div>', 'paper') + cta('Contamos con todas las herramientas para hacer crecer tu empresa.')
    return page('soluciones.html', 'Soluciones', body, 'soluciones')

def nosotros():
    vals = [('Eficiencia', 'De la forma más eficiente y económica.'), ('Rapidez', 'Superamos la curva de aprendizaje rápido.'), ('Innovación', 'Desarrollo interno más la suma de soluciones accesibles de clase mundial.'),
            ('Sencillez', 'En el camino de uso y aprendizaje más sencillo y simple.'), ('Compromiso', 'Superar las expectativas del cliente.'), ('Calidad', 'Que sea percibido un servicio de alta calidad y clase mundial.')]
    vh = ''.join(f'<div class="val rv" style="--d:{(i%3)*.08:.2f}s"><div class="d"></div><h3>{t}</h3><p>{x}</p></div>' for i, (t, x) in enumerate(vals))
    flags = ''.join(f'<span class="flag"><img src="{m("2021/08/"+f+".svg")}" alt="">{n}</span>' for f, n in (('mexico', 'México'), ('colombia', 'Colombia'), ('peru', 'Perú')))
    story = section(f'''<div class="split"><div class="rv"><span class="eyebrow">Nosotros</span><h2 class="h2" style="margin:.35em 0 .6em">De la experiencia al <span class="grad">software</span></h2>
<p class="lead">Hoy en día, las aplicaciones de software deben estar a la altura de las necesidades de las empresas. Wimprove nace para desarrollar aplicaciones de software con el fin de asegurar la demanda de los usuarios.</p>
<p>Nuestro principal beneficio es hacer que los desarrollos de software estén a la medida de lo que requiere el negocio, con resultados visibles, responder a picos de demanda, asequibles y bajo coste. La actividad de las empresas necesita que sus herramientas tecnológicas se mantengan a pleno rendimiento, estén protegidas y supervisadas por un equipo preparado para solucionar cualquier eventualidad en el mínimo espacio de tiempo.</p></div>
<div class="pic rv right"><img src="{m("2021/08/nosotros-antes.jpg")}" alt="Equipo de contact center" loading="lazy"><img src="{m("2021/08/nosotros-despues.jpg")}" alt="Operación Wimprove" loading="lazy" style="margin-top:18px"></div></div>''')
    values = section(head('Valores', 'Lo que nos <span class="grad">define</span>', center=True) + f'<div class="vals">{vh}</div><div class="rv" style="text-align:center;margin-top:50px"><img src="{m("2021/08/figura-valores.png")}" alt="Valores Wimprove" style="margin-inline:auto;max-width:420px" loading="lazy"></div>', 'paper')
    why = f'''<section class="sec dark mesh"><div class="wrap"><div class="split"><div class="rv"><span class="eyebrow">¿Por qué Wimprove?</span><h2 class="h2" style="margin:.35em 0 .6em">Calidad reconocida en <span class="grad">Latinoamérica</span></h2>
<p class="lead">Wimprove es su mejor alternativa para soluciones BPO y Contact Center, nuestras soluciones operan en Latinoamérica, probadas con la rigurosidad de clientes de telecomunicaciones, banca, retail, etc.</p><div class="flags">{flags.replace("background:var(--paper)", "")}</div></div>
<div class="rv right"><p style="font-size:1.1rem">Wimprove es una organización con una visión global, dedicada a generar servicios y soluciones tecnológicas estratégicas, generadoras de valor, mayores ingresos y una excelente experiencia al ser sus aliados.</p>
<p style="font-size:1.1rem">En 2014 iniciamos WIMPROVE, lo hicimos con una firme convicción que nos ha permitido crecer y ganar confianza en México y el mundo, <b style="color:#fff">“Hacer más rentables a nuestros clientes.”</b> Contamos con la experiencia de tener operaciones en Perú, Colombia y México.</p></div></div></div></section>'''
    why = why.replace('class="flag"', 'class="flag" style="background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.18);color:#fff"')
    body = phero([('Inicio', 'index.html'), ('Nosotros', '')], 'Nosotros', 'De la experiencia <br>al <span class="grad">software</span>') + story + values + why + cta('Hagamos más rentable tu operación.')
    return page('nosotros.html', 'Nosotros', body, 'nosotros')

def servicios():
    blocks = ''
    for i, s in enumerate(SERVICES):
        rev = ' rev' if i % 2 else ''
        blocks += f'''<div class="split{rev}" id="{s["id"]}" style="padding:clamp(30px,4vw,60px) 0;scroll-margin-top:110px"><div class="rv"><span class="eyebrow">Servicio 0{i+1}</span><h2 class="h2" style="margin:.35em 0 .6em">{s["name"]}</h2><p class="lead">{s["text"]}</p></div>
<div class="rv zoom" style="display:grid;place-items:center"><div style="width:min(320px,70%);aspect-ratio:1;border-radius:var(--leaf);background:linear-gradient(145deg,var(--teal),var(--ink));display:grid;place-items:center;box-shadow:var(--shadow);position:relative;overflow:hidden"><i class="rh" style="width:300px;right:-100px;top:-100px;border-color:rgba(255,255,255,.2)"></i><div style="width:44%;aspect-ratio:1;background:#fff;border-radius:28%;display:grid;place-items:center">{ico(s["ico"],"big")}</div></div></div></div>'''
    body = phero([('Inicio', 'index.html'), ('Servicios', '')], 'Servicios', 'Te acompañamos en <span class="grad">cada etapa</span>') + section(blocks) + cta('Contacte con nosotros', 'Contamos con todas las herramientas para hacer crecer tu empresa.', 'Contactar ahora')
    return page('servicios.html', 'Servicios', body, 'servicios')

def contacto():
    info = f'''<div class="cinfo rv left"><div class="ci"><div class="ic"><img src="{m("2021/08/telefono-contactanos.svg")}" alt=""></div><div><b>Juan Gonzalez</b><a href="tel:+52812321838">(+52) 812321838</a></div></div>
<div class="ci"><div class="ic"><img src="{m("2021/08/mail-contactanos.svg")}" alt=""></div><div><b>Correo</b><a href="mailto:juan.gonzalez@mdybpo.com">juan.gonzalez@mdybpo.com</a></div></div>
<div class="ci"><div class="ic"><img src="{m("2021/08/direccion-contactanos.svg")}" alt=""></div><div><b>Dirección</b><span>Av. Ruiz Cortines 390, Mitras Centro, 64460 Monterrey, N.L., México</span></div></div>
<div class="ci"><div class="ic"><img src="{m("2021/08/telefono-contactanos.svg")}" alt=""></div><div><b>Johnny Torres</b><a href="tel:+51989005436">+51 989005436</a> · <a href="mailto:jtorres@wimprove.com">jtorres@wimprove.com</a></div></div></div>'''
    body = phero([('Inicio', 'index.html'), ('Contáctanos', '')], 'Contáctanos', '¿Tienes <span class="grad">dudas?</span>', 'Déjanos un mensaje') + section(f'<div class="contact">{info}{form_block("Déjanos un mensaje", "Completa el formulario y te responderemos a la brevedad.", "Contacto desde wimprove.com", ident="c")}</div>', 'paper')
    return page('contacto.html', 'Contáctanos', body, 'contacto')

def privacidad():
    raw = open('../_build/privacidad.txt', encoding='utf-8').read()
    return None  # se construye en build.py desde privacidad.txt
