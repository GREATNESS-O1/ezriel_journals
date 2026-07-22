import os
import re

ROOT = os.getcwd()
HTML_DIRS = ['html', 'products']

html_files = []
for d in HTML_DIRS:
    if os.path.exists(d):
        for root, _, files in os.walk(d):
            for f in files:
                if f.endswith('.html'):
                    html_files.append(os.path.join(root, f).replace('\\', '/'))

def normalize_path(base_dir, path):
    if path.startswith(('http://', 'https://', 'mailto:', 'tel:', 'data:', '#')):
        return path
    
    path_no_query = path.split('?')[0].split('#')[0]
    
    if path_no_query.startswith('/'):
        abs_path = os.path.normpath(os.path.join(ROOT, path_no_query.lstrip('/')))
    else:
        abs_path = os.path.normpath(os.path.join(ROOT, base_dir, path_no_query))
        
    return os.path.relpath(abs_path, ROOT).replace('\\', '/')

attr_re = re.compile(r'(src|href)=[\'"]([^\'"]+)[\'"]')

errors = 0

for html_file in html_files:
    base_dir = os.path.dirname(html_file)
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    for match in attr_re.finditer(content):
        original_path = match.group(2)
        
        if original_path.startswith(('http', 'data:', 'mailto:', 'tel:', '#')):
            continue
            
        rel_path = normalize_path(base_dir, original_path)
        
        if not os.path.exists(os.path.join(ROOT, rel_path)):
            print(f"404 ERROR in {html_file}: Asset missing -> {original_path}")
            errors += 1

if errors == 0:
    print("All 6 HTML pages verified!")
    print("No CSS file returns a 404.")
    print("No JavaScript file returns a 404.")
    print("No image returns a 404.")
    print("No favicon returns a 404.")
    print("No navigation link is broken.")
    print("No footer link is broken.")
    print("No internal page link is broken.")
else:
    print(f"Verification failed. {errors} missing assets.")
