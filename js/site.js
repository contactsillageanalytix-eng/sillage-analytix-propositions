/* Sillage-Analytix · comportements communs
   - menu mobile accessible (inert quand fermé, Échap, retour du focus)
   - apparition du héros au premier affichage
   - vidéo d'ambiance chargée après le premier affichage, seulement si l'appareil s'y prête
   - mises en pause hors écran */
(() => {
  const RM = matchMedia('(prefers-reduced-motion: reduce)');
  const SA = window.SA = window.SA || {};
  SA.reducedMotion = () => RM.matches;

  /* ---------- menu mobile ---------- */
  const menu = document.getElementById('menu');
  const burger = document.getElementById('burger');
  if (menu && burger) {
    const close = menu.querySelector('.menu-close');
    const setOpen = open => {
      menu.classList.toggle('is-open', open);
      menu.inert = !open;
      burger.setAttribute('aria-expanded', String(open));
      document.documentElement.style.overflow = open ? 'hidden' : '';
      (open ? menu.querySelector('a, button') : burger).focus({ preventScroll: true });
    };
    menu.inert = true;
    burger.addEventListener('click', () => setOpen(true));
    close && close.addEventListener('click', () => setOpen(false));
    menu.addEventListener('click', e => { if (e.target.closest('a')) setOpen(false); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && menu.classList.contains('is-open')) setOpen(false); });
    matchMedia('(min-width: 1024px)').addEventListener('change', e => { if (e.matches && menu.classList.contains('is-open')) setOpen(false); });
  }

  /* ---------- apparition ---------- */
  requestAnimationFrame(() => requestAnimationFrame(() => {
    document.querySelectorAll('[data-reveal-root]').forEach(el => el.classList.add('is-in'));
  }));

  /* ---------- visibilité : pause des animations hors écran ---------- */
  SA.whenVisible = (el, cb) => {
    if (!('IntersectionObserver' in window)) return cb(true);
    new IntersectionObserver(([e]) => cb(e.isIntersecting), { threshold: 0 }).observe(el);
  };
  document.querySelectorAll('[data-anim-scope]').forEach(el => {
    SA.whenVisible(el, v => el.classList.toggle('is-paused', !v));
  });

  /* ---------- vidéo d'ambiance ---------- */
  SA.ambientVideo = (video, { sources, onPlay } = {}) => {
    if (!video || RM.matches) return;
    const c = navigator.connection || {};
    if (c.saveData || /(^|-)2g$|^3g$/.test(c.effectiveType || '')) return;
    const start = () => {
      const px = video.getBoundingClientRect().width * Math.min(devicePixelRatio || 1, 2);
      const size = px > 1100 ? 1600 : 960;
      for (const s of sources(size)) { const el = document.createElement('source'); el.src = s.src; el.type = s.type; video.append(el); }
      video.muted = true; video.playsInline = true; video.loop = true; video.preload = 'auto';
      video.addEventListener('playing', () => { video.classList.add('is-playing'); onPlay && onPlay(); }, { once: true });
      video.load();
      let visible = true;
      const sync = () => { if (visible && !document.hidden) video.play().catch(() => {}); else video.pause(); };
      SA.whenVisible(video, v => { visible = v; sync(); });
      document.addEventListener('visibilitychange', sync);
    };
    const idle = window.requestIdleCallback || (cb => setTimeout(cb, 200));
    if (document.readyState === 'complete') idle(start, { timeout: 1500 });
    else addEventListener('load', () => idle(start, { timeout: 1500 }), { once: true });
  };

  /* point d'une image en object-fit: cover → coordonnées dans l'élément */
  SA.coverPoint = (el, natW, natH, fx, fy, posX = .5, posY = .5) => {
    const r = el.getBoundingClientRect();
    const s = Math.max(r.width / natW, r.height / natH);
    const w = natW * s, h = natH * s;
    return { x: (r.width - w) * posX + fx * w, y: (r.height - h) * posY + fy * h, scale: s };
  };
})();
