/* Wimprove premium — interactions (vanilla JS, no dependencies) */
(function () {
  var d = document, de = d.documentElement, body = d.body;
  de.classList.add('js');
  var $ = function (s, c) { return (c || d).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };

  /* header state + progress bar */
  var hdr = $('.hdr'), bar = $('.progress');
  function onScroll() {
    var y = window.scrollY || de.scrollTop;
    if (hdr) hdr.classList.toggle('stuck', y > 40);
    if (bar) bar.style.width = (y / Math.max(1, de.scrollHeight - innerHeight) * 100) + '%';
  }
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* mobile menu */
  var burger = $('.burger');
  if (burger) {
    burger.addEventListener('click', function () { body.classList.toggle('menu'); });
    $$('.nav a').forEach(function (a) { a.addEventListener('click', function () { body.classList.remove('menu'); }); });
  }

  /* reveal on scroll */
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: .12, rootMargin: '0px 0px -6% 0px' }) : null;
  $$('.rv').forEach(function (el) { io ? io.observe(el) : el.classList.add('in'); });

  /* counters */
  function count(el) {
    var to = parseFloat(el.dataset.to), dec = (el.dataset.to.split('.')[1] || '').length, t0 = null, dur = 1800;
    function f(t) {
      if (!t0) t0 = t; var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 4);
      var v = to * e; el.textContent = dec ? v.toFixed(dec) : Math.round(v).toLocaleString('en-US');
      if (p < 1) requestAnimationFrame(f);
    }
    requestAnimationFrame(f);
  }
  var cio = 'IntersectionObserver' in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { count(e.target); cio.unobserve(e.target); } });
  }, { threshold: .6 }) : null;
  $$('[data-to]').forEach(function (el) { cio ? cio.observe(el) : (el.textContent = el.dataset.to); });

  /* hero slider */
  var slides = $$('.slide'), dots = $$('.dots button'), cur = 0, timer;
  function go(i) {
    cur = (i + slides.length) % slides.length;
    slides.forEach(function (s, k) {
      s.classList.toggle('on', k === cur);
      var v = $('video', s); if (v) { k === cur ? v.play().catch(function () {}) : v.pause(); }
    });
    dots.forEach(function (b, k) { b.classList.remove('on', 'done'); void b.offsetWidth; if (k < cur) b.classList.add('done'); if (k === cur) b.classList.add('on'); });
    clearTimeout(timer); timer = setTimeout(function () { go(cur + 1); }, 7000);
  }
  if (slides.length) {
    dots.forEach(function (b, k) { b.addEventListener('click', function () { go(k); }); });
    go(0);
  }

  /* solution panels */
  var panels = $$('.panel');
  panels.forEach(function (p) {
    function act() { panels.forEach(function (o) { o.classList.toggle('on', o === p); }); }
    p.addEventListener('mouseenter', function () { if (matchMedia('(min-width:901px)').matches) act(); });
    p.addEventListener('click', function (e) { if (!p.classList.contains('on')) { e.preventDefault(); act(); } });
  });

  /* tabs */
  $$('.tabset').forEach(function (set) {
    var tabs = $$('.tab', set), panes = $$('.tpane', set);
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () {
        tabs.forEach(function (x, k) { x.classList.toggle('on', k === i); });
        panes.forEach(function (x, k) { x.classList.toggle('on', k === i); });
      });
    });
  });

  /* faq */
  $$('.q').forEach(function (q) {
    var b = $('button', q), a = $('.a', q);
    b.addEventListener('click', function () {
      var open = q.classList.toggle('open');
      a.style.maxHeight = open ? a.scrollHeight + 'px' : 0;
      b.setAttribute('aria-expanded', open);
    });
  });

  /* lite youtube */
  $$('.yt[data-id]').forEach(function (y) {
    y.addEventListener('click', function () {
      y.innerHTML = '<iframe src="https://www.youtube.com/embed/' + y.dataset.id + '?autoplay=1&rel=0" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen title="Video Wimprove"></iframe>';
    }, { once: true });
  });

  /* dock */
  var dock = $('.dock');
  if (dock) $('.main', dock).addEventListener('click', function () { dock.classList.toggle('open'); });

  /* modal */
  var modal = $('.modal');
  function openModal(e) { if (e) e.preventDefault(); if (modal) { modal.classList.add('open'); if (dock) dock.classList.remove('open'); } }
  $$('[data-modal]').forEach(function (a) { a.addEventListener('click', openModal); });
  if (modal) {
    modal.addEventListener('click', function (e) { if (e.target === modal || e.target.classList.contains('x')) modal.classList.remove('open'); });
    addEventListener('keydown', function (e) { if (e.key === 'Escape') modal.classList.remove('open'); });
  }

  /* forms: validación en vivo + mailto (no hay backend en la versión estática) */
  function fieldOk(inp) {
    var v = inp.value.trim();
    if (inp.required && !v) return 'Este campo es obligatorio';
    if (v && inp.type === 'email' && !/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(v)) return 'Escribe un correo válido';
    if (v && inp.type === 'tel' && v.replace(/\D/g, '').length < 7) return 'Escribe un teléfono válido';
    return '';
  }
  function mark(inp) {
    var f = inp.closest('.fld'); if (!f) return true;
    var msg = fieldOk(inp), err = f.querySelector('small.err');
    f.classList.toggle('invalid', !!msg); f.classList.toggle('valid', !msg && !!inp.value.trim());
    if (msg) { if (!err) { err = d.createElement('small'); err.className = 'err'; f.appendChild(err); } err.textContent = msg; }
    else if (err) err.remove();
    return !msg;
  }
  $$('form[data-mailto]').forEach(function (f) {
    var fields = $$('input:not([type=checkbox]), textarea', f);
    fields.forEach(function (inp) {
      inp.addEventListener('blur', function () { if (inp.value || inp.dataset.t) { inp.dataset.t = 1; mark(inp); } });
      inp.addEventListener('input', function () { if (inp.dataset.t) mark(inp); });
    });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = null;
      fields.forEach(function (inp) { inp.dataset.t = 1; if (!mark(inp) && !bad) bad = inp; });
      var chk = $('input[type=checkbox]', f), chkWrap = chk && chk.closest('.chk');
      if (chk) { chkWrap.classList.toggle('invalid', !chk.checked); if (!chk.checked && !bad) bad = chk; }
      var box = f.closest('.form');
      if (bad) { box.classList.remove('shake'); void box.offsetWidth; box.classList.add('shake'); bad.focus(); return; }
      var fd = new FormData(f), lines = [];
      fd.forEach(function (v, k) { if (v && k !== 'acepto') lines.push(k + ': ' + v); });
      var subj = encodeURIComponent(f.dataset.subject || 'Solicitud de información — Wimprove');
      box.classList.add('sent');
      setTimeout(function () { location.href = 'mailto:' + f.dataset.mailto + '?subject=' + subj + '&body=' + encodeURIComponent(lines.join('\n')); }, 900);
    });
    $$('input[type=checkbox]', f).forEach(function (c) { c.addEventListener('change', function () { c.closest('.chk').classList.remove('invalid'); }); });
  });

  /* subtle tilt on cards (desktop pointer only) */
  if (matchMedia('(hover:hover) and (pointer:fine)').matches) {
    $$('.tilt').forEach(function (el) {
      el.addEventListener('mousemove', function (e) {
        var r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
        el.style.transform = 'perspective(900px) rotateY(' + x * 6 + 'deg) rotateX(' + -y * 6 + 'deg)';
      });
      el.addEventListener('mouseleave', function () { el.style.transform = ''; });
    });
  }

  /* ===== v5: títulos palabra por palabra, parallax, botones magnéticos, transición de página ===== */
  var reduce = matchMedia('(prefers-reduced-motion:reduce)').matches;

  function splitWords(el) {
    el.setAttribute('aria-label', el.textContent.replace(/\s+/g, ' ').trim());
    var i = 0;
    (function walk(node, inGrad) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var frag = d.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function (p) {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(d.createTextNode(' ')); return; }
            var w = d.createElement('span'); w.className = 'w'; w.setAttribute('aria-hidden', 'true');
            var s = d.createElement('span'); s.textContent = p; s.style.setProperty('--i', i++);
            if (inGrad) s.className = 'grad';
            w.appendChild(s); frag.appendChild(w);
          });
          node.replaceChild(frag, n);
        } else if (n.nodeType === 1 && n.tagName !== 'BR') {
          var g = inGrad || n.classList.contains('grad');
          walk(n, g);
          if (n.classList.contains('grad')) n.classList.add('grad-split');
        }
      });
    })(el, false);
  }
  if (!reduce && 'IntersectionObserver' in window) {
    var wio = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('words-in'); wio.unobserve(e.target); } });
    }, { threshold: .35 });
    $$('.h2, .phero h1').forEach(function (el) { splitWords(el); el.classList.add('words'); wio.observe(el); });
  }

  /* parallax suave en imágenes grandes (usa la propiedad `translate`, no choca con las animaciones) */
  var par = $$('.split .pic, .about .vis, .accel, .cpimg');
  if (par.length && !reduce) {
    var ticking = false;
    var run = function () {
      ticking = false;
      if (innerWidth < 901) { par.forEach(function (el) { el.style.translate = ''; }); return; }
      par.forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.bottom < -100 || r.top > innerHeight + 100) return;
        var c = r.top + r.height / 2 - innerHeight / 2;
        el.style.translate = '0 ' + Math.max(-36, Math.min(36, -c * .07)).toFixed(1) + 'px';
      });
    };
    addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(run); } }, { passive: true });
    addEventListener('resize', run); run();
  }

  /* botones magnéticos (solo con mouse) */
  if (matchMedia('(hover:hover) and (pointer:fine)').matches && !reduce) {
    $$('.btn').forEach(function (b) {
      b.addEventListener('mousemove', function (e) {
        var r = b.getBoundingClientRect();
        b.style.translate = ((e.clientX - r.left - r.width / 2) * .18).toFixed(1) + 'px ' + ((e.clientY - r.top - r.height / 2) * .28).toFixed(1) + 'px';
      });
      b.addEventListener('mouseleave', function () { b.style.translate = ''; });
    });
  }

  /* transición entre páginas: telón petróleo */
  addEventListener('pageshow', function (e) { if (e.persisted) body.classList.remove('leaving'); });
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
    var h = a.getAttribute('href');
    if (!h || h.charAt(0) === '#' || a.target === '_blank' || a.hasAttribute('download') || /^(mailto:|tel:|https?:|whatsapp:)/i.test(h) || a.hasAttribute('data-modal')) return;
    if (reduce) return;
    e.preventDefault(); body.classList.add('leaving');
    setTimeout(function () { location.href = a.href; }, 520);
  });
})();
