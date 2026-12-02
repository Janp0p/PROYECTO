/**
 * MOTOVERSE GTA — main.js
 * Lógica frontend: navbar, acordeones, countdown, animaciones
 */

document.addEventListener('DOMContentLoaded', () => {

  /* ────────────────────────────────────────────
     1. NAVBAR — sticky scroll + hamburguesa
  ──────────────────────────────────────────── */
  const navbar   = document.querySelector('.navbar');
  const toggle   = document.querySelector('.navbar__toggle');
  const menu     = document.querySelector('.navbar__menu');

  // Clase "scrolled" al bajar la página
  window.addEventListener('scroll', () => {
    navbar.classList.toggle('scrolled', window.scrollY > 60);
    scrollTopBtn.classList.toggle('visible', window.scrollY > 400);
  });

  // Menú hamburguesa (móvil)
  if (toggle && menu) {
    toggle.addEventListener('click', () => {
      menu.classList.toggle('open');
      toggle.setAttribute('aria-expanded', menu.classList.contains('open'));
    });

    // Cierra menú al hacer clic en un enlace
    menu.querySelectorAll('a').forEach(link => {
      link.addEventListener('click', () => menu.classList.remove('open'));
    });
  }

  // Marcar enlace activo
  const currentPath = window.location.pathname;
  document.querySelectorAll('.navbar__link').forEach(link => {
    if (link.getAttribute('href') === currentPath) {
      link.classList.add('active');
    }
  });

  /* ────────────────────────────────────────────
     2. ACORDEONES (desplegables de categorías)
  ──────────────────────────────────────────── */
  document.querySelectorAll('.accordion__header').forEach(header => {
    header.addEventListener('click', () => {
      const body    = header.nextElementSibling;
      const isOpen  = header.classList.contains('active');

      // Cierra todos
      document.querySelectorAll('.accordion__header').forEach(h => {
        h.classList.remove('active');
        if (h.nextElementSibling) h.nextElementSibling.classList.remove('open');
      });

      // Si estaba cerrado, ábrelo
      if (!isOpen) {
        header.classList.add('active');
        body.classList.add('open');
      }
    });
  });

  /* ────────────────────────────────────────────
     3. BARRAS DE VELOCIDAD ANIMADAS
  ──────────────────────────────────────────── */
  function animateSpeedBars() {
    document.querySelectorAll('.speed-bar__fill').forEach(fill => {
      const target = fill.dataset.speed || '0';
      fill.style.width = target + '%';
    });
  }

  // Trigger cuando la sección es visible
  const speedSection = document.querySelector('.speed-bar');
  if (speedSection) {
    const obs = new IntersectionObserver(entries => {
      entries.forEach(e => { if (e.isIntersecting) { animateSpeedBars(); obs.disconnect(); } });
    }, { threshold: 0.3 });
    obs.observe(speedSection);
  }

  /* ────────────────────────────────────────────
     4. REVEAL ON SCROLL
  ──────────────────────────────────────────── */
  const revealEls = document.querySelectorAll('.reveal');
  if (revealEls.length) {
    const revealObs = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (e.isIntersecting) {
          e.target.classList.add('visible');
          revealObs.unobserve(e.target);
        }
      });
    }, { threshold: 0.15 });

    revealEls.forEach(el => revealObs.observe(el));
  }

  /* ────────────────────────────────────────────
     5. BOTÓN SCROLL TOP
  ──────────────────────────────────────────── */
  const scrollTopBtn = document.querySelector('.scroll-top');
  if (scrollTopBtn) {
    scrollTopBtn.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  /* ────────────────────────────────────────────
     6. COUNTDOWN PREVENTA
     Modifica la fecha objetivo (targetDate) según necesites
  ──────────────────────────────────────────── */
  const cdEl = document.getElementById('countdown');
  if (cdEl) {
    // ── PERSONALIZA LA FECHA DE PREVENTA ──
    const targetDate = new Date('2027-01-01T00:00:00');

    function updateCountdown() {
      const now  = new Date();
      const diff = targetDate - now;

      if (diff <= 0) {
        cdEl.innerHTML = '<span style="color:var(--color-primary);font-family:var(--font-title);font-size:1.5rem;">¡PREVENTA ACTIVA!</span>';
        return;
      }

      const days    = Math.floor(diff / (1000 * 60 * 60 * 24));
      const hours   = Math.floor((diff / (1000 * 60 * 60)) % 24);
      const minutes = Math.floor((diff / (1000 * 60)) % 60);
      const seconds = Math.floor((diff / 1000) % 60);

      const pad = n => String(n).padStart(2, '0');

      cdEl.innerHTML = `
        <div class="countdown-unit">
          <span class="countdown-unit__num">${pad(days)}</span>
          <span class="countdown-unit__label">Días</span>
        </div>
        <div class="countdown-unit">
          <span class="countdown-unit__num">${pad(hours)}</span>
          <span class="countdown-unit__label">Horas</span>
        </div>
        <div class="countdown-unit">
          <span class="countdown-unit__num">${pad(minutes)}</span>
          <span class="countdown-unit__label">Min</span>
        </div>
        <div class="countdown-unit">
          <span class="countdown-unit__num">${pad(seconds)}</span>
          <span class="countdown-unit__label">Seg</span>
        </div>
      `;
    }

    updateCountdown();
    setInterval(updateCountdown, 1000);
  }

  /* ────────────────────────────────────────────
     7. LAZY LOAD IMÁGENES (fallback elegante)
  ──────────────────────────────────────────── */
  document.querySelectorAll('img[data-src]').forEach(img => {
    const io = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (e.isIntersecting) {
          img.src = img.dataset.src;
          img.removeAttribute('data-src');
          io.disconnect();
        }
      });
    });
    io.observe(img);
  });

  /* ────────────────────────────────────────────
     8. TOOLTIPS SIMPLES (atributo data-tooltip)
  ──────────────────────────────────────────── */
  document.querySelectorAll('[data-tooltip]').forEach(el => {
    el.style.position = 'relative';
    el.addEventListener('mouseenter', () => {
      const tip = document.createElement('div');
      tip.className = 'tooltip-popup';
      tip.textContent = el.dataset.tooltip;
      tip.style.cssText = `
        position:absolute; bottom:calc(100% + 8px); left:50%; transform:translateX(-50%);
        background:#1c1c2e; border:1px solid var(--color-border); color:var(--color-text);
        padding:4px 10px; border-radius:4px; font-size:.75rem; white-space:nowrap;
        z-index:999; pointer-events:none; box-shadow:0 4px 12px rgba(0,0,0,.4);
      `;
      el.appendChild(tip);
    });
    el.addEventListener('mouseleave', () => {
      el.querySelector('.tooltip-popup')?.remove();
    });
  });

});

