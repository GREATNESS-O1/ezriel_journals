import os
import re

files = [
    'html/index.html', 'html/about.html', 'html/faq.html',
    'products/faux-leather-journal.html', 'products/executive-journal.html', 'products/magnetic-ring-journal.html'
]

img_tag = '<img src="../assets/images/new-emblem.jpg" alt="Ezriel Emblem" class="nav__logo-emblem" loading="lazy">\n          '

for file in files:
    if os.path.exists(file):
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check if it already has the emblem to avoid doubling
        if 'nav__logo-emblem' not in content:
            content = content.replace('<svg class="nav__logo-svg"', img_tag + '<svg class="nav__logo-svg"')
            
            with open(file, 'w', encoding='utf-8') as f:
                f.write(content)

print("Emblem HTML injected successfully!")
