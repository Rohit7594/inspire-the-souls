param()

$base = "d:\Gen AI\inspire_the_souls\inspire_the_souls_website"

function Make-Related($href, $img, $title, $orig, $sale) {
  return @"

        <a href="../../products/$href/index.html" class="product-card">
          <div class="product-card__image-wrap">
            <img src="../../assets/images/$img" alt="$title" loading="lazy">
            <span class="product-card__badge">Sale</span>
          </div>
          <div class="product-card__info">
            <h3 class="product-card__title">$title</h3>
            <div class="product-card__price"><span class="price-original">Rs. $orig</span><span class="price-sale">Rs. $sale</span></div>
          </div>
        </a>
"@
}

function Make-Product {
  param($folder, $title, $metaDesc, $mainImg, $thumbImgs, $ratingText, $salePrice, $origPrice, $desc, $relatedHtml)
  
  $salePriceNum = [int]($salePrice -replace ",","")
  $wa = "https://wa.me/__WHATSAPP_NUMBER__?text=" + [uri]::EscapeDataString("Hello InspireTheSouls! I want to order: $title (Rs. $salePrice)")
  
  $thumbsHtml = ""
  $first = $true
  foreach ($t in $thumbImgs) {
    $ac = if ($first) { " active" } else { "" }
    $thumbsHtml += "          <div class=""gallery-thumb$ac""><img src=""../../assets/images/$t"" alt=""$title"" loading=""lazy""></div>`n"
    $first = $false
  }
  
  $content = "<!DOCTYPE html>`n<html lang=""en"">`n<head>`n  <meta charset=""UTF-8"">`n  <meta name=""viewport"" content=""width=device-width, initial-scale=1.0"">`n  <title>$title -- InspireTheSouls</title>`n  <meta name=""description"" content=""$metaDesc"">`n  <link rel=""icon"" type=""image/png"" href=""../../assets/images/Picsart_25-07-14_10-38-54-179.png"">`n  <link rel=""preconnect"" href=""https://fonts.googleapis.com"">`n  <link rel=""stylesheet"" href=""../../assets/css/style.css"">`n  <link rel=""stylesheet"" href=""../../assets/css/layout.css"">`n  <link rel=""stylesheet"" href=""../../assets/css/components.css"">`n</head>`n<body>`n<div id=""site-header-placeholder""></div>`n<main>`n  <div class=""container"">`n    <div class=""product-page"">`n      <div class=""product-gallery"">`n        <div class=""gallery-main"">`n          <button class=""gallery-prev"">&#8249;</button>`n          <img src=""../../assets/images/$mainImg"" alt=""$title"" id=""main-img"">`n          <button class=""gallery-next"">&#8250;</button>`n        </div>`n        <div class=""gallery-thumbs"">`n$thumbsHtml`n        </div>`n      </div>`n      <div class=""product-info"">`n        <nav class=""breadcrumb""><a href=""../../index.html"">Home</a><span>â€º</span><a href=""../../collections/all/index.html"">All Products</a><span>â€º</span><span>$title</span></nav>`n        <h1 class=""product-info__title"">$title</h1>`n        <div class=""product-info__rating""><span class=""stars"">&#9733;&#9733;&#9733;&#9733;&#9733;</span><span class=""stars-text"">$ratingText</span></div>`n        <div class=""product-info__price""><span class=""product-price-sale"">Rs. $salePrice</span><span class=""product-price-original"">Rs. $origPrice</span><span class=""product-badge-sale"">Sale</span></div>`n        <p style=""font-size:0.85rem;color:var(--clr-text-muted);margin-bottom:var(--space-md)"">Taxes included. Shipping calculated at checkout.</p>`n        <div class=""product-info__section""><div class=""product-info__label"">Quantity</div><div class=""quantity-picker""><button class=""qty-btn"" onclick=""changeQty(-1)"">-</button><input type=""number"" class=""qty-input"" id=""qty"" value=""1"" min=""1"" readonly><button class=""qty-btn"" onclick=""changeQty(1)"">+</button></div></div>`n        <div class=""product-actions""><button class=""btn btn-outline btn-full"" onclick=""handleAddToCart()"">Add to Cart</button><a href=""$wa"" target=""_blank"" rel=""noopener"" class=""btn btn-primary btn-full"">Buy it Now via WhatsApp</a></div>`n        <div style=""margin-bottom:var(--space-md)""><p style=""font-size:0.8rem;color:var(--clr-text-muted);margin-bottom:8px"">100% secure payment option available</p><div class=""payment-icons""><span class=""payment-icon"">VISA</span><span class=""payment-icon"">MC</span><span class=""payment-icon"">AMEX</span><span class=""payment-icon"">UPI</span><span class=""payment-icon"">GPay</span></div></div>`n        <div class=""shipping-box""><div>Order in the next <span id=""ship-timer"">08h 00m</span> to get your treasure shipped today!</div><div class=""arrives"">Arrives: in 3-5 business days</div></div>`n        <div class=""accordion-list""><div class=""accordion-item""><button class=""accordion-header""><span>Free Shipping on Orders Above Rs. 1500</span><span class=""accordion-icon"">+</span></button><div class=""accordion-body""><div class=""accordion-body-inner"">Free shipping on orders above Rs. 1500. Standard delivery in 3-5 business days.</div></div></div><div class=""accordion-item""><button class=""accordion-header""><span>Cash on Delivery Available</span><span class=""accordion-icon"">+</span></button><div class=""accordion-body""><div class=""accordion-body-inner"">Pay when your order arrives.</div></div></div><div class=""accordion-item""><button class=""accordion-header""><span>Easy Returns and Exchanges</span><span class=""accordion-icon"">+</span></button><div class=""accordion-body""><div class=""accordion-body-inner"">7-day return policy for damaged or defective items.</div></div></div><div class=""accordion-item""><button class=""accordion-header""><span>Certificate of Authenticity Included</span><span class=""accordion-icon"">+</span></button><div class=""accordion-body""><div class=""accordion-body-inner"">Every bracelet includes a Certificate of Authenticity for 100% genuine crystals.</div></div></div></div>`n      </div>`n    </div>`n    <div style=""max-width:800px;margin:var(--space-xl) auto;padding-top:var(--space-xl);border-top:1px solid var(--clr-border)""><h2 style=""margin-bottom:var(--space-md)"">Product Description</h2><div class=""rte"">$desc</div></div>`n    <section class=""related-products""><div class=""section-heading""><h2>You May Also Like</h2></div><div class=""products-grid"">$relatedHtml</div></section>`n  </div>`n</main>`n<div id=""site-footer-placeholder""></div>`n<script>`nconst PRODUCT={id:'$folder',name:`"$title`",price:$salePriceNum,image:'../../assets/images/$mainImg'};`nfunction changeQty(d){const i=document.getElementById('qty');i.value=Math.max(1,parseInt(i.value)+d);}`nfunction handleAddToCart(){addToCart({...PRODUCT,qty:parseInt(document.getElementById('qty').value)});}`n(function(){const el=document.getElementById('ship-timer');if(!el)return;const now=new Date(),cut=new Date(now);cut.setHours(20,0,0,0);if(now>cut)cut.setDate(cut.getDate()+1);setInterval(()=>{const d=cut-new Date(),h=Math.floor(d/3600000).toString().padStart(2,'0'),m=Math.floor((d%3600000)/60000).toString().padStart(2,'0');el.textContent=h+'h '+m+'m';},1000);})();`n</script>`n<script src=""../../assets/js/main.js""></script>`n<script src=""../../assets/js/shared.js""></script>`n<script src=""../../assets/js/components.js""></script>`n</body>`n</html>"
  
  $path = "$base\products\$folder\index.html"
  [System.IO.File]::WriteAllText($path, $content, [System.Text.Encoding]::UTF8)
  Write-Host "Created: $folder"
}

