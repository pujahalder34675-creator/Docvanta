# Docvanta research notes

## Processing decisions

| Question | Evidence from the current engine | Next evaluation |
| --- | --- | --- |
| When does a page need recognition? | PDFium exposes glyphs, positions and fonts. Selective OCR can recover text on image regions. The parse pipeline merges native and OCR items. | Pair a text-native page with a rasterized copy and a mixed page. Score text fidelity, coverage and duplicate words separately. |
| Can one inference contract serve different engines? | Native Tesseract, OCRia and remote OCR share `OcrEngine`. HTTP responses supply boxes and optional confidence, while OCRia routes lines by script. | Compare backends on identical rendered inputs and keep missing confidence distinct from zero. Record rendering DPI and language settings. |
| Which table extractor should run? | Geometric Markdown table construction works without weights. Optional LayoutNet consumes positioned units and can return cells and blocks. | Measure cell values, spans and coordinates separately on ruled, borderless, rotated and scanned tables. Retain both paths until the evaluation supports a change. |
| Do workers improve throughput? | PDFium calls are serialized within a process. The SDKs can distribute documents to persistent child processes. | Measure one and multiple workers at the same page count, cold/warm state and CPU budget. Record peak memory and tail latency. |

[Parser](crates/pdfocr/src/parser.rs), [OCR interface](crates/pdfocr/src/ocr/mod.rs), [model registry](MODEL_REGISTRY.md), [geometric tables](crates/pdfocr/src/markdown_layout/tables.rs), [learned tables](crates/pdfocr/src/table_model/mod.rs).

## Evidence and data rights

The initial review covers source, package manifests and published license statements. A model performance evaluation requires a frozen artifact, dataset revision, ground truth and reproducible runner. The regression generator records output from the current parser. Those snapshots detect behavior changes. Measuring accuracy requires independently labeled examples. The optional evaluation suite can send material to an external LLM, so choose an approved dataset before using it. [Regression scripts](scripts/create-dataset.sh) · [Evaluation tools](dataset_eval_utils/README.md) · [Recorded measurements](BENCHMARKS.md)

For each external corpus, record its owner, source revision, applicable license, consent or permitted purpose, redistribution conditions and evaluation split. The repository retains upstream LiteParse provenance and an Apache-2.0 code license. Rights to individual sample documents, model weights and external corpora require separate evidence. Uploaded customer documents require explicit authorization for training. [Upstream provenance](README.md) · [Repository license](LICENSE)

The research queue after OCR covers handwriting, layout, tables, formulas, charts, classification, embeddings, document QA and vision-language systems. Track each candidate by the evaluation fields in Module K, including training data availability, redistribution, CPU/GPU support, latency and accuracy. [Feature checklist](FEATURE_CHECKLIST.md)
