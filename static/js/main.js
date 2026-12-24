document.addEventListener('DOMContentLoaded', () => {
  // Scroll Progress Bar & Back-to-Top button
  const progressBar = document.getElementById('scrollProgressBar');
  const backToTopBtn = document.getElementById('backToTopBtn');
  if (progressBar || backToTopBtn) {
    window.addEventListener('scroll', () => {
      const scrollTop = window.scrollY || document.documentElement.scrollTop;
      const docHeight = document.documentElement.scrollHeight - document.documentElement.clientHeight;
      if (progressBar && docHeight > 0) {
        progressBar.style.width = `${Math.min(100, (scrollTop / docHeight) * 100)}%`;
      }
      if (backToTopBtn) {
        backToTopBtn.classList.toggle('visible', scrollTop > 320);
      }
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
});
