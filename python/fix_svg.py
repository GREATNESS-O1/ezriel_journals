import os

files = [
    'html/index.html', 'html/about.html', 'html/faq.html',
    'products/faux-leather-journal.html', 'products/executive-journal.html', 'products/magnetic-ring-journal.html'
]

for file in files:
    if os.path.exists(file):
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Fix the SVG crop
        content = content.replace('viewBox="115 0 90 90"', 'viewBox="90 0 140 90"')
        
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)

print("SVG viewBox fixed to show all text!")
