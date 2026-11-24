---
this_file: WORK.md
---

# Work log

The September collection run reported TMX output for 37 of 40 books. After six low-yield books were compared across models, all 37 output files parsed with 131,295 translation units. The converter timings, per-book table and alignment comparisons are in the [September run log](https://github.com/vexyart/vexy-paraltext/blob/0be98ce4654a150251f4fc14154c1c943427f655/WORK.md).

## Latest verification

- The strict documentation build with fly-january 0.2.1 produced 12 HTML pages with zero build warnings. The site uses `chrome: none`.
- `./test.sh` passed 115 tests with 93.36% coverage, including the new-tag and same-tag publishing assertions. Ruff and ty passed. Two OCR tests require the `ocr` dependency group. PyMuPDF emitted one `fitz` deprecation warning.
- `./build.sh package` built a wheel and source archive. Both passed Twine and archive-content checks. `actionlint .github/workflows/release.yml` passed. The release handoff was tested locally without publishing.
