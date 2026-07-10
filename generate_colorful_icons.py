import os

BASE_DIR = r"d:\Gen AI\inspire_the_souls\inspire_the_souls_website\assets\images\icons"
os.makedirs(BASE_DIR, exist_ok=True)

# 1. Visa (Colorful Blue)
visa = '''<svg role="img" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><path fill="#1434CB" d="M11.666 19.349H8.718l1.83-11.472h2.949zM7.228 15.65c-.046-.22-.656-3.32-3.151-6.702l-1.921 10.4h2.981l.596-1.636h3.645l.341 1.636h2.628L9.932 7.877H6.969c-.58 0-1.045.328-1.277.838L.044 19.349H3.14l.623-1.688h4.29zm-1.89-3.957h2.518l-1.267-6.046zM24 7.877h-2.909c-.596 0-1.041.229-1.3.834L15.351 19.35h3.093l.617-1.683h3.766l.352 1.683h2.72L22.42 7.877h-3.692l1.272 5.922zm-2.073 7.854h-2.528l1.277-6.045zM17.842 9.071c-1.39-.636-3.73-.974-5.918 1.085-1.745 1.644-1.884 3.732-.303 5.092 1.139.98 2.503 1.258 4.093.856l.332-1.745c-1.218.423-2.613.256-3.143-.327-.474-.522-.44-1.503.493-2.222.846-.653 2.195-.877 3.394-.486.993.325 1.571 1.216 1.458 2.378l2.946-.615c.162-2.316-1.31-3.69-3.352-4.016z"/></svg>'''

# 2. Mastercard (Red and Yellow)
mastercard = '''<svg viewBox="0 0 100 60" xmlns="http://www.w3.org/2000/svg">
  <circle cx="35" cy="30" r="30" fill="#EB001B"/>
  <circle cx="65" cy="30" r="30" fill="#F79E1B"/>
  <path d="M50 8a30 30 0 0 0 0 44 30 30 0 0 0 0-44z" fill="#FF5F00"/>
</svg>'''

# 3. Amex (Blue Box)
amex = '''<svg viewBox="0 0 100 60" xmlns="http://www.w3.org/2000/svg">
  <rect width="100" height="60" rx="10" fill="#006FCF"/>
  <text x="50" y="36" font-family="Arial, sans-serif" font-weight="900" font-size="20" fill="#FFFFFF" font-style="italic" text-anchor="middle" letter-spacing="1">AMEX</text>
</svg>'''

# 4. GPay (Colorful G, Grey Pay)
gpay = '''<svg viewBox="0 0 120 40" xmlns="http://www.w3.org/2000/svg">
  <!-- Google G -->
  <path fill="#4285F4" d="M21.2 20.3c0-1.4-.1-2.7-.4-4H10.9v7.5h5.8c-.2 2.4-1.8 4.5-4 5.9l5.9 4.6c3.4-3.2 5.6-7.8 5.6-14z"/>
  <path fill="#34A853" d="M10.9 30.7c2.9 0 5.3-1 7.1-2.6l-5.9-4.6c-1 .7-2.2 1.1-3.5 1.1-2.7 0-5-1.8-5.8-4.3H-3.5v4.8c1.9 3.7 5.7 6.6 9.4 6.6h5z"/>
  <path fill="#FBBC05" d="M5.1 20.3c0-1 .2-2 .5-3v-4.8H-3.5C-4.1 14.1-4.4 17.2-4.4 20.3s.3 6.2 1 8.3L5.6 24c-.3-.9-.5-2.1-.5-3.7z"/>
  <path fill="#EA4335" d="M10.9 9.8c1.6 0 3 .5 4.1 1.6L18 8.4C16.1 6.6 13.7 5.6 10.9 5.6c-4.2 0-7.8 2.4-9.6 5.9l6.3 4.8c.8-2.5 3.1-4.3 5.8-4.3z"/>
  <!-- Pay -->
  <text x="28" y="27" font-family="sans-serif" font-weight="bold" font-size="22" fill="#5F6368" letter-spacing="-1">Pay</text>
</svg>'''

# 5. UPI (Green, Orange, Grey)
upi = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500">
  <path d="M125.84,179.9H82.26L52.88,326.68h43.59l11.45-57.24h43.59c38.14,0,67.57-22.34,74.12-54.5C232.17,183.17,175.43,179.9,125.84,179.9Z" fill="#737373"/>
  <path d="M141.09,235.32H103.5l-6.54,32.7h37.59c11.99,0,21.8-6.54,23.43-16.35C159.08,241.86,151.44,235.32,141.09,235.32Z" fill="#E9691F"/>
  <path d="M259.95,203.32h-43.59l-25.07,123.37h43.59L259.95,203.32Z" fill="#737373"/>
  <path d="M433.24,179.9H259.41l-29.43,146.78h43.59l13.08-64.84h117.72c38.14,0,67.57-22.34,74.12-54.5C484.51,183.17,458.31,179.9,433.24,179.9Z" fill="#007F3E"/>
  <path d="M447.41,209.32c-1.63,9.81-11.45,16.35-23.43,16.35H322.09l-6.54,32.7H413.1c11.99,0,21.8-6.54,23.43-16.35C438.14,232.23,449.04,209.32,447.41,209.32Z" fill="#007F3E"/>
</svg>'''

icons = {
    "visa.svg": visa,
    "mastercard.svg": mastercard,
    "americanexpress.svg": amex,
    "googlepay.svg": gpay,
    "upi.svg": upi
}

for name, svg_data in icons.items():
    with open(os.path.join(BASE_DIR, name), 'w', encoding='utf-8') as f:
        f.write(svg_data)
    print(f"Generated clean colorful {name}")
