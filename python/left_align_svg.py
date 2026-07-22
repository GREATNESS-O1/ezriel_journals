import os

HTML_DIRS = ['html', 'products']
html_files = [os.path.join(r, f).replace('\\', '/') for d in HTML_DIRS if os.path.exists(d) for r, _, fl in os.walk(d) for f in fl if f.endswith('.html')]

old_svg = '''          <svg class="site-footer__logo-svg" viewBox="70 0 180 90" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
            <text x="160" y="46" text-anchor="middle"
                  font-family="'Cormorant Garamond', 'Georgia', serif"
                  font-size="40" font-weight="700" letter-spacing="-0.5" fill="currentColor">
              Ezriel
            </text>
            <line x1="112" y1="57" x2="208" y2="57" stroke="currentColor" stroke-width="0.8" opacity="0.3"/>
            <text x="160" y="77" text-anchor="middle"
                  font-family="'Inter', 'Helvetica Neue', sans-serif"
                  font-size="11" font-weight="400" letter-spacing="9" fill="currentColor" opacity="0.6">
              JOURNALS
            </text>
          </svg>'''

new_svg = '''          <svg class="site-footer__logo-svg" viewBox="70 0 160 90" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
            <text x="70" y="46" text-anchor="start"
                  font-family="'Cormorant Garamond', 'Georgia', serif"
                  font-size="40" font-weight="700" letter-spacing="-0.5" fill="currentColor">
              Ezriel
            </text>
            <line x1="70" y1="57" x2="160" y2="57" stroke="currentColor" stroke-width="0.8" opacity="0.3"/>
            <text x="70" y="77" text-anchor="start"
                  font-family="'Inter', 'Helvetica Neue', sans-serif"
                  font-size="11" font-weight="400" letter-spacing="9" fill="currentColor" opacity="0.6">
              JOURNALS
            </text>
          </svg>'''

for html_file in html_files:
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if old_svg in content:
        content = content.replace(old_svg, new_svg)
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated {html_file}")
    else:
        print(f"Warning: SVG not found in {html_file}")

print("SVG updates completed!")