# Related snippets
$r_amethyst  = Make-Related "mystic-bloom-amethyst-bracelet-soulstone-series" "AMETHYST_FINAL.jpg" "Mystic Bloom - Amethyst" "2,100.00" "1,299.00"
$r_citrine   = Make-Related "golden-glow-citrine-bracelet-soulstone-series" "Citrine_Bracelet_from_the_SoulStone_Series.jpg" "Golden Glow - Citrine" "2,200.00" "1,299.00"
$r_rose      = Make-Related "heart-bloom-rose-quartz-bracelet-soulstone-series" "RoseQuartz.jpg" "Heart Bloom - Rose Quartz" "2,100.00" "1,299.00"
$r_tiger     = Make-Related "golden-vision-tiger-s-eye-bracelet-soulstone-series" "Tigers_Eye_Soulstone_series.jpg" "Golden Vision - Tiger's Eye" "2,200.00" "1,299.00"
$r_aventurine = Make-Related "green-grace-aventurine-bracelet-soulstone-series" "Aventurine_Bracelet_SoulStone_Series.jpg" "Green Grace - Aventurine" "2,100.00" "1,199.00"
$r_lapis     = Make-Related "awaken-the-royal-within-lapis-lazuli-bracelet-soulstone-series" "Lapis_Lazuli_SoulStone_Series.jpg" "Ocean Wisdom - Lapis Lazuli" "2,300.00" "1,299.00"
$r_quartz    = Make-Related "crown-of-light-clear-quartz-bracelet-soulstone-series" "Clear_Quartz_SoulStone_Series.jpg" "Crown of Light - Clear Quartz" "2,300.00" "1,199.00"
$r_chakra    = Make-Related "7-chakra-balance-crystal-healing-bracelet" "7_Chakra_Bracelet.jpg" "7 Chakra Balance Bracelet" "1,199.00" "899.00"
$r_money     = Make-Related "authentic-money-magnet-bracelet-green-jade-zibu-coin" "Boost_your_wealth_with_our_Money_Magnet_Bracelet_featuring_Green_Jade_Citrine_Aventurine_Pyrite_and_Tiger_Eye..jpg" "Money Magnet Bracelet" "1,699.00" "1,299.00"

