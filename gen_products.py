import os

BASE = r"d:\Gen AI\inspire_the_souls\inspire_the_souls_website"

def related_card(folder, img, title, orig, sale):
    return f'''        <a href="../{folder}/index.html" class="product-card">
          <div class="product-card__image-wrap"><img src="../../assets/images/{img}" alt="{title}" loading="lazy"><span class="product-card__badge">Sale</span></div>
          <div class="product-card__info"><h3 class="product-card__title">{title}</h3><div class="product-card__price"><span class="price-original">Rs. {orig}</span><span class="price-sale">Rs. {sale}</span></div></div>
        </a>'''

def make_product(folder, title, meta, main_img, thumbs, sale_price, orig_price, desc, related):
    sale_num = int(sale_price.replace(',','').replace('.00',''))
    wa_text = f"Hello InspireTheSouls! I want to order: {title} (Rs. {sale_price}). Please confirm!"
    import urllib.parse
    wa_link = f"https://wa.me/__WHATSAPP_NUMBER__?text={urllib.parse.quote(wa_text)}"

    thumbs_html = ''
    for i, t in enumerate(thumbs):
        ac = ' active' if i == 0 else ''
        thumbs_html += f'          <div class="gallery-thumb{ac}"><img src="../../assets/images/{t}" alt="{title}" loading="lazy"></div>\n'

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} â€” InspireTheSouls</title>
  <meta name="description" content="{meta}">
  <link rel="icon" type="image/png" href="../../assets/images/Picsart_25-07-14_10-38-54-179.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="stylesheet" href="../../assets/css/style.css">
  <link rel="stylesheet" href="../../assets/css/layout.css">
  <link rel="stylesheet" href="../../assets/css/components.css">
