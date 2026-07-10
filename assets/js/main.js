/* ============================================
   INSPIRE THE SOULS — Main JavaScript
   ============================================ */

document.addEventListener('DOMContentLoaded', () => {
  setTimeout(() => {
    initAnnouncements();
    initStickyHeader();
    initMobileMenu();
    initScrollReveal();
    initAccordions();
    initSearchModal();
    updateCartBadge();
    initProductFilter();
  }, 0);
});

/* ─── Announcement Bar Rotator ─── */
function initAnnouncements() {
  const messages = document.querySelectorAll('.ann-message');
  if (!messages.length) return;
  let current = 0;
  messages[0].classList.add('active');

  function next() {
    messages[current].classList.remove('active');
    current = (current + 1) % messages.length;
    messages[current].classList.add('active');
  }
  function prev() {
    messages[current].classList.remove('active');
    current = (current - 1 + messages.length) % messages.length;
    messages[current].classList.add('active');
  }

  const interval = setInterval(next, 4000);

  const nextBtn = document.querySelector('.ann-next');
  const prevBtn = document.querySelector('.ann-prev');
  if (nextBtn) nextBtn.addEventListener('click', () => { clearInterval(interval); next(); });
  if (prevBtn) prevBtn.addEventListener('click', () => { clearInterval(interval); prev(); });
}

/* ─── Sticky Header ─── */
function initStickyHeader() {
  const header = document.querySelector('.site-header');
  if (!header) return;
  let lastY = window.scrollY;

  window.addEventListener('scroll', () => {
    const y = window.scrollY;
    if (y > 80) {
      header.classList.add('scrolled');
      if (y > lastY && y > 200) {
        header.classList.add('header-hidden');
      } else {
        header.classList.remove('header-hidden');
      }
    } else {
      header.classList.remove('scrolled', 'header-hidden');
    }
    lastY = y;
  }, { passive: true });
}

/* ─── Mobile Menu ─── */
function initMobileMenu() {
  const hamburger = document.querySelector('.hamburger');
  const mobileMenu = document.querySelector('.mobile-menu');
  if (!hamburger || !mobileMenu) return;

  hamburger.addEventListener('click', () => {
    hamburger.classList.toggle('open');
    mobileMenu.classList.toggle('open');
    document.body.style.overflow = mobileMenu.classList.contains('open') ? 'hidden' : '';
  });

  // Close on link click
  mobileMenu.querySelectorAll('.mobile-nav-link').forEach(link => {
    link.addEventListener('click', () => {
      hamburger.classList.remove('open');
      mobileMenu.classList.remove('open');
      document.body.style.overflow = '';
    });
  });
}

/* ─── Scroll Reveal ─── */
function initScrollReveal() {
  const reveals = document.querySelectorAll('.reveal');
  if (!reveals.length) return;

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.15 });

  reveals.forEach(el => observer.observe(el));
}

/* ─── Accordions ─── */
function initAccordions() {
  document.querySelectorAll('.accordion-header').forEach(header => {
    header.addEventListener('click', () => {
      const item = header.closest('.accordion-item');
      const isOpen = item.classList.contains('open');
      // Close all in same parent
      const siblings = item.parentElement.querySelectorAll('.accordion-item');
      siblings.forEach(s => s.classList.remove('open'));
      if (!isOpen) item.classList.add('open');
    });
  });
}

