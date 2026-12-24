document.addEventListener('DOMContentLoaded', () => {
  // Scroll Progress Bar, Back-to-Top & Interactive Navbar
  const progressBar = document.getElementById('scrollProgressBar');
  const backToTopBtn = document.getElementById('backToTopBtn');
  const navbarEl = document.querySelector('.navbar-heritage');
  if (progressBar || backToTopBtn || navbarEl) {
    const updateScrollUI = () => {
      const scrollTop = window.scrollY || document.documentElement.scrollTop;
      const docHeight = document.documentElement.scrollHeight - document.documentElement.clientHeight;
      if (progressBar && docHeight > 0) {
        progressBar.style.width = `${Math.min(100, (scrollTop / docHeight) * 100)}%`;
      }
      if (backToTopBtn) {
        backToTopBtn.classList.toggle('visible', scrollTop > 320);
      }
      if (navbarEl) {
        navbarEl.classList.toggle('is-scrolled', scrollTop > 28);
      }
    };
    window.addEventListener('scroll', updateScrollUI, { passive: true });
    updateScrollUI();
  }
  if (navbarEl) {
    navbarEl.addEventListener('mousemove', (e) => {
      const rect = navbarEl.getBoundingClientRect();
      navbarEl.style.setProperty('--nav-mx', `${(e.clientX - rect.left).toFixed(1)}px`);
    }, { passive: true });
  }
  if (backToTopBtn) {
    backToTopBtn.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  // Smooth Scroll Reveal & Stat Counter animation
  const revealEls = document.querySelectorAll('.reveal-on-scroll');
  if ('IntersectionObserver' in window && revealEls.length) {
    const obs = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('revealed');
        entry.target.querySelectorAll('.stat-counter').forEach((counter) => {
          const target = parseInt(counter.dataset.target || '0', 10);
          if (!target || counter.dataset.counted) return;
          counter.dataset.counted = '1';
          let current = 0;
          const step = Math.max(1, Math.ceil(target / 24));
          const tick = () => {
            current = Math.min(target, current + step);
            counter.textContent = current;
            if (current < target) requestAnimationFrame(tick);
          };
          requestAnimationFrame(tick);
        });
        obs.unobserve(entry.target);
      });
    }, { threshold: 0.1 });
    revealEls.forEach((el) => obs.observe(el));
  } else {
    revealEls.forEach((el) => el.classList.add('revealed'));
  }

  // Skeleton shimmer fade-in for destination card & carousel images
  document.querySelectorAll('.showcase-bg-wrap, .destination-carousel').forEach((wrap) => {
    const firstImg = wrap.querySelector('img');
    if (!firstImg || firstImg.complete) {
      wrap.classList.add('img-ready');
    } else {
      firstImg.addEventListener('load', () => wrap.classList.add('img-ready'), { once: true });
      firstImg.addEventListener('error', () => wrap.classList.add('img-ready'), { once: true });
    }
  });

  // Rich Dark Mode toggle & persistence
  const themeInputs = document.querySelectorAll('.theme-toggle-input');
  const applyTheme = (isDark) => {
    if (isDark) {
      document.documentElement.setAttribute('data-theme', 'dark');
      document.documentElement.setAttribute('data-bs-theme', 'dark');
      localStorage.setItem('mhe_theme', 'dark');
    } else {
      document.documentElement.removeAttribute('data-theme');
      document.documentElement.removeAttribute('data-bs-theme');
      localStorage.setItem('mhe_theme', 'light');
    }
    themeInputs.forEach((input) => {
      input.checked = isDark;
    });
  };

  const initialDark = localStorage.getItem('mhe_theme') === 'dark';
  applyTheme(initialDark);

  themeInputs.forEach((input) => {
    input.addEventListener('change', (e) => {
      applyTheme(e.target.checked);
    });
  });

  // Live Local Weather & Sunrise/Sunset Badge (Open-Meteo API, no API key needed)
  const weatherBadge = document.getElementById('liveWeatherBadge');
  const sunBadge = document.getElementById('liveSunBadge');
  if (weatherBadge && weatherBadge.dataset.lat && weatherBadge.dataset.lng) {
    const lat = weatherBadge.dataset.lat;
    const lng = weatherBadge.dataset.lng;
    const wmoLabel = (code) => {
      if (code === 0) return ['fa-sun text-warning', 'Clear Sky'];
      if (code <= 3) return ['fa-cloud-sun text-warning', 'Partly Cloudy'];
      if (code <= 48) return ['fa-smog text-light', 'Foggy / Misty'];
      if (code <= 67 || (code >= 80 && code <= 82)) return ['fa-cloud-rain text-info', 'Rainy'];
      if (code >= 95) return ['fa-cloud-bolt text-warning', 'Thunderstorm'];
      return ['fa-cloud text-light', 'Cloudy'];
    };
    const fmtTime = (isoStr) => {
      if (!isoStr || !isoStr.includes('T')) return '';
      const [hStr, mStr] = isoStr.split('T')[1].split(':');
      let h = parseInt(hStr, 10);
      const ampm = h >= 12 ? 'PM' : 'AM';
      h = h % 12 || 12;
      return `${h}:${mStr} ${ampm}`;
    };
    fetch(`https://api.open-meteo.com/v1/forecast?latitude=${encodeURIComponent(lat)}&longitude=${encodeURIComponent(lng)}&current_weather=true&daily=sunrise,sunset&timezone=Asia%2FKolkata`)
      .then((r) => (r.ok ? r.json() : null))
      .then((data) => {
        if (!data) return;
        if (data.current_weather) {
          const temp = Math.round(data.current_weather.temperature);
          const [icon, label] = wmoLabel(data.current_weather.weathercode);
          weatherBadge.innerHTML = `<i class="fa-solid ${icon} me-1"></i>${temp}&deg;C &middot; ${label}`;
          weatherBadge.classList.remove('d-none');
        }
        if (sunBadge && data.daily && data.daily.sunrise && data.daily.sunset) {
          const sr = fmtTime(data.daily.sunrise[0]);
          const ss = fmtTime(data.daily.sunset[0]);
          if (sr && ss) {
            sunBadge.innerHTML = `<i class="fa-regular fa-sun text-warning me-1"></i>Sunrise ${sr} &middot; Sunset ${ss}`;
            sunBadge.classList.remove('d-none');
          }
        }
      })
      .catch(() => {})
      .finally(() => {
        weatherBadge.setAttribute('aria-busy', 'false');
        if (sunBadge) sunBadge.setAttribute('aria-busy', 'false');
      });
  }

  // Share Destination button (Web Share API with reliable clipboard fallback)
  const shareBtn = document.getElementById('shareDestinationBtn');
  if (shareBtn) {
    shareBtn.addEventListener('click', async () => {
      const title = shareBtn.dataset.title || document.title;
      const url = shareBtn.dataset.url || window.location.href;
      if (navigator.share) {
        try {
          await navigator.share({ title, text: `Explore ${title} on Maharashtra Heritage Explorer`, url });
          return;
        } catch (err) {
          if (err && err.name === 'AbortError') return;
        }
      }
      let copied = false;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        try {
          await navigator.clipboard.writeText(url);
          copied = true;
        } catch (_) {}
      }
      if (!copied) {
        const tmp = document.createElement('input');
        tmp.value = url;
        document.body.appendChild(tmp);
        tmp.select();
        try { copied = document.execCommand('copy'); } catch (_) {}
        document.body.removeChild(tmp);
      }
      if (copied) {
        const orig = shareBtn.innerHTML;
        shareBtn.innerHTML = '<i class="fa-solid fa-check me-1"></i>Link Copied';
        setTimeout(() => { shareBtn.innerHTML = orig; }, 2000);
      }
    });
  }

  // Destination Gallery Fullscreen Lightbox Overlay (zero-dependency, never freezes)
  const galleryItems = Array.from(document.querySelectorAll('.gallery-lightbox-item'));
  const lightboxOverlay = document.getElementById('mheLightboxOverlay');
  if (galleryItems.length && lightboxOverlay) {
    document.body.appendChild(lightboxOverlay);
    const imgEl = document.getElementById('lightboxImg');
    const capEl = document.getElementById('lightboxCaption');
    const prevBtn = document.getElementById('lightboxPrev');
    const nextBtn = document.getElementById('lightboxNext');
    const closeBtn = document.getElementById('lightboxClose');
    let activeIdx = 0;
    let lastFocusedEl = null;

    const showLightbox = (idx) => {
      if (lightboxOverlay.classList.contains('d-none')) {
        lastFocusedEl = document.activeElement;
      }
      activeIdx = (idx + galleryItems.length) % galleryItems.length;
      const item = galleryItems[activeIdx];
      if (imgEl) {
        imgEl.src = item.dataset.src;
        imgEl.alt = item.dataset.caption || '';
      }
      if (capEl) capEl.textContent = `${item.dataset.caption || ''} (${activeIdx + 1} / ${galleryItems.length})`;
      lightboxOverlay.classList.remove('d-none');
      document.body.style.overflow = 'hidden';
      if (closeBtn) closeBtn.focus();
    };

    const closeLightbox = () => {
      lightboxOverlay.classList.add('d-none');
      document.body.style.overflow = '';
      if (lastFocusedEl && typeof lastFocusedEl.focus === 'function') {
        lastFocusedEl.focus();
      }
    };

    galleryItems.forEach((item, idx) => {
      item.addEventListener('click', () => showLightbox(idx));
      item.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' || e.key === ' ') {
          e.preventDefault();
          showLightbox(idx);
        }
      });
    });

    if (prevBtn) prevBtn.addEventListener('click', (e) => { e.stopPropagation(); showLightbox(activeIdx - 1); });
    if (nextBtn) nextBtn.addEventListener('click', (e) => { e.stopPropagation(); showLightbox(activeIdx + 1); });
    if (closeBtn) closeBtn.addEventListener('click', closeLightbox);
    lightboxOverlay.addEventListener('click', (e) => {
      if (e.target === lightboxOverlay) closeLightbox();
    });
    document.addEventListener('keydown', (e) => {
      if (lightboxOverlay.classList.contains('d-none')) return;
      if (e.key === 'Escape') closeLightbox();
      if (e.key === 'ArrowLeft') showLightbox(activeIdx - 1);
      if (e.key === 'ArrowRight') showLightbox(activeIdx + 1);
    });

    // Mobile touch swipe support (left/right)
    let touchStartX = 0;
    lightboxOverlay.addEventListener('touchstart', (e) => {
      touchStartX = e.changedTouches[0].screenX;
    }, { passive: true });
    lightboxOverlay.addEventListener('touchend', (e) => {
      const diff = e.changedTouches[0].screenX - touchStartX;
      if (Math.abs(diff) > 45) {
        if (diff < 0) showLightbox(activeIdx + 1);
        else showLightbox(activeIdx - 1);
      }
    }, { passive: true });
  }

  // Newsletter preview feedback
  const newsletterForm = document.getElementById('newsletterForm');
  if (newsletterForm) {
    newsletterForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const emailInput = newsletterForm.querySelector('input[type="email"]');
      const feedback = document.getElementById('newsletterFeedback');
      if (emailInput && emailInput.value.trim() && feedback) {
        feedback.textContent = `Thank you! Tourism updates will be sent to ${emailInput.value.trim()}.`;
        feedback.classList.remove('d-none');
        emailInput.value = '';
      }
    });
  }

  // Interactive hover photo carousel on destination cards
  const cards = document.querySelectorAll('.hover-carousel-card');
  cards.forEach((card) => {
    const slides = card.querySelectorAll('.card-slide');
    const dots = card.querySelectorAll('.card-slide-dots .dot');
    if (slides.length <= 1) return;

    let currentIndex = 0;
    let timer = null;

    const showSlide = (idx) => {
      slides.forEach((s, i) => s.classList.toggle('active', i === idx));
      dots.forEach((d, i) => d.classList.toggle('active', i === idx));
    };

    card.addEventListener('mouseenter', () => {
      if (timer) return;
      // Advance immediately once on hover so feedback feels instant
      currentIndex = (currentIndex + 1) % slides.length;
      showSlide(currentIndex);
      timer = setInterval(() => {
        currentIndex = (currentIndex + 1) % slides.length;
        showSlide(currentIndex);
      }, 1200);
    });

    card.addEventListener('mouseleave', () => {
      if (timer) {
        clearInterval(timer);
        timer = null;
      }
      currentIndex = 0;
      showSlide(0);
    });
  });

  // Staggered scroll reveal for card grids (respects reduced motion)
  const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const autoRevealTargets = document.querySelectorAll('.row .heritage-card:not(.reveal-on-scroll), .row .card.border-0:not(.reveal-on-scroll)');
  if (!prefersReducedMotion && 'IntersectionObserver' in window && autoRevealTargets.length) {
    const gridObs = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('revealed');
        gridObs.unobserve(entry.target);
      });
    }, { threshold: 0.08, rootMargin: '0px 0px -24px 0px' });

    autoRevealTargets.forEach((el, idx) => {
      el.style.setProperty('--reveal-delay', `${(idx % 3) * 70}ms`);
      el.classList.add('mhe-auto-reveal');
      gridObs.observe(el);
    });
  }

  // Interactive Glass Spotlight & subtle 3D Tilt on fine-pointer devices
  const isFinePointer = window.matchMedia('(pointer: fine)').matches;
  if (isFinePointer && !prefersReducedMotion) {
    document.querySelectorAll('.heritage-card').forEach((card) => {
      card.addEventListener('mousemove', (e) => {
        const rect = card.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;
        card.style.setProperty('--mx', `${x}px`);
        card.style.setProperty('--my', `${y}px`);
        const rx = ((y / rect.height) - 0.5) * -4.5;
        const ry = ((x / rect.width) - 0.5) * 4.5;
        card.style.transform = `perspective(950px) rotateX(${rx.toFixed(2)}deg) rotateY(${ry.toFixed(2)}deg) translateY(-4px)`;
      });
      card.addEventListener('mouseleave', () => {
        card.style.transform = '';
      });
    });
  }

  // Tactile heart pop on Favorite toggle submit
  document.querySelectorAll('form[action*="/favorite/"] button').forEach((btn) => {
    btn.addEventListener('click', () => {
      const icon = btn.querySelector('.fa-heart');
      if (icon) {
        icon.classList.remove('heart-pop');
        void icon.offsetWidth;
        icon.classList.add('heart-pop');
      }
    });
  });

  // Interactive Animated Cursor Glow (desktop fine-pointer, respects reduced motion)
  if (isFinePointer && !prefersReducedMotion) {
    const glow = document.createElement('div');
    glow.id = 'mheCursorGlow';
    glow.setAttribute('aria-hidden', 'true');
    document.body.appendChild(glow);

    let targetX = -500;
    let targetY = -500;
    let currentX = -500;
    let currentY = -500;
    let rafId = null;
    let lastSparkleTime = 0;
    let lastSparkleX = -500;
    let lastSparkleY = -500;

    const spawnSparkle = (x, y) => {
      const sp = document.createElement('span');
      sp.className = 'mhe-sparkle';
      const size = 5 + Math.random() * 5;
      sp.style.width = `${size.toFixed(1)}px`;
      sp.style.height = `${size.toFixed(1)}px`;
      sp.style.left = `${(x + (Math.random() - 0.5) * 26).toFixed(1)}px`;
      sp.style.top = `${(y + (Math.random() - 0.5) * 26).toFixed(1)}px`;
      document.body.appendChild(sp);
      setTimeout(() => sp.remove(), 560);
    };

    const animateGlow = () => {
      currentX += (targetX - currentX) * 0.22;
      currentY += (targetY - currentY) * 0.22;
      glow.style.transform = `translate3d(${currentX.toFixed(1)}px, ${currentY.toFixed(1)}px, 0)`;
      if (Math.abs(targetX - currentX) > 0.3 || Math.abs(targetY - currentY) > 0.3) {
        rafId = requestAnimationFrame(animateGlow);
      } else {
        rafId = null;
      }
    };

    document.addEventListener('mousemove', (e) => {
      targetX = e.clientX;
      targetY = e.clientY;
      if (!glow.classList.contains('is-visible')) {
        currentX = targetX;
        currentY = targetY;
        glow.classList.add('is-visible');
      }
      const interactive = e.target && e.target.closest('a, button, .btn, .heritage-card, .region-pill, input, select');
      glow.classList.toggle('is-active', Boolean(interactive));
      if (!rafId) rafId = requestAnimationFrame(animateGlow);

      const now = performance.now();
      const dist = Math.hypot(targetX - lastSparkleX, targetY - lastSparkleY);
      if (now - lastSparkleTime > 55 && dist > 12) {
        lastSparkleTime = now;
        lastSparkleX = targetX;
        lastSparkleY = targetY;
        spawnSparkle(targetX, targetY);
      }
    }, { passive: true });

    document.addEventListener('mousedown', () => glow.classList.add('is-pressed'));
    document.addEventListener('mouseup', () => glow.classList.remove('is-pressed'));
    document.addEventListener('mouseleave', () => glow.classList.remove('is-visible'));
  }
});
