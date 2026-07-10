import os
import re
import urllib.request
from bs4 import BeautifulSoup

BASE_DIR = r"d:\Gen AI\inspire_the_souls\inspire_the_souls_website"
BLOG_DIR = os.path.join(BASE_DIR, "blogs", "crystal-chronicles")
IMG_DIR = os.path.join(BASE_DIR, "assets", "images", "blog")

os.makedirs(BLOG_DIR, exist_ok=True)
os.makedirs(IMG_DIR, exist_ok=True)

MAIN_BLOG_URL = 'https://www.inspirethesouls.com/blogs/crystal-chronicles'

def fetch_html(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    return urllib.request.urlopen(req).read().decode('utf-8')

def sanitize_slug(slug):
    # Just in case there's URL encoded characters like %F0...
    import urllib.parse
    s = urllib.parse.unquote(slug)
    # Remove emojis and non-alphanumeric (keep hyphens)
    s = re.sub(r'[^a-zA-Z0-9-]', '', s)
    return s.strip('-')

print("Fetching main blog index...")
html = fetch_html(MAIN_BLOG_URL)
soup = BeautifulSoup(html, 'html.parser')
article_cards = soup.find_all('div', class_='blog-articles__article')

articles = []

for card in article_cards:
    link_tag = card.find('a', class_='full-unstyled-link')
    if not link_tag: continue
    
    href = link_tag.get('href')
    title = link_tag.get_text(strip=True)
    
    # Original slug might have emojis
    raw_slug = href.split('/')[-1]
    slug = sanitize_slug(raw_slug)
    
    # Image
    img_tag = card.find('img')
    img_url = img_tag.get('src') if img_tag else ''
    if img_url and img_url.startswith('//'):
        img_url = 'https:' + img_url
        
    date_tag = card.find('span', class_='circle-divider')
    date = date_tag.get_text(strip=True) if date_tag else ''
    
    articles.append({
        'title': title,
        'slug': slug,
        'raw_url': 'https://www.inspirethesouls.com' + href,
        'img_url': img_url,
        'date': date
    })

print(f"Found {len(articles)} articles.")

# Download images and generate individual pages
for art in articles:
    print(f"Processing article: {art['title']}")
    # Download Image
    local_img_name = f"{art['slug']}.jpg"
    local_img_path = os.path.join(IMG_DIR, local_img_name)
    
    if art['img_url']:
        # sometimes urls have query params like ?v=...
        clean_img_url = art['img_url'].split('?')[0] if '?' in art['img_url'] else art['img_url']
        try:
            req = urllib.request.Request(art['img_url'], headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req) as resp, open(local_img_path, 'wb') as f:
                f.write(resp.read())
        except Exception as e:
            print(f"Error downloading image: {e}")
            local_img_name = ""
    else:
        local_img_name = ""
        
    art['local_img'] = local_img_name
    
    # Fetch full article content
    try:
        art_html = fetch_html(art['raw_url'])
        art_soup = BeautifulSoup(art_html, 'html.parser')
        content_div = art_soup.find('div', class_='article-template__content')
        if not content_div:
            # Fallback
            content_div = art_soup.find('div', class_='rte')
            
        content_inner = content_div.decode_contents() if content_div else "<p>Content not found.</p>"
    except Exception as e:
        print(f"Error fetching article content: {e}")
        content_inner = "<p>Error loading content.</p>"
        
    # Generate Page HTML
    page_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{art['title']} — InspireTheSouls</title>
  <link rel="icon" type="image/png" href="../../../assets/images/Picsart_25-07-14_10-38-54-179.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="stylesheet" href="../../../assets/css/style.css">
  <link rel="stylesheet" href="../../../assets/css/layout.css">
  <link rel="stylesheet" href="../../../assets/css/components.css">
  <style>
    .article-header {{ text-align: center; margin-bottom: var(--space-xl); }}
    .article-meta {{ color: var(--clr-text-muted); font-size: 0.9rem; margin-bottom: var(--space-md); text-transform: uppercase; letter-spacing: 1px; }}
    .article-title {{ font-size: clamp(2rem, 4vw, 3rem); line-height: 1.2; margin-bottom: var(--space-lg); }}
    .article-img {{ width: 100%; border-radius: 8px; margin-bottom: var(--space-xl); }}
    .article-content {{ font-size: 1.1rem; line-height: 1.8; }}
    .article-content h2 {{ margin-top: var(--space-xl); margin-bottom: var(--space-sm); }}
    .article-content img {{ max-width: 100%; height: auto; border-radius: 8px; margin: var(--space-md) 0; }}
  </style>
</head>
<body>
<div id="site-header-placeholder"></div>

<article class="section">
  <div class="container" style="max-width: 800px; margin: 0 auto; padding-top: var(--space-xl);">
    <div class="article-header reveal">
      <div class="article-meta">{art['date']}</div>
      <h1 class="article-title">{art['title']}</h1>
    </div>
    
    {f'<img src="../../../assets/images/blog/{local_img_name}" alt="" class="article-img reveal">' if local_img_name else ''}
    
    <div class="article-content rte reveal">
      {content_inner}
    </div>
    
    <div style="text-align: center; margin-top: var(--space-xxl);">
      <button onclick="window.location.href = ROOT + 'blogs/crystal-chronicles/index.html'" class="btn btn-outline" style="cursor:pointer;">← Back to Crystal Chronicles</button>
    </div>
  </div>
</article>

<div id="site-footer-placeholder"></div>

<script src="../../../assets/js/main.js"></script>
<script src="../../../assets/js/shared.js"></script>
<script src="../../../assets/js/components.js"></script>
</body>
</html>'''

    art_dir = os.path.join(BLOG_DIR, art['slug'])
    os.makedirs(art_dir, exist_ok=True)
    with open(os.path.join(art_dir, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page_html)

# Generate Main Blog Index Page
print("Generating Main Blog Index...")
cards_html = ""
for art in articles:
    img_src = f"../../assets/images/blog/{art['local_img']}" if art.get('local_img') else ""
    cards_html += f'''
      <div class="product-card reveal">
        <a href="{art['slug']}/index.html" style="text-decoration:none; color:inherit;">
          <div class="product-img-wrap" style="aspect-ratio:1.5/1; overflow:hidden;">
            {f'<img src="{img_src}" alt="" style="width:100%; height:100%; object-fit:cover; transition:transform 0.5s;">' if img_src else ''}
          </div>
          <div class="product-info" style="padding:var(--space-md)">
            <div style="font-size:0.8rem; color:var(--clr-accent); margin-bottom:8px; font-weight:600; letter-spacing:1px; text-transform:uppercase;">{art['date']}</div>
            <h3 style="font-size:1.2rem; margin-bottom:12px; line-height:1.4;">{art['title']}</h3>
            <span class="btn btn-accent-outline btn-sm">Read Article</span>
          </div>
        </a>
      </div>'''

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
    <div class="product-grid" style="grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));">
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

print("Blog generation complete!")
