/* ETS Les Jeunes Bâtisseurs — interactions & motion design (sans dépendance) */
(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const desktop = window.matchMedia('(min-width: 1200px)');
  const header = document.querySelector('.header');

  /* 1. En-tête : transparent → anthracite après 80 px, se cache en descendant, réapparaît en remontant */
  let lastY = 0;
  const onScrollHeader = () => {
    const y = window.scrollY;
    if (!header) return;
    header.classList.toggle('is-solid', y > 80 || header.dataset.solid === 'true');
    if (!document.body.classList.contains('menu-open')) {
      header.classList.toggle('is-hidden', y > 600 && y > lastY + 4);
      if (y < lastY - 4) header.classList.remove('is-hidden');
    }
    lastY = y;
  };

  /* 2. Menu mobile plein écran */
  const burger = document.querySelector('.burger');
  burger && burger.addEventListener('click', () => {
    const open = document.body.classList.toggle('menu-open');
    burger.setAttribute('aria-expanded', open);
    document.body.style.overflow = open ? 'hidden' : '';
  });
  document.querySelectorAll('.mobile-menu a').forEach(a => a.addEventListener('click', () => {
    document.body.classList.remove('menu-open'); document.body.style.overflow = '';
  }));

  /* 3. Révélation au scroll avec décalage (stagger) automatique pour les groupes */
  document.querySelectorAll('[data-stagger]').forEach(group => {
    const step = parseInt(group.dataset.stagger || '80', 10);
    [...group.querySelectorAll(':scope > [data-reveal]')].forEach((el, i) => el.style.setProperty('--delay', `${i * step}ms`));
  });
  const io = new IntersectionObserver(entries => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -12% 0px', threshold: 0.12 });
  document.querySelectorAll('[data-reveal]').forEach(el => reduce ? el.classList.add('is-in') : io.observe(el));

  /* 4. Parallaxe légère (desktop uniquement, max ±28 px) */
  const px = [...document.querySelectorAll('[data-parallax]')];
  const parallax = () => {
    if (reduce || !desktop.matches) { px.forEach(el => el.style.transform = ''); return; }
    const vh = window.innerHeight;
    px.forEach(el => {
      const r = el.parentElement.getBoundingClientRect();
      if (r.bottom < 0 || r.top > vh) return;
      const progress = (r.top + r.height / 2 - vh / 2) / (vh / 2 + r.height / 2); // -1 … 1
      const max = parseFloat(el.dataset.parallax || '28');
      el.style.transform = `translate3d(0, ${(-progress * max).toFixed(1)}px, 0)`;
    });
  };

  /* 5. Section « Notre méthode » : défilement horizontal piloté par le scroll vertical */
  const proc = document.querySelector('.process');
  const track = proc && proc.querySelector('.process__track');
  const bar = proc && proc.querySelector('.process__bar');
  const sizeProcess = () => {
    if (!proc) return;
    if (!desktop.matches || reduce) { proc.style.height = ''; track.style.transform = ''; return; }
    const dist = track.scrollWidth - window.innerWidth + 64;
    proc.style.height = `${window.innerHeight + Math.max(dist, 0)}px`;
  };
  const processScroll = () => {
    if (!proc || !desktop.matches || reduce) return;
    const r = proc.getBoundingClientRect();
    const total = proc.offsetHeight - window.innerHeight;
    const p = Math.min(Math.max(-r.top / total, 0), 1);
    const dist = track.scrollWidth - window.innerWidth + 64;
    track.style.transform = `translate3d(${(-p * dist).toFixed(1)}px,0,0)`;
    bar && bar.style.setProperty('--p', p.toFixed(3));
  };

  /* Boucle rAF unique pour tous les effets liés au scroll */
  let ticking = false;
  const onScroll = () => {
    if (ticking) return; ticking = true;
    requestAnimationFrame(() => { onScrollHeader(); parallax(); processScroll(); waFloat(); ticking = false; });
  };
  const wa = document.querySelector('.wa-float');
  const waFloat = () => wa && wa.classList.toggle('show', window.scrollY > window.innerHeight * 0.6);
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', () => { sizeProcess(); onScroll(); });
  sizeProcess(); onScroll();

  /* 6. Galerie : carrousel rond 3D (adaptation du RoundCarousel d'OriginKit) + filtres + visionneuse */
  const rc = document.querySelector('[data-rc]');
  const lb = document.querySelector('.lightbox');
  if (rc) {
    const d = rc.dataset, num = (k, v) => (d[k] !== undefined ? parseFloat(d[k]) : v);
    const cfg = {
      w: num('width', 300), h: num('height', 300), spacing: num('spacing', 3), speed: num('speed', 7),
      dir: d.direction === 'left' ? -1 : 1, tilt: num('tilt', -7), radius: num('radius', 22),
      innerDim: num('innerDim', 3.5), perspective: num('perspective', 3000), drag: d.drag !== 'false', sens: num('sensitivity', 5),
    };
    const stage = rc.querySelector('.rc__stage'), ring = rc.querySelector('.rc__ring');
    const capT = rc.querySelector('.rc__cap b'), capS = rc.querySelector('.rc__cap small'), count = rc.querySelector('.rc__count');
    stage.style.perspective = cfg.perspective + 'px';
    rc.style.setProperty('--rc-r', cfg.radius + 'px');
    rc.style.setProperty('--rc-dim', (1 - 1 / cfg.innerDim).toFixed(3)); // 3.5 → face intérieure à ~29 % de luminosité

    // Le HTML sert de source : on lit les cartes une fois, puis on reconstruit l'anneau à chaque filtre
    const tpl = [...ring.children].map(el => ({ el, cat: el.dataset.cat, title: el.dataset.title, tag: el.dataset.tag }));
    const MIN = 8; // en dessous, on répète les photos pour garder un vrai cylindre
    let items = [], cards = [], n = 0, step = 0, R = 0, w = cfg.w, h = cfg.h;
    let offY = 0, angle = 0, vel = 0, target = null, holdUntil = 0, hover = false, visible = true, front = -1;

    const layout = () => {
      const s = Math.min(1, (stage.clientWidth * 0.62) / cfg.w);
      w = Math.round(cfg.w * s); h = Math.round(cfg.h * s);
      rc.style.setProperty('--rc-w', w + 'px'); rc.style.setProperty('--rc-h', h + 'px');
      R = Math.max((w + cfg.spacing) / (2 * Math.tan(Math.PI / n)), w * 0.6);
      cards.forEach((c, i) => c.style.transform = `rotateY(${-i * step}deg) translateZ(${R.toFixed(1)}px)`);
      // l'inclinaison décale l'avant et l'arrière de l'anneau : on recentre et on ajuste la hauteur de la scène
      const lift = R * Math.sin(Math.abs(cfg.tilt) * Math.PI / 180);
      offY = Math.sign(cfg.tilt) * lift * 0.5;
      stage.style.height = Math.round(h * 1.12 + lift + 48) + 'px';
    };
    const build = filter => {
      items = tpl.filter(t => filter === 'all' || t.cat === filter);
      const reps = Math.max(1, Math.ceil(MIN / items.length));
      ring.textContent = ''; cards = [];
      for (let r = 0; r < reps; r++) items.forEach((it, k) => {
        const c = r === 0 ? it.el : it.el.cloneNode(true);
        c.dataset.k = k; ring.appendChild(c); cards.push(c);
      });
      n = cards.length; step = 360 / n; angle = 0; vel = 0; target = null; front = -1;
      layout(); render(true);
    };
    const frontIndex = () => ((Math.round(angle / step) % n) + n) % n; // la carte i est placée à -i·pas : elle arrive au centre quand l'anneau tourne
    const render = force => {
      ring.style.transform = `translateY(${offY.toFixed(1)}px) translateZ(${(-R).toFixed(1)}px) rotateX(${cfg.tilt}deg) rotateY(${angle.toFixed(3)}deg)`;
      const f = frontIndex();
      if (f === front && !force) return;
      front = f;
      cards.forEach((c, i) => { c.classList.toggle('is-front', i === f); c.tabIndex = i === f ? 0 : -1; });
      const it = items[+cards[f].dataset.k];
      capT.textContent = it.title; capS.textContent = it.tag;
      count.textContent = `${String(+cards[f].dataset.k + 1).padStart(2, '0')} / ${String(items.length).padStart(2, '0')}`;
    };
    const goTo = i => { // amène la carte i (ou la plus proche copie) au centre
      const base = i * step, k = Math.round((angle - base) / 360);
      target = base + k * 360; vel = 0; holdUntil = performance.now() + 3500;
      if (reduce) { angle = target; target = null; render(); }
    };

    // Boucle d'animation : rotation automatique + inertie après le glisser + aimantation des boutons
    let last = performance.now(), dragging = false;
    const tick = now => {
      const dt = Math.min(now - last, 64) / 1000; last = now;
      if (visible && !dragging && !(lb && lb.classList.contains('open'))) {
        if (target !== null) {
          angle += (target - angle) * Math.min(1, dt * 7);
          if (Math.abs(target - angle) < 0.05) { angle = target; target = null; }
        } else if (Math.abs(vel) > 0.5) {
          angle += vel * dt; vel *= Math.pow(0.04, dt); // inertie (~1 s)
        } else if (!reduce && now > holdUntil) {
          angle += cfg.dir * cfg.speed * (hover ? 0.35 : 1) * dt;
        }
        render();
      }
      requestAnimationFrame(tick);
    };

    // Glisser (souris + tactile)
    let sx = 0, sy = 0, lx = 0, lt = 0, moved = 0, axis = null;
    const degPerPx = () => (180 / Math.PI / R) * (cfg.sens / 5);
    if (cfg.drag) {
      stage.addEventListener('pointerdown', e => {
        if (e.button !== 0) return;
        dragging = true; axis = null; moved = 0; target = null; vel = 0;
        sx = lx = e.clientX; sy = e.clientY; lt = performance.now();
      });
      window.addEventListener('pointermove', e => {
        if (!dragging) return;
        const dx = e.clientX - lx, now = performance.now();
        if (!axis) { // sur mobile, un geste vertical garde le défilement de la page
          if (Math.abs(e.clientX - sx) + Math.abs(e.clientY - sy) < 6) return;
          axis = Math.abs(e.clientX - sx) > Math.abs(e.clientY - sy) ? 'x' : 'y';
          if (axis === 'x') rc.classList.add('is-dragging');
        }
        if (axis !== 'x') { dragging = false; return; }
        moved += Math.abs(dx);
        angle += dx * degPerPx();
        vel = 0.8 * vel + 0.2 * (dx * degPerPx()) / Math.max((now - lt) / 1000, 0.001);
        lx = e.clientX; lt = now; render();
      });
      const end = () => {
        if (!dragging) return;
        dragging = false; rc.classList.remove('is-dragging');
        if (performance.now() - lt > 80) vel = 0;
        vel = Math.max(-720, Math.min(720, vel)); holdUntil = performance.now() + 1200;
      };
      window.addEventListener('pointerup', end); window.addEventListener('pointercancel', end);
    }
    stage.addEventListener('mouseenter', () => hover = true);
    stage.addEventListener('mouseleave', () => hover = false);
    rc.querySelector('.rc__prev').addEventListener('click', () => goTo(frontIndex() - 1));
    rc.querySelector('.rc__next').addEventListener('click', () => goTo(frontIndex() + 1));
    stage.addEventListener('keydown', e => {
      if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') {
        e.preventDefault(); goTo(frontIndex() + (e.key === 'ArrowRight' ? 1 : -1));
        requestAnimationFrame(() => cards[frontIndex()].focus({ preventScroll: true }));
      }
    });
    new IntersectionObserver(([en]) => visible = en.isIntersecting).observe(rc);
    document.addEventListener('visibilitychange', () => { last = performance.now(); });

    // Visionneuse : clic sur une carte (sans glisser) → plein écran ; la navigation fait aussi tourner l'anneau
    let idx = 0;
    const lbImg = lb && lb.querySelector('img'), lbCap = lb && lb.querySelector('.lb-cap');
    const show = i => {
      idx = (i + items.length) % items.length; const it = items[idx], im = it.el.querySelector('img');
      lbImg.src = im.src; lbImg.alt = im.alt; lbCap.textContent = it.title;
      goTo(idx);
    };
    ring.addEventListener('click', e => {
      const c = e.target.closest('.rc__card');
      if (!c || moved > 6) { moved = 0; return; }
      if (!lb) return;
      show(+c.dataset.k); lb.classList.add('open'); lb.querySelector('.lb-close').focus();
    });
    if (lb) {
      lb.querySelector('.lb-close').addEventListener('click', () => lb.classList.remove('open'));
      lb.querySelector('.lb-prev').addEventListener('click', () => show(idx - 1));
      lb.querySelector('.lb-next').addEventListener('click', () => show(idx + 1));
      lb.addEventListener('click', e => { if (e.target === lb) lb.classList.remove('open'); });
      document.addEventListener('keydown', e => {
        if (!lb.classList.contains('open')) return;
        if (e.key === 'Escape') lb.classList.remove('open');
        if (e.key === 'ArrowLeft') show(idx - 1);
        if (e.key === 'ArrowRight') show(idx + 1);
      });
    }

    // Filtres : fondu, reconstruction de l'anneau, réapparition
    const chips = document.querySelectorAll('.chip');
    chips.forEach(c => c.addEventListener('click', () => {
      if (c.classList.contains('active')) return;
      chips.forEach(x => x.classList.remove('active')); c.classList.add('active');
      ring.classList.add('is-swapping');
      setTimeout(() => { build(c.dataset.filter); ring.classList.remove('is-swapping'); }, reduce ? 0 : 300);
    }));

    window.addEventListener('resize', () => { layout(); render(true); });
    build('all');
    requestAnimationFrame(tick);
  }

  /* 6 bis. Compteurs : défilent de 1 jusqu'à la valeur quand ils apparaissent à l'écran */
  const fmt = new Intl.NumberFormat('fr-FR');
  const counters = [...document.querySelectorAll('[data-count]')];
  const runCount = el => {
    const end = parseInt(el.dataset.count, 10), dur = 2600, t0 = performance.now();
    const step = now => {
      const p = Math.min((now - t0) / dur, 1), e = 1 - Math.pow(1 - p, 3); // compte de 1 au nombre, ralentit à la fin
      el.textContent = fmt.format(Math.max(1, Math.round(1 + (end - 1) * (p === 1 ? 1 : e))));
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  if (reduce) counters.forEach(el => el.textContent = fmt.format(+el.dataset.count));
  else {
    counters.forEach(el => el.textContent = '1');
    const cio = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { runCount(e.target); cio.unobserve(e.target); } }), { threshold: 0.6 });
    counters.forEach(el => cio.observe(el));
  }

  /* 7. Transition de page (fondu 180 ms) pour les liens internes */
  const fade = document.querySelector('.page-fade');
  document.querySelectorAll('a[href$=".html"]').forEach(a => a.addEventListener('click', e => {
    if (reduce || e.metaKey || e.ctrlKey) return;
    e.preventDefault(); fade.classList.add('on');
    setTimeout(() => location.href = a.href, 180);
  }));
  window.addEventListener('pageshow', () => fade && fade.classList.remove('on'));

  /* 8. Formulaire de devis : confirmation claire */
  const form = document.querySelector('form.form');
  form && form.addEventListener('submit', e => {
    e.preventDefault();
    form.querySelector('.success').hidden = false;
    form.querySelector('.success').animate([{ opacity: 0, transform: 'translateY(8px)' }, { opacity: 1, transform: 'none' }], { duration: 400, easing: 'cubic-bezier(.16,1,.3,1)' });
  });

  /* Outils de capture (dossier de design) : ?freeze=ms fige l'intro, ?reveal=all affiche tout */
  const q = new URLSearchParams(location.search);
  if (q.has('reveal')) document.documentElement.classList.add('freeze-reveal');
  if (q.has('freeze')) document.getAnimations().forEach(a => { a.pause(); a.currentTime = +q.get('freeze'); });
})();
