const ROOT = new URL('../../', document.currentScript.src).href;
// Browsers list directories on disk, while the web server serves the homepage at the root.
const homeURL = location.protocol === 'file:' ? ROOT + 'index.html' : ROOT;
if (homeURL === ROOT) {
  const homeFile = ROOT + 'index.html';
  // Keep bookmarks, campaign parameters and section links working without another navigation.
  if (location.origin + location.pathname === homeFile) {
    history.replaceState(history.state, '', ROOT + location.search + location.hash);
  }
  for (const link of document.links) {
    if (link.origin + link.pathname === homeFile) {
      link.href = ROOT + link.search + link.hash;
    }
  }
}
const shopURL = ROOT + 'collections/all/index.html';
const icons = {
  moon: '<path d="M21 13.4A9.1 9.1 0 0 1 10.6 3 9.3 9.3 0 1 0 21 13.4Z"/><path d="M17 2v6m-3-3h6"/>',
  sun: '<circle cx="12" cy="12" r="4.5"/><path d="M12 1v3m0 16v3M1 12h3m16 0h3M4.2 4.2l2.1 2.1m11.4 11.4 2.1 2.1m0-15.6-2.1 2.1M6.3 17.7l-2.1 2.1"/>',
  menu: '<path d="M2 5h20M2 12h20M2 19h15"/>',
  search: '<circle cx="10.5" cy="10.5" r="7.8"/><path d="M16.5 16.5 22 22"/>',
  heart: '<path d="M20.8 4.9A5.7 5.7 0 0 0 12 6a5.7 5.7 0 0 0-8.8-1.1c-2.6 2.6-2 6.6.5 9.1l8.3 7.6 8.3-7.6c2.5-2.5 3.1-6.5.5-9.1Z"/>',
  bag: '<path d="M4 7h16l1.5 14H2.5L4 7Zm4 2V6a4 4 0 0 1 8 0v3"/>',
  left: '<path d="m15 5-7 7 7 7"/>',
  right: '<path d="m9 5 7 7-7 7"/>',
  arrow: '<path d="M2 12h19m-7-7 7 7-7 7"/>',
  close: '<path d="M5 5l14 14M19 5 5 19"/>',
  plus: '<path d="M4 12h16M12 4v16"/>',
  spark: '<path fill="currentColor" stroke="none" d="M12 0C13.7 9.7 14.4 10.4 23 12 14.4 13.6 13.7 14.3 12 24 10.3 14.3 9.6 13.6 1 12 9.6 10.4 10.3 9.7 12 0Z"/>',
  stars: '<path d="M10 4Q11 13 19 14 11 15 10 23 9 15 1 14 9 13 10 4ZM19 1v8m-4-4h8"/>',
  gem: '<path d="M1 9 6 3h12l5 6-11 12L1 9Zm0 0h22M6 3l2 6 4-6 4 6 2-6M8 9l4 12 4-12"/>',
  lotus: '<path d="M12 20c-5-6-5-11 0-18 5 7 5 12 0 18ZM8 10Q5 7 2 7q0 10 10 13Q22 17 22 7q-3 0-6 3M3 13l-2 1q2 7 11 6 9 1 11-6l-2-1"/>',
  award: '<path d="M8 15 6 23l6-3 6 3-2-8"/><circle cx="12" cy="9" r="7.6"/><path d="m8.8 9 2 2 4.3-4.3"/>',
  truck: '<path d="M3 5h12v12H9m-4 0H2v-3M1 8h6m-5 3h4m9-3h4l4 5v4h-2m-4 0h-2m3-8v4h5"/><circle cx="7" cy="17.5" r="2.3"/><circle cx="19" cy="17.5" r="2.3"/>',
  whatsapp: '<path d="M3.7 17.3A10 10 0 1 1 7 20.7l-5 1.2 1.7-4.6Z"/><path d="M8 6.8 10 7l1 3-1.3 1.2q1 2.1 3.4 3.1l1.3-1.3 3 1.4v1.8c-2.4 4.8-13.9-4.6-9.4-9.4Z"/>'
};
function icon(name) {
  return `<svg class="icon" aria-hidden="true" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" fill="none">${icons[name]}</svg>`;
}