# 1. AMETHYST
Make-Product -folder "mystic-bloom-amethyst-bracelet-soulstone-series" `
  -title "Mystic Bloom - Amethyst Bracelet | SoulStone Series" `
  -metaDesc "Mystic Bloom Amethyst Bracelet from the SoulStone Series by InspireTheSouls. Crown Chakra activation, intuition, and spiritual clarity. Genuine amethyst with certificate of authenticity." `
  -mainImg "AMETHYST_FINAL.jpg" `
  -thumbImgs @("AMETHYST_FINAL.jpg","amethyst_soulstone_series_by_Inspirethesouls.jpg","amethyst_soulstone_by_Inspirethesouls.jpg","IMG_20250715_184907.jpg","amethyst_soulstone_series.jpg") `
  -ratingText "Verified Purchase" `
  -salePrice "1,299.00" -origPrice "2,100.00" `
  -desc "<h3><strong>Awaken inner peace. Tap into higher clarity. Protect your energy.</strong></h3><p>The <strong>Mystic Bloom â€“ Amethyst Bracelet</strong> is a handcrafted piece of soulful elegance, featuring a rare, polished Amethyst centerpiece â€” the crown jewel of spiritual healing â€” surrounded by smooth Amethyst beads and radiant gold-toned accents. This timeless fusion of beauty and high vibration is designed to <strong>calm the mind, elevate intuition, and realign your aura</strong>.</p><h3>Crystal Benefits:</h3><ul><li><strong>Amethyst:</strong> Enhances intuition, mental clarity and spiritual protection</li><li><strong>Crown Chakra Activation:</strong> Supports emotional balance and higher self-connection</li><li><strong>Natural Calming Energy:</strong> Eases anxiety and improves focus during meditation</li></ul><h3>Ideal For:</h3><ul><li>Spiritual seekers and meditators</li><li>Those on a healing or manifestation journey</li><li>Daily wear for energy balance</li><li>Meaningful gifting with soul</li></ul><h3>Key Features:</h3><ul><li>Certificate of authenticity included</li><li>Real, ethically sourced Amethyst crystals</li><li>Hand-strung with intention and care</li><li>Adjustable thread design with golden detailing</li><li>More durable and energetically symbolic than elastic</li></ul><p><strong>Step into your power. Align your energy. Own your peace.</strong></p>" `
  -relatedHtml ($r_citrine + $r_rose + $r_tiger + $r_chakra)

