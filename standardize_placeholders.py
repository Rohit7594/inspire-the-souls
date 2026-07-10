import os
import glob
import re

base_dir = r"d:\Gen AI\inspire_the_souls\inspire_the_souls_website"
patterns = [
    os.path.join(base_dir, "**", "*.html"),
    os.path.join(base_dir, "**", "*.js"),
    os.path.join(base_dir, "*.ps1"),
    os.path.join(base_dir, "*.py")
]

def main():
    for pattern in patterns:
        for file_path in glob.glob(pattern, recursive=True):
            if "node_modules" in file_path or ".git" in file_path:
                continue
                
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
                
            new_content = content.replace("__WHATSAPP_NUMBER__", "__WHATSAPP_NUMBER__").replace("__WHATSAPP_NUMBER__", "__WHATSAPP_NUMBER__")
            
            if new_content != content:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(new_content)
                print(f"Standardized {file_path}")

if __name__ == "__main__":
    main()
