---
this_file: CHANGELOG.md
---

# Changelog

## Unreleased

- Documentation builds use fly-january 0.4.0 or later (remote theme assets).
- Documentation builds now use fly-january 0.3.0 or later.
- Site now uses the fly-january 0.2.1 theme (chrome: none).
- The gated release helper now hands PyPI uploads to GitHub Actions. The PyPI owner must configure a trusted publisher for `vexyart/vexy-paraltext`, workflow `release.yml`, environment `pypi`.
- Issue 301 completed the shared uubed inference and vector-cache integration. The final check in `0be98ce` passed 112 tests and produced 63 FontExplorer units at both float32 and int8 precision, with 62 identical alignments.
- TMX output removes XML 1.0-forbidden characters from segment text and metadata, and quotes attribute values safely. Legal Unicode and XML whitespace remain intact.
- Repaired all three affected collection TMX files (19 forbidden characters); all 37 files parse successfully, retaining 131,295 translation units.

## 1.0.0 (2026-09-10)

- Package scaffold (`uv`, `src/` layout, ruff, ty, pytest at 91% coverage). Tagged v1.0.0 by gitnextver.
- Pipeline: convert (markit / docling / epub2md), segment (pysbd), embed (llama.cpp GGUF, cached), align (margin mining + monotonic filter, 1-1 and 2-1 spans), TMX writer.
- CLI `vexy-paraltext run|batch`.
- PDF converter bake-off and jina-vs-gemma comparison recorded in the [September run log](https://github.com/vexyart/vexy-paraltext/blob/0be98ce4654a150251f4fc14154c1c943427f655/WORK.md).
- Issue 103: `paraltext.toml` config (`config.py`), LLM normalize stage through LM Studio (`normalize.py`), per-stage CLI commands `convert|normalize|embed|align` with `run` chaining them, diskcache for LLM chunks and per-sentence embeddings, parallel conversion / normalization / alignment. Default embedding model switched to gemma (more units at equal precision).
- Issue 106: Granite 311m r2 added as third model; vectors are mean-centred before mining (`[embed] center`, default on) which turns Granite from unusable into competitive and lifts jina/gemma 4-12%; default model switched to jina after the 15-language King test; `min_langs` defaults to 2; converter output lives next to the sources (no hidden folders, `paraltext-cache/` for diskcache); DjVu support via djvulibre.
- Ran the 40-book collection batch (`78bfcf5`). The per-book table records 37 TMX files and 131,115 units before the low-yield reruns. Hardening from the run: docling OCR isolated in a child process (segfaults skip an edition), image-only EPUBs OCRed via a stacked PDF, PyMuPDF fallback when markit rejects or truncates a text layer, cp1251 mojibake repair for Cyrillic editions, sparse-text-layer detection, unconvertible editions skipped instead of failing the book.
- Six-language (Lakoff) and fifteen-language (King) tests; findings in the September run log and `llm-embed/JINA-VS-GEMMA-VS-GRANITE.md` section 12. Scanned PDFs now OCR one at a time; image-only EPUBs raise a clear error; identical (untranslated) pairs are dropped from the TMX.

## Unreleased — release tooling

- Standardized the build, test and release scripts and derived Python versions from Git tags with Hatch VCS. Excluded private corpora, databases, credentials, generated versions and agent state from Git and packages. Removed conflicting upload workflows.
- Verified the tag-based release helper, dry run, same-tag retry and private-file exclusions in `0be98ce`. The shared release suite passed 11 tests and the v1.0.1 preview wheel and sdist passed their checks.

## 2026-09-12 — License-file release validation

The shared archive gate now checks every License-File declaration in metadata
2.4+ against a regular file at the required sdist or wheel location. Missing,
misplaced and directory-only licenses fail before pushing or uploading. Synced
the helper across all six repositories. Verification: 14 release-tool tests
passed; nine existing sibling preview artifacts passed the stronger checks.

## 2026-10-18: documentation plugins

- Use MaterialX search, inherited metadata and a topic index; keep ordered navigation in awesome-nav.
- The documentation wrapper installs the plugins required by this site.
- Strict documentation build and rendered output checks passed.
