import os
import urllib.request

BASE_DIR = r"d:\Gen AI\inspire_the_souls\inspire_the_souls_website\assets\images\icons"
os.makedirs(BASE_DIR, exist_ok=True)

icons = {
    "visa.svg": "https://upload.wikimedia.org/wikipedia/commons/5/5e/Visa_Inc._logo.svg",
    "mastercard.svg": "https://upload.wikimedia.org/wikipedia/commons/2/2a/Mastercard-logo.svg",
    "americanexpress.svg": "https://upload.wikimedia.org/wikipedia/commons/f/fa/American_Express_logo_%282018%29.svg",
    "googlepay.svg": "https://upload.wikimedia.org/wikipedia/commons/f/f2/Google_Pay_Logo.svg",
    "upi.svg": "https://upload.wikimedia.org/wikipedia/commons/e/e1/UPI-Logo-vector.svg"
}

for name, url in icons.items():
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            svg_data = response.read().decode('utf-8')
            with open(os.path.join(BASE_DIR, name), 'w', encoding='utf-8') as f:
                f.write(svg_data)
        print(f"Downloaded colorful {name}")
    except Exception as e:
        print(f"Error downloading {name}: {e}")

print("Done downloading colorful SVGs")
