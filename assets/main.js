// Diálogo Interior · web. Sin librerías.
(function () {
  'use strict';

  var IOS = 'https://apps.apple.com/app/id6762490880';
  var ANDROID = 'https://play.google.com/store/apps/details?id=com.dialogointerior.app';
  var IOS_REVIEW = IOS + '?action=write-review';
  var ANDROID_REVIEW = ANDROID + '&showAllReviews=true';

  // ---------- Sistema del visitante ----------
  var ua = navigator.userAgent || '';
  var isIOS = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  var isAndroid = /Android/.test(ua);
  var root = document.documentElement;
  if (isIOS) root.classList.add('is-ios');
  if (isAndroid) root.classList.add('is-android');

  // "Descargar" va directo a la tienda en el celular; en compu baja a #descargar.
  if (isIOS || isAndroid) {
    var store = isIOS ? IOS : ANDROID;
    document.querySelectorAll('[data-store]').forEach(function (a) {
      a.href = store;
      a.target = '_blank';
      a.rel = 'noopener';
    });
    document.querySelectorAll('[data-review]').forEach(function (a) {
      a.href = isIOS ? IOS_REVIEW : ANDROID_REVIEW;
      a.target = '_blank';
      a.rel = 'noopener';
    });
  }

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hasIO = 'IntersectionObserver' in window;

  // ---------- Luz del día: se subraya al entrar en pantalla ----------
  var luces = document.querySelectorAll('.luz');
  if (!hasIO || reduceMotion) {
    luces.forEach(function (el) { el.classList.add('is-lit'); });
  } else {
    var luzIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          var el = e.target;
          // pequeña pausa para que se vea el gesto del resaltador
          setTimeout(function () { el.classList.add('is-lit'); }, 250);
          luzIO.unobserve(el);
        }
      });
    }, { rootMargin: '0px 0px -15% 0px' });
    luces.forEach(function (el) { luzIO.observe(el); });
  }

  // ---------- Header con borde al hacer scroll ----------
  var header = document.querySelector('.site-header');
  var onScroll = function () {
    header.classList.toggle('is-scrolled', window.scrollY > 8);
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // ---------- Barra de descarga fija (celular) ----------
  // Aparece cuando los botones del hero salen de pantalla y se esconde en el cierre.
  var bar = document.getElementById('dl-bar');
  var heroStores = document.getElementById('hero-stores');
  var final = document.getElementById('descargar');
  if (bar && heroStores && final && hasIO) {
    var heroGone = false;
    var finalVisible = false;
    var update = function () {
      bar.classList.toggle('is-visible', heroGone && !finalVisible);
    };
    new IntersectionObserver(function (entries) {
      var e = entries[0];
      heroGone = !e.isIntersecting && e.boundingClientRect.top < 0;
      update();
    }).observe(heroStores);
    new IntersectionObserver(function (entries) {
      finalVisible = entries[0].isIntersecting;
      update();
    }).observe(final);
  }

  // ---------- Carruseles: puntos de progreso ----------
  var galleries = document.querySelectorAll('[data-gallery]');
  galleries.forEach(function (list, gi) {
    var dots = document.querySelector('[data-dots-for="' + gi + '"]');
    if (!dots) return;
    var items = Array.prototype.slice.call(list.children);
    var buttons = items.map(function (item, i) {
      var b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', 'Ir a la tarjeta ' + (i + 1) + ' de ' + items.length);
      b.addEventListener('click', function () {
        list.scrollTo({
          left: item.offsetLeft - items[0].offsetLeft,
          behavior: reduceMotion ? 'auto' : 'smooth'
        });
      });
      dots.appendChild(b);
      return b;
    });
    var setActive = function (idx) {
      buttons.forEach(function (b, i) {
        if (i === idx) b.setAttribute('aria-current', 'true');
        else b.removeAttribute('aria-current');
      });
    };
    setActive(0);
    if (!hasIO) return;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) setActive(items.indexOf(e.target));
      });
    }, { root: list, threshold: 0.6 });
    items.forEach(function (it) { io.observe(it); });
  });

  // ---------- Preguntas: una abierta por vez ----------
  var faqs = document.querySelectorAll('.faq details');
  faqs.forEach(function (d) {
    d.addEventListener('toggle', function () {
      if (!d.open) return;
      faqs.forEach(function (o) { if (o !== d) o.open = false; });
    });
  });
})();
