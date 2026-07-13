import os

for root, _, files in os.walk(r"d:\Gen AI\inspire_the_souls\inspire_the_souls_website"):
    for file in files:
        if file.endswith(".html"):
            path = os.path.join(root, file)
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
            
            content = content.replace('v=9', 'v=10')
            if 'v=10' not in content:
                content = content.replace('src="assets/js/main.js"', 'src="assets/js/main.js?v=10"')
                content = content.replace('src="../../assets/js/main.js"', 'src="../../assets/js/main.js?v=10"')
                content = content.replace('src="assets/js/shared.js"', 'src="assets/js/shared.js?v=10"')
                content = content.replace('src="../../assets/js/shared.js"', 'src="../../assets/js/shared.js?v=10"')
                
            content = content.replace('href="assets/css/style.css"', 'href="assets/css/style.css?v=10"')
            content = content.replace('href="../../assets/css/style.css"', 'href="../../assets/css/style.css?v=10"')
            
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)

print("Cache busted in all HTML files.")
