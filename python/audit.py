import os
import re
import json

ROOT = os.getcwd()

# Folders to scan
HTML_DIRS = ['html', 'products']
ASSET_DIRS = ['assets/images', 'css', 'javascript', 'logos']

# Collect all actual files
all_assets = set()
for d in ASSET_DIRS:
    if os.path.exists(d):
        for root, _, files in os.walk(d):
            for f in files:
                all_assets.add(os.path.relpath(os.path.join(root, f), ROOT).replace('\\', '/'))

def normalize_path(base_dir, path):
    if path.startswith(('http://', 'https://', 'mailto:', 'tel:', 'data:', '#')):
        return path
    
    # Strip query params for checking existence
    path_no_query = path.split('?')[0].split('#')[0]
    
    if path_no_query.startswith('/'):
        # Root relative
        abs_path = os.path.normpath(os.path.join(ROOT, path_no_query.lstrip('/')))
    else:
        # Relative to current file
        abs_path = os.path.normpath(os.path.join(ROOT, base_dir, path_no_query))
        
    return os.path.relpath(abs_path, ROOT).replace('\\', '/')

html_files = []
for d in HTML_DIRS:
    if os.path.exists(d):
        for root, _, files in os.walk(d):
            for f in files:
                if f.endswith('.html'):
                    html_files.append(os.path.join(root, f).replace('\\', '/'))

broken_links = []
corrected_paths = {}
missing_assets = []
files_modified = set()
used_assets = set()

# Regex to find src and href attributes
attr_re = re.compile(r'(src|href)=[\'"]([^\'"]+)[\'"]')

# Mapping of file names to correct paths for auto-correction
file_map = {os.path.basename(f): f for f in all_assets}

for html_file in html_files:
    base_dir = os.path.dirname(html_file)
    with open(html_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    
    def replacer(match):
        attr = match.group(1)
        original_path = match.group(2)
        
        # Ignore external links, data URIs, anchor links
        if original_path.startswith(('http', 'data:', 'mailto:', 'tel:')):
            return match.group(0)
            
        # Ignore anchor-only links
        if original_path.startswith('#'):
            return match.group(0)
            
        rel_path = normalize_path(base_dir, original_path)
        
        # Check if exists
        exists = rel_path in all_assets or os.path.exists(os.path.join(ROOT, rel_path))
        
        if exists:
            used_assets.add(rel_path)
            return match.group(0)
        
        # Doesn't exist, try to fix it
        filename = os.path.basename(original_path.split('?')[0].split('#')[0])
        
        if filename in file_map:
            # Auto correct
            correct_rel_path = file_map[filename]
            
            # calculate new relative path
            # from base_dir to correct_rel_path
            new_path = os.path.relpath(os.path.join(ROOT, correct_rel_path), os.path.join(ROOT, base_dir)).replace('\\', '/')
            
            # preserve query string
            if '?' in original_path:
                new_path += '?' + original_path.split('?')[1]
                
            broken_links.append({"file": html_file, "broken": original_path, "corrected": new_path})
            used_assets.add(correct_rel_path)
            return f'{attr}="{new_path}"'
        else:
            missing_assets.append({"file": html_file, "missing": original_path})
            return match.group(0)
            
    new_content = attr_re.sub(replacer, content)
    
    if new_content != original_content:
        files_modified.add(html_file)
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(new_content)

unused_assets = all_assets - used_assets

report = {
    "files_modified": list(files_modified),
    "broken_links": broken_links,
    "missing_assets": missing_assets,
    "unused_assets": list(unused_assets)
}

with open('audit_report.json', 'w', encoding='utf-8') as f:
    json.dump(report, f, indent=2)

print("Audit complete!")
