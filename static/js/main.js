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

  // Share Destination button (Web Share API with clipboard fallback)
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
      if (navigator.clipboard) {
        await navigator.clipboard.writeText(url);
        const orig = shareBtn.innerHTML;
        shareBtn.innerHTML = '<i class="fa-solid fa-check me-1"></i>Link Copied';
        setTimeout(() => { shareBtn.innerHTML = orig; }, 2000);
      }
    });
  }

  // Destination Gallery Lightbox Modal
  const galleryItems = Array.from(document.querySelectorAll('.gallery-lightbox-item'));
  const lightboxEl = document.getElementById('galleryLightboxModal');
  if (galleryItems.length && lightboxEl && typeof bootstrap !== 'undefined') {
    document.body.appendChild(lightboxEl);
    const lightboxModal = new bootstrap.Modal(lightboxEl);
    const imgEl = document.getElementById('lightboxImg');
    const capEl = document.getElementById('lightboxCaption');
    const prevBtn = document.getElementById('lightboxPrev');
    const nextBtn = document.getElementById('lightboxNext');
    let activeIdx = 0;

    const showLightbox = (idx) => {
      activeIdx = (idx + galleryItems.length) % galleryItems.length;
      const item = galleryItems[activeIdx];
      if (imgEl) imgEl.src = item.dataset.src;
      if (imgEl) imgEl.alt = item.dataset.caption || '';
      if (capEl) capEl.textContent = `${item.dataset.caption || ''} (${activeIdx + 1}/${galleryItems.length})`;
    };

    galleryItems.forEach((item, idx) => {
      item.addEventListener('click', () => {
        showLightbox(idx);
        lightboxModal.show();
      });
    });

    if (prevBtn) prevBtn.addEventListener('click', () => showLightbox(activeIdx - 1));
    if (nextBtn) nextBtn.addEventListener('click', () => showLightbox(activeIdx + 1));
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
