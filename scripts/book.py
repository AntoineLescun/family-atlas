"""Build a flowing A4 editorial proof from reviewed data. Requires PyMuPDF."""
from html import escape
import json
import sys
from pathlib import Path
import pymupdf as fitz
from proof import review

src, dst = map(Path, sys.argv[1:])
data = review(json.loads(src.read_text(encoding="utf-8")))
names = {p["id"]: escape(p["name"]) for p in data["people"]}
ids = {s["id"]: str(i) for i, s in enumerate(data["sources"], 1)}
def cite(row):
    return '<small> [' + ', '.join(ids[k] for k in row["refs"]) + ']</small>'

body = ['<p class="label">FAMILY HISTORY / EDITORIAL PROOF</p>',
        '<h1>' + escape(data["title"]) + '</h1>', '<h2>Family register</h2>']
for p in data["people"]:
    body.append('<h3>' + names[p["id"]] + ' · ' + escape(p["dates"]) + '</h3>')
    body.append('<p>' + escape(p["branch"]) + cite(p) + '</p>')
    for edge in data["links"]:
        if edge["child"] == p["id"]:
            body.append('<p>Parent (' + edge["status"] + ') · ' +
                        names[edge["parent"]] + cite(edge) + '</p>')
body.append('<h2>Family chronology</h2>')
for e in sorted(data["events"], key=lambda x:(x["year"] is None, x["year"])):
    year = str(e["year"]) if e["year"] is not None else "Undated"
    body.append('<p class="label">' + year + ' · ' + escape(e["place"]) +
                ' · ' + e["status"] + '</p><h3>' + escape(e["title"]) + '</h3>')
    body.append('<p>' + escape(e["text"]) + cite(e) + '</p>')
    body.append('<p><i>' + ', '.join(names[k] for k in e["people"]) + '</i></p>')
body.append('<h2>Sources</h2>')
for s in data["sources"]:
    body.append('<p>[' + ids[s["id"]] + '] ' + escape(s["citation"]) + '</p>')
css = """body{font:12pt serif;color:#32251b;line-height:1.34}
h1{font-size:34pt}h2{font-size:23pt;color:#693a20}h3{font-size:16pt}
.label,small{font:10pt sans-serif;color:#894721}p{margin:5pt 0}"""
story = fitz.Story(html="".join(body), user_css=css)
box = fitz.paper_rect("a4")
def frame(number, filled):
    return box, box + (55,55,-55,-65), None
pdf = story.write_with_links(frame)
footer = fitz.Font("helv")
for number, page in enumerate(pdf, 1):
    page.insert_font(fontname="Footer", fontbuffer=footer.buffer)
    page.insert_text((55,810), "Family atlas    /    " + str(number), fontname="Footer", fontsize=9)
with dst.open("xb") as stream:
    stream.write(pdf.tobytes(garbage=4, deflate=True))
print(len(pdf), "proof pages")
