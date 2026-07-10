/* ============================================
   INSPIRE THE SOULS — Shared UI Components
   ============================================ */

const INSTAGRAM_SVG = `<svg class="social-icon" role="img" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><title>Instagram</title><path d="M12 0C8.74 0 8.333.015 7.053.072 5.775.132 4.905.333 4.14.63c-.789.306-1.459.717-2.126 1.384S.935 3.35.63 4.14C.333 4.905.131 5.775.072 7.053.012 8.333 0 8.74 0 12s.015 3.667.072 4.947c.06 1.277.261 2.148.558 2.913.306.788.717 1.459 1.384 2.126.667.666 1.336 1.079 2.126 1.384.766.296 1.636.499 2.913.558C8.333 23.988 8.74 24 12 24s3.667-.015 4.947-.072c1.277-.06 2.148-.262 2.913-.558.788-.306 1.459-.718 2.126-1.384.666-.667 1.079-1.335 1.384-2.126.296-.765.499-1.636.558-2.913.06-1.28.072-1.687.072-4.947s-.015-3.667-.072-4.947c-.06-1.277-.262-2.149-.558-2.913-.306-.789-.718-1.459-1.384-2.126C21.319 1.347 20.651.935 19.86.63c-.765-.297-1.636-.499-2.913-.558C15.667.012 15.26 0 12 0zm0 2.16c3.203 0 3.585.016 4.85.071 1.17.055 1.805.249 2.227.415.562.217.96.477 1.382.896.419.42.679.819.896 1.381.164.422.359 1.057.413 2.227.057 1.266.07 1.646.07 4.85s-.015 3.585-.074 4.85c-.061 1.17-.256 1.805-.421 2.227-.224.562-.479.96-.899 1.382-.419.419-.824.679-1.38.896-.42.164-1.065.344-2.235.411-1.274.057-1.649.07-4.859.07-3.211 0-3.586-.015-4.859-.074-1.171-.061-1.816-.256-2.236-.421-.569-.224-.96-.479-1.379-.899-.421-.419-.69-.824-.9-1.38-.165-.42-.359-1.065-.42-2.235-.045-1.26-.061-1.649-.061-4.844 0-3.196.016-3.586.061-4.861.061-1.17.255-1.814.42-2.234.21-.57.479-.96.9-1.381.419-.419.81-.689 1.379-.898.42-.166 1.051-.361 2.221-.421 1.275-.045 1.65-.06 4.859-.06l.045.03zm0 3.678c-3.405 0-6.162 2.76-6.162 6.162 0 3.405 2.757 6.162 6.162 6.162 3.405 0 6.162-2.757 6.162-6.162 0-3.402-2.757-6.162-6.162-6.162zm0 10.162c-2.209 0-4-1.79-4-4 0-2.209 1.791-4 4-4s4 1.791 4 4c0 2.21-1.791 4-4 4zm6.406-11.845c-.796 0-1.441.645-1.441 1.44s.645 1.44 1.441 1.44c.795 0 1.439-.645 1.439-1.44s-.644-1.44-1.439-1.44z"/></svg>`;
const X_SVG = `<svg class="social-icon" role="img" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><title>X</title><path d="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"/></svg>`;
const SEARCH_SVG = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="width: 22px; height: 22px; vertical-align: middle;"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>`;

const ROOT = (() => {
  const script = document.currentScript || document.querySelector('script[src*="shared.js"]');
  if (script) {
    const src = script.getAttribute('src');
    return src.split('?')[0].replace('assets/js/shared.js', '');
  }
  return './';
})();

/* ─── Header HTML ─── */
const HEADER_HTML = `
<div class="announcement-bar">
  <div class="container">
    <div class="ann-social">
      <a href="https://www.instagram.com/inspirethesouls/" target="_blank" rel="noopener" aria-label="Instagram">${INSTAGRAM_SVG}</a>
      <a href="https://x.com/Inspirethesouls" target="_blank" rel="noopener" aria-label="X/Twitter">${X_SVG}</a>
    </div>
    <div class="ann-messages">
      <span class="ann-message">Welcome Beautiful <strong>Soul</strong> ✨</span>
      <span class="ann-message">🌙 Free Shipping on Orders Above Rs. 1500</span>
      <span class="ann-message">💎 Certificate of Authenticity with Every Order</span>
      <span class="ann-message">🔮 Ethically Sourced Genuine Crystals</span>
    </div>
    <div class="ann-nav">
      <button class="ann-prev" aria-label="Previous">&#8249;</button>
      <button class="ann-next" aria-label="Next">&#8250;</button>
    </div>
  </div>
