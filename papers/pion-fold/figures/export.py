"""Build the bilingual static figures from their analytical definitions.

Usage: python3 export.py --assets /path/to/exports
Requires node, Inkscape 1.4, DejaVu Sans/Serif/Mono and pypdf 6.
The SVGs, generated PDFs, PNGs, and ZIP need no browser or network.
"""
from pathlib import Path
from argparse import ArgumentParser
import json
import subprocess
import tempfile
from zipfile import ZipFile, ZIP_DEFLATED
from pypdf import PdfReader, PdfWriter

here = Path(__file__).resolve().parent
parser = ArgumentParser(description=__doc__)
parser.add_argument("--assets", required=True, type=Path,
                    help="Separate output directory for the PNG files and ZIP")
dest = parser.parse_args().assets.expanduser().resolve()
dest.mkdir(parents=True, exist_ok=True)
subprocess.run(["node", str(here / "plates.js")], check=True)

def inkscape(src, target, *args):
    subprocess.run(["inkscape", str(src), "--export-area-page",
                    "--export-filename=" + str(target), *args], check=True)

with tempfile.TemporaryDirectory() as temp:
    tmp = Path(temp)
    for lang in ("es", "en"):
        prefix = here / lang
        titles = json.loads((prefix / "titles.json").read_text(encoding="utf-8"))
        sources = sorted((prefix / "svg").glob("[0-9][0-9]-*.svg"))
        if len(titles) != 7 or len(sources) != 7:
            raise ValueError(f"{lang} needs exactly seven plates")
        out = dest / lang / "png"
        out.mkdir(parents=True, exist_ok=True)
        book = PdfWriter()
        for i, src in enumerate(sources):
            if not src.name.startswith(f"{i+1:02d}-"):
                raise ValueError(src)
            page = tmp / f"{lang}-{i}.pdf"
            inkscape(src, page)
            svg_pdf = PdfReader(page)
            if len(svg_pdf.pages) != 1:
                raise ValueError(page)
            book.add_page(svg_pdf.pages[0])
            book.add_outline_item(titles[i], i)
            inkscape(src, out / f"{src.stem}.png", "--export-width=2880")
        title = ("Dos supercargas y el espectro" if lang == "es"
                 else "Two supercharges and the spectrum")
        book.add_metadata({"/Title": title, "/Author": "OpenAI Codex",
                           "/Subject": "DualSM · 2026-12-29"})
        target = here / f"dualsm-{lang}.pdf"
        book.write(target)
        assert len(PdfReader(target).pages) == len(titles)
        print(target, len(titles), "pages")

bundle = dest / "dualsm-figures.zip"
with ZipFile(bundle, "w", compression=ZIP_DEFLATED) as z:
    for name in ("README.md", "plates.js", "export.py"):
        z.write(here / name, name)
    for lang in ("es", "en"):
        name = f"dualsm-{lang}.pdf"
        z.write(here / name, name)
        for src in sorted((here / lang / "svg").glob("[0-9][0-9]-*.svg")):
            z.write(src, f"{lang}/svg/{src.name}")
            z.write(dest / lang / "png" / (src.stem + ".png"),
                    f"{lang}/png/{src.stem}.png")
with ZipFile(bundle) as z:
    assert z.testzip() is None and len(z.namelist()) == 33
print(bundle, "CRC passed")