# 2. CITRINE
Make-Product -folder "golden-glow-citrine-bracelet-soulstone-series" `
  -title "Golden Glow - Citrine Bracelet | SoulStone Series" `
  -metaDesc "Golden Glow Citrine Bracelet from the SoulStone Series. Solar Plexus activation, abundance, joy and manifestation. Genuine Citrine crystal with certificate of authenticity." `
  -mainImg "Citrine_Bracelet_from_the_SoulStone_Series.jpg" `
  -thumbImgs @("Citrine_Bracelet_from_the_SoulStone_Series.jpg","inspirethesouls_citrine-soulstone_bracelet_series.png","inspirethesouls_citrine_soulstone_bracelet_series.jpg","citrine_crystal_bracelet_of_soulstone_series_by_inspire_the_souls.png") `
  -ratingText "Verified Purchase" `
  -salePrice "1,299.00" -origPrice "2,200.00" `
  -desc "<h3><strong>Ignite your abundance. Radiate joy. Embrace your personal power.</strong></h3><p>The <em>Golden Glow â€“ Citrine Bracelet</em> is a radiant piece of intentional design, featuring a polished Citrine centerpiece â€” the crystal of manifestation â€” framed by smooth Citrine beads and gold-toned accents. It is a wearable burst of light, crafted to energize your spirit, attract prosperity, and uplift your mood.</p><h3>Crystal Benefits:</h3><ul><li><strong>Citrine:</strong> Attracts abundance, success and personal power</li><li><strong>Solar Plexus Activation:</strong> Boosts confidence, self-worth and decision-making</li><li><strong>Natural Joy Amplifier:</strong> Lifts mood and dissolves negativity</li></ul><h3>Ideal For:</h3><ul><li>Manifestation and abundance seekers</li><li>Entrepreneurs, creatives and go-getters</li><li>Daily wear for confidence and positivity</li><li>Gifting with vibrant energy</li></ul><h3>Key Features:</h3><ul><li>Certificate of authenticity included</li><li>Real, ethically sourced Citrine crystals</li><li>Hand-strung with care and high intention</li><li>Adjustable thread design with golden detailing</li></ul><p><strong>Shine bright. Attract abundance. Walk your golden path.</strong></p>" `
  -relatedHtml ($r_amethyst + $r_rose + $r_money + $r_chakra)

# 3. ROSE QUARTZ
Make-Product -folder "heart-bloom-rose-quartz-bracelet-soulstone-series" `
  -title "Heart Bloom - Rose Quartz Bracelet | SoulStone Series" `
  -metaDesc "Heart Bloom Rose Quartz Bracelet from the SoulStone Series. Heart Chakra activation, self-love, emotional healing and compassion. Genuine Rose Quartz with certificate." `
  -mainImg "RoseQuartz.jpg" `
  -thumbImgs @("RoseQuartz.jpg","rose_quartz_soulstone_series_by_Inspirethesouls.jpg","rose_quartz_crystal_bracelete_of_soulstone_series_by_inspire_the_souls.jpg","rose_quartz_soulstone_series_bracelet_by_inspirethesouls.jpg") `
  -ratingText "Verified Purchase" `
  -salePrice "1,299.00" -origPrice "2,100.00" `
  -desc "<h3><strong>Open your heart. Embrace softness. Let love lead the way.</strong></h3><p>The <em>Heart Bloom â€“ Rose Quartz Bracelet</em> is a tender expression of emotional healing and unconditional love. It features a luminous Rose Quartz crystal bar â€” the stone of the heart â€” framed by smooth pink beads and gold-toned accents that reflect warmth, compassion, and divine femininity.</p><h3>Crystal Benefits:</h3><ul><li><strong>Rose Quartz:</strong> Encourages self-love, forgiveness and compassion</li><li><strong>Heart Chakra Activation:</strong> Heals emotional wounds and opens you to love</li><li><strong>Soothing Energy:</strong> Calms anxiety, nurtures inner peace and tenderness</li></ul><h3>Ideal For:</h3><ul><li>Heart-healing journeys and emotional restoration</li><li>Those working on self-worth and inner child connection</li><li>Meaningful gifts of love, care, and emotional presence</li><li>Daily wear to invite softness, empathy and connection</li></ul><h3>Key Features:</h3><ul><li>Certificate of authenticity included</li><li>Genuine, ethically sourced Rose Quartz crystals</li><li>Hand-strung with love, intention and precision</li><li>Adjustable thread design with golden detailing</li></ul><p><strong>Love deeply. Heal gently. Wear your heart with intention.</strong></p>" `
  -relatedHtml ($r_amethyst + $r_citrine + $r_lapis + $r_aventurine)

