import os

files = [
    'html/index.html', 'html/about.html', 'html/faq.html',
    'products/faux-leather-journal.html', 'products/executive-journal.html', 'products/magnetic-ring-journal.html'
]

for file in files:
    if os.path.exists(file):
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Crop the SVG by modifying the viewBox
        content = content.replace('viewBox="0 0 320 90"', 'viewBox="100 0 120 90"')
        
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)

print("SVG viewBox updated!")
