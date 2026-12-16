"""Rebuild local responsive variants from the private pre-migration snapshot.

Run at project root after collecting .audit/performance/display.json.
Pillow and numpy are required. The source snapshot is never modified.
"""
import concurrent.futures
import hashlib
import html
import json
import math
import re
import struct
import unicodedata
from pathlib import Path
from urllib.parse import unquote

import numpy as np
from PIL import Image, ImageOps

BASE = Path(".audit/baseline")
OUTPUT = Path("assets/optimized")
MANIFEST = Path("docs/media-manifest.json")
SOURCES = BASE / "assets"
FILES = [p for p in BASE.iterdir() if p.suffix in {".js", ".css", ".html"}]
CODE = html.unescape(unquote("\n".join(p.read_text(encoding="utf-8-sig") for p in FILES))).casefold()
# CSS URLs in exported inline styles may escape spaces or use hexadecimal escapes.
CODE += "\n" + re.sub(r"\\([0-9a-fA-F]{1,6})[ \t\r\n\f]?|\\([^\n\r\f])",
                       lambda m: chr(min(int(m[1],16),0x10ffff)) if m[1] else m[2], CODE)
SLIDERS = (BASE / "script.js").read_text(encoding="utf-8")
DISPLAYS = json.loads(Path(".audit/performance/display.json").read_text(encoding="utf-8"))
EXTENSIONS = {".webp", ".png", ".jpeg", ".jpg"}


def display_records(name):
    records = []
    for row in DISPLAYS:
        if unquote(row["src"]) == name or name in unquote(row.get("background", "")):
            records.append({k: row[k] for k in ("page", "viewport", "width", "height", "aboveFold")})
    return records


def plan(source):
    original = "assets/" + source.name
    with Image.open(source) as image:
        ow, oh = image.size
        if image.getexif().get(274) in (5, 6, 7, 8):
            ow, oh = oh, ow
        if getattr(image, "n_frames", 1) != 1:
            return None
    display = display_records(original)
    if source.stat().st_size < 70_000 or max(ow, oh) < 550:
        return None
    hero = original in SLIDERS or "brosura" in source.name.lower()
    visible = [r for r in display if r["width"] > 0 and r["height"] > 0]
    # A cover crop must also supply enough pixels along its short dimension.
    rendered = max([max(r["width"], r["height"] * ow / oh) for r in visible], default=0)
    cap = min(ow, 2560 if hero else 2048)
    if rendered and not hero:
        cap = min(cap, max(640, 64 * math.ceil(1.7 * rendered / 64)))
    widths = sorted({w for w in (640, 1280) if w < cap * .88} | {cap})
    slug = re.sub("[^a-z0-9]+", "-", unicodedata.normalize("NFKD",source.stem).encode("ascii","ignore").decode().lower()).strip("-")[:64]
    slug += "-" + hashlib.sha256(source.name.encode()).hexdigest()[:8]
    variants = [{"src": (OUTPUT / f"{slug}-{w}.webp").as_posix(), "width": w} for w in widths]
    return dict(original=original, fallback=variants[-1]["src"], variants=variants,
                width=ow, height=oh, display=display, beforeBytes=source.stat().st_size, hero=hero)


def quality_score(reference, decoded):
    # Luminance SSIM using independent 8x8 windows, measured at up to 720 px.
    ref = reference.convert("L")
    ref.thumbnail((720, 720), Image.Resampling.LANCZOS)
    test = decoded.convert("L").resize(ref.size, Image.Resampling.LANCZOS)
    w, h = ref.size
    if w < 8 or h < 8:
        return None
    arrays = [np.asarray(im, dtype=np.float64)[:h//8*8, :w//8*8].reshape(h//8,8,w//8,8) for im in (ref,test)]
    x,y = arrays
    mx,my = (a.mean(axis=(1,3), keepdims=True) for a in arrays)
    vx,vy = ((a-m)**2 for a,m in zip(arrays,(mx,my)))
    cov = ((x-mx)*(y-my)).mean(axis=(1,3),keepdims=True)
    ssim = ((2*mx*my+6.5025)*(2*cov+58.5225))/((mx*mx+my*my+6.5025)*(vx.mean(axis=(1,3),keepdims=True)+vy.mean(axis=(1,3),keepdims=True)+58.5225))
    return round(float(ssim.mean()),5)


def webp_without_private_tags(source):
    """Keep the original VP8 bitstream and ICC chunk, dropping EXIF and XMP."""
    data = source.read_bytes()
    if data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        raise ValueError(f"Invalid WebP container: {source}")
    chunks = bytearray(b"WEBP")
    offset = 12
    while offset < len(data):
        kind = data[offset:offset+4]
        length = int.from_bytes(data[offset+4:offset+8], "little")
        end = offset + 8 + length + length % 2
        chunk = bytearray(data[offset:end])
        if kind == b"VP8X":
            chunk[8] &= ~0x0C
        if kind not in (b"EXIF", b"XMP "):
            chunks.extend(chunk)
        offset = end
    return b"RIFF" + struct.pack("<I", len(chunks)) + chunks


def encode(row):
    with Image.open(BASE / row["original"]) as source:
        icc = source.info.get("icc_profile")
        image = ImageOps.exif_transpose(source)
        if image.mode not in ("RGB", "RGBA"):
            image = image.convert("RGBA" if "transparency" in image.info else "RGB")
        for variant in row["variants"]:
            w = variant["width"]
            out = image.resize((w, max(1, round(w * image.height / image.width))), Image.Resampling.LANCZOS)
            path = Path(variant["src"])
            options = {"format":"WEBP","quality":89,"method":4,"exact":True}
            if icc:
                options["icc_profile"] = icc
            out.save(path, **options)
            if w == image.width and source.format == "WEBP" and source.getexif().get(274,1) == 1:
                original_pixels = webp_without_private_tags(BASE / row["original"])
                if len(original_pixels) < path.stat().st_size:
                    path.write_bytes(original_pixels)
            elif path.stat().st_size > row["beforeBytes"]:
                out.save(path, **{**options,"quality":83})
            with Image.open(path) as result:
                variant["ssim"] = quality_score(out, result)
                assert result.size == out.size
                assert result.info.get("icc_profile") == icc
                if "A" in out.getbands():
                    # A fully opaque source alpha plane may be omitted by WebP.
                    assert out.getchannel("A").tobytes() == result.convert("RGBA").getchannel("A").tobytes()
            variant["bytes"] = path.stat().st_size
        row["afterBytes"] = row["variants"][-1]["bytes"]
    return row


if __name__ == "__main__":
    OUTPUT.mkdir(exist_ok=True)
    rows = []
    for source in sorted(SOURCES.iterdir()):
        if source.suffix.lower() not in EXTENSIONS or source.name.casefold() not in CODE:
            continue
        try:
            row = plan(source)
        except OSError as error:
            print("Cannot decode; keeping source:",source.name,error,flush=True)
            continue
        if row:
            rows.append(row)
    print("Planned", len(rows), flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        for count, row in enumerate(pool.map(encode, rows), 1):
            if count % 10 == 0:
                print("Encoded",count,flush=True)
    existing = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {}
    existing["images"] = rows
    result = MANIFEST.with_suffix(".json.tmp")
    result.write_text(json.dumps(existing,ensure_ascii=False,indent=2),encoding="utf-8")
    result.replace(MANIFEST)
