import os
import glob
import sys

def main():
    # Read the secret from the environment variables
    whatsapp_number = os.environ.get("WHATSAPP_NUMBER")
    
    if not whatsapp_number:
        print("Error: WHATSAPP_NUMBER environment variable is not set.")
        sys.exit(1)

    print(f"Injecting WhatsApp number ending in ...{whatsapp_number[-4:]}")

    # Find all HTML and JS files in the project
    patterns = ["**/*.html", "**/*.js"]
    
    count = 0
    for pattern in patterns:
        for file_path in glob.glob(pattern, recursive=True):
            if "node_modules" in file_path or ".git" in file_path:
                continue
                
            try:
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
            except Exception as e:
                continue
                
            if "__WHATSAPP_NUMBER__" in content:
                new_content = content.replace("__WHATSAPP_NUMBER__", whatsapp_number)
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(new_content)
                count += 1
                
    print(f"Successfully injected secret into {count} files.")

if __name__ == "__main__":
    main()
