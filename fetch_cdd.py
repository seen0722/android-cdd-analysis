#!/usr/bin/env python3
"""
Fetch Android CDD content and save to Markdown + HTML
"""
import requests
from bs4 import BeautifulSoup
import re
import html2text
import subprocess
import sys

def fetch_cdd(version):
    url = f"https://source.android.com/docs/compatibility/{version}/android-{version}-cdd"
    print(f"Fetching Android {version} CDD from {url}...")
    
    resp = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
    resp.raise_for_status()
    
    soup = BeautifulSoup(resp.text, 'html.parser')
    
    # Find main content area
    article = soup.find('article') or soup.find('main') or soup.find('div', class_='devsite-article-body')
    if not article:
        article = soup.find('body')
    
    # Convert to markdown
    h = html2text.HTML2Text()
    h.ignore_links = False
    h.ignore_images = True
    h.body_width = 0  # No wrapping
    
    md_content = h.handle(str(article))
    
    # Clean up
    md_content = re.sub(r'\n{3,}', '\n\n', md_content)
    
    # Add title
    final = f"# Android {version} Compatibility Definition\n\nSource: {url}\n\n---\n\n{md_content}"
    
    md_file = f"android_{version}_cdd.md"
    with open(md_file, "w") as f:
        f.write(final)
    
    print(f"Saved to {md_file} ({len(final)} chars)")
    
    # Convert to HTML
    html_file = f"android_{version}_cdd.html"
    print(f"Converting to HTML...")
    result = subprocess.run([
        'pandoc', md_file, '-o', html_file,
        '--standalone',
        '--toc', '--toc-depth=2',
        '--metadata', f'title=Android {version} Compatibility Definition',
        '-c', 'https://cdn.jsdelivr.net/npm/github-markdown-css@5/github-markdown.min.css'
    ], capture_output=True, text=True)
    
    if result.returncode == 0:
        print(f"Saved to {html_file}")
    else:
        print(f"HTML conversion failed: {result.stderr}")
    
    return md_file, html_file

def main():
    versions = sys.argv[1:] if len(sys.argv) > 1 else ['15']
    for v in versions:
        fetch_cdd(v)

if __name__ == "__main__":
    main()
