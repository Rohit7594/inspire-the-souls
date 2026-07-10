import urllib.request
import os

BASE_DIR = r"d:\Gen AI\inspire_the_souls\inspire_the_souls_website\assets\images\icons"

def download(url, filename):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as response:
        with open(os.path.join(BASE_DIR, filename), 'wb') as f:
            f.write(response.read())

try:
    # Google Pay from Wikimedia
    download("https://upload.wikimedia.org/wikipedia/commons/f/f2/Google_Pay_Logo.svg", "gpay-pay.svg")
    print("Downloaded GPay")
except Exception as e:
    print("GPay Error:", e)

try:
    # Amex from Wikimedia
    download("https://upload.wikimedia.org/wikipedia/commons/f/fa/American_Express_logo_%282018%29.svg", "amex-pay.svg")
    print("Downloaded Amex")
except Exception as e:
    print("Amex Error:", e)

try:
    download("https://cdn.worldvectorlogo.com/logos/upi-1.svg", "upi-pay.svg")
    print("Downloaded UPI from WorldVectorLogo")
except Exception as e:
    try:
        download("https://upload.wikimedia.org/wikipedia/commons/e/e1/UPI-Logo-vector.svg", "upi-pay.svg")
        print("Downloaded UPI from Wiki")
    except Exception as e2:
        print("UPI Error:", e2)