</head>
<body>
<div id="site-header-placeholder"></div>
<main>
  <div class="container">
    <div class="product-page">
      <div class="product-gallery">
        <div class="gallery-main">
          <button class="gallery-prev">&#8249;</button>
          <img src="../../assets/images/{main_img}" alt="{title}" id="main-img">
          <button class="gallery-next">&#8250;</button>
        </div>
        <div class="gallery-thumbs">
{thumbs_html}        </div>
      </div>
      <div class="product-info">
        <nav class="breadcrumb">
          <a href="../../index.html">Home</a><span>â€º</span>
          <a href="../../collections/all/index.html">All Products</a><span>â€º</span>
          <span>{title}</span>
        </nav>
        <h1 class="product-info__title">{title}</h1>
        <div class="product-info__rating">
          <span class="stars">â˜…â˜…â˜…â˜…â˜…</span>
          <span class="stars-text" style="color:var(--clr-text-muted);font-size:0.85rem">Verified Purchase</span>
        </div>
        <div class="product-info__price">
          <span class="product-price-sale">Rs. {sale_price}</span>
          <span class="product-price-original">Rs. {orig_price}</span>
          <span class="product-badge-sale">Sale</span>
        </div>
        <p style="font-size:0.85rem;color:var(--clr-text-muted);margin-bottom:var(--space-md)">Taxes included. Shipping calculated at checkout.</p>
        <div class="product-info__section">
          <div class="product-info__label">Quantity</div>
          <div class="quantity-picker">
            <button class="qty-btn" onclick="changeQty(-1)">âˆ’</button>
            <input type="number" class="qty-input" id="qty" value="1" min="1" readonly>
            <button class="qty-btn" onclick="changeQty(1)">+</button>
          </div>
        </div>
        <div class="product-actions">
          <button class="btn btn-outline btn-full" onclick="handleAddToCart()">Add to Cart</button>
          <a href="{wa_link}" target="_blank" rel="noopener" class="btn btn-primary btn-full">ðŸ’¬ Buy it Now</a>
        </div>
        <div style="margin-bottom:var(--space-md)">
          <p style="font-size:0.8rem;color:var(--clr-text-muted);margin-bottom:8px">100% secure payment option available</p>
          <div class="footer-payment-icons">
            <span class="footer-payment-icon"><img src="../../assets/images/icons/visa-pay.svg" alt="VISA" loading="lazy"></span>
            <span class="footer-payment-icon"><img src="../../assets/images/icons/mc-pay.svg" alt="MasterCard" loading="lazy"></span>
            <span class="footer-payment-icon"><img src="../../assets/images/icons/amex-pay.svg" alt="AMEX" loading="lazy"></span>
            <span class="footer-payment-icon"><img src="../../assets/images/icons/upi-pay.svg" alt="UPI" loading="lazy"></span>
            <span class="footer-payment-icon"><img src="../../assets/images/icons/gpay-pay.svg" alt="GPay" loading="lazy"></span>
          </div>
        </div>
        <div class="shipping-box">
          <div>Order in the next <span id="ship-timer" class="timer">08h 00m</span> to get your treasure shipped today! â³</div>
          <div class="arrives">Arrives: in 3â€“5 business days ðŸ“¦</div>
        </div>
        <div class="accordion-list">
          <div class="accordion-item"><button class="accordion-header"><span>ðŸšš Free Shipping on Orders Above Rs. 1500</span><span class="accordion-icon">+</span></button><div class="accordion-body"><div class="accordion-body-inner">Free shipping on orders above Rs. 1500. Standard delivery 3â€“5 days.</div></div></div>
          <div class="accordion-item"><button class="accordion-header"><span>ðŸ’µ Cash on Delivery Available</span><span class="accordion-icon">+</span></button><div class="accordion-body"><div class="accordion-body-inner">Pay when your order arrives â€” no online payment needed.</div></div></div>
          <div class="accordion-item"><button class="accordion-header"><span>ðŸ”„ Easy Returns &amp; Exchanges</span><span class="accordion-icon">+</span></button><div class="accordion-body"><div class="accordion-body-inner">7-day return policy for damaged items. Email: contact@inspirethesouls.com</div></div></div>
          <div class="accordion-item"><button class="accordion-header"><span>ðŸ“œ Certificate of Authenticity Included</span><span class="accordion-icon">+</span></button><div class="accordion-body"><div class="accordion-body-inner">Every bracelet includes a Certificate of Authenticity for 100% genuine crystals.</div></div></div>
        </div>
      </div>
    </div>

    <div style="max-width:800px;margin:var(--space-xl) auto;padding-top:var(--space-xl);border-top:1px solid var(--clr-border)">
      <h2 style="margin-bottom:var(--space-md)">Product Description</h2>
      <div class="rte">{desc}</div>
    </div>

    <section class="related-products">
      <div class="section-heading"><h2>You May Also Like</h2></div>
      <div class="products-grid">
{related}
      </div>
    </section>
  </div>
