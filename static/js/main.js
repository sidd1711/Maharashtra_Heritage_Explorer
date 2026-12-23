document.addEventListener('DOMContentLoaded', () => {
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
