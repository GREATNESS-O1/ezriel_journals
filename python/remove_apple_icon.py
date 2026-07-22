import os

file = 'html/index.html'
if os.path.exists(file):
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    content = content.replace('<link rel="apple-touch-icon" href="/apple-touch-icon.png">', '')
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)
print("Removed broken apple-touch-icon reference")
