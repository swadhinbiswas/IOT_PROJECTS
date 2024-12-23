/* ============================================================
   IoT Projects Portfolio — interactive front-end
   ============================================================ */
(() => {
  'use strict';

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const hasGSAP = typeof window.gsap !== 'undefined';
  const hasScrollTrigger = hasGSAP && typeof window.ScrollTrigger !== 'undefined';
  if (hasScrollTrigger) gsap.registerPlugin(ScrollTrigger);

  let projects = [];
  let currentFilter = 'all';
  let currentView = 'grid';
  let panzoomInstance = null;
  let lastFocused = null;

  /* ---------------- Data ---------------- */
  async function loadProjects() {
    try {
      const res = await fetch('projects.json');
      if (!res.ok) throw new Error(res.status);
      const data = await res.json();
      projects = data.projects || [];
    } catch (err) {
      console.error('Could not load projects.json', err);
      projects = [];
    }
  }

  /* ---------------- Icons ---------------- */
  function refreshIcons() {
    if (window.lucide && typeof window.lucide.createIcons === 'function') {
      window.lucide.createIcons();
    }
  }

  /* ---------------- Toast ---------------- */
  let toastTimer;
  function toast(message) {
    const el = $('#toast');
    el.textContent = message;
    el.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove('show'), 2200);
  }

  /* ---------------- Reveal on scroll ---------------- */
  function setupReveal() {
    const items = $$('.reveal');
    if (!('IntersectionObserver' in window) || reduceMotion) {
      items.forEach(el => el.classList.add('visible'));
      return;
    }
    const io = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('visible');
        io.unobserve(entry.target);
      });
    }, { threshold: .12, rootMargin: '0px 0px -40px 0px' });
    items.forEach(el => io.observe(el));
    // Failsafe: never leave content hidden if the observer is throttled.
    setTimeout(() => items.forEach(el => el.classList.add('visible')), 1800);
  }

  /* ---------------- Hero animations ---------------- */
  function setupHero() {
    const words = ['Automate.', 'Monitor.', 'Protect.', 'Build.'];
    let i = 0;
    const el = $('#rotateWord');
    if (el && !reduceMotion) {
      setInterval(() => {
        i = (i + 1) % words.length;
        el.style.opacity = '0';
        setTimeout(() => { el.textContent = words[i]; el.style.opacity = '1'; }, 260);
      }, 2800);
    }

    // Visibility-critical hero motion is CSS-driven. GSAP is used only for parallax.
    if (hasScrollTrigger && !reduceMotion) {
      gsap.to('.hero-visual img', {
        yPercent: -8, ease: 'none',
        scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true }
      });
    }

    // Stat counters use timers (not the GSAP ticker) so they always finish.
    $$('#heroStats strong').forEach(node => {
      const target = parseInt(node.dataset.count, 10) || 0;
      if (reduceMotion) { node.textContent = target; return; }
      const start = Date.now();
      const tick = () => {
        const progress = Math.min(1, (Date.now() - start) / 1100);
        node.textContent = Math.round(target * (1 - Math.pow(1 - progress, 3)));
        if (progress < 1) setTimeout(tick, 28);
        else node.textContent = target;
      };
      tick();
    });
  }

  /* ---------------- Particle network canvas ---------------- */
  function setupNetwork() {
    const canvas = $('#network');
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    let w = 0, h = 0, particles = [], raf;
    const light = () => document.documentElement.dataset.theme === 'light';

    function resize() {
      w = canvas.width = window.innerWidth;
      h = canvas.height = window.innerHeight;
      const count = w < 700 ? 24 : 58;
      particles = Array.from({ length: count }, () => ({
        x: Math.random() * w, y: Math.random() * h,
        vx: (Math.random() - .5) * .25, vy: (Math.random() - .5) * .25,
        r: Math.random() * 1.6 + .6
      }));
    }

    function draw() {
      ctx.clearRect(0, 0, w, h);
      const dot = light() ? 'rgba(15,23,42,.16)' : 'rgba(148,163,184,.30)';
      const line = light() ? 'rgba(14,165,233,.10)' : 'rgba(56,189,248,.13)';
      particles.forEach(p => {
        p.x += p.vx; p.y += p.vy;
        if (p.x < 0 || p.x > w) p.vx *= -1;
        if (p.y < 0 || p.y > h) p.vy *= -1;
        ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
        ctx.fillStyle = dot; ctx.fill();
      });
      for (let a = 0; a < particles.length; a++) {
        for (let b = a + 1; b < particles.length; b++) {
          const dx = particles[a].x - particles[b].x;
          const dy = particles[a].y - particles[b].y;
          const d2 = dx * dx + dy * dy;
          if (d2 < 15000) {
            ctx.beginPath();
            ctx.moveTo(particles[a].x, particles[a].y);
            ctx.lineTo(particles[b].x, particles[b].y);
            ctx.strokeStyle = line; ctx.lineWidth = .7; ctx.stroke();
          }
        }
      }
      if (!reduceMotion) raf = requestAnimationFrame(draw);
    }

    resize(); draw();
    window.addEventListener('resize', () => { cancelAnimationFrame(raf); resize(); draw(); });
  }

  /* ---------------- Navigation ---------------- */
  function setupNav() {
    const menuBtn = $('#menuBtn');
    const links = $('#navLinks');
    menuBtn?.addEventListener('click', () => {
      const open = links.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', String(open));
    });
    links?.addEventListener('click', e => {
      if (e.target.tagName === 'A') { links.classList.remove('open'); menuBtn?.setAttribute('aria-expanded', 'false'); }
    });

    const sections = $$('main section[id]');
    if ('IntersectionObserver' in window) {
      const io = new IntersectionObserver(entries => {
        entries.forEach(entry => {
          if (!entry.isIntersecting) return;
          $$('.nav-links a').forEach(a => a.classList.toggle('active', a.getAttribute('href') === `#${entry.target.id}`));
        });
      }, { rootMargin: '-40% 0px -55% 0px' });
      sections.forEach(s => io.observe(s));
    }

    // Scroll progress line in the nav
    if (hasScrollTrigger) {
      const bar = document.createElement('div');
      bar.style.cssText = 'position:absolute;left:0;bottom:0;height:2px;width:0;background:linear-gradient(90deg,#38bdf8,#a78bfa);';
      $('#nav').appendChild(bar);
      gsap.to(bar, { width: '100%', ease: 'none', scrollTrigger: { start: 0, end: 'max', scrub: .3 } });
    }
  }

  /* ---------------- Theme ---------------- */
  function setupTheme() {
    const saved = localStorage.getItem('iot-theme');
    if (saved) document.documentElement.dataset.theme = saved;
    updateIcon();
    $('#themeToggle')?.addEventListener('click', () => {
      const next = document.documentElement.dataset.theme === 'light' ? 'dark' : 'light';
      document.documentElement.dataset.theme = next;
      localStorage.setItem('iot-theme', next);
      updateIcon();
      setupNetwork();
    });
    function updateIcon() {
      const btn = $('#themeToggle');
      if (!btn) return;
      btn.innerHTML = `<i data-lucide="${document.documentElement.dataset.theme === 'light' ? 'sun' : 'moon'}"></i>`;
      refreshIcons();
    }
  }

  /* ---------------- Project catalog ---------------- */
  function filteredProjects() {
    const q = ($('#searchInput')?.value || '').toLowerCase().trim();
    return projects.filter(p => {
      let matchFilter = true;
      if (currentFilter === 'wokwi') matchFilter = !!p.wokwi;
      else if (currentFilter !== 'all') matchFilter = p.family === currentFilter;
      const haystack = [p.title, p.platform, p.description, ...p.tags, ...p.components].join(' ').toLowerCase();
      return matchFilter && (!q || haystack.includes(q));
    });
  }

  function renderProjects() {
    const grid = $('#projectGrid');
    const list = filteredProjects();
    grid.innerHTML = '';
    grid.classList.toggle('list', currentView === 'list');
    $('#emptyState').hidden = list.length > 0;

    list.forEach((p, idx) => {
      const card = document.createElement('article');
      card.className = 'project-card';
      card.tabIndex = 0;
      card.setAttribute('role', 'button');
      card.setAttribute('aria-label', `Open ${p.title} details`);
      card.innerHTML = `
        <div class="card-thumb">
          <img src="${p.card}" alt="${p.title} card" loading="lazy">
          <div class="card-badges">
            <span class="badge">${p.platform}</span>
            ${p.wokwi ? '<span class="badge wokwi">Wokwi</span>' : '<span></span>'}
          </div>
        </div>
        <div class="card-body">
          <div class="card-num">PROJECT ${p.id}</div>
          <h3 class="card-title">${p.title}</h3>
          <p class="card-desc">${p.description}</p>
          <div class="card-tags">${p.tags.slice(0, 3).map(t => `<span class="tag">${t}</span>`).join('')}</div>
          <div class="card-foot">
            <button class="btn btn-primary btn-sm" data-open="${p.id}"><i data-lucide="maximize-2"></i> Open</button>
            <button class="btn btn-ghost btn-sm" data-play="${p.id}"><i data-lucide="play"></i> Watch</button>
          </div>
        </div>`;
      card.addEventListener('click', e => {
        if (e.target.closest('[data-play]')) openModal(p, 'video');
        else if (e.target.closest('[data-open]')) openModal(p, 'overview');
        else openModal(p, 'overview');
      });
      card.addEventListener('keydown', e => {
        if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); openModal(p, 'overview'); }
      });
      card.style.animation = `cardIn .55s cubic-bezier(.2,.8,.2,1) ${(idx % 6) * 55}ms`;
      grid.appendChild(card);
    });
    refreshIcons();
  }

  function setupFilters() {
    $$('#filters .chip').forEach(chip => chip.addEventListener('click', () => {
      $$('#filters .chip').forEach(c => c.classList.remove('active'));
      chip.classList.add('active');
      currentFilter = chip.dataset.filter;
      renderProjects();
    }));
    $('#searchInput')?.addEventListener('input', renderProjects);
    $$('.view-toggle [data-view]').forEach(btn => btn.addEventListener('click', () => {
      $$('.view-toggle [data-view]').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      currentView = btn.dataset.view;
      renderProjects();
    }));
  }

  /* ---------------- Videos ---------------- */
  function renderVideos() {
    const grid = $('#videoGrid');
    grid.innerHTML = '';
    projects.forEach(p => {
      const card = document.createElement('article');
      card.className = 'video-card';
      card.tabIndex = 0;
      card.innerHTML = `
        <div class="video-thumb">
          <img src="${p.card}" alt="${p.title} preview" loading="lazy">
          <div class="play"><span><i data-lucide="play"></i></span></div>
          <small>11s</small>
        </div>
        <div class="video-meta">${p.id} · ${p.title}</div>`;
      const open = () => openModal(p, 'video');
      card.addEventListener('click', open);
      card.addEventListener('keydown', e => { if (e.key === 'Enter') open(); });
      grid.appendChild(card);
    });
    refreshIcons();
  }

  /* ---------------- Modal ---------------- */
  function openModal(project, tab = 'overview') {
    lastFocused = document.activeElement;
    const modal = $('#projectModal');
    modal.hidden = false;
    document.body.classList.add('modal-open');

    $('#modalKicker').textContent = `PROJECT ${project.id} · ${project.platform}`;
    $('#modalTitle').textContent = project.title;
    $('#modalDesc').textContent = project.description;
    $('#modalTags').innerHTML = project.tags.map(t => `<span class="tag">${t}</span>`).join('');

    $('#panel-overview').innerHTML = `
      <div class="panel-grid">
        <div class="panel-box"><h4>Components</h4><ul>${project.components.map(c => `<li>${c}</li>`).join('')}</ul></div>
        <div class="panel-box"><h4>Pin map</h4>${project.pins.map(p => `<div class="pin-row"><span>${p.label}</span><span>${p.pin}</span></div>`).join('')}</div>
        <div class="panel-box"><h4>Quick start</h4><ul>${project.steps.map(s => `<li>${s}</li>`).join('')}</ul></div>
      </div>`;

    $('#diagramImage').src = project.diagram;
    $('#diagramOpen').href = project.diagram;
    const video = $('#modalVideo');
    video.src = project.video;
    video.pause();

    $('#panel-chart').innerHTML = project.chart
      ? `<div class="chart-preview"><img src="${project.chart}" alt="Historical chart preview for ${project.title}"></div>
         <p style="color:var(--muted);font-size:13px;margin-top:12px">Live Chart.js dashboards are included in projects 11 and 16. This preview shows the trend style.</p>`
      : `<div class="panel-box"><h4>No history chart</h4><p style="color:var(--muted);margin:0">This project does not log historical data. See projects 11 and 16 for Chart.js dashboards.</p></div>`;

    const codeEl = $('#codeBlock');
    codeEl.className = 'language-' + (project.codeName.endsWith('.py') ? 'python' : 'cpp');
    codeEl.textContent = '// Loading source…';
    fetch(project.code)
      .then(r => r.ok ? r.text() : Promise.reject(new Error(String(r.status))))
      .then(text => {
        codeEl.textContent = text;
        if (window.hljs) hljs.highlightElement(codeEl);
      })
      .catch(() => { codeEl.textContent = `// Could not load ${project.codeName}\n// Open it directly: ${project.code}`; });

    $('#modalActions').innerHTML = `
      <a class="btn btn-primary" href="${project.readme}" target="_blank" rel="noopener"><i data-lucide="book-open"></i> Full README</a>
      <a class="btn btn-ghost" href="${project.code}" target="_blank" rel="noopener"><i data-lucide="file-code"></i> Source code</a>
      <a class="btn btn-ghost" href="${project.diagram}" target="_blank" rel="noopener"><i data-lucide="workflow"></i> Diagram SVG</a>
      ${project.wokwi ? `<a class="btn btn-ghost" href="${project.wokwi}" target="_blank" rel="noopener"><i data-lucide="flask-conical"></i> Wokwi JSON</a>` : ''}
      <a class="btn btn-ghost" href="${project.video}" target="_blank" rel="noopener"><i data-lucide="video"></i> Video file</a>`;

    if (panzoomInstance) { panzoomInstance.destroy(); panzoomInstance = null; }
    if (window.Panzoom) {
      panzoomInstance = window.Panzoom($('#diagramImage'), {
        maxScale: 5, minScale: .5, step: .35, cursor: 'grab',
        panOnlyWhenZoomed: false, contain: 'outside'
      });
    }

    selectTab(tab);
    refreshIcons();
    $('.modal-close')?.focus();
  }

  function closeModal() {
    const modal = $('#projectModal');
    modal.hidden = true;
    document.body.classList.remove('modal-open');
    $('#modalVideo').pause();
    if (panzoomInstance) { panzoomInstance.destroy(); panzoomInstance = null; }
    lastFocused?.focus?.();
  }

  function selectTab(name) {
    $$('.tab').forEach(t => t.classList.toggle('active', t.dataset.tab === name));
    $$('.tab-panel').forEach(p => p.classList.toggle('active', p.id === `panel-${name}`));
    if (name !== 'video') $('#modalVideo').pause();
  }

  function setupModal() {
    $$('[data-close]').forEach(el => el.addEventListener('click', closeModal));
    $$('.tab').forEach(tab => tab.addEventListener('click', () => selectTab(tab.dataset.tab)));
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && !$('#projectModal').hidden) closeModal(); });
    $('#zoomIn')?.addEventListener('click', () => panzoomInstance?.zoomIn());
    $('#zoomOut')?.addEventListener('click', () => panzoomInstance?.zoomOut());
    $('#zoomReset')?.addEventListener('click', () => panzoomInstance?.reset());
  }

  /* ---------------- Copy buttons ---------------- */
  function setupCopy() {
    document.addEventListener('click', async e => {
      const btn = e.target.closest('[data-copy]');
      if (!btn) return;
      const text = btn.dataset.copy;
      try {
        await navigator.clipboard.writeText(text);
        toast('Copied to clipboard');
      } catch {
        toast('Clipboard blocked — copy manually');
      }
    });
  }

  /* ---------------- Boot ---------------- */
  async function init() {
    setupTheme();
    setupNetwork();
    setupNav();
    setupReveal();
    setupHero();
    setupFilters();
    setupModal();
    setupCopy();
    await loadProjects();
    renderProjects();
    renderVideos();
    if (hasScrollTrigger) ScrollTrigger.refresh();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
