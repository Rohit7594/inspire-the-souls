import os
BASE = r"d:\Gen AI\inspire_the_souls\inspire_the_souls_website"

def policy_page(folder, title, content):
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>""" + title + """ -- InspireTheSouls</title>
  <meta name="description" content=\"""" + title + """ for InspireTheSouls crystal healing bracelets.\">
  <link rel="icon" type="image/png" href="../../assets/images/Picsart_25-07-14_10-38-54-179.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="stylesheet" href="../../assets/css/style.css">
  <link rel="stylesheet" href="../../assets/css/layout.css">
  <link rel="stylesheet" href="../../assets/css/components.css">
</head>
<body>
<div id="site-header-placeholder"></div>
<div class="page-hero"><div class="container"><h1>""" + title + """</h1><p>Last updated: July 2025</p></div></div>
<section class="section"><div class="container" style="max-width:800px"><div class="rte">""" + content + """</div></div></section>
<div id="site-footer-placeholder"></div>
<script src="../../assets/js/main.js"></script>
<script src="../../assets/js/shared.js"></script>
<script src="../../assets/js/components.js"></script>
</body>
</html>"""
    path = os.path.join(BASE, 'pages', folder, 'index.html')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f'Created: {folder}')

privacy_content = """<h2>1. Information We Collect</h2>
<p>When you place an order or contact us, we may collect your name, email address, phone number, shipping address, and payment information.</p>
<h2>2. How We Use Your Information</h2>
<p>We use this information to process your orders, communicate about your orders, and improve our products and services.</p>
<h2>3. Information Sharing</h2>
<p>We do not sell or trade your personally identifiable information to outside parties. We work with trusted third parties who assist in operating our website and business, under strict confidentiality.</p>
<h2>4. Cookies</h2>
<p>We use cookies to understand your preferences and keep track of your session. You may disable cookies through your browser settings.</p>
<h2>5. Data Security</h2>
<p>We implement security measures to maintain the safety of your personal information.</p>
<h2>6. Contact Us</h2>
<p>Questions? Email us at contact@inspirethesouls.com</p>"""

refund_content = """<h2>Our Return Policy</h2>
<p>We want you to be completely satisfied. If you are not satisfied, please contact us within <strong>7 days of receiving your order</strong>.</p>
<h2>Eligibility for Returns</h2>
<ul>
  <li>Item must be unused and in original condition</li>
  <li>Must be in original packaging</li>
  <li>Must include proof of purchase</li>
</ul>
<h2>Non-Returnable Items</h2>
<ul>
  <li>Used or worn items</li>
  <li>Items damaged due to customer mishandling</li>
  <li>Custom or personalized orders</li>
</ul>
<h2>Refund Process</h2>
<p>Once your return is received and inspected, we will notify you by email. If approved, your refund will be processed within <strong>5-7 business days</strong> to your original payment method.</p>
<h2>Damaged or Defective Items</h2>
<p>If you receive a damaged item, please contact us at contact@inspirethesouls.com with photos within 48 hours of delivery.</p>
<h2>Shipping Costs for Returns</h2>
<p>You are responsible for return shipping costs unless the return is due to our error.</p>"""

shipping_content = """<h2>Processing Time</h2>
<p>All orders are processed within <strong>1-2 business days</strong> after receiving your order confirmation. You will receive a notification when your order has shipped.</p>
<h2>Shipping Rates and Delivery Times</h2>
<p>We currently ship within India only.</p>
<ul>
  <li><strong>Standard Shipping:</strong> 3-5 business days | Rs. 99 (Free on orders above Rs. 1,500)</li>
  <li><strong>Express Shipping:</strong> 1-2 business days | Rs. 199</li>
</ul>
<h2>Cash on Delivery (COD)</h2>
<p>We offer Cash on Delivery for orders within India. COD orders may take an additional 1-2 business days to process.</p>
<h2>Order Tracking</h2>
<p>You will receive a shipment confirmation email with your tracking number once your order has shipped. The tracking number will be active within 24 hours.</p>
<h2>Damages During Shipping</h2>
<p>If your order was damaged during shipping, please contact us immediately with photos at contact@inspirethesouls.com</p>"""

tos_content = """<h2>1. Acceptance of Terms</h2>
<p>By accessing this website, you agree to be bound by these terms and conditions and agree that you are responsible for compliance with any applicable local laws.</p>
<h2>2. Product Descriptions</h2>
<p>We attempt to describe our products as accurately as possible. Crystal properties described are based on traditional and metaphysical uses and are not intended as medical advice.</p>
<h2>3. Pricing</h2>
<p>All prices are in Indian Rupees (INR) inclusive of applicable taxes. We reserve the right to change prices at any time without prior notice.</p>
<h2>4. Crystal Properties Disclaimer</h2>
<p>The crystal healing properties mentioned on this website are based on traditional metaphysical beliefs and are not scientifically proven. They are not intended to diagnose, treat, cure, or prevent any medical condition. Please consult a qualified healthcare provider for medical advice.</p>
<h2>5. Limitations of Liability</h2>
<p>InspireTheSouls shall not be liable for any damages arising from the use or inability to use the materials on our website.</p>
<h2>6. Governing Law</h2>
<p>These terms shall be governed by and construed in accordance with the laws of India.</p>
<h2>7. Contact Us</h2>
<p>For any questions regarding these terms, contact us at contact@inspirethesouls.com</p>"""

policy_page('privacy-policy', 'Privacy Policy', privacy_content)
policy_page('refund-policy', 'Refund Policy', refund_content)
policy_page('shipping-policy', 'Shipping Policy', shipping_content)
policy_page('terms-of-service', 'Terms of Service', tos_content)

print('All policy pages created!')
