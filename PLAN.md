---
this_file: PLAN.md
---

# Plan

1. **Compare the union of Jina and Gemma links on King.** Merge the two runs per target language, keeping the higher margin for conflicting links. Compare unit count with each model alone and spot-check the extra translations.

1. **Measure the effect of normalization on the complete Frutiger book.** Run the three editions with normalization on and off, using the same embedding model, threshold and minimum language count. Compare yield and spot-check precision before deciding the default. The earlier raw Gemma run at threshold 1.05 produced 4,863 trilingual units.

1. **Time a 4B-class normalizer on the same chunks.** Compare its throughput and text repairs with the 26B-A4B run. Check letter-spaced words, sentence breaks and dropped text.

1. **Inspect missed alignments before deciding on trigram spans.** Sample gaps in the full-book TMX against the source editions and count genuine three-to-one matches before adding another embedding pass.

1. **Split multilingual single volumes into editions.** Try paragraph-level language identification on a de-en or de-en-fr volume. Check the language assignments and resulting TMX against the source.

1. **Recover scans that crash Docling and check their OCR language support.** Try ocrmac or page-batched OCR on the Ogilvy English scan. Check that the engine supports the edition’s language and that the recovered text aligns with another edition.

1. **Verify Granite pricing on Hugging Face Inference Providers (issue 104).** The old model comparison mentions pricing. Check whether a provider serves `ibm-granite/granite-embedding-311m-multilingual-r2` and whether its dated rate supports a cost for one million input tokens.
