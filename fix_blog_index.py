import os
import json

BASE_DIR = r"d:\Gen AI\inspire_the_souls\inspire_the_souls_website"
BLOG_DIR = os.path.join(BASE_DIR, "blogs", "crystal-chronicles")

articles = [
  {
    "title": "Attract Abundance the Natural Way with a Money Magnet Bracelet",
    "slug": "attract-abundance-the-natural-way-with-a-money-magnet-bracelet",
    "local_img": "attract-abundance-the-natural-way-with-a-money-magnet-bracelet.jpg",
    "date": "February 12, 2026"
  },
  {
    "title": "Attract Love & Abundance: The Power of Crystals 🔮",
    "slug": "attract-love-abundance-the-power-of-crystals",
    "local_img": "attract-love-abundance-the-power-of-crystals.jpg",
    "date": "August 24, 2025"
  },
  {
    "title": "Crystals Explained: How They Work and Why They’re More Than Just Stones 💎✨",
    "slug": "crystals-explained-how-they-work-and-why-they-re-more-than-just-stones",
    "local_img": "crystals-explained-how-they-work-and-why-they-re-more-than-just-stones.jpg",
    "date": "August 17, 2025"
  },
  {
    "title": "Your Birth Date Holds the Key to Your Crystal 🔮",
    "slug": "find-your-perfect-crystal-powered-by-your-date-of-birth",
    "local_img": "find-your-perfect-crystal-powered-by-your-date-of-birth.jpg",
    "date": "August 14, 2025"
  }
]

cards_html = ""
for i, art in enumerate(articles):
    img_src = f"../../assets/images/blog/{art['local_img']}"
    delay = f" reveal-delay-{i}" if i > 0 else ""
    cards_html += f'''
      <a href="javascript:void(0)" onclick="window.location.href = ROOT + 'blogs/crystal-chronicles/{art['slug']}/index.html'" style="text-decoration:none; color:inherit; display:block;">
        <article class="blog-card reveal{delay}">
          <div class="blog-card__img">
            <img src="{img_src}" alt="" loading="lazy">
          </div>
          <div class="blog-card__body">
            <div class="blog-card__category">Crystal Chronicles</div>
            <h3 class="blog-card__title">{art['title']}</h3>
            <div class="blog-card__date">{art['date']}</div>
          </div>
        </article>
      </a>'''

index_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Crystal Chronicles — InspireTheSouls</title>
  <link rel="icon" type="image/png" href="../../assets/images/Picsart_25-07-14_10-38-54-179.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="stylesheet" href="../../assets/css/style.css">
  <link rel="stylesheet" href="../../assets/css/layout.css">
  <link rel="stylesheet" href="../../assets/css/components.css">
</head>
<body>
<div id="site-header-placeholder"></div>

<div class="page-hero">
  <div class="container">
    <h1>Crystal Chronicles</h1>
    <p>Insights, guides, and inspiration for your spiritual journey.</p>
  </div>
</div>

<section class="section">
  <div class="container">
    <div class="blog-grid">
      {cards_html}
    </div>
  </div>
</section>

<div id="site-footer-placeholder"></div>

<script src="../../assets/js/main.js"></script>
<script src="../../assets/js/shared.js"></script>
<script src="../../assets/js/components.js"></script>
</body>
</html>'''

with open(os.path.join(BLOG_DIR, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(index_html)