</div>

<header class="site-header" id="site-header">
  <div class="header-inner">
    <div class="header-logo">
      <a href="${ROOT}index.html">
        <img src="${ROOT}assets/images/4.png" alt="Inspire The Souls" width="220" height="auto">
      </a>
    </div>
    <nav class="header-nav" role="navigation" aria-label="Main navigation">
      <a href="${ROOT}index.html" class="nav-link">Home</a>
      <a href="${ROOT}collections/all/index.html" class="nav-link">All Products</a>
      <a href="${ROOT}collections/soulstone-series/index.html" class="nav-link">SoulStone Series</a>
      <a href="https://inspirethesouls.onrender.com/" target="_blank" rel="noopener" class="nav-link">Crystal Recommender</a>
    </nav>
    <div class="header-icons">
      <button class="header-icon-btn search-open-btn" aria-label="Search">${SEARCH_SVG}</button>
      <button class="header-icon-btn cart-open-btn" aria-label="Cart">
        🛒<span class="cart-badge" style="display:none">0</span>
      </button>
      <button class="hamburger" aria-label="Menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </div>
</header>

<nav class="mobile-menu" role="navigation" aria-label="Mobile navigation">
  <div class="mobile-nav">
    <a href="${ROOT}index.html" class="mobile-nav-link">Home</a>
    <a href="${ROOT}collections/all/index.html" class="mobile-nav-link">All Products</a>
    <a href="${ROOT}collections/soulstone-series/index.html" class="mobile-nav-link">SoulStone Series</a>
    <a href="https://inspirethesouls.onrender.com/" target="_blank" rel="noopener" class="mobile-nav-link">Crystal Recommender</a>
  </div>
  <div class="mobile-social">
    <a href="https://www.instagram.com/inspirethesouls/" target="_blank" rel="noopener" aria-label="Instagram">${INSTAGRAM_SVG}</a>
    <a href="https://x.com/Inspirethesouls" target="_blank" rel="noopener" aria-label="X">${X_SVG}</a>
  </div>
</nav>

<!-- Cart Overlay & Drawer -->
<div class="cart-overlay" onclick="closeCart()"></div>
<div class="cart-drawer">
  <div class="cart-drawer__header">
    <span class="cart-drawer__title">🛒 Your Cart</span>
    <button class="cart-close-btn header-icon-btn" onclick="closeCart()" aria-label="Close cart">✕</button>
  </div>
  <div class="cart-drawer__body">
    <div class="cart-empty">
      <div class="cart-empty__icon">🛒</div>
      <p>Your cart is empty</p>
      <a href="${ROOT}collections/all/index.html" class="btn btn-primary btn-sm" style="margin-top:16px">Shop Now</a>
    </div>
  </div>
  <div class="cart-drawer__footer">
    <div class="cart-total">
      <span>Total</span>
      <span class="cart-total-price">Rs. 0</span>
    </div>
    <button class="btn btn-primary btn-full" onclick="checkoutWhatsApp()">
      💬 Order via WhatsApp
    </button>
    <p style="text-align:center;font-size:0.8rem;color:var(--clr-text-muted);margin-top:10px">
      Secure ordering via WhatsApp
    </p>
  </div>
</div>

<!-- Search Modal -->
<div class="search-modal" id="searchModal" role="dialog" aria-modal="true">
  <div class="search-modal__inner">
    <form class="search-modal__form" action="${ROOT}collections/all/index.html" method="get">
      <input type="text" class="search-modal__input" name="q" placeholder="Search crystals, bracelets..." aria-label="Search" autocomplete="off">
      <button type="submit" class="search-modal__btn" aria-label="Search">${SEARCH_SVG}</button>
    </form>
    <div class="search-modal__results" id="liveSearchResults"></div>
  </div>
</div>
`;

/* ─── Footer HTML ─── */
const FOOTER_HTML = `
<section class="newsletter-section">
  <div class="container">
    <h2>SUBSCRIBE TO OUR EMAILS</h2>
    <p>Be the first Soul to know about our new launches and exclusive offers.</p>
    <form class="newsletter-form" onsubmit="handleNewsletter(event)">
      <input type="email" class="newsletter-input" placeholder="Email" required aria-label="Email address">
      <button type="submit" class="newsletter-btn" aria-label="Subscribe">→</button>
    </form>
  </div>
