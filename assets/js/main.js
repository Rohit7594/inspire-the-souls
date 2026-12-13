const byId = id => catalog.find(p => p.id === id);
const money = value => '₹' + value.toLocaleString('en-IN');
const titleFor = product => product.name.split(' |')[0];
const whatsapp = text => 'https://wa.me/__WHATSAPP_NUMBER__?text=' + encodeURIComponent(text);
const subtotal = items => items.reduce((sum, item) => sum + byId(item.id).price * item.qty, 0);
function orderLink(items) {
  const lines = items.map(({id, qty}) => {
    const product = byId(id);
    return `${product.name} × ${qty} — ${money(product.price * qty)}`;
  });
  return whatsapp(`Hello InspireTheSouls! I'd like to order:\n\n${lines.join('\n')}\n\nSubtotal: ${money(subtotal(items))}\nPlease confirm availability, delivery and payment.`);
}

function loadList(key) {
  try {
    const list = JSON.parse(localStorage.getItem(key));
    if (Array.isArray(list)) return list;
  } catch { /* Private browsing may restrict storage. */ }
  return [];
}
function persist(key, list) {
  try { localStorage.setItem(key, JSON.stringify(list)); }
  catch { /* Keep the current page usable without storage. */ }
}

// Resolve older carts against the current catalogue, including prices and image paths.
function readBag() {
  return loadList('its_cart')
    .filter(row => byId(row?.id) && Number.isSafeInteger(row.qty) && row.qty > 0)
    .map(({id, qty}) => ({id, qty}));
}
let bag = readBag();
let saved = loadList('its_saved').filter(byId);
const bagDialog = document.querySelector('#bag');
const savedDialog = document.querySelector('#wishlist');
const searchDialog = document.querySelector('#search');
const searchInput = searchDialog.querySelector('input');

function updateUI() {
  for (const [key, count] of [['bag', bag.reduce((sum, item) => sum + item.qty, 0)], ['saved', saved.length]]) {
    const badge = document.querySelector('.' + key + '-count');
    badge.textContent = count;
    badge.hidden = !count;
  }
  document.querySelectorAll('.save-product').forEach(btn => {
    btn.setAttribute('aria-pressed', saved.includes(btn.closest('[data-id]').dataset.id));
  });
}
function productRow(product, mode, qty = 1) {
  const name = titleFor(product);
  return `<div class="item" data-id="${product.id}">
    <a href="${ROOT}${product.link}">
      <img src="${ROOT}${product.image}" width="78" height="78" alt="">
      <span>${name}<strong>${money(product.price * qty)}</strong></span>
    </a>
    ${mode === 'bag' ? `<div class="quantity-picker">
      <button data-action="less" aria-label="Decrease ${name} quantity" ${qty === 1 ? 'disabled' : ''}>−</button>
      <span>${qty}</span>
      <button data-action="more" aria-label="Increase ${name} quantity">+</button>
    </div>` : ''}
    ${mode === 'saved' ? '<button class="text-button quick-add">Add to bag</button>' : ''}
    ${mode !== 'search' ? `<button class="tool" data-action="remove" aria-label="Remove ${name}">${icon('close')}</button>` : ''}
  </div>`;
}
function empty(label) {
  return `<div class="empty"><h3>${label}</h3><a class="btn btn-primary" href="${shopURL}">Shop all products</a></div>`;
}
function renderBag() {
  bagDialog.querySelector('.panel-body').innerHTML = bag.length
    ? bag.map(item => productRow(byId(item.id), 'bag', item.qty)).join('')
    : empty('Your bag is empty');
  bagDialog.querySelector('.bag-footer').hidden = !bag.length;
  bagDialog.querySelector('.total strong').textContent = money(subtotal(bag));
  bagDialog.querySelector('.checkout').href = orderLink(bag);
}
function renderSaved() {
  savedDialog.querySelector('.panel-body').innerHTML = saved.length
    ? saved.map(id => productRow(byId(id), 'saved')).join('')
    : empty('Your wishlist is empty');
}
function matchingProducts(query) {
  const normalize = text => text.toLowerCase().replace(/['’]/g, '');
  const words = normalize(query.trim()).split(/\s+/);
  return catalog.filter(p => {
    const text = normalize([p.name, p.tags, p.description].join(' '));
    return words.every(word => text.includes(word));
  });
}
function renderSearch() {
  const query = searchInput.value.trim();
  const matches = matchingProducts(query);
  searchDialog.querySelector('.panel-body').innerHTML = matches.length
    ? matches.map(p => productRow(p, 'search')).join('') : empty('No matching pieces');
}
searchInput.addEventListener('input', renderSearch);

function showPanel(id) {
  document.querySelector('dialog[open]')?.close();
  if (id === 'bag') renderBag();
  if (id === 'wishlist') renderSaved();
  if (id === 'search') renderSearch();
  document.getElementById(id).showModal();
}
function addToBag(id, qty = 1) {
  const item = bag.find(item => item.id === id);
  if (item) item.qty += qty;
  else bag.push({id, qty});
  persist('its_cart', bag);
  updateUI();
  showPanel('bag');
}
document.addEventListener('click', e => {
  const dialog = e.target.closest('dialog');
  if (dialog && (e.target.closest('[data-close], nav a') ||
      (e.target === dialog && (e.clientX < dialog.offsetLeft || e.clientX > dialog.offsetLeft + dialog.offsetWidth)))) {
    dialog.close();
    return;
  }
  const button = e.target.closest('button');
  if (!button) return;
  const {panel, action} = button.dataset;
  if (panel) return showPanel(panel);
  const row = button.closest('[data-id]');
  if (!row) return;
  const {id} = row.dataset;
  if (button.matches('.quick-add')) return addToBag(id);
  if (button.matches('.save-product') || dialog === savedDialog) {
    saved = saved.includes(id) ? saved.filter(value => value !== id) : [...saved, id];
    persist('its_saved', saved);
    if (dialog) renderSaved();
  }
  if (dialog === bagDialog && action) {
    const item = bag.find(item => item.id === id);
    if (action === 'remove') bag = bag.filter(item => item.id !== id);
    else item.qty += action === 'more' ? 1 : -1;
    persist('its_cart', bag);
    renderBag();
    const next = bagDialog.querySelector(`[data-id="${id}"] [data-action="${action}"]:enabled`);
    (next || bagDialog.querySelector('[data-close]')).focus({preventScroll:true});
  }
  updateUI();
});

function refreshStorage() {
  bag = readBag();
  saved = loadList('its_saved').filter(byId);
  updateUI();
  if (bagDialog.open) renderBag();
  if (savedDialog.open) renderSaved();
}
window.addEventListener('storage', refreshStorage);
window.addEventListener('pageshow', event => {
  if (event.persisted) refreshStorage();
});
updateUI();

document.querySelector('#contact-form')?.addEventListener('submit', event => {
  event.preventDefault();
  const field = key => document.getElementById('contact-' + key).value;
  const phone = field('phone') ? '\nPhone: ' + field('phone') : '';
  window.open(whatsapp(`Hello InspireTheSouls!\n\nName: ${field('name')}\nEmail: ${field('email')}${phone}\nSubject: ${field('subject')}\n\n${field('message')}`), '_blank', 'noopener');
});
