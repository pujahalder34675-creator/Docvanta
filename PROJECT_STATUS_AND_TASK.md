# Docvanta development status

## First increment

The baseline is the merged `pdfocr` tree at `3145b47` (2.21.3). The earlier Docvanta branding PR #1 is closed. PR #2 supplies the current Rust engine, package contracts and CI. The product uses the Docvanta name while preserving those interfaces.

The first milestone establishes the complete feature inventory and starts with A01 native PDF text extraction. The CLI reproduces an issue in the existing ligature recovery path where ordinary identifiers and punctuation change, for example `a9b` becoming `atib`. Acceptance requires correct literal output through the public parser and evidence that intended ligature recovery still works. [Feature inventory](FEATURE_CHECKLIST.md) · [Test report](TEST_REPORT.md)

## Work sequence

| Order | Deliverable | Owners by role | Dependency or acceptance |
| --- | --- | --- | --- |
| 1 | A01 native text fidelity, then A02 scanned PDF and A03 image OCR | Rust core, OCR, QA | Exercise the existing engine and check source coordinates. Record each feature's test scope. |
| 2 | Layout, reading order, tables and versioned source references | Document intelligence, core | Preserve the parser's page identity and coordinate system across SDKs. |
| 3 | Searchable PDFs, page operations and conversion | PDF manipulation, conversion | Verify generated files by reopening them in an independent reader. Test redaction by inspecting the underlying output. |
| 4 | Isolated local jobs, storage, job status and REST/MCP | Backend, developer platform, security | Exercise job cancellation, access controls, bounded inputs and cleanup before accepting remote uploads. |
| 5 | Viewer, correction, exports, document chat and business extraction | Web, AI, business automation | Use real service results, cite source regions and validate extracted records before approval. |
| 6 | Deployment, resource limits, licensing and release assessment | DevOps, model research, independent QA | Run end-to-end and cross-platform tests, reproduce benchmarks, review model/data terms and demonstrate recovery. |

The eight-week target assigns week 1 to the inventory, baseline and shared interfaces, weeks 2–3 to core processing and utilities, weeks 4–5 to end-to-end product workflows, week 6 to integration and feature freeze, and weeks 7–8 to validation and release decisions. Specialist research starts only when its evaluation data and license are identified. Handwriting and other research features have their own acceptance criteria.

For each feature, start from its checklist row, follow the evidence to the existing implementation, run a representative case, and record any failure before changing the shared engine. Update the row and test report when that case passes. The deployment, security and licensing documents record open release requirements. [Architecture](ARCHITECTURE.md) · [Limitations](KNOWN_LIMITATIONS.md)