</section>

<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-col">
        <div class="footer-col-title">100% Secure Payment</div>
        <div class="footer-payment-icons">
          <span class="footer-payment-icon"><img src="${ROOT}assets/images/icons/visa-pay.svg" alt="VISA" loading="lazy"></span>
          <span class="footer-payment-icon"><img src="${ROOT}assets/images/icons/mc-pay.svg" alt="MasterCard" loading="lazy"></span>
          <span class="footer-payment-icon"><img src="${ROOT}assets/images/icons/amex-pay.svg" alt="AMEX" loading="lazy"></span>
          <span class="footer-payment-icon"><img src="${ROOT}assets/images/icons/upi-pay.svg" alt="UPI" loading="lazy"></span>
          <span class="footer-payment-icon"><img src="${ROOT}assets/images/icons/gpay-pay.svg" alt="GPay" loading="lazy"></span>
        </div>
        <p style="margin-top:12px;font-size:0.8rem;color:var(--clr-text-muted)">
          100% secure payment option available
        </p>
      </div>
      <div class="footer-col">
        <div class="footer-col-title">About Us</div>
        <p class="footer-about-text">
          <strong>InspireTheSouls</strong> is a mindful lifestyle brand offering spiritual tools and wellness products to help you align with your soul, clear your energy, raise your vibration and manifest your highest self.
        </p>
        <div style="font-size:0.85rem;color:var(--clr-text-muted);margin-bottom:8px">Follow Us</div>
        <div class="footer-social">
          <a href="https://www.instagram.com/inspirethesouls/" target="_blank" rel="noopener" aria-label="Instagram">${INSTAGRAM_SVG}</a>
          <a href="https://x.com/Inspirethesouls" target="_blank" rel="noopener" aria-label="X/Twitter">${X_SVG}</a>
        </div>
      </div>
      <div class="footer-col">
        <div class="footer-col-title">Quick links</div>
        <div class="footer-links">
          <a href="${ROOT}pages/privacy-policy/index.html" class="footer-link">Privacy Policy</a>
          <a href="${ROOT}pages/refund-policy/index.html" class="footer-link">Refund Policy</a>
          <a href="${ROOT}pages/shipping-policy/index.html" class="footer-link">Shipping Policy</a>
          <a href="${ROOT}pages/terms-of-service/index.html" class="footer-link">Terms of Service</a>
          <a href="${ROOT}pages/contact/index.html" class="footer-link">Contact Us</a>
        </div>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2025, InspireTheSouls — Crafted with 💛 and Soul</p>
    </div>
  </div>
</footer>
`;

/* ─── Inject Header ─── */
function injectHeader() {
  const placeholder = document.getElementById('site-header-placeholder');
  if (placeholder) {
    placeholder.innerHTML = HEADER_HTML;
  }
  // Mark active nav link
  const current = window.location.pathname;
  document.querySelectorAll('.nav-link').forEach(link => {
    const href = link.getAttribute('href');
    if (href && current.includes(href.replace(ROOT, '').replace('index.html', ''))) {
      link.classList.add('active');
    }
  });
}

/* ─── Inject Footer ─── */
function injectFooter() {
  const placeholder = document.getElementById('site-footer-placeholder');
  if (placeholder) placeholder.innerHTML = FOOTER_HTML;
}

/* ─── Newsletter Handler ─── */
window.handleNewsletter = function(e) {
  e.preventDefault();
  const email = e.target.querySelector('input[type="email"]').value;
  if (email) {
    showToast('🌟 Thank you for subscribing!');
    e.target.reset();
  }
};

/* ─── WhatsApp Checkout ─── */
window.checkoutWhatsApp = function() {
  const cart = getCart ? getCart() : [];
  if (!cart.length) { showToast('Your cart is empty!'); return; }
  const items = cart.map(i => `${i.name} (Qty: ${i.qty}) — Rs. ${i.price}`).join('\n');
  const total = cart.reduce((s, i) => s + i.price * i.qty, 0);
  const msg = encodeURIComponent(`Hello InspireTheSouls! 🌟\n\nI'd like to order:\n${items}\n\nTotal: Rs. ${total}\n\nPlease confirm my order. Thank you!`);
  window.open(`https://wa.me/__WHATSAPP_NUMBER__?text=${msg}`, '_blank');
};

/* ─── Init on DOM ready ─── */
document.addEventListener('DOMContentLoaded', () => {
  injectHeader();
  injectFooter();
});