# 4. TIGER'S EYE
Make-Product -folder "golden-vision-tiger-s-eye-bracelet-soulstone-series" `
  -title "Golden Vision - Tiger's Eye Bracelet | SoulStone Series" `
  -metaDesc "Golden Vision Tiger's Eye Bracelet from the SoulStone Series. Protection, mental clarity and confidence. Genuine Tiger's Eye crystal with certificate of authenticity." `
  -mainImg "Tigers_Eye_Soulstone_series.jpg" `
  -thumbImgs @("Tigers_Eye_Soulstone_series.jpg","tiger_eyes_soulstone_series_by_Inspirethesouls.jpg","tiger_eye_soulstone_series.jpg","tiger_eye_soulstone_series_by_Inspirethesouls.jpg","inspirethesouls_tiger_eye_soulstone_bracelet_series.jpg") `
  -ratingText "Verified Purchase" `
  -salePrice "1,299.00" -origPrice "2,200.00" `
  -desc "<h3><strong>Stand firm. Walk protected. Let clarity guide your path.</strong></h3><p>The <strong>Golden Vision â€“ Tiger's Eye Bracelet</strong> is a bold statement of protection, focus, and inner strength. At its core lies a polished Tiger's Eye crystal bar â€” the guardian stone of courage and insight. Framed by smooth golden-brown beads and luminous gold-toned accents, echoing the warm, earthy glow of sunlight over stone.</p><p>Tiger's Eye has long been revered as a talisman against ill will and negative energies. Its golden bands reflect light in captivating waves â€” a natural phenomenon known as chatoyancy â€” symbolizing the watchful eye that sees clearly and shields fiercely.</p><h3>Crystal Benefits:</h3><ul><li><strong>Tiger's Eye:</strong> Wards off negativity and strengthens resilience</li><li><strong>Confidence Amplifier:</strong> Promotes courage and self-assurance</li><li><strong>Mental Focus:</strong> Enhances clarity and decision-making</li></ul><h3>Ideal For:</h3><ul><li>Daily wear for energy protection</li><li>Periods of transition or new challenges</li><li>Those seeking mental clarity and emotional stability</li><li>Meaningful gifts for encouragement and strength</li></ul><h3>Key Features:</h3><ul><li>Certificate of authenticity included</li><li>Genuine, ethically sourced Tiger's Eye crystals</li><li>Adjustable thread with golden detailing</li></ul><p><strong>Protect fiercely. See clearly. Walk in your light.</strong></p>" `
  -relatedHtml ($r_amethyst + $r_citrine + $r_lapis + $r_money)

# 5. AVENTURINE
Make-Product -folder "green-grace-aventurine-bracelet-soulstone-series" `
  -title "Green Grace - Aventurine Bracelet | SoulStone Series" `
  -metaDesc "Green Grace Aventurine Bracelet from the SoulStone Series. Luck, prosperity, confidence and growth. Genuine Green Aventurine with certificate of authenticity." `
  -mainImg "Aventurine_Bracelet_SoulStone_Series.jpg" `
  -thumbImgs @("Aventurine_Bracelet_SoulStone_Series.jpg","inspirethesouls_green_aventurine_soulstone_bracelet_series.jpg","inspirethesouls_green_aventurine_bracelete_on_men_hand.jpg","green_aventurine_soulstone_series_bracelet_by_inspirethesouls.jpg") `
  -ratingText "Verified Purchase" `
  -salePrice "1,199.00" -origPrice "2,100.00" `
  -desc "<h3><strong>Invite fortune. Radiate confidence. Grow with grace.</strong></h3><p>The <strong>Green Grace â€“ Aventurine Bracelet</strong> is a symbol of opportunity and renewal, featuring smooth, polished Green Aventurine beads paired with a sleek crystal bar centerpiece and delicate gold accents. Known as the <em>Stone of Luck</em>, Green Aventurine is believed to attract prosperity, boost self-assurance, and open the heart to new beginnings.</p><h3>Crystal Benefits:</h3><ul><li><strong>Luck:</strong> Enhances chances of success in endeavors</li><li><strong>Prosperity:</strong> Attracts wealth and abundance</li><li><strong>Confidence:</strong> Encourages self-belief and optimism</li><li><strong>Growth:</strong> Inspires renewal and personal development</li></ul><h3>Ideal For:</h3><ul><li>New beginnings and career opportunities</li><li>Those seeking prosperity and positive outcomes</li><li>Daily wear to inspire confidence and optimism</li><li>Meaningful gifts of encouragement and success</li></ul><h3>Key Features:</h3><ul><li>Certificate of authenticity included</li><li>Premium natural Green Aventurine beads</li><li>Elegant gold-toned accents for a luxurious finish</li><li>Adjustable durable cord for a perfect fit</li></ul><p><strong>Wear it as your talisman for good fortune, and let abundance flow effortlessly into your life.</strong></p>" `
  -relatedHtml ($r_amethyst + $r_money + $r_citrine + $r_rose)