const brand = `<a class="brand" href="${homeURL}"><img src="${ROOT}assets/images/store/owl.webp" alt="" width="52" height="52">Inspire The Souls</a>`;
const navLinks = `
  <a href="${shopURL}">Shop All</a>
  <a href="${ROOT}collections/soulstone-series/index.html">SoulStone Series</a>
  <a href="${homeURL}#intentions">Shop by Intention</a>
  <a href="https://inspirethesouls.onrender.com/" target="_blank" rel="noopener">${icon('stars')}Crystal Finder</a>
  <a href="${ROOT}blogs/crystal-chronicles/index.html">Journal</a>`;
const contactLink = `<a href="${ROOT}pages/contact/index.html">Contact us</a>`;
const themeButton = `<button type="button" class="tool theme-toggle" aria-label="Dark mode">
  ${icon('moon')}${icon('sun')}
</button>`;
function panel(id, title, content) {
  return `<dialog id="${id}" aria-labelledby="${id}-title">
    <div class="panel-heading"><h2 id="${id}-title">${title}</h2>
      <button class="tool" aria-label="Close ${title}" data-close>${icon('close')}</button>
    </div>
    ${content}
  </dialog>`;
}
document.querySelector('#site-header-placeholder').outerHTML = `
  <aside class="announcement">${icon('spark')} Cash on delivery available across India ${icon('spark')}${themeButton}</aside>
  <header class="site-header">
    <div class="header-inner container">
      <button class="tool menu-open" data-panel="menu" aria-label="Menu">${icon('menu')}</button>
      ${brand}
      <nav aria-label="Main navigation">${navLinks}</nav>
      <div class="tools">
        ${themeButton}
        <button class="tool" aria-label="Search" data-panel="search">${icon('search')}</button>
        <button class="tool" aria-label="Wishlist" data-panel="wishlist">${icon('heart')}<span class="saved-count" hidden></span></button>
        <button class="tool" aria-label="Shopping bag" data-panel="bag">${icon('bag')}<span class="bag-count" hidden></span></button>
      </div>
    </div>
  </header>
  ${panel('menu','Menu',`<nav aria-label="Mobile navigation"><a href="${homeURL}">Home</a>${navLinks}${contactLink}</nav>
    <button type="button" class="theme-toggle" aria-label="Dark mode">${icon('moon')}${icon('sun')}Dark mode</button>`)}
  ${panel('search','Search',`
    <form class="search-form" action="${shopURL}">
      <input type="search" name="q" aria-label="Search products" placeholder="Search crystals and bracelets" autocomplete="off" autofocus>
      <button class="tool" aria-label="View results">${icon('search')}</button>
    </form>
    <div class="panel-body" aria-live="polite"></div>`)}
  ${panel('wishlist','Wishlist','<div class="panel-body"></div>')}
  ${panel('bag','Shopping bag',`
    <div class="panel-body"></div>
    <div class="bag-footer">
      <div class="total" aria-live="polite">Subtotal <strong></strong></div>
      <a class="btn btn-primary btn-full checkout" target="_blank" rel="noopener">${icon('whatsapp')}Order via WhatsApp</a>
      <p class="fine">Confirm delivery and payment with us in the chat.</p>
    </div>`)}
`;

document.querySelector('#site-footer-placeholder').innerHTML = `
  <footer>
    <div class="container">
      <div class="footer-grid">
        <div>${brand}<p>Handcrafted crystal jewelry for everyday rituals.</p>
          <a href="mailto:contact@inspirethesouls.com">contact@inspirethesouls.com</a>
        </div>
        <div><h3>Explore</h3>${navLinks}</div>
        <div><h3>Customer care</h3>
          ${contactLink}
          <a href="${ROOT}pages/shipping-policy/index.html">Shipping policy</a>
          <a href="${ROOT}pages/refund-policy/index.html">Refund policy</a>
          <a href="${ROOT}pages/privacy-policy/index.html">Privacy policy</a>
          <a href="${ROOT}pages/terms-of-service/index.html">Terms of service</a>
        </div>
      </div>
      <div class="footer-end">
        <span>© ${new Date().getFullYear()} InspireTheSouls</span>
        <a href="https://www.instagram.com/inspirethesouls/" target="_blank" rel="noopener">Instagram</a>
        <a href="https://x.com/Inspirethesouls" target="_blank" rel="noopener">X (Twitter)</a>
      </div>
    </div>
  </footer>`;

document.querySelectorAll('[data-icon]').forEach(el => el.innerHTML = icon(el.dataset.icon));
document.querySelectorAll('nav a').forEach(link => {
  if (link.origin === location.origin && !link.hash && link.pathname.replace(/index\.html$/, '') === location.pathname.replace(/index\.html$/, '')) {
    link.setAttribute('aria-current', 'page');
  }
});
