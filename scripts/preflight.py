"""Emit a JSON report without page text, addresses or link targets. Requires PyMuPDF."""
from pathlib import Path
import sys
import json
import math
import hashlib
import pymupdf as fitz

for name in sys.argv[1:]:
    path = Path(name)
    doc = fitz.open(path)
    report = dict(file=path.name, sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                  pages=len(doc), bookmarks=len(doc.get_toc()), attachments=doc.embfile_count(),
                  low_ppi=[], edge_text=[], invalid_links=[], empty_render=[], sizes={}, fonts_to_check=[])
    fonts = set()
    for i, page in enumerate(doc, 1):
        w, h = page.cropbox.width, page.cropbox.height
        size = " x ".join(str(round(x * 25.4 / 72, 1)) for x in (w,h))
        report["sizes"].setdefault(size, []).append(i)
        if any(min(x,y,w-u,h-v)<5*72/25.4 for x,y,u,v,*_ in page.get_text("words")):
            report["edge_text"].append(i)
        for im in page.get_image_info():
            a,b,c,d,_,_ = im["transform"]
            density = min(im["width"]/max(math.hypot(a,b),1e-9),
                          im["height"]/max(math.hypot(c,d),1e-9))*72
            if density < 299.5:
                report["low_ppi"].append([i, round(density,1)])
        for link in page.get_links():
            if link["kind"] == fitz.LINK_GOTO and not 0 <= link.get("page",-1) < len(doc):
                report["invalid_links"].append(i)
        for xref, ext, kind, font, *_ in page.get_fonts():
            if ext in ("", "n/a") or not xref:
                fonts.add(font)
        pix = page.get_pixmap(matrix=fitz.Matrix(.3,.3), colorspace=fitz.csGRAY)
        if min(pix.samples)>244:
            report["empty_render"].append(i)
    report["fonts_to_check"] = sorted(fonts)
    print(json.dumps(report,ensure_ascii=False))