/* ─── Search Modal ─── */
function initSearchModal() {
  const modal = document.getElementById('searchModal');
  const openBtn = document.querySelector('.search-open-btn');
  const closeBtn = document.querySelector('.search-close-btn');
  if (!modal) return;

  if (openBtn) openBtn.addEventListener('click', () => {
    modal.classList.add('open');
    modal.querySelector('.search-modal__input')?.focus();
  });
  if (closeBtn) closeBtn.addEventListener('click', () => modal.classList.remove('open'));
  modal.addEventListener('click', e => { if (e.target === modal) modal.classList.remove('open'); });

  // Search form submit
  const form = modal.querySelector('.search-modal__form');
  if (form) {
    form.addEventListener('submit', e => {
      e.preventDefault();
      const q = form.querySelector('.search-modal__input')?.value?.trim().toLowerCase();
      if (q) {
        modal.classList.remove('open');
        const prefix = (typeof ROOT !== 'undefined') ? ROOT : '/';
        window.location.href = prefix + `collections/all/index.html?q=${encodeURIComponent(q)}`;
      }
    });

    // Live Search Dropdown
    const inputEl = form.querySelector('.search-modal__input');
    const resultsEl = modal.querySelector('#liveSearchResults');
    if (inputEl && resultsEl) {
      let debounceTimer;
      inputEl.addEventListener('input', () => {
        clearTimeout(debounceTimer);
        const q = inputEl.value.trim().toLowerCase();
        if (q.length < 2) {
          resultsEl.innerHTML = '';
          resultsEl.style.display = 'none';
          return;
        }
        
        debounceTimer = setTimeout(() => {
          const prefix = (typeof ROOT !== 'undefined') ? ROOT : '/';
          fetch(prefix + 'assets/js/search_index.json')
            .then(res => res.json())
            .then(products => {
              let matches = [];
              
              products.forEach(p => {
                if (p.title.toLowerCase().includes(q) || p.description.toLowerCase().includes(q)) {
                  matches.push(`
                    <a href="${prefix}${p.link.substring(1)}" class="live-search-item">
                      ${p.image ? `<img src="${prefix}${p.image.substring(1)}" class="live-search-img" alt="${p.title.replace(/"/g, '&quot;')}">` : ''}
                      <div class="live-search-info">
                        <div class="live-search-title">${p.title}</div>
                        <div class="live-search-price">${p.price}</div>
                      </div>
                    </a>
                  `);
                }
              });
              
              resultsEl.style.display = 'flex';
              if (matches.length > 0) {
                resultsEl.innerHTML = matches.join('');
              } else {
                resultsEl.innerHTML = `<div class="live-search-empty">No products found for "${q.replace(/</g, '&lt;')}".</div>`;
              }
            })
            .catch(err => console.error('Live search error:', err));
        }, 300);
      });
    }
  }
}

/* ─── Product Filtering (Collections) ─── */
function initProductFilter() {
  const urlParams = new URLSearchParams(window.location.search);
  const q = urlParams.get('q');
  if (!q) return;

  const query = q.toLowerCase();
  const productsNodes = document.querySelectorAll('.product-card');
  if (!productsNodes.length) return;

  const prefix = (typeof ROOT !== 'undefined') ? ROOT : '/';
  fetch(prefix + 'assets/js/search_index.json')
    .then(res => res.json())
    .then(productsData => {
      const matchingLinks = productsData
        .filter(p => p.title.toLowerCase().includes(query) || p.description.toLowerCase().includes(query))
        .map(p => p.link);

      let matchCount = 0;
      
      productsNodes.forEach(p => {
        const href = p.getAttribute('href');
        const isMatch = matchingLinks.some(link => href.endsWith(link));
        
        if (isMatch) {
          p.style.display = '';
          matchCount++;
        } else {
          p.style.display = 'none';
        }
      });

      const heading = document.querySelector('.page-hero h1');
      if (heading) heading.textContent = `Search results for "${q}"`;
      
      const desc = document.querySelector('.page-hero p');
      if (desc) desc.textContent = `${matchCount} product${matchCount !== 1 ? 's' : ''} found.`;
    })
    .catch(err => console.error('Product filter error:', err));
}

/* ─── Cart Badge Update ─── */
function updateCartBadge() {
  const cart = getCart();
  const count = cart.reduce((sum, item) => sum + item.qty, 0);
  document.querySelectorAll('.cart-badge').forEach(el => {
    el.textContent = count;
    el.style.display = count > 0 ? 'flex' : 'none';
  });
}

/* ─── Toast Notification ─── */
function showToast(msg, duration = 3000) {
  let toast = document.querySelector('.toast');
  if (!toast) {
    toast = document.createElement('div');
    toast.className = 'toast';
    document.body.appendChild(toast);
  }
  toast.textContent = msg;
  toast.classList.add('show');
  setTimeout(() => toast.classList.remove('show'), duration);
}

/* ─── Cart Storage ─── */
function getCart() {
  try { return JSON.parse(localStorage.getItem('its_cart') || '[]'); } catch { return []; }
}
function saveCart(cart) {
  localStorage.setItem('its_cart', JSON.stringify(cart));
}
function addToCart(product) {
  const cart = getCart();
  const idx = cart.findIndex(i => i.id === product.id);
  if (idx > -1) cart[idx].qty += product.qty || 1;
  else cart.push({ ...product, qty: product.qty || 1 });
  saveCart(cart);
  updateCartBadge();
  renderCartItems();
  showToast(`✨ ${product.name} added to cart!`);
  openCart();
}
function removeFromCart(id) {
  const cart = getCart().filter(i => i.id !== id);
  saveCart(cart);
  updateCartBadge();
  renderCartItems();
}
function updateCartQty(id, qty) {
  const cart = getCart();
  const idx = cart.findIndex(i => i.id === id);
  if (idx > -1) {
    if (qty <= 0) cart.splice(idx, 1);
    else cart[idx].qty = qty;
  }
  saveCart(cart);
  updateCartBadge();
  renderCartItems();
}
function getCartTotal() {
  return getCart().reduce((sum, item) => sum + item.price * item.qty, 0);
}

/* ─── Cart Drawer ─── */
function openCart() {
  document.querySelector('.cart-drawer')?.classList.add('open');
  document.querySelector('.cart-overlay')?.classList.add('open');
  document.body.style.overflow = 'hidden';
  renderCartItems();
}
function closeCart() {
  document.querySelector('.cart-drawer')?.classList.remove('open');
  document.querySelector('.cart-overlay')?.classList.remove('open');
  document.body.style.overflow = '';
}
function renderCartItems() {
  const body = document.querySelector('.cart-drawer__body');
  const totalEl = document.querySelector('.cart-total-price');
  if (!body) return;

  const cart = getCart();
  if (cart.length === 0) {
    body.innerHTML = `<div class="cart-empty">
      <div class="cart-empty__icon">🛒</div>
      <p>Your cart is empty</p>
      <a href="/collections/all/" class="btn btn-primary btn-sm mt-sm">Shop Now</a>
    </div>`;
  } else {
    body.innerHTML = cart.map(item => `
      <div class="cart-item">
        <img src="${item.image}" alt="${item.name}" class="cart-item__img" onerror="this.src='/assets/images/4.png'">
        <div class="cart-item__info">
          <div class="cart-item__name">${item.name}</div>
          <div class="cart-item__price">Rs. ${(item.price * item.qty).toLocaleString('en-IN')}</div>
          <div class="cart-item__qty">
            <button onclick="updateCartQty('${item.id}', ${item.qty - 1})">−</button>
            <span>${item.qty}</span>
            <button onclick="updateCartQty('${item.id}', ${item.qty + 1})">+</button>
          </div>
        </div>
        <button class="cart-item__remove" onclick="removeFromCart('${item.id}')" title="Remove">×</button>
      </div>
    `).join('');
  }

  if (totalEl) totalEl.textContent = `Rs. ${getCartTotal().toLocaleString('en-IN')}`;
}

// Cart button listeners (event delegation to handle dynamically injected elements)
document.body.addEventListener('click', (e) => {
  if (e.target.closest('.cart-open-btn')) {
    openCart();
  } else if (e.target.closest('.cart-close-btn') || e.target.classList.contains('cart-overlay')) {
    closeCart();
  }
});


// Expose globally
window.addToCart = addToCart;
window.removeFromCart = removeFromCart;
window.updateCartQty = updateCartQty;
window.openCart = openCart;
window.closeCart = closeCart;
window.showToast = showToast;
