function initCollection(collection) {
  const params = new URLSearchParams(location.search);
  const query = params.get('q')?.trim();
  const filter = collection.querySelector('#filter');
  const sort = collection.querySelector('#sort');
  const grid = collection.querySelector('.products-grid');
  const cards = Array.from(grid.children);
  const matches = new Set(matchingProducts(query || '').map(p => p.id));
  if (query) {
    document.querySelector('.page-hero h1').textContent = `Results for “${query}”`;
    document.querySelector('.page-hero p').hidden = true;
  }
  filter.value = params.get('intention') || '';
  sort.value = params.get('sort') || '';
  function applyFilters() {
    let count = 0;
    const direction = sort.value === 'asc' ? 1 : -1;
    const ordered = sort.value
      ? [...cards].sort((a,b) => direction * (a.dataset.price - b.dataset.price)) : cards;
    for (const card of ordered) {
      const {id, tags} = card.dataset;
      card.hidden = !matches.has(id) || (filter.value && !tags.split(' ').includes(filter.value));
      if (!card.hidden) count++;
      grid.append(card);
    }
    collection.querySelector('.empty').hidden = count !== 0;
    collection.querySelector('#count').textContent = `${count} product${count === 1 ? '' : 's'}`;
    collection.querySelector('.reset').hidden = !(query || filter.value || sort.value);
  }
  collection.querySelector('.filters').addEventListener('change', () => {
    const url = new URL(location.href);
    for (const [name, value] of [['intention', filter.value], ['sort', sort.value]]) {
      if (value) url.searchParams.set(name, value);
      else url.searchParams.delete(name);
    }
    history.replaceState(null, '', url);
    applyFilters();
  });
  applyFilters();
}

function initProduct(page) {
  const {id} = page.dataset;
  const qty = page.querySelector('#qty');
  const less = page.querySelector('.less');
  const buy = page.querySelector('.buy-now');
  const total = document.createElement('span');
  total.className = 'buy-total';
  buy.append(total);
  function change(delta) {
    qty.value = Math.max(1, qty.valueAsNumber + delta);
    less.disabled = qty.valueAsNumber === 1;
    buy.href = orderLink([{id, qty:qty.valueAsNumber}]);
    total.textContent = money(byId(id).price * qty.valueAsNumber);
  }
  change(0);
  less.addEventListener('click', () => change(-1));
  page.querySelector('.more').addEventListener('click', () => change(1));
  page.querySelector('.add-to-bag').addEventListener('click', () => addToBag(id, qty.valueAsNumber));

  const main = page.querySelector('.gallery-main');
  const image = main.querySelector('img');
  const thumbs = [...page.querySelectorAll('.gallery-thumb')];
  if (thumbs.length < 2) {
    main.querySelectorAll('button').forEach(button => button.hidden = true);
    page.querySelector('.gallery-thumbs').hidden = true;
    return;
  }
  let current = 0;
  function display(index) {
    current = (index + thumbs.length) % thumbs.length;
    const selected = thumbs[current];
    image.src = selected.querySelector('img').src;
    image.alt = `${titleFor(byId(id))}, image ${current + 1} of ${thumbs.length}`;
    thumbs.forEach(button => button.setAttribute('aria-pressed', button === selected));
  }
  display(0);
  thumbs.forEach((button, i) => button.addEventListener('click', () => display(i)));
  main.querySelector('.gallery-next').addEventListener('click', () => display(current + 1));
  main.querySelector('.gallery-prev').addEventListener('click', () => display(current - 1));
  let start;
  main.addEventListener('touchstart', e => {
    start = e.touches.length === 1 ? e.touches[0] : null;
  }, {passive:true});
  main.addEventListener('touchend', e => {
    if (!start) return;
    const dx = start.clientX - e.changedTouches[0].clientX;
    const dy = start.clientY - e.changedTouches[0].clientY;
    if (Math.abs(dx) > Math.max(45, Math.abs(dy))) display(current + Math.sign(dx));
    start = null;
  });
}

document.querySelectorAll('.collection').forEach(initCollection);
document.querySelectorAll('.product-page').forEach(initProduct);