# 6. LAPIS LAZULI
Make-Product -folder "awaken-the-royal-within-lapis-lazuli-bracelet-soulstone-series" `
  -title "Ocean Wisdom - Lapis Lazuli Bracelet | SoulStone Series" `
  -metaDesc "Ocean Wisdom Lapis Lazuli Bracelet from the SoulStone Series. Third Eye Chakra, wisdom, clarity and self-expression. Genuine Lapis Lazuli with certificate of authenticity." `
  -mainImg "Lapis_Lazuli_SoulStone_Series.jpg" `
  -thumbImgs @("Lapis_Lazuli_SoulStone_Series.jpg","lapis_lazuli_soulstone_series_bracelets_by_inspirethesouls.jpg","lapis_lazuli_soulstone_series_bracelet_by_inspirethesouls.jpg","inspirethesouls_lapis_lazuli_soulstone_bracelet_series.jpg") `
  -ratingText "Verified Purchase" `
  -salePrice "1,299.00" -origPrice "2,300.00" `
  -desc "<h3><strong>Dive deep into clarity. Speak with truth. Let wisdom flow through you.</strong></h3><p>The <strong>Ocean Wisdom â€“ Lapis Lazuli Bracelet</strong> captures the essence of the boundless sea and the infinite sky, blending their energy into a talisman of truth, insight, and spiritual depth. Crafted from rich, celestial-blue Lapis Lazuli beads adorned with natural golden pyrite flecks, this piece mirrors the shimmering horizon where water meets light.</p><p>Treasured for millennia as the Stone of Wisdom, Lapis Lazuli is known to awaken inner vision, enhance communication, and guide you toward authenticity.</p><h3>Crystal Benefits:</h3><ul><li><strong>Lapis Lazuli:</strong> Enhances wisdom, clarity, and self-expression</li><li><strong>Third Eye Chakra Activation:</strong> Strengthens intuition and spiritual awareness</li><li><strong>Truth and Protection:</strong> Encourages honesty while shielding from negativity</li></ul><h3>Ideal For:</h3><ul><li>Energy workers and spiritual seekers</li><li>Those wishing to speak authentically and with confidence</li><li>Meditation and deep spiritual alignment</li><li>Meaningful gifts symbolizing wisdom, truth, and personal power</li></ul><h3>Key Features:</h3><ul><li>Certificate of authenticity included</li><li>Genuine, ethically sourced natural Lapis Lazuli</li><li>Hand-strung with precision and care</li><li>Adjustable thread design with golden detailing</li></ul><p><strong>Speak truth. See clearly. Wear your wisdom.</strong></p>" `
  -relatedHtml ($r_amethyst + $r_quartz + $r_rose + $r_tiger)

