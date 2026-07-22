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

old_svg_regex = re.compile(r'<svg class="nav__logo-svg" viewBox="90 0 140 90".*?</svg>', re.DOTALL)

new_svg = '''<svg class="nav__logo-svg" viewBox="70 0 180 90" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
            <text x="160" y="46" text-anchor="middle"
                  font-family="'Cormorant Garamond', 'Georgia', serif"
                  font-size="40" font-weight="700" letter-spacing="-0.5" fill="currentColor">
              Ezriel
            </text>
            <line x1="105" y1="57" x2="215" y2="57" stroke="currentColor" stroke-width="0.8" opacity="0.3"/>
            <text x="160" y="77" text-anchor="middle"
                  font-family="'Inter', 'Helvetica Neue', sans-serif"
                  font-size="11" font-weight="400" letter-spacing="10.5" fill="currentColor" opacity="0.6">
              JOURNALS
            </text>
          </svg>'''

favicon_regex = re.compile(r'<link rel="icon" type="image/svg\+xml" href="data:image/svg\+xml,<svg.*?</svg>">')
new_favicon = '''<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,<svg xmlns='%22http://www.w3.org/2000/svg%22' viewBox='%220 0 100 100%22'><path d='%22M50,85 C50,85 25,75 10,80 L10,20 C25,15 50,25 50,25 Z%22' fill='%22%23b8860b%22'/><path d='%22M50,85 C50,85 75,75 90,80 L90,20 C75,15 50,25 50,25 Z%22' fill='%22%23b8860b%22'/></svg>">'''

# To fix quoting issues with data URI, let's just use a clean one:
new_favicon = '<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><path d=%22M50,85 C50,85 25,75 10,80 L10,20 C25,15 50,25 50,25 Z%22 fill=%22%23b8860b%22/><path d=%22M50,85 C50,85 75,75 90,80 L90,20 C75,15 50,25 50,25 Z%22 fill=%22%23b8860b%22/></svg>">'

for html_file in html_files:
    is_product = 'products' in html_file
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. Update Header SVG
    content = old_svg_regex.sub(new_svg, content)
    
    # 2. Update Favicon
    if '<link rel="icon"' in content:
        content = favicon_regex.sub(new_favicon, content)
    
    # 3. Update Footer Logo
    # Find <h3 class="site-footer__logo">Ezriel Journals</h3> and replace with stacked variant
    footer_emblem_src = "../assets/images/new-emblem.jpg" if is_product else "../assets/images/new-emblem.jpg"
    footer_href = "../html/index.html" if is_product else "index.html"
    
    footer_stacked = f'''<a href="{footer_href}" class="site-footer__logo-lockup" aria-label="Ezriel Journals — Home">
          <img src="{footer_emblem_src}" alt="Ezriel Emblem" class="site-footer__logo-emblem" loading="lazy">
          <svg class="site-footer__logo-svg" viewBox="70 0 180 90" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
            <text x="160" y="46" text-anchor="middle"
                  font-family="'Cormorant Garamond', 'Georgia', serif"
                  font-size="40" font-weight="700" letter-spacing="-0.5" fill="currentColor">
              Ezriel
            </text>
            <line x1="105" y1="57" x2="215" y2="57" stroke="currentColor" stroke-width="0.8" opacity="0.3"/>
            <text x="160" y="77" text-anchor="middle"
                  font-family="'Inter', 'Helvetica Neue', sans-serif"
                  font-size="11" font-weight="400" letter-spacing="10.5" fill="currentColor" opacity="0.6">
              JOURNALS
            </text>
          </svg>
        </a>'''
        
    content = content.replace('<h3 class="site-footer__logo">Ezriel Journals</h3>', footer_stacked)
    
    with open(html_file, 'w', encoding='utf-8') as f:
        f.write(content)

print("HTML updates completed!")
