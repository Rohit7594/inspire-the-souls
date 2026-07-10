const puppeteer = require('puppeteer');

(async () => {
  const browser = await puppeteer.launch();
  const page = await browser.newPage();

  page.on('console', msg => console.log('PAGE LOG:', msg.text()));
  page.on('pageerror', error => console.log('PAGE ERROR:', error.message));
  page.on('requestfailed', request => console.log('REQUEST FAILED:', request.url(), request.failure().errorText));

  await page.goto('http://localhost:4321/collections/all?q=Amethyst', { waitUntil: 'networkidle0' });

  const products = await page.$$eval('.product-card', cards => {
    return cards.map(c => ({
      title: c.querySelector('.product-card__title') ? c.querySelector('.product-card__title').textContent : 'none',
      display: window.getComputedStyle(c).display
    }));
  });

  console.log("PRODUCTS:", products);
  
  const heading = await page.$eval('.page-hero h1', el => el.textContent).catch(() => 'No heading');
  console.log("HEADING:", heading);

  await browser.close();
})();