# 7. CLEAR QUARTZ
Make-Product -folder "crown-of-light-clear-quartz-bracelet-soulstone-series" `
  -title "Crown of Light - Clear Quartz Bracelet | SoulStone Series" `
  -metaDesc "Crown of Light Clear Quartz Bracelet from the SoulStone Series. The master healer â€” amplifies energy, clarity and spiritual alignment. Genuine Clear Quartz with certificate." `
  -mainImg "Clear_Quartz_SoulStone_Series.jpg" `
  -thumbImgs @("Clear_Quartz_SoulStone_Series.jpg","clear_quartz_soulstone_series_bracelet_by_inspirethesouls.jpg","inspirethesouls_clear_quartz_soulstone_bracelet_series.jpg","clear_quartz_soulstone_series_by_Inspirethesouls.jpg") `
  -ratingText "Verified Purchase" `
  -salePrice "1,199.00" -origPrice "2,300.00" `
  -desc "<h3><strong>Amplify. Align. Illuminate your path.</strong></h3><p>The <strong>Crown of Light â€“ Clear Quartz Bracelet</strong> is a timeless symbol of clarity, energy, and elevated intention. At its heart lies a polished Clear Quartz crystal bar â€” the master healer â€” framed by luminous white beads and refined gold-toned accents, creating an aura of pure elegance and balance.</p><p>Clear Quartz is revered as the ultimate energy amplifier, harmonizing the mind, body, and spirit. Its transparent beauty refracts light into subtle rainbows, symbolizing the infinite potential within you.</p><h3>Crystal Benefits:</h3><ul><li><strong>Clear Quartz:</strong> Amplifies energy and intention</li><li><strong>Protection:</strong> Shields from negativity and distortion</li><li><strong>Clarity:</strong> Enhances focus and spiritual alignment</li><li><strong>Healing:</strong> Promotes overall balance and well-being</li></ul><h3>Ideal For:</h3><ul><li>Mindfulness and meditation practices</li><li>Energy workers and spiritual alignment</li><li>Everyday wear to subtly elevate any outfit</li><li>Professionals seeking mental focus and productivity</li><li>Gifting as a symbol of purity and new beginnings</li></ul><h3>Key Features:</h3><ul><li>Certificate of authenticity included</li><li>Genuine, ethically sourced natural Clear Quartz crystals</li><li>Hand-strung with love, intention and precision</li><li>Adjustable thread design with golden detailing</li></ul><p><strong>Shine clearly. Think brightly. Align with your highest light.</strong></p>" `
  -relatedHtml ($r_amethyst + $r_lapis + $r_citrine + $r_chakra)

# 8. 7 CHAKRA
Make-Product -folder "7-chakra-balance-crystal-healing-bracelet" `
  -title "7 Chakra Balance - Crystal Healing Bracelet" `
  -metaDesc "7 Chakra Crystal Healing Bracelet by InspireTheSouls. Amethyst, Lapis Lazuli, Blue Aventurine, Green Aventurine, Tiger's Eye, Carnelian and Red Jasper. Balance all 7 chakras." `
  -mainImg "7_Chakra_Bracelet.jpg" `
  -thumbImgs @("7_Chakra_Bracelet.jpg","Bracelet_7_Chakra_inspirethesouls.jpg","7_Chakra_healing_Bracelet.jpg","Bracelet_7_Chakra.jpg","seven_Chakra_Bracelet.jpg") `
  -ratingText "Verified Purchase" `
  -salePrice "899.00" -origPrice "1,199.00" `
  -desc "<h3><strong>Product Description</strong></h3><p>Awaken your inner harmony and restore your natural flow of energy with the <strong>7 Chakra Crystal Healing Bracelet.</strong></p><p>Each bead is carefully chosen from seven powerful crystals, aligned with your body's seven chakras, designed to balance your mind, body, and spirit.</p><h3>Crystal Benefits:</h3><ul><li><strong>Amethyst</strong> â€“ Enhances intuition and spiritual growth</li><li><strong>Lapis Lazuli</strong> â€“ Activates wisdom and truth</li><li><strong>Blue Aventurine</strong> â€“ Calms the mind and improves communication</li><li><strong>Green Aventurine</strong> â€“ Promotes emotional healing and heart balance</li><li><strong>Tiger's Eye</strong> â€“ Strengthens confidence and willpower</li><li><strong>Carnelian</strong> â€“ Boosts vitality and motivation</li><li><strong>Red Jasper</strong> â€“ Grounds energy and builds inner stability</li></ul><h3>Ideal For:</h3><ul><li>Those seeking emotional, mental, and spiritual balance</li><li>Meditation, yoga, and spiritual practices</li><li>Enhancing focus, positivity, and self-awareness</li><li>Anyone wanting to align their seven chakras naturally</li></ul><h3>Key Features:</h3><ul><li>Premium Natural Crystals â€“ Ethically sourced, high-vibration gemstones</li><li>Handcrafted Elegance â€“ Expertly made with love and intention</li><li>Adjustable Fit â€“ Comfortable design suitable for all wrist sizes</li><li>Energy Alignment â€“ Crafted to balance your seven chakras</li><li>Certificate of Authenticity â€“ Guaranteed 100% genuine crystals</li></ul>" `
  -relatedHtml ($r_amethyst + $r_citrine + $r_lapis + $r_money)

