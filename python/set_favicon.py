import os

files = [
    'html/index.html', 'html/about.html', 'html/faq.html',
    'products/faux-leather-journal.html', 'products/executive-journal.html', 'products/magnetic-ring-journal.html'
]

emoji_favicon = '<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>📓</text></svg>">'

for file in files:
    if os.path.exists(file):
        with open(file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Remove any existing favicon tags to be safe
        content = content.replace('<link rel="icon" href="/favicon.ico" sizes="any">', '')
        content = content.replace('<link rel="icon" type="image/svg+xml" href="/favicon.svg">', '')
        content = content.replace('<!--Favicon Generator-->', '')
        
        # Insert the inline SVG emoji favicon right before </head>
        if emoji_favicon not in content:
            content = content.replace('</head>', f'  {emoji_favicon}\n</head>')
        
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)

print("Favicon replaced with emoji!")
