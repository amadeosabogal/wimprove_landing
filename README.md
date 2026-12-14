# Wimprove — rediseño premium

Sitio estático (HTML + CSS + JS, sin dependencias) con el **mismo contenido** de wimprove.com y un diseño nuevo.

## Ver el sitio
Abrir `index.html` en el navegador, o servir la carpeta:

```bash
python3 -m http.server 5173
```

## Estructura
- `index.html`, `productos.html`, `soluciones.html`, `nosotros.html`, `servicios.html`, `contacto.html`, `blog.html`, `privacidad.html`
- `producto-*.html` (8) y `solucion-*.html` (5): una página por producto/solución del sitio original
- `assets/css/style.css`, `assets/js/main.js`: sistema de diseño e interacciones
- `assets/media/`: las 148 imágenes, SVG y los 3 videos descargados del sitio original
- `_build/`: generador (Python 3). Los textos viven en `_build/content.py` y `_build/pages_*.py`.
  Para regenerar tras editar: `python3 _build/build.py`

## Sistema de diseño
- Colores de marca: naranja `#FF5B00`, azul petróleo `#003748`, aqua `#59BBC6` / `#00BFCB`
- Tipografía: Red Hat Display (la misma del sitio original)
- Motivo: el rombo del logo, usado en formas, bordes y bullets

## Pendiente para producción
- Los formularios abren el cliente de correo (`mailto:`); conectar a un backend/CRM para envío real.
- Se quitó el blog (no tenía entradas en el sitio original).
- Google Tag Manager (GTM-M8TRV5QH) del sitio original no se incluyó.
