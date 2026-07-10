import os
import glob

base_dir = r"d:\Gen AI\inspire_the_souls\inspire_the_souls_website"
products_pattern = os.path.join(base_dir, "products", "*", "index.html")

old_icons_block = """          <div class="footer-payment-icons">
            <span class="footer-payment-icon"><img src="../../assets/images/icons/visa.svg" alt="VISA" loading="lazy"></span>
            <span class="footer-payment-icon"><img src="../../assets/images/icons/mastercard.svg" alt="MasterCard" loading="lazy"></span>
            <span class="footer-payment-icon"><img src="../../assets/images/icons/americanexpress.svg" alt="AMEX" loading="lazy"></span>
            <span class="footer-payment-icon"><img src="../../assets/images/icons/upi.svg" alt="UPI" loading="lazy"></span>
            <span class="footer-payment-icon"><img src="../../assets/images/icons/googlepay.svg" alt="GPay" loading="lazy"></span>
          </div>"""

new_icons_block = """          <div class="footer-payment-icons">
            <span class="footer-payment-icon"><img src="../../assets/images/icons/visa-pay.svg" alt="VISA" loading="lazy"></span>
            <span class="footer-payment-icon"><img src="../../assets/images/icons/mc-pay.svg" alt="MasterCard" loading="lazy"></span>
            <span class="footer-payment-icon"><img src="../../assets/images/icons/amex-pay.svg" alt="AMEX" loading="lazy"></span>
            <span class="footer-payment-icon"><img src="../../assets/images/icons/upi-pay.svg" alt="UPI" loading="lazy"></span>
            <span class="footer-payment-icon"><img src="../../assets/images/icons/gpay-pay.svg" alt="GPay" loading="lazy"></span>
          </div>"""

def main():
    count = 0
    for file_path in glob.glob(products_pattern):
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
            
        if old_icons_block in content:
            new_content = content.replace(old_icons_block, new_icons_block)
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(new_content)
            count += 1
            print(f"Updated {file_path}")
    print(f"Successfully updated {count} product pages.")

if __name__ == "__main__":
    main()
