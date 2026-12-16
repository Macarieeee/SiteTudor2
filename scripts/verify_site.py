"""Read-only deployment checks; run from the repository root with Python 3."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import json
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
LEGACY = {
    'service.html': 'businessevents.html',
    'businesstravelmanagement2.html': 'businesstravelmanagement.html',
    'leisuretravel.html': 'leisure.html',
}
WEBFLOW = ('website-files.com', 'webflow.com', 'webflow.io', 'cloudfront.net')


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.refs = []
        self.ids = []
        self.canonicals = []
        self.forms = []
        self.inline_script = False
        self.script_kind = ''
        self.inline_count = 0
        self.handlers = []
        self.titles = 0
        self.description = []
        self.in_style = False

    def css_references(self, text):
        for match in re.finditer(r'url\(\s*([\"\x27]?)(.*?)\1\s*\)', text, re.S | re.I):
            value = re.sub(r'\\([ \"\x27()\\])', r'\1', match[2]).strip()
            if value:
                self.refs.append(('style', 'url', value))

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == 'style':
            self.in_style = True
        if values.get('style'):
            self.css_references(values['style'])
        if values.get('id'):
            self.ids.append(values['id'])
        self.handlers.extend(name for name, value in attrs if name.startswith('on'))
        if tag == 'title':
            self.titles += 1
        if tag == 'meta' and values.get('name') == 'description':
            self.description.append(values.get('content', ''))
        if tag == 'link' and values.get('rel') == 'canonical':
            self.canonicals.append(values.get('href'))
        if tag == 'form':
            self.forms.append((values.get('method'), values.get('action')))
        if tag == 'script':
            self.inline_script = not values.get('src')
            self.script_kind = values.get('type', '')
        for attr in ('src', 'href', 'poster'):
            if values.get(attr):
                self.refs.append((tag, attr, values[attr]))
        for item in values.get('srcset', '').split(','):
            if item.strip():
                # All generated srcset filenames are URL-encoded; encoded spaces are preserved.
                self.refs.append((tag, 'srcset', item.strip().rsplit(None, 1)[0].strip()))

    def handle_endtag(self, tag):
        if tag == 'style':
            self.in_style = False
        if tag == 'script':
            self.inline_script = False

    def handle_data(self, data):
        if self.in_style:
            self.css_references(data)
        if self.inline_script and data.strip() and self.script_kind not in ('application/ld+json', 'application/json'):
            self.inline_count += 1


def main():
    pages = {}
    errors = []
    notices = []
    externals = set()
    for path in ROOT.glob('*.html'):
        page = Page()
        page.feed(path.read_text(encoding='utf-8-sig'))
        pages[path.name] = page
    all_files = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
                 if p.is_file() and '.git' not in p.parts and '.audit' not in p.parts}
    for filename, page in sorted(pages.items()):
        expected = 'https://avantsolutions.ro/' + ('' if filename == 'index.html' else LEGACY.get(filename, filename).replace('&', '%26'))
        if page.canonicals != [expected]:
            errors.append([filename, 'canonical', page.canonicals, expected])
        if page.titles != 1 or len(page.description) != 1 or not page.description[0].strip():
            errors.append([filename, 'title/description missing or duplicated'])
        duplicates = [value for value, count in Counter(page.ids).items() if count > 1]
        if duplicates:
            notices.append([filename, 'pre-existing/remaining duplicate IDs', duplicates])
        if page.inline_count or page.handlers:
            notices.append([filename, 'inline code requires CSP hash', page.inline_count, page.handlers])
        for method, action in page.forms:
            if method != 'post' or action != '/api/contact.php':
                errors.append([filename, 'unexpected form destination', method, action])
        for tag, attr, reference in page.refs:
            url = urlsplit(reference)
            if url.scheme in ('mailto', 'tel', 'data', 'blob'):
                continue
            if url.netloc and url.hostname not in ('avantsolutions.ro', 'www.avantsolutions.ro'):
                externals.add(url.hostname)
                if any(url.hostname == host or url.hostname.endswith('.' + host) for host in WEBFLOW):
                    errors.append([filename, 'external Webflow resource', reference])
                continue
            target = unquote(url.path).lstrip('/') or (filename if not url.path else 'index.html')
            if target not in all_files:
                item = [filename, 'missing local target', reference]
                (notices if filename in LEGACY else errors).append(item)
            if tag == 'a' and url.path and target in LEGACY:
                errors.append([filename, 'internal legacy link', reference])
            if tag == 'a' and url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                item = [filename, 'missing anchor', reference]
                (notices if filename in LEGACY else errors).append(item)
    tree = ET.parse(ROOT / 'sitemap.xml')
    locations = [node.text for node in tree.findall('.//{*}loc')]
    if len(locations) != len(set(locations)):
        errors.append(['sitemap.xml', 'duplicate URLs'])
    for location in locations:
        path = unquote(urlsplit(location).path).lstrip('/') or 'index.html'
        if path not in pages or path in LEGACY:
            errors.append(['sitemap.xml', 'missing or redirected target', location])
    result = {'pages': len(pages), 'sitemap_urls': len(locations), 'external_hosts': sorted(externals),
              'errors': errors, 'notices': notices}
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return bool(errors)


if __name__ == '__main__':
    sys.exit(main())
