"""Add accessible names to existing icon links/buttons without visible changes."""
from pathlib import Path
from html import escape
import re

ROOT = Path(__file__).resolve().parents[1]
for path in ROOT.glob('*.html'):
    data = path.read_bytes().decode('utf-8')
    def label(match):
        tag = match[0]
        if 'aria-label=' in tag or 'aria-labelledby=' in tag:
            return tag
        name = None
        if 'site-logo-wrapper' in tag:
            name = 'Avant Solutions - Acasă'
        elif 'footer-social-icon' in tag:
            for domain, platform in [('facebook.com', 'Facebook'), ('instagram.com', 'Instagram'), ('linkedin.com', 'LinkedIn'), ('youtube.com', 'YouTube')]:
                if domain in tag:
                    name = platform
        elif re.search(r'type=["\x27]submit["\x27]', tag) and re.search(r'value=["\x27]["\x27]', tag):
            name = 'Abonează-te la newsletter' if 'newsletter-button' in tag else 'Trimite mesajul'
        if name:
            return re.sub(r'(\s*/?>)$', lambda m: ' aria-label="' + escape(name) + '"' + m[1], tag, count=1)
        return tag
    updated = re.sub(r'<(?:a|input)\b[^>]*>', label, data, flags=re.S | re.I)
    if updated != data:
        path.write_bytes(updated.encode('utf-8'))
