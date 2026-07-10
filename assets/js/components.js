/* ============================================
   INSPIRE THE SOULS — Hero Slider
   ============================================ */
(function() {
  const slider = document.querySelector('.hero-slider');
  if (!slider) return;

  const slides = slider.querySelectorAll('.hero-slide');
  const dotsContainer = slider.querySelector('.hero-dots');
  const prevBtn = slider.querySelector('.hero-prev');
  const nextBtn = slider.querySelector('.hero-next');
  const counter = slider.querySelector('.hero-counter');

  let current = 0;
  let timer;

  // Create dots
  slides.forEach((_, i) => {
    const dot = document.createElement('button');
    dot.className = 'hero-dot' + (i === 0 ? ' active' : '');
    dot.setAttribute('aria-label', `Go to slide ${i + 1}`);
    dot.addEventListener('click', () => goTo(i));
    if (dotsContainer) dotsContainer.appendChild(dot);
  });

  function goTo(n) {
    slides[current].classList.remove('active');
    current = (n + slides.length) % slides.length;
    slides[current].classList.add('active');
    updateUI();
    resetTimer();
  }

  function updateUI() {
    slider.querySelectorAll('.hero-dot').forEach((d, i) => d.classList.toggle('active', i === current));
    if (counter) counter.textContent = `${current + 1}/${slides.length}`;
  }

  function resetTimer() {
    clearInterval(timer);
    timer = setInterval(() => goTo(current + 1), 5000);
  }

  if (prevBtn) prevBtn.addEventListener('click', () => goTo(current - 1));
  if (nextBtn) nextBtn.addEventListener('click', () => goTo(current + 1));

  // Touch swipe
  let startX = 0;
  slider.addEventListener('touchstart', e => { startX = e.touches[0].clientX; }, { passive: true });
  slider.addEventListener('touchend', e => {
    const diff = startX - e.changedTouches[0].clientX;
    if (Math.abs(diff) > 50) goTo(diff > 0 ? current + 1 : current - 1);
  });

  // Init
  slides[0].classList.add('active');
  updateUI();
  resetTimer();
})();

/* ============================================
   INSPIRE THE SOULS — Product Carousel
   ============================================ */
(function() {
  document.querySelectorAll('.product-carousel').forEach(carousel => {
    const track = carousel.querySelector('.carousel-track');
    const prevBtn = carousel.querySelector('.carousel-prev');
    const nextBtn = carousel.querySelector('.carousel-next');
    const counter = carousel.querySelector('.carousel-counter');
    const cards = carousel.querySelectorAll('.product-card');
    if (!track || !cards.length) return;

    let page = 0;
    const visibleCount = () => window.innerWidth > 1100 ? 4 : window.innerWidth > 768 ? 3 : window.innerWidth > 480 ? 2 : 1;
    const maxPage = () => Math.max(0, Math.ceil(cards.length / visibleCount()) - 1);

    function updateCarousel() {
      const vCount = visibleCount();
      const cardWidth = track.offsetWidth / vCount;
      track.style.transform = `translateX(-${page * cardWidth * vCount}px)`;
      if (counter) counter.textContent = `${page + 1}/${maxPage() + 1}`;
      if (prevBtn) prevBtn.disabled = page === 0;
      if (nextBtn) nextBtn.disabled = page >= maxPage();
    }

    if (prevBtn) prevBtn.addEventListener('click', () => { if (page > 0) { page--; updateCarousel(); } });
    if (nextBtn) nextBtn.addEventListener('click', () => { if (page < maxPage()) { page++; updateCarousel(); } });

    window.addEventListener('resize', updateCarousel);
    updateCarousel();
  });
})();

/* ============================================
   INSPIRE THE SOULS — Product Gallery
   ============================================ */
(function() {
  const gallery = document.querySelector('.product-gallery');
  if (!gallery) return;

  const mainImg = gallery.querySelector('.gallery-main img');
  const thumbs = gallery.querySelectorAll('.gallery-thumb img');
  const prevBtn = gallery.querySelector('.gallery-prev');
  const nextBtn = gallery.querySelector('.gallery-next');
  let current = 0;
  const images = Array.from(thumbs).map(t => t.src.replace('_thumb', ''));

  if (!mainImg || !thumbs.length) return;

  function goTo(n) {
    current = (n + thumbs.length) % thumbs.length;
    mainImg.style.opacity = '0';
    setTimeout(() => {
      mainImg.src = thumbs[current].src;
      mainImg.style.opacity = '1';
    }, 150);
    thumbs.forEach((t, i) => t.closest('.gallery-thumb').classList.toggle('active', i === current));
  }

  thumbs.forEach((thumb, i) => {
    thumb.closest('.gallery-thumb').addEventListener('click', () => goTo(i));
  });

  if (prevBtn) prevBtn.addEventListener('click', () => goTo(current - 1));
  if (nextBtn) nextBtn.addEventListener('click', () => goTo(current + 1));

  mainImg.style.transition = 'opacity 0.15s ease';
})();