</main>
<div id="site-footer-placeholder"></div>
<script>
const PRODUCT={{id:'{folder}',name:'{title}',price:{sale_num},image:'../../assets/images/{main_img}'}};
function changeQty(d){{const i=document.getElementById('qty');i.value=Math.max(1,parseInt(i.value)+d);}}
function handleAddToCart(){{addToCart({{...PRODUCT,qty:parseInt(document.getElementById('qty').value)}});}}
(function(){{const el=document.getElementById('ship-timer');if(!el)return;const now=new Date(),cut=new Date(now);cut.setHours(20,0,0,0);if(now>cut)cut.setDate(cut.getDate()+1);setInterval(()=>{{const d=cut-new Date(),h=Math.floor(d/3600000).toString().padStart(2,'0'),m=Math.floor((d%3600000)/60000).toString().padStart(2,'0');el.textContent=h+'h '+m+'m';}},1000);}})(  );
</script>
<script src="../../assets/js/main.js"></script>
<script src="../../assets/js/shared.js"></script>
<script src="../../assets/js/components.js"></script>
</body>
</html>'''

    path = os.path.join(BASE, 'products', folder, 'index.html')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Created: {folder}")

# Related snippets
r_amethyst = related_card("mystic-bloom-amethyst-bracelet-soulstone-series", "AMETHYST_FINAL.jpg", "Mystic Bloom â€“ Amethyst Bracelet", "2,100.00", "1,299.00")
r_citrine  = related_card("golden-glow-citrine-bracelet-soulstone-series", "Citrine_Bracelet_from_the_SoulStone_Series.jpg", "Golden Glow â€“ Citrine Bracelet", "2,200.00", "1,299.00")
r_rose     = related_card("heart-bloom-rose-quartz-bracelet-soulstone-series", "RoseQuartz.jpg", "Heart Bloom â€“ Rose Quartz Bracelet", "2,100.00", "1,299.00")
r_tiger    = related_card("golden-vision-tiger-s-eye-bracelet-soulstone-series", "Tigers_Eye_Soulstone_series.jpg", "Golden Vision â€“ Tiger's Eye Bracelet", "2,200.00", "1,299.00")
r_aven     = related_card("green-grace-aventurine-bracelet-soulstone-series", "Aventurine_Bracelet_SoulStone_Series.jpg", "Green Grace â€“ Aventurine Bracelet", "2,100.00", "1,199.00")
r_lapis    = related_card("awaken-the-royal-within-lapis-lazuli-bracelet-soulstone-series", "Lapis_Lazuli_SoulStone_Series.jpg", "Ocean Wisdom â€“ Lapis Lazuli Bracelet", "2,300.00", "1,299.00")
r_quartz   = related_card("crown-of-light-clear-quartz-bracelet-soulstone-series", "Clear_Quartz_SoulStone_Series.jpg", "Crown of Light â€“ Clear Quartz Bracelet", "2,300.00", "1,199.00")
r_chakra   = related_card("7-chakra-balance-crystal-healing-bracelet", "7_Chakra_Bracelet.jpg", "7 Chakra Balance Bracelet", "1,199.00", "899.00")
r_money    = related_card("authentic-money-magnet-bracelet-green-jade-zibu-coin", "Boost_your_wealth_with_our_Money_Magnet_Bracelet_featuring_Green_Jade_Citrine_Aventurine_Pyrite_and_Tiger_Eye..jpg", "Money Magnet Bracelet", "1,699.00", "1,299.00")

# 2. CITRINE
make_product("golden-glow-citrine-bracelet-soulstone-series",
  "Golden Glow â€“ Citrine Bracelet | SoulStone Series",
  "Golden Glow Citrine Bracelet from the SoulStone Series. Solar Plexus activation, abundance, joy and manifestation. Genuine Citrine with certificate of authenticity. Rs. 1,299.",
  "Citrine_Bracelet_from_the_SoulStone_Series.jpg",
  ["Citrine_Bracelet_from_the_SoulStone_Series.jpg","inspirethesouls_citrine-soulstone_bracelet_series.png","inspirethesouls_citrine_soulstone_bracelet_series.jpg","citrine_crystal_bracelet_of_soulstone_series_by_inspire_the_souls.png"],
  "1,299.00","2,200.00",
  """<h3><strong>Ignite your abundance. Radiate joy. Embrace your personal power.</strong></h3>
<p>The <strong>Golden Glow â€“ Citrine Bracelet</strong> is a radiant piece of intentional design, featuring a polished Citrine centerpiece â€” the crystal of manifestation. It is a wearable burst of light, crafted to energize your spirit, attract prosperity, and uplift your mood.</p>
<h3>Crystal Benefits:</h3>
<ul>
  <li><strong>Citrine:</strong> Attracts abundance, success and personal power</li>
  <li><strong>Solar Plexus Activation:</strong> Boosts confidence, self-worth and decision-making</li>
  <li><strong>Joy Amplifier:</strong> Lifts mood and dissolves negativity</li>
</ul>
<h3>Key Features:</h3>
<ul>
  <li>Certificate of Authenticity included</li>
  <li>Real, ethically sourced Citrine crystals</li>
  <li>Hand-strung with intention and care</li>
  <li>Adjustable thread design with golden detailing</li>
</ul>
<p><strong>Shine bright. Attract abundance. Walk your golden path.</strong></p>""",
  "\n".join([r_amethyst, r_rose, r_money, r_chakra]))

# 3. ROSE QUARTZ
make_product("heart-bloom-rose-quartz-bracelet-soulstone-series",
  "Heart Bloom â€“ Rose Quartz Bracelet | SoulStone Series",
  "Heart Bloom Rose Quartz Bracelet from the SoulStone Series. Heart Chakra activation, self-love, emotional healing. Genuine Rose Quartz with certificate. Rs. 1,299.",
  "RoseQuartz.jpg",
  ["RoseQuartz.jpg","rose_quartz_soulstone_series_by_Inspirethesouls.jpg","rose_quartz_crystal_bracelete_of_soulstone_series_by_inspire_the_souls.jpg","rose_quartz_soulstone_series_bracelet_by_inspirethesouls.jpg"],
  "1,299.00","2,100.00",
  """<h3><strong>Open your heart. Embrace softness. Let love lead the way.</strong></h3>
<p>The <strong>Heart Bloom â€“ Rose Quartz Bracelet</strong> is a tender expression of emotional healing and unconditional love. It features a luminous Rose Quartz crystal â€” the stone of the heart â€” framed by smooth pink beads and gold-toned accents.</p>
<h3>Crystal Benefits:</h3>
<ul>
  <li><strong>Rose Quartz:</strong> Encourages self-love, forgiveness and compassion</li>
  <li><strong>Heart Chakra Activation:</strong> Heals emotional wounds and opens you to love</li>
  <li><strong>Soothing Energy:</strong> Calms anxiety and nurtures inner peace</li>
</ul>
<h3>Key Features:</h3>
<ul>
  <li>Certificate of Authenticity included</li>
  <li>Genuine, ethically sourced Rose Quartz crystals</li>
  <li>Adjustable thread design with golden detailing</li>
</ul>
<p><strong>Love deeply. Heal gently. Wear your heart with intention.</strong></p>""",
  "\n".join([r_amethyst, r_citrine, r_lapis, r_aven]))

# 4. TIGER'S EYE
make_product("golden-vision-tiger-s-eye-bracelet-soulstone-series",
  "Golden Vision â€“ Tiger's Eye Bracelet | SoulStone Series",
  "Golden Vision Tiger's Eye Bracelet from the SoulStone Series. Protection, mental clarity and confidence. Genuine Tiger's Eye with certificate. Rs. 1,299.",
  "Tigers_Eye_Soulstone_series.jpg",
  ["Tigers_Eye_Soulstone_series.jpg","tiger_eyes_soulstone_series_by_Inspirethesouls.jpg","tiger_eye_soulstone_series.jpg","tiger_eye_soulstone_series_by_Inspirethesouls.jpg","inspirethesouls_tiger_eye_soulstone_bracelet_series.jpg"],
  "1,299.00","2,200.00",
  """<h3><strong>Stand firm. Walk protected. Let clarity guide your path.</strong></h3>
<p>The <strong>Golden Vision â€“ Tiger's Eye Bracelet</strong> is a bold statement of protection, focus, and inner strength. Tiger's Eye has long been revered as a talisman against ill will and negative energies.</p>
<h3>Crystal Benefits:</h3>
<ul>
  <li><strong>Tiger's Eye:</strong> Wards off negativity and strengthens resilience</li>
  <li><strong>Confidence Amplifier:</strong> Promotes courage and self-assurance</li>
  <li><strong>Mental Focus:</strong> Enhances clarity and decision-making</li>
</ul>
<h3>Key Features:</h3>
<ul>
  <li>Certificate of Authenticity included</li>
  <li>Genuine, ethically sourced Tiger's Eye crystals</li>
  <li>Adjustable thread with golden detailing</li>
</ul>
<p><strong>Protect fiercely. See clearly. Walk in your light.</strong></p>""",
  "\n".join([r_amethyst, r_citrine, r_lapis, r_money]))

# 5. AVENTURINE
make_product("green-grace-aventurine-bracelet-soulstone-series",
  "Green Grace â€“ Aventurine Bracelet | SoulStone Series",
  "Green Grace Aventurine Bracelet from the SoulStone Series. Luck, prosperity, confidence and growth. Genuine Green Aventurine with certificate. Rs. 1,199.",
  "Aventurine_Bracelet_SoulStone_Series.jpg",
  ["Aventurine_Bracelet_SoulStone_Series.jpg","inspirethesouls_green_aventurine_soulstone_bracelet_series.jpg","inspirethesouls_green_aventurine_bracelete_on_men_hand.jpg","green_aventurine_soulstone_series_bracelet_by_inspirethesouls.jpg"],
  "1,199.00","2,100.00",
  """<h3><strong>Invite fortune. Radiate confidence. Grow with grace.</strong></h3>
<p>The <strong>Green Grace â€“ Aventurine Bracelet</strong> features smooth, polished Green Aventurine beads â€” the Stone of Luck â€” believed to attract prosperity, boost self-assurance, and open the heart to new beginnings.</p>
<h3>Crystal Benefits:</h3>
<ul>
  <li><strong>Luck:</strong> Enhances chances of success in all endeavors</li>
  <li><strong>Prosperity:</strong> Attracts wealth and abundance</li>
  <li><strong>Confidence:</strong> Encourages self-belief and optimism</li>
  <li><strong>Growth:</strong> Inspires renewal and personal development</li>
</ul>
<h3>Key Features:</h3>
<ul>
  <li>Certificate of Authenticity included</li>
  <li>Premium natural Green Aventurine beads</li>
  <li>Adjustable durable cord for a perfect fit</li>
</ul>
<p><strong>Wear it as your talisman for good fortune, and let abundance flow effortlessly into your life.</strong></p>""",
  "\n".join([r_amethyst, r_money, r_citrine, r_rose]))

# 6. LAPIS LAZULI
make_product("awaken-the-royal-within-lapis-lazuli-bracelet-soulstone-series",
  "Ocean Wisdom â€“ Lapis Lazuli Bracelet | SoulStone Series",
  "Ocean Wisdom Lapis Lazuli Bracelet from the SoulStone Series. Third Eye Chakra, wisdom, clarity and self-expression. Genuine Lapis Lazuli with certificate. Rs. 1,299.",
  "Lapis_Lazuli_SoulStone_Series.jpg",
  ["Lapis_Lazuli_SoulStone_Series.jpg","lapis_lazuli_soulstone_series_bracelets_by_inspirethesouls.jpg","lapis_lazuli_soulstone_series_bracelet_by_inspirethesouls.jpg","inspirethesouls_lapis_lazuli_soulstone_bracelet_series.jpg"],
  "1,299.00","2,300.00",
  """<h3><strong>Dive deep into clarity. Speak with truth. Let wisdom flow through you.</strong></h3>
<p>The <strong>Ocean Wisdom â€“ Lapis Lazuli Bracelet</strong> captures the essence of the boundless sea, blending celestial-blue Lapis Lazuli with natural golden pyrite flecks â€” a wearable talisman of truth, insight, and spiritual depth.</p>
<h3>Crystal Benefits:</h3>
<ul>
  <li><strong>Lapis Lazuli:</strong> Enhances wisdom, clarity, and self-expression</li>
  <li><strong>Third Eye Activation:</strong> Strengthens intuition and spiritual awareness</li>
  <li><strong>Truth and Protection:</strong> Encourages honesty while shielding from negativity</li>
</ul>
<h3>Key Features:</h3>
<ul>
  <li>Certificate of Authenticity included</li>
  <li>Genuine, ethically sourced Lapis Lazuli crystals</li>
  <li>Adjustable thread design with golden detailing</li>
</ul>
<p><strong>Speak truth. See clearly. Wear your wisdom.</strong></p>""",
  "\n".join([r_amethyst, r_quartz, r_rose, r_tiger]))

# 7. CLEAR QUARTZ
make_product("crown-of-light-clear-quartz-bracelet-soulstone-series",
  "Crown of Light â€“ Clear Quartz Bracelet | SoulStone Series",
  "Crown of Light Clear Quartz Bracelet from the SoulStone Series. The master healer â€” amplifies energy, clarity and spiritual alignment. Genuine Clear Quartz with certificate. Rs. 1,199.",
  "Clear_Quartz_SoulStone_Series.jpg",
  ["Clear_Quartz_SoulStone_Series.jpg","clear_quartz_soulstone_series_bracelet_by_inspirethesouls.jpg","inspirethesouls_clear_quartz_soulstone_bracelet_series.jpg","clear_quartz_soulstone_series_by_Inspirethesouls.jpg"],
  "1,199.00","2,300.00",
  """<h3><strong>Amplify. Align. Illuminate your path.</strong></h3>
<p>The <strong>Crown of Light â€“ Clear Quartz Bracelet</strong> is a timeless symbol of clarity, energy, and elevated intention. Clear Quartz is revered as the ultimate energy amplifier, harmonizing the mind, body, and spirit.</p>
<h3>Crystal Benefits:</h3>
<ul>
  <li><strong>Clear Quartz:</strong> Amplifies energy and intention</li>
  <li><strong>Protection:</strong> Shields from negativity and distortion</li>
  <li><strong>Clarity:</strong> Enhances focus and spiritual alignment</li>
  <li><strong>Healing:</strong> Promotes overall balance and well-being</li>
</ul>
<h3>Key Features:</h3>
<ul>
  <li>Certificate of Authenticity included</li>
  <li>Genuine, ethically sourced Clear Quartz crystals</li>
  <li>Adjustable thread design with golden detailing</li>
</ul>
<p><strong>Shine clearly. Think brightly. Align with your highest light.</strong></p>""",
  "\n".join([r_amethyst, r_lapis, r_citrine, r_chakra]))

# 8. 7 CHAKRA
make_product("7-chakra-balance-crystal-healing-bracelet",
  "7 Chakra Balance â€“ Crystal Healing Bracelet",
  "7 Chakra Crystal Healing Bracelet by InspireTheSouls. Features Amethyst, Lapis Lazuli, Blue Aventurine, Green Aventurine, Tiger's Eye, Carnelian and Red Jasper. Balance all 7 chakras. Rs. 899.",
  "7_Chakra_Bracelet.jpg",
  ["7_Chakra_Bracelet.jpg","Bracelet_7_Chakra_inspirethesouls.jpg","7_Chakra_healing_Bracelet.jpg","Bracelet_7_Chakra.jpg","seven_Chakra_Bracelet.jpg"],
  "899.00","1,199.00",
  """<h3><strong>Awaken your inner harmony. Restore your natural flow of energy.</strong></h3>
<p>The <strong>7 Chakra Balance â€“ Crystal Healing Bracelet</strong> features seven powerful crystals, each aligned with your body's seven energy centers, designed to balance your mind, body, and spirit.</p>
<h3>Crystal Benefits:</h3>
<ul>
  <li><strong>Amethyst</strong> â€“ Crown Chakra: Enhances intuition and spiritual growth</li>
  <li><strong>Lapis Lazuli</strong> â€“ Third Eye: Activates wisdom and truth</li>
  <li><strong>Blue Aventurine</strong> â€“ Throat: Calms the mind and improves communication</li>
  <li><strong>Green Aventurine</strong> â€“ Heart: Promotes emotional healing and heart balance</li>
  <li><strong>Tiger's Eye</strong> â€“ Solar Plexus: Strengthens confidence and willpower</li>
  <li><strong>Carnelian</strong> â€“ Sacral: Boosts vitality and motivation</li>
  <li><strong>Red Jasper</strong> â€“ Root: Grounds energy and builds inner stability</li>
</ul>
<h3>Key Features:</h3>
<ul>
  <li>Premium Natural Crystals â€” Ethically sourced, high-vibration gemstones</li>
  <li>Handcrafted Elegance â€” Expertly made with love and intention</li>
  <li>Adjustable Fit â€” Comfortable for all wrist sizes</li>
  <li>Certificate of Authenticity â€” Guaranteed 100% genuine crystals</li>
</ul>""",
  "\n".join([r_amethyst, r_citrine, r_lapis, r_money]))

# 9. MONEY MAGNET
make_product("authentic-money-magnet-bracelet-green-jade-zibu-coin",
  "Authentic Money Magnet Bracelet with Green Jade Zibu Coin",
  "Authentic Money Magnet Bracelet with Green Jade Zibu Coin, Citrine, Aventurine, Pyrite and Tiger Eye. Manifest abundance and attract financial growth. Energy cleansed. Rs. 1,299.",
  "Boost_your_wealth_with_our_Money_Magnet_Bracelet_featuring_Green_Jade_Citrine_Aventurine_Pyrite_and_Tiger_Eye..jpg",
  ["Boost_your_wealth_with_our_Money_Magnet_Bracelet_featuring_Green_Jade_Citrine_Aventurine_Pyrite_and_Tiger_Eye..jpg","Picsart_25-07-14_20-40-49-526.jpg","Picsart_25-07-14_20-56-44-721.jpg","Picsart_25-07-14_20-40-17-666.jpg","Picsart_25-07-14_19-00-52-702.jpg"],
  "1,299.00","1,699.00",
  """<h3><strong>Manifest abundance. Attract wealth. Align with prosperity.</strong></h3>
<p>The <strong>Money Magnet Bracelet</strong> is a powerful combination of 5 high-vibration crystals, each known to support financial growth, confidence, and success.</p>
<h3>Crystal Benefits:</h3>
<ul>
  <li>ðŸ’š <strong>Green Jade</strong> â€“ Brings harmony and luck in money matters</li>
  <li>ðŸŸ¡ <strong>Citrine</strong> â€“ The Merchant's Stone for abundance and income</li>
  <li>ðŸŒ¿ <strong>Green Aventurine</strong> â€“ Attracts opportunities and prosperity</li>
  <li>ðŸŒŸ <strong>Pyrite</strong> â€“ Sparks confidence, protection and wealth mindset</li>
  <li>ðŸ… <strong>Tiger's Eye</strong> â€“ Enhances decision-making and stability</li>
</ul>
<p><strong>Zibu Coin Charm:</strong> Imprinted with sacred symbols of prosperity and divine flow.</p>
<h3>Key Features:</h3>
<ul>
  <li>Stretchable Fit | Handcrafted | Energy Cleansed | Unisex Design</li>
  <li>Certificate of Authenticity included</li>
  <li>5 genuine crystal types in one powerful bracelet</li>
</ul>
<h3>Ideal For:</h3>
<ul>
  <li>Entrepreneurs and business owners</li>
  <li>Manifestation and abundance seekers</li>
  <li>Anyone seeking financial growth and stability</li>
</ul>
<p><strong>Feel it. Wear it. Attract it.</strong></p>""",
  "\n".join([r_citrine, r_aven, r_tiger, r_chakra]))

# 10. CRYSTAL LAMP
make_product("3d-crystal-lamp-ballassorted-design",
  "Crystal Lamp 3D Ball",
  "3D Crystal Lamp Ball by InspireTheSouls. Laser-engraved spiritual designs inside a polished crystal orb with LED base. Perfect for meditation, decor and gifting. Rs. 699.",
  "Inspire_The_Souls_20250714_035837_0000.png",
  ["Inspire_The_Souls_20250714_035837_0000.png","ChatGPT_Image_Jun_17_2025_03_58_09_AM.png"],
  "699.00","1,699.00",
  """<h3><strong>Illuminate your space with magic and meaning.</strong></h3>
<p>Our <strong>3D Crystal Lamp Ball</strong> is more than just a light â€” it's a window into wonder, designed to soothe the soul and elevate your space.</p>
<p>Each crystal sphere features a beautifully <strong>laser-engraved 3D design</strong> â€” from galaxies and moons to sacred symbols and spiritual patterns floating inside a polished orb. When lit by the LED base, the design <strong>glows with mesmerizing clarity</strong>, filling your room with calming, cosmic energy.</p>
<h3>Why You'll Love It:</h3>
<ul>
  <li>Assorted spiritual and celestial designs</li>
  <li>Touch-controlled LED base with warm ambient glow</li>
  <li>Perfect for meditation corners, bedrooms, desks</li>
  <li>Ideal for gifting â€” birthdays, anniversaries, housewarming</li>
</ul>
<p><strong>Bring light to your intention. Inspire your space.</strong></p>""",
  "\n".join([r_amethyst, r_citrine, r_money, r_chakra]))

print("\nAll 9 remaining product pages created successfully!")

