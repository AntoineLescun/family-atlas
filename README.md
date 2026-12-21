# Family Atlas

A Codex skill for researching a family history and turning it into an illustrated book and a private interactive atlas. Start with a town and a nickname, a box of photographs, or a GEDCOM export.

## Get started

**Recommended for long research sessions:** Select **GPT-6.3 Astra** and enable **Persistent Mode** if your app offers both. You can also use another model or run shorter sessions. The private research log records where to resume after each wave.

Download [the ZIP](https://github.com/AntoineLescun/family-atlas/archive/refs/heads/main.zip). Extract it, rename the folder `family-atlas`, and place it in `~/.codex/skills/`. Start a new Codex session in a separate private project directory.

> Use $family-atlas to research my family. Start by asking what I know about my grandparents. Run parallel investigations by branch, then send independent researchers to check the strongest discoveries. Show me a sourced tree, a proposed book outline and a sample spread before composing the full book and interactive atlas. Keep everything local.

The instructions are in English. Tell the agent which language your family reads. You can also ask for a narrower investigation, such as who lived on a farm or what a relative's military unit recorded on a particular day.

## How the research works

The [multi-agent playbook](references/teams.md) divides a project into eight waves. Branch researchers and specialists work in parallel when the host permits it. A coordinator reconciles duplicate identities, disputed dates and conflicting sources. Independent reviewers check historical claims and page layouts.

- [Research guide](references/research.md) covers civil registers, census records, deeds, military files, newspapers and family objects.
- [Evidence model](references/data.md) explains how to keep uncertain links visible and private material out of reader exports.
- [Production guide](references/production.md) covers maps, large family trees, branch editions, protected hosting, QR access and printing.

## Try the fictional example

From the repository root, generate an offline atlas with Python 3.9 or later. Open the resulting HTML in a browser and search for “Ada” to see a tentative parent relationship and its sources.

```sh
python3 scripts/proof.py examples/orchard.json atlas-proof.html
```

For a PDF proof and a print report, install PyMuPDF in a virtual environment.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install PyMuPDF
.venv/bin/python scripts/book.py examples/orchard.json book-proof.pdf
.venv/bin/python scripts/preflight.py book-proof.pdf
```

The generators create initial proofs from reviewed JSON and refuse to overwrite existing files. The full workflow includes archival research, custom design, source verification and print preparation. The scripts alone do not perform those steps.

**Keep real family projects outside this public repository.** An offline HTML file contains its reader data. Anyone with a copy can read it. Review permissions before distributing files or uploading them to a printer or website.
