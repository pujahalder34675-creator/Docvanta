# Known limitations

| Area | Current constraint and consequence |
| --- | --- |
| OCR quality | Native extraction requires a usable PDF text layer. Scans need an OCR engine and corresponding language data or models. Script routing and language selection do not establish recognition accuracy for a language or handwriting style. See [model inventory](MODEL_REGISTRY.md) and [benchmark evidence](BENCHMARKS.md). |
| Tables and layout | Geometric and learned layout paths depend on positioned page elements. LayoutNet limits a page to 1,500 units because inference and decoding grow quadratically. Dense pages can miss learned tables. See the [model implementation](crates/pdfocr/src/table_model/mod.rs). |
| Editable formats and redaction | Current parsing exports describe content and coordinates. A text box or filtered export leaves the source PDF intact. Genuine redaction requires removal from the output PDF and subsequent verification. General-purpose editing and editable Office reconstruction are separate checklist items. See [feature status](FEATURE_CHECKLIST.md). |
| Office and browser parity | Native Office conversion requires a compatible LibreOffice installation. Its pagination can vary by version and fonts. Browser WASM runs with a distinct runtime and OCR configuration. See [format guide](docs/src/content/docs/pdfocr/guides/multi-format.mdx) and [browser guide](docs/src/content/docs/pdfocr/guides/browser-usage.md). |
| Parallelism and resource use | Native PDFium access is serialized within a process. Multiple SDK worker processes can improve document throughput with additional memory per process. Wall-clock limits and peak memory depend on workload and deployment. See [library guide](docs/src/content/docs/pdfocr/guides/library-usage.mdx). |
| Hosted service | The CLI, SDKs and optional OCR HTTP adapters are usable separately. The managed multi-tenant platform, billing, upload isolation, assistant and human review workflows are tracked in the [checklist](FEATURE_CHECKLIST.md). |

Current test outcomes, including failures and exclusions, belong in [TEST_REPORT.md](TEST_REPORT.md). Published upstream benchmarks and unreviewed third-party model weights need independent evaluation before supporting product claims.