# 9. MONEY MAGNET
Make-Product -folder "authentic-money-magnet-bracelet-green-jade-zibu-coin" `
  -title "Authentic Money Magnet Bracelet with Green Jade Zibu Coin" `
  -metaDesc "Authentic Money Magnet Bracelet with Green Jade Zibu Coin, Citrine, Aventurine, Pyrite and Tiger Eye. Manifest abundance and attract financial growth. Energy cleansed." `
  -mainImg "Boost_your_wealth_with_our_Money_Magnet_Bracelet_featuring_Green_Jade_Citrine_Aventurine_Pyrite_and_Tiger_Eye..jpg" `
  -thumbImgs @("Boost_your_wealth_with_our_Money_Magnet_Bracelet_featuring_Green_Jade_Citrine_Aventurine_Pyrite_and_Tiger_Eye..jpg","Picsart_25-07-14_20-40-49-526.jpg","Picsart_25-07-14_20-56-44-721.jpg","Picsart_25-07-14_20-40-17-666.jpg","Picsart_25-07-14_19-00-52-702.jpg") `
  -ratingText "5 reviews" `
  -salePrice "1,299.00" -origPrice "1,699.00" `
  -desc "<h3>Product Description</h3><p><strong>Manifest abundance. Attract wealth. Align with prosperity.</strong></p><p>The <strong>Money Magnet Bracelet</strong> is a powerful combination of 5 high-vibration crystals, each known to support financial growth, confidence, and success:</p><ul><li>ðŸ’š <strong>Green Jade</strong> â€“ Brings harmony and luck in money matters</li><li>ðŸŸ¡ <strong>Citrine</strong> â€“ The Merchant's Stone for abundance and income</li><li>ðŸŒ¿ <strong>Green Aventurine</strong> â€“ Attracts opportunities and prosperity</li><li>ðŸŒŸ <strong>Pyrite</strong> â€“ Sparks confidence, protection and wealth mindset</li><li>ðŸ… <strong>Tiger's Eye</strong> â€“ Enhances decision-making and stability</li></ul><p><strong>Zibu Coin Charm:</strong> Imprinted with sacred symbols of prosperity and divine flow.</p><h4>Key Features:</h4><p>Stretchable Fit | Handcrafted | Energy Cleansed | Unisex Design | Certificate included</p><h4>Ideal for:</h4><ul><li>Anyone seeking financial growth and stability</li><li>Manifestation and abundance seekers</li><li>Spiritual souls working with wealth energy</li><li>Entrepreneurs and business owners</li><li>Gifting with intention and purpose</li></ul><p><strong>Feel it. Wear it. Attract it.</strong></p>" `
  -relatedHtml ($r_citrine + $r_aventurine + $r_tiger + $r_chakra)

# 10. CRYSTAL LAMP
Make-Product -folder "3d-crystal-lamp-ballassorted-design" `
  -title "Crystal Lamp 3D Ball" `
  -metaDesc "3D Crystal Lamp Ball by InspireTheSouls. Laser-engraved spiritual designs inside a polished crystal orb with LED base. Perfect for meditation, decor and gifting." `
  -mainImg "Inspire_The_Souls_20250714_035837_0000.png" `
  -thumbImgs @("Inspire_The_Souls_20250714_035837_0000.png","Inspire_The_Souls_20250714_040356_0000.png","ChatGPT_Image_Jun_17_2025_03_58_09_AM.png") `
  -ratingText "Verified Purchase" `
  -salePrice "699.00" -origPrice "1,699.00" `
  -desc "<h3>Product Description</h3><p>Illuminate your space with magic and meaning.</p><p>Our <strong>3D Crystal Lamp Ball</strong> is more than just a light â€” it's a window into wonder, designed to soothe the soul and elevate your space.</p><p>Each crystal sphere features a beautifully <strong>laser-engraved 3D design</strong> ranging from galaxies and moons to sacred symbols and spiritual patterns floating inside a polished orb. When lit from below by the soft LED base, the entire design <strong>glows with mesmerizing clarity</strong>, filling your room with calming, cosmic energy.</p><h3>Why You'll Love It:</h3><ul><li>Assorted spiritual and celestial designs from stars to sacred geometry</li><li>Touch-controlled LED base â€” warm, ambient glow to set the mood</li><li>Perfect for meditation corners, bedrooms, desks, or gifting</li><li>Ideal for birthdays, anniversaries, or soul-soothing surprises</li></ul><p><strong>Bring light to your intention. Inspire your space.</strong></p>" `
  -relatedHtml ($r_amethyst + $r_citrine + $r_money + $r_chakra)

Write-Host ""
Write-Host "All 10 product pages created successfully!"

