"""Refresh or verify the Apache CSP after changing inline HTML (Python 3)."""
import argparse
import base64
import hashlib
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BEGIN = "  # BEGIN generated CSP"
END = "  # END generated CSP"


class InlineBlocks(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.tag = None
        self.blocks = {"script": set(), "style": set()}

    def handle_starttag(self, tag, attrs):
        if tag in self.blocks and "src" not in dict(attrs):
            self.tag = tag

    def handle_data(self, value):
        if self.tag and value.strip():
            self.blocks[self.tag].add(value)

    def handle_endtag(self, tag):
        if self.tag == tag:
            self.tag = None


def hashes(values):
    result = []
    for text in values:
        digest = hashlib.sha256(text.encode("utf-8")).digest()
        result.append("'sha256-" + base64.b64encode(digest).decode("ascii") + "'")
    return " ".join(sorted(result))


def policy():
    parser = InlineBlocks()
    for html in sorted(ROOT.glob("*.html")):
        # read_text normalizes CRLF the same way as the HTML tokenizer.
        parser.feed(html.read_text(encoding="utf-8"))
        parser.close()
        parser.reset()
        parser.tag = None
    scripts = hashes(parser.blocks["script"])
    # Webflow's accessibility module injects this exact rule as a style element.
    parser.blocks["style"].add('.wf-force-outline-none[tabindex="-1"]:focus{outline:none;}')
    styles = hashes(parser.blocks["style"])
    return "; ".join([
        "default-src 'self'",
        ("script-src 'self' " + scripts).strip(),
        "script-src-attr 'none'",
        "style-src 'self'",
        ("style-src-elem 'self' " + styles).strip(),
        "style-src-attr 'unsafe-inline'",
        "img-src 'self'",
        "font-src 'self'",
        "connect-src 'self'",
        "media-src 'self'",
        "frame-src 'none'",
        "worker-src 'none'",
        "object-src 'none'",
        "base-uri 'none'",
        "form-action 'self'",
        "frame-ancestors 'self'",
    ])


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true", help="exit 1 for a stale generated policy")
    cli.add_argument("--mode", choices=["report", "enforce"], help="defaults to the current header mode")
    args = cli.parse_args()
    path = ROOT / ".htaccess"
    data = path.read_text(encoding="utf-8")
    before, remainder = data.split(BEGIN, 1)
    old, after = remainder.split(END, 1)
    report = args.mode == "report" or (args.mode is None and "Content-Security-Policy-Report-Only" in old)
    header = "Content-Security-Policy-Report-Only" if report else "Content-Security-Policy"
    baseline = ('  Header always set Content-Security-Policy "base-uri \'none\'; object-src \'none\'; '
                'frame-ancestors \'self\'; form-action \'self\'"\n') if report else ""
    next_data = before + BEGIN + "\n" + baseline + f'  Header always set {header} "{policy()}"\n' + END + after
    if args.check:
        if data != next_data:
            raise SystemExit("CSP differs from current inline content. Run scripts/csp-generation.py.")
    elif data != next_data:
        path.write_text(next_data, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
