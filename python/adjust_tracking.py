import os
import re

HTML_DIRS = ['html', 'products']

html_files = []
for d in HTML_DIRS:
    if os.path.exists(d):
        for root, _, files in os.walk(d):
            for f in files:
                if f.endswith('.html'):
                    html_files.append(os.path.join(root, f).replace('\\', '/'))

# We need to change letter-spacing="10.5" to letter-spacing="9"
# and change line x1="105" x2="215" to x1="112" x2="208"

for html_file in html_files:
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Update letter spacing on JOURNALS
    content = content.replace('letter-spacing="10.5"', 'letter-spacing="9"')
    
    # Update line width
    content = content.replace('x1="105" y1="57" x2="215"', 'x1="112" y1="57" x2="208"')
    
    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(content)

print("SVG spacing updated!")
