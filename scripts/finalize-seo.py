"""Consolidate legacy URLs after the matching Apache 301 rules are installed."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
REDIRECTS = {
    'service.html': 'businessevents.html',
    'businesstravelmanagement2.html': 'businesstravelmanagement.html',
    'leisuretravel.html': 'leisure.html',
}

for path in ROOT.glob('*.html'):
    source = path.read_bytes()
    changed = source
    for old, new in REDIRECTS.items():
        # Restrict changes to navigation URLs; preserve classes, visual content and runtime IDs.
        pattern = rb'(<a\b[^>]*\bhref=["\"])(/?' + re.escape(old.encode()) + rb')([#?][^"\"]*)?(["\"])'
        changed = re.sub(pattern, lambda match: match[1] + new.encode() + (match[3] or b'') + match[4], changed, flags=re.I)
    if path.name in REDIRECTS:
        changed = changed.replace(
            ('https://avantsolutions.ro/' + path.name).encode(),
            ('https://avantsolutions.ro/' + REDIRECTS[path.name]).encode())
    if changed != source:
        path.write_bytes(changed)
        print(path.name)
