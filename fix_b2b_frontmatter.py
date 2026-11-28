import os
import glob
import re

b2b_dir = r"C:\susa ai\2026 cifra audit\brain\wiki\merch_news\b2b"

for filepath in glob.glob(os.path.join(b2b_dir, "2026-11-26-*.md")):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original = content
    
    # Check if frontmatter has confidence and source_name
    frontmatter_match = re.match(r'^---\n(.*?)\n---', content, re.DOTALL)
    if frontmatter_match:
        fm = frontmatter_match.group(1)
        
        # Add confidence if missing
        if 'confidence:' not in fm:
            # Insert before the closing ---
            fm = fm.rstrip() + '\nconfidence: 7/10'
        
        # Add source_name if missing (extract from source_url or use default)
        if 'source_name:' not in fm:
            # Try to extract from source_url
            url_match = re.search(r'source_url:\s*"([^"]+)"', fm)
            if url_match:
                url = url_match.group(1)
                # Extract domain as source_name
                from urllib.parse import urlparse
                domain = urlparse(url).netloc.replace('www.', '')
                fm = fm.rstrip() + f'\nsource_name: "{domain}"'
            else:
                fm = fm.rstrip() + '\nsource_name: "Unknown"'
        
        # Reconstruct content
        content = '---\n' + fm + '\n---' + content[frontmatter_match.end():]
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed frontmatter: {os.path.basename(filepath)}")

print("Done fixing B2B frontmatter")