# -*- coding: utf-8 -*-
"""Genera el sitio estático. Uso:  python3 _build/build.py  (desde wimprove-premium/)"""
import os, re, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import pages_main as M, pages_prod as P

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

def write(name, content):
    with open(os.path.join(ROOT, name), 'w', encoding='utf-8') as f:
        f.write(content)

def privacidad():
    paras = open(os.path.join(os.path.dirname(__file__), 'privacidad.txt'), encoding='utf-8').read().split('\n')
    out = ''
    for p in paras:
        p = p.strip()
        if not p: continue
        esc = html.escape(p, quote=False)
        if p.isupper() and len(p) < 90: out += f'<h3>{esc}</h3>'
        else: out += f'<p>{esc}</p>'
    body = phero([('Inicio', 'index.html'), ('Política de privacidad', '')], 'Legal', 'Política de Privacidad y <span class="grad">Protección de Datos Personales</span>') + section(f'<div class="legal rv">{out}</div>', 'paper')
    return page('privacidad.html', 'Política de Privacidad y Protección de Datos Personales', body, '')

pages = {
    'index.html': M.home(), 'productos.html': M.productos(), 'soluciones.html': M.soluciones(), 'nosotros.html': M.nosotros(),
    'servicios.html': M.servicios(), 'contacto.html': M.contacto(), 'privacidad.html': privacidad(),
    purl('wi-iaudit'): P.iaudit(), purl('wixperiences'): P.wixperiences(), purl('wicontact'): P.wicontact(), purl('chatbots'): P.chatbots(),
    purl('voicebots'): P.voicebots(), purl('wi-desk'): P.wi_desk(), purl('wi-mail'): P.wi_mail(), purl('wi-inteligence'): P.wi_inteligence(),
}
for s in SOLUTIONS: pages[surl(s['slug'])] = P.solution(s)

missing = set()
for name, c in pages.items():
    write(name, c)
    for a in re.findall(r'assets/media/[^"\') ]+', c):
        if not os.path.exists(os.path.join(ROOT, a)): missing.add(a)
    for h in re.findall(r'href="([a-z0-9\-]+\.html)', c):
        if h not in pages: missing.add('LINK ' + h)
print(len(pages), 'páginas generadas')
print('faltantes:', sorted(missing) or 'ninguno')
