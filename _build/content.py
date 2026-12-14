# -*- coding: utf-8 -*-
"""Contenido extraído de wimprove.com (mismos textos, mismos assets)."""

def m(p):  # ruta de asset: 2024/07/x.webp -> assets/media/2024_07_x.webp
    return 'assets/media/' + p.replace('/', '_')

PRODUCTS = [
    dict(slug='wi-iaudit', name='Wi IAudit', tag='Inteligencia Artificial',
         short='Procesamos tus llamadas, chats y emails con Inteligencia Artificial',
         img='2024/07/wi-iaudit-1.webp'),
    dict(slug='wixperiences', name='WIXperiences', tag='Videollamadas',
         short='Sistema de videollamadas para gestión con tus clientes',
         img='2022/04/landing-4.jpg'),
    dict(slug='wicontact', name='Wi Contact', tag='Omnicanal',
         short='Suite para Contact Centers de Calidad Omnicanal',
         img='2021/08/productos-wicontact.jpg'),
    dict(slug='wi-mail', name='Wi Mail', tag='Correo',
         short='Sistema de medición de atención de cuentas de correo corporativas.',
         img='2021/08/productos-mail.jpg'),
    dict(slug='wi-inteligence', name='Wi Inteligence', tag='Data',
         short='Integración de información a través de un almacén de datos.',
         img='2021/08/productos-inteligence.jpg'),
    dict(slug='wi-desk', name='Wi Desk', tag='CRM',
         short='Administración interacciones omnicanal.',
         img='2021/08/productos-crm.jpg'),
    dict(slug='chatbots', name='Chatbots', tag='Mensajería',
         short='Respuesta con mensajes estructurados.',
         img='2021/08/productos-chatbot.jpg'),
    dict(slug='voicebots', name='Voicebots', tag='Voz',
         short='Programa informático para mantener una conversación.',
         img='2021/08/productos-voicebot.jpg'),
]

SOLUTIONS = [
    dict(slug='atencion-al-cliente', name='Atención al cliente',
         short='Entregamos al cliente una experiencia única de atención',
         long='Entregamos al cliente una experiencia única de atención con el objetivo primordial de resolver las necesidades del cliente',
         img='2021/08/atencion-cliente.jpg', icon='2021/08/atencion-cliente.svg'),
    dict(slug='cobranza', name='Cobranza',
         short='Recuperación de clientes en cartera vencida',
         long='Recuperación de clientes en cartera vencida, rescatar ese ingreso y mantener a tus clientes satisfechos.',
         img='2021/08/cobranza-1.jpg', icon='2021/08/cobranza-f.svg'),
    dict(slug='telemarketing', name='Telemarketing',
         short='Atendemos de manera directa con medios de comunicación efectivos',
         long='Atendemos de manera directa con medios de comunicación efectivos, contactando a tus clientes potenciales',
         img='2021/08/telemarketing-1.jpg', icon='2021/08/cobranza-f.svg'),
    dict(slug='helpdesk', name='Helpdesk',
         short='Prestar servicios con la posibilidad de gestionar y solucionar',
         long='Es un conjunto de recursos tecnológicos y humanos, para prestar servicios con la posibilidad de gestionar y solucionar',
         img='2021/08/helpdesk-1.jpg', icon='2021/08/caracteristica-2-f.svg'),
    dict(slug='telemedicina', name='Telemedicina',
         short='Es la mejor opción para solucionar muchos vacíos en el Sistema Sanitario',
         long='Se ha implementado hace 6 años en MiConsultorioya, 80% de las visitas al Doctor son enfermedades de primer contacto.',
         img='2021/08/telemedicina-1.jpg', icon='2021/08/caracteristica-3-f.svg'),
]

SERVICES = [
    dict(id='entrenamiento', ico='cap', name='Entrenamiento', icon='2021/08/servicio-1-f.svg',
         text='Tenemos una herramienta llamada Wi Learning, en ella podemos configurar una serie de materiales para el entrenamiento sobre la plataforma y la operación de nuestros agentes, supervisores y ejecutivos.'),
    dict(id='desarrollo', ico='code', name='Servicios de desarrollo', icon='2021/08/servicio-2-f.svg',
         text='Podemos personalizar nuestra plataforma de acuerdo a sus necesidades, integrarlos con CRMs, incluyen profesionales con mucha experiencia en el negocio, que facilitan al usuario generar valor a su solicitud. Para ello usamos metodologías ágiles para una entrega y un control de cambios supervisados por el cliente.'),
    dict(id='tecnico', ico='lifebuoy', name='Soporte técnico', icon='2021/08/servicio-3-f.svg',
         text='Por el canal que más se adecue a tu operación, nosotros te acompañamos en el soporte para tener una continuidad en el servicio, con ingenieros empáticos con tu negocio. Nuestro equipo cuenta con personal las 24 horas del día, los 7 días de la semana y está dedicado a su éxito continuo.'),
]

BRANDS = ['marca-1', 'marca-2', 'marca-3', 'marca-4', 'marca-5']  # los '-1' eran duplicados exactos

HERO_SLIDES = [
    dict(kicker='WI XPERIENCES', title='Sistema de atención mediante videollamada',
         text='Wi Xperiences es un aplicativo orientado a atender kioscos virtuales o insertar en landing page sistemas de atención mediante videollamada.',
         href='producto-wixperiences.html', video='2022/11/20221123-Wimprove-video-slider-1.mp4', poster='2024/07/slider-1-foto.webp',
         chip1=('+200,000', 'videollamadas atendidas desde 2018'), chip2=('Multicanal', 'Web · QR · tótem · kiosco')),
    dict(kicker='WISA', title='Reduzca sus costos automatizando procesos con la inteligencia artificial',
         text='Herramienta innovadora diseñada para llevar su operación al siguiente nivel.',
         href='producto-wi-iaudit.html', video='2024/07/video-wi-iaudit.mp4', poster='2024/07/slider-3-foto.webp',
         chip1=('Wi IAudit', 'Procesa llamadas, chats y emails con IA'), chip2=('100%', 'de interacciones evaluadas')),
    dict(kicker='WI INTELIGENCE', title='Convierta su centro de contacto en un centro de experiencia al cliente',
         text='Automatización, Eficiencia y Mejora Continua',
         href='producto-wi-inteligence.html', video=None, poster='2024/07/slider-4-foto.webp',
         chip1=('24/7', 'Operación continua'), chip2=('Omnicanal', 'Voz · chat · email · video')),
]

OFFICES = [
    ('Juan Gonzalez', '+52 18123218385', 'juan.gonzalez@mdybpo.com'),
    ('Johnny Torres', '+51 989005436', 'jtorres@wimprove.com'),
]
