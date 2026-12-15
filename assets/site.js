/* JRG Roofing — site behaviour */
(function () {
  'use strict';
  var d = document, root = d.documentElement, $ = function (s, c) { return (c || d).querySelector(s); }, $$ = function (s, c) { return [].slice.call((c || d).querySelectorAll(s)); };

  // To have enquiries emailed straight to the inbox, paste a Web3Forms access key here (web3forms.com).
  // While it is empty the form opens WhatsApp (or the visitor's email app) with the details filled in.
  var FORM_KEY = '4e29857d-fb0b-467f-b257-5e17e24e5cb8';
  var WA = '353852222047';
  var MAIL = 'info@jrgroofing.ie';
  var TEL = '<a href="tel:+353852222047">085 222 2047</a>';

  requestAnimationFrame(function () { root.classList.add('ready'); });

  /* ---- headline word reveal ---- */
  $$('.split-w').forEach(function (h) {
    var i = 0;
    (function walk(node) {
      [].slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var f = d.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function (w) {
            if (!w.trim()) { f.appendChild(d.createTextNode(w)); return; }
            var o = d.createElement('span'), s = d.createElement('span');
            o.className = 'w'; s.textContent = w; s.style.transitionDelay = (i++ * 55) + 'ms'; o.appendChild(s); f.appendChild(o);
          });
          node.replaceChild(f, n);
        } else if (n.nodeType === 1) walk(n);
      });
    })(h);
  });

  /* ---- header ---- */
  var hdr = $('#hdr'), burger = $('#burger');
  function onScroll() { if (hdr) hdr.classList.toggle('stuck', window.scrollY > 40); }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  if (burger) {
    burger.addEventListener('click', function () {
      var on = d.body.classList.toggle('menu-open'); burger.setAttribute('aria-expanded', on);
      var mn = $('#mnav'); if (mn && hdr) mn.style.top = hdr.offsetHeight + 'px';
    });
    $$('#mnav a').forEach(function (a) { a.addEventListener('click', function () { d.body.classList.remove('menu-open'); }); });
  }

  /* ---- reveal on scroll ---- */
  var rv = $$('.rv');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    rv.forEach(function (el) { io.observe(el); });
  } else rv.forEach(function (el) { el.classList.add('in'); });

  /* ---- hero parallax ---- */
  var bg = $('.hero-bg');
  if (bg && !matchMedia('(prefers-reduced-motion:reduce)').matches) {
    window.addEventListener('scroll', function () { var y = window.scrollY; if (y < 900) bg.style.translate = '0 ' + (y * 0.18) + 'px'; }, { passive: true });
  }

  /* ---- faq: one open at a time ---- */
  $$('.faq details').forEach(function (dt) {
    dt.addEventListener('toggle', function () { if (dt.open) $$('.faq details').forEach(function (o) { if (o !== dt) o.open = false; }); });
  });

  /* ---- lightbox ---- */
  var lb = $('#lb'), set = [], at = 0;
  function show(i) {
    at = (i + set.length) % set.length; $('img', lb).src = set[at].href; $('img', lb).alt = ($('img', set[at]) || {}).alt || '';
    $('.cnt', lb).textContent = set.length > 1 ? (at + 1) + ' / ' + set.length : '';
    $('.p', lb).style.display = $('.n', lb).style.display = set.length > 1 ? '' : 'none';
  }
  function open(list, i) { set = list; lb.classList.add('on'); d.body.style.overflow = 'hidden'; show(i); }
  function close() { lb.classList.remove('on'); d.body.style.overflow = ''; $('img', lb).src = ''; }
  if (lb) {
    $$('[data-lb]').forEach(function (g) {
      var list = $$('a', g);
      list.forEach(function (a, i) { a.addEventListener('click', function (e) { e.preventDefault(); open(list, i); }); });
    });
    $('.x', lb).addEventListener('click', close);
    $('.p', lb).addEventListener('click', function () { show(at - 1); });
    $('.n', lb).addEventListener('click', function () { show(at + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
    d.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('on')) return;
      if (e.key === 'Escape') close(); if (e.key === 'ArrowLeft') show(at - 1); if (e.key === 'ArrowRight') show(at + 1);
    });
    var sx = 0;
    lb.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', function (e) { var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) show(at + (dx < 0 ? 1 : -1)); });
  }

  /* ---- quote forms: name + phone required, +353 fixed in front of the phone box ---- */
  function valid(f) {
    var err = $('.err', f), nEl = f.elements.name, pEl = f.elements.phone, eEl = f.elements.email;
    [nEl, pEl, eEl].forEach(function (x) { if (x) x.classList.remove('bad'); });
    var n = nEl.value.trim().replace(/\s+/g, ' '), em = eEl ? eEl.value.trim() : '', dg = pEl.value.replace(/\D/g, '');
    if (dg.indexOf('00353') === 0) dg = dg.slice(5); else if (dg.indexOf('353') === 0 && dg.length > 10) dg = dg.slice(3);
    if (dg.charAt(0) === '0') dg = dg.slice(1);
    var okP = dg.length >= 7 && dg.length <= 9 && !/^(\d)\1+$/.test(dg);
    var bad = !/[A-Za-zÀ-ɏ]{2,}/.test(n) ? [nEl, 'Please enter your name.'] :
      !okP ? [pEl, 'Please enter your number after +353, e.g. 85 123 4567.'] :
      em && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em) ? [eEl, 'Please check your email address, or leave it blank.'] : null;
    if (bad) { bad[0].classList.add('bad'); err.textContent = bad[1]; err.classList.add('on'); bad[0].focus(); return null; }
    err.classList.remove('on');
    nEl.value = n; if (eEl) eEl.value = em;
    if (dg.length === 9) pEl.value = dg.replace(/^(\d{2})(\d{3})(\d{4})$/, '$1 $2 $3');
    var g = function (k) { return f.elements[k] && f.elements[k].value ? f.elements[k].value.trim() : ''; };
    return { name: n, phone: '+353 ' + pEl.value, email: em, area: g('area'), service: g('service'), message: g('message'), page: g('page') };
  }
  function lines(v) {
    var t = ['Hi JRG Roofing, I’d like a free quote.', 'Name: ' + v.name, 'Phone: ' + v.phone];
    if (v.email) t.push('Email: ' + v.email); if (v.area) t.push('Area: ' + v.area); if (v.service) t.push('Job: ' + v.service); if (v.message) t.push('Details: ' + v.message);
    return t.join('\n');
  }
  function toWa(v) { window.open('https://wa.me/' + WA + '?text=' + encodeURIComponent(lines(v)), '_blank', 'noopener'); }
  function toMail(v) { location.href = 'mailto:' + MAIL + '?subject=' + encodeURIComponent('Quote request from ' + v.name + (v.area ? ' in ' + v.area : '')) + '&body=' + encodeURIComponent(lines(v)); }

  $$('form[data-quote]').forEach(function (f) {
    var btn = $('button[type=submit]', f), label = $('span', btn), err = $('.err', f), alt = $('[data-alt]', f);
    if (FORM_KEY) { label.textContent = 'Send my free quote request'; if (alt) $('span', alt).textContent = 'or send it on WhatsApp instead'; }
    $$('input,select', f).forEach(function (x) { x.addEventListener('input', function () { x.classList.remove('bad'); }); });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      if (f.botcheck.value) return;
      var v = valid(f); if (!v) return;
      if (!FORM_KEY) { toWa(v); return; }
      var old = label.textContent; btn.disabled = true; label.textContent = 'Sending…';
      fetch('https://api.web3forms.com/submit', {
        method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ access_key: FORM_KEY, subject: 'New quote request from ' + v.name + (v.area ? ' in ' + v.area : '') + (v.service ? ' (' + v.service + ')' : ''), from_name: 'JRG Roofing website',
          name: v.name, phone: v.phone, email: v.email || undefined, area: v.area, service: v.service, details: v.message, page: v.page + ' – ' + location.href })
      }).then(function (r) { return r.json(); }).then(function (j) {
        if (!j.success) throw 0;
        var ok = d.createElement('p'); ok.className = 'sent'; ok.setAttribute('role', 'status');
        ok.textContent = 'Thanks ' + v.name.split(' ')[0] + ' – your request is sent. We’ll be in touch shortly.';
        f.parentNode.replaceChild(ok, f);
      }).catch(function () {
        err.innerHTML = 'Sorry, that didn’t send. Please call ' + TEL + ' or use WhatsApp.'; err.classList.add('on');
        btn.disabled = false; label.textContent = old;
      });
    });
    if (alt) alt.addEventListener('click', function () { var v = valid(f); if (!v) return; if (FORM_KEY) toWa(v); else toMail(v); });
  });

  /* hide the floating WhatsApp button while a quote form is on screen, so it never covers the form */
  if ('IntersectionObserver' in window) {
    var onScreen = new Set();
    var fio = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) onScreen.add(en.target); else onScreen.delete(en.target); });
      root.classList.toggle('fab-off', onScreen.size > 0);
    }, { threshold: 0.25 });
    $$('.qcard').forEach(function (c) { fio.observe(c); });
  }

  var yr = $('#yr'); if (yr) yr.textContent = new Date().getFullYear();
})();
