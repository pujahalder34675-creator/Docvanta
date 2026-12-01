# Docvanta test report

## Baseline on 2026-12-01

These results use the source tree at `3145b47`. The prepared Linux x86-64 environment used system Tesseract, PDFium and LibreOffice. Native SDK tests used locally built baseline extensions. Results apply to the cases named below.

| Surface | Execution | Outcome |
| --- | --- | --- |
| Rust core | Locked `pdfocr` suite with system Tesseract. Ran the standard three Office exclusions separately using the same compiled baseline test binaries and fixture directory. | 673 passed in the first run and all 3 Office cases passed separately. 676 unique tests passed, zero failed or ignored. |
| Node and TypeScript | `npm test` in the staged Node package with its Linux x64 addon. Includes TypeScript build, ESM/CJS, CLI, parsing and worker coverage. | 29 passed, one platform-specific case skipped on Linux. |
| Python | `python -m pytest -q packages/python/tests`; strict mypy on the package. | 49 tests passed. Type checking passed on seven files. |
| WASM | Inspected the hosted run for this exact source commit, including browser, Node and edge-runtime jobs. | Workflow passed. [GitHub Actions run](https://github.com/pujahalder34675-creator/pdfocr/actions/runs/46628573671) |
| CLI input edges | `tests/validate_cli_edges.py` with a local binary and `pypdf`. | Seven cases passed, including empty/corrupt inputs, encrypted inputs and a 256-page PDF limited to three parsed pages. |
| Dataset tooling | `PDFOCR_BIN=/path/to/pdfocr python3 scripts/test_dataset.py` | Four tests passed. |
| Native text CLI | Real sample PDF in the benchmark, plus the first page of the bundled Apple 10-K with OCR disabled. | Verified text and geometry. The 10-K returned 66 positioned text items on the selected page. |

To reproduce the complete Rust core run with native development dependencies installed, use `cargo test --locked -p pdfocr --features system-tesseract` from the checkout root. The three separately verified cases were `test_parse_bytes_office_integration`, `test_parse_office_doc_integration` and `test_batch_session_owns_converted_source_for_its_lifetime`.

## Acceptance scope

This increment covers the shared extractor, local CLI fixtures and existing adapters. The web application, multi-tenant API, PDF editing suite, research models, billing and cloud deployment have no release acceptance here. Representative English fixture checks do not establish accuracy across languages, handwriting, fonts or document classes. Quality, security, deployment and performance gates for the larger platform remain open. [Feature status](FEATURE_CHECKLIST.md) · [Benchmarks](BENCHMARKS.md) · [Known limitations](KNOWN_LIMITATIONS.md)
