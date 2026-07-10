import os
import json
import re

base_dir = r"d:\Gen AI\inspire_the_souls\inspire_the_souls_website"
collections_html_path = os.path.join(base_dir, "collections", "all", "index.html")
output_json_path = os.path.join(base_dir, "assets", "js", "search_index.json")

def extract_text_from_html(html_snippet):
    # Quick and dirty HTML tag removal
    text = re.sub(r'<[^>]+>', ' ', html_snippet)
    # Remove multiple spaces
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def extract_description(product_path):
    try:
        with open(os.path.join(base_dir, product_path), 'r', encoding='utf-8') as f:
            html = f.read()
            # Find the rte div
            match = re.search(r'<div class="rte">(.*?)</div>', html, re.DOTALL)
            if match:
                raw_desc = match.group(1)
                return extract_text_from_html(raw_desc)
    except Exception as e:
        print(f"Error reading {product_path}: {e}")
    return ""

def main():
    with open(collections_html_path, 'r', encoding='utf-8') as f:
        html = f.read()

    # Find all product cards in collections/all/index.html
    # <a href="../../products/..." class="product-card ..."> ... </a>
    # We will use regex to find each card block
    # This regex assumes the a tag closes with </a> before the next product card starts
    
    product_blocks = re.findall(r'<a href="\.\./\.\./(products/[^"]+)" class="product-card[^>]*>.*?</a>', html, re.DOTALL)
    
    # Actually, the above regex might be too greedy. Let's find each a tag and process carefully.
    # A safer approach using split:
    cards_html = html.split('class="product-card')[1:]
    
    products = []
    
    # We will extract href by finding '<a href="../../' manually before the class.
    # Alternatively, just regex on the whole HTML for the exact fields.
    
    # Better yet, regex finditer for: 
    # <a href="../../(products/[^"]+)" class="product-card[^>]*>
    # (.*?)
    # </a>
    matches = re.finditer(r'<a href="\.\./\.\./(products/[^"]+)" class="product-card[^>]*>(.*?)</a>', html, re.DOTALL)
    
    for match in matches:
        link_path = match.group(1)
        inner_html = match.group(2)
        
        # Title
        title_match = re.search(r'<h2 class="product-card__title">(.*?)</h2>', inner_html)
        title = title_match.group(1).strip() if title_match else ""
        
        # Image
        img_match = re.search(r'<img src="\.\./\.\./(assets/images/[^"]+)"', inner_html)
        img_src = img_match.group(1) if img_match else ""
        
        # Price (Current sale price or original price)
        price_match = re.search(r'<span class="price-sale">(.*?)</span>', inner_html)
        if not price_match:
            price_match = re.search(r'<span class="price-original">(.*?)</span>', inner_html)
        price = price_match.group(1).strip() if price_match else ""
        
        # Get description from the product page
        description = extract_description(link_path)
        
        products.append({
            "title": title,
            "link": "/" + link_path,
            "image": "/" + img_src,
            "price": price,
            "description": description
        })
        print(f"Extracted: {title}")
        
    with open(output_json_path, 'w', encoding='utf-8') as f:
        json.dump(products, f, indent=2)
        
    print(f"Successfully generated {output_json_path} with {len(products)} products.")

if __name__ == "__main__":
    main()
