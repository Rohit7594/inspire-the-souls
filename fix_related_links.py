import os
import glob
import re

base_dir = r"d:\Gen AI\inspire_the_souls\inspire_the_souls_website"
products_pattern = os.path.join(base_dir, "products", "*", "index.html")

def main():
    count = 0
    # Match href="../something"
    pattern = re.compile(r'href="\.\./([^/"]+)/index\.html"')
    
    for file_path in glob.glob(products_pattern):
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
            
        new_content = pattern.sub(r'href="../../products/\1/index.html"', content)
        
        if new_content != content:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(new_content)
            count += 1
            print(f"Updated {file_path}")
            
    print(f"Successfully updated {count} product pages.")

if __name__ == "__main__":
    main()
