# Evidence and reproducible proofs

Keep the private ledger richer than the reader export. Use stable IDs across generations and editions. Store people, names, relationships, households, events, places, sources, images and claims as separate linked tables. Maintain a conflict log and a mapping from each printed sentence and atlas item to its claims.

- **Claim**: ID, subject IDs, exact assertion, original wording, event date and precision, normalized place ID, supporting and opposing source IDs, reasoning, confidence, reviewer, revision and release permission.
- **Source**: ID, repository, collection, series, shelfmark, commune, year, act number, page/view, URL, access date, scan or index, transcription, language, restrictions, file checksum, original pixel size and crop. Give oral testimony a dated private locator. Do not invent a missing shelfmark.
- **Relationship**: explicit endpoints and type, date range, evidence and confidence independent of the two identities. Preserve social, adoptive and biological relationships separately. Keep candidate merges reversible.
- **Confidence**: established requires sufficient direct or converging evidence with conflicts addressed. Probable means a strong match with a remaining gap. Possible means a lead. Disputed means conflicting evidence. Keep unsupported guesses in the research queue. Mark paths that include uncertain links.

Check chronology, cycles, age outliers, overlapping residences, improbable journeys, repeated names and changes of surname. Treat unusual ages as review flags. Record an exact correction once and rebuild all affected artifacts. Exclude addresses, minors, contact details, secrets, sensitive claims, unlicensed scans and living people by default. Apply separate approval for a private family edition and an internet edition.

## Local proof commands for the agent

Create an isolated project environment. The interactive generator uses Python 3.9+ only. The book and preflight helpers need PyMuPDF with pymupdf.Story. Use absolute paths relative to the installed skill and the current family project. Keep generated files outside the installed skill.

```text
python scripts/proof.py reader.json atlas-proof.html
python scripts/book.py reader.json book-proof.pdf
python scripts/preflight.py book-proof.pdf
```

Both generators refuse an existing destination. Use a new revision. Validate the private ledger separately. Export only reviewed reader rows. Every row explicitly needs approved true and private false. The flags must reflect an actual review. Inspect all text and coordinates manually. The validators cannot detect private details within prose or judge historical truth.

Fictional input for testing only:

```json
{
  "title": "The Orchard House",
  "sources": [
    {"id":"s1","citation":"Fictional village register, 1905, act 8, view 12","private":false,"approved":true},
    {"id":"s2","citation":"Fictional household notebook, leaf 3, undated","private":false,"approved":true}
  ],
  "people": [
    {"id":"a","name":"Adèle Vale","aliases":["Ada"],"branch":"Vale","dates":"born about 1880","refs":["s2"],"private":false,"approved":true},
    {"id":"b","name":"Robin Vale","branch":"Vale","dates":"born 1905","refs":["s1"],"private":false,"approved":true}
  ],
  "links": [
    {"parent":"a","child":"b","status":"probable","refs":["s1","s2"],"private":false,"approved":true}
  ],
  "events": [
    {"title":"A birth at the orchard","year":1905,"place":"Example village","lat":45.1,"lon":1.3,"text":"The register gives the house name beside Robin’s entry.","people":["b"],"status":"established","refs":["s1"],"private":false,"approved":true},
    {"title":"A name in the notebook","year":null,"place":"Example village","text":"The notebook calls Adèle by the name Ada.","people":["a"],"status":"possible","refs":["s2"],"private":false,"approved":true}
  ]
}
```

Year is a sort key, null for undated. Keep full or qualified dates in prose. Coordinates are optional pairs. The prototype shows a relative location plot and a generation diagram with single-type parent links. Extend the model for unions, multiple parent types, source images, full dates, map layers and dense pedigrees before production. Localize labels and check fonts. The simple book proof tests text flow, register, chronology and citations. Compose the final illustrated spreads separately per the production guide.

Preflight reports use 1-based PDF positions. They flag placed resolution below roughly 300 ppi, text within 5 mm of a crop edge, potential font issues, blank renders and out-of-range internal links. They cannot certify native source resolution, bleed, binding safety, QR reachability or printer compliance. Use original image logs and current printer specifications.

## Acceptance test

Run the fictional example. Confirm two people, a dashed relationship, accent-insensitive search, alias lookup, a dated and undated event, linked evidence and a readable PDF. Change one reference to an absent ID, form a cycle and mark one row private in separate copies. Each must fail before creating output. Verify that extra private fields never appear. Inspect the actual book at final size. Replace every fictional input before family work.
