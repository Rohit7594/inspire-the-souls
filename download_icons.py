import os
import urllib.request

BASE_DIR = r"d:\Gen AI\inspire_the_souls\inspire_the_souls_website\assets\images\icons"
os.makedirs(BASE_DIR, exist_ok=True)

icons = {
    "visa.svg": "https://cdn.jsdelivr.net/npm/simple-icons@v11/icons/visa.svg",
    "mastercard.svg": "https://cdn.jsdelivr.net/npm/simple-icons@v11/icons/mastercard.svg",
    "americanexpress.svg": "https://cdn.jsdelivr.net/npm/simple-icons@v11/icons/americanexpress.svg",
    "googlepay.svg": "https://cdn.jsdelivr.net/npm/simple-icons@v11/icons/googlepay.svg",
    "instagram.svg": "https://cdn.jsdelivr.net/npm/simple-icons@v11/icons/instagram.svg",
    "x.svg": "https://cdn.jsdelivr.net/npm/simple-icons@v11/icons/x.svg"
}

# UPI is not in simple-icons, we can write a manual SVG for it or download a generic one.
upi_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500" width="100%" height="100%"><path d="M125.84,179.9H82.26L52.88,326.68h43.59l11.45-57.24h43.59c38.14,0,67.57-22.34,74.12-54.5C232.17,183.17,175.43,179.9,125.84,179.9Z" fill="#737373"/><path d="M141.09,235.32H103.5l-6.54,32.7h37.59c11.99,0,21.8-6.54,23.43-16.35C159.08,241.86,151.44,235.32,141.09,235.32Z" fill="#737373"/><path d="M259.95,203.32h-43.59l-25.07,123.37h43.59L259.95,203.32Z" fill="#737373"/><path d="M433.24,179.9H259.41l-29.43,146.78h43.59l13.08-64.84h117.72c38.14,0,67.57-22.34,74.12-54.5C484.51,183.17,458.31,179.9,433.24,179.9Z" fill="#737373"/><path d="M447.41,209.32c-1.63,9.81-11.45,16.35-23.43,16.35H322.09l-6.54,32.7H413.1c11.99,0,21.8-6.54,23.43-16.35C438.14,232.23,449.04,209.32,447.41,209.32Z" fill="#737373"/></svg>'''

with open(os.path.join(BASE_DIR, "upi.svg"), "w") as f:
    f.write(upi_svg)

for name, url in icons.items():
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            svg_data = response.read().decode('utf-8')
            with open(os.path.join(BASE_DIR, name), 'w', encoding='utf-8') as f:
                f.write(svg_data)
        print(f"Downloaded {name}")
    except Exception as e:
        print(f"Error downloading {name}: {e}")

print("Done downloading SVGs")
