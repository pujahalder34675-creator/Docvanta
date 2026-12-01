# Docvanta architecture

## Current processing path

| Boundary | Implementation and data |
| --- | --- |
| Ingestion | The Rust CLI and binding crates pass a file or bytes to `PdfOcr`. Native format conversion can invoke LibreOffice or construct a PDF from image input. `crates/pdfocr/src/conversion.rs`, `image_pdf.rs` |
| PDF access | `crates/pdfium-sys` loads the platform PDFium library. `crates/pdfium` wraps document, page, text, font and rendering handles. The parsing layer owns the handle lifetime. |
| Native extraction | `extract.rs` reads glyphs, geometry and optional document objects. `raw_text.rs` exposes lower-level runs. `text_clip.rs` handles visibility and `projection.rs` reconstructs page text. |
| OCR | `ocr::OcrEngine` accepts images and returns recognized text, geometry and confidence. `stages.rs` and `ocr_merge.rs` coordinate rendering, inference, and merging OCR with native items. Local and HTTP backends have different installation and privacy requirements. |
| Layout and tables | `layout.rs`, `markdown_layout/`, `table_model/` and `tex_math/` classify and format extracted content. Some learned stages need separately installed assets. |
| Results and output | `parser::ParseResult` contains document text, selected pages, source page count and optional metadata. `types::ParsedPage` and `TextItem` carry page content and geometry. `output/json.rs` owns the CLI JSON representation. |
| Consumer APIs | `crates/pdfocr-napi`, `crates/pdfocr-python` and `crates/pdfocr-wasm` call into the Rust core. JS and Python packages provide language-specific APIs. WASM also has platform-specific input and OCR support. |

### Source grounding and compatibility

Use the source page number from the result when a caller selects a subset of pages. A word box uses its parent text item's viewport coordinates, with top-left origin in 72-DPI units. Native extraction can lack confidence values. Preserve that absence. OCR scores belong to the backend that supplied them. Lower-level raw text, serialized internal pages and public JSON have different contracts and callers. [Rust types](crates/pdfocr/src/types.rs) · [Processing stages](crates/pdfocr/src/stages.rs)

A01 changes glyph recovery inside the existing native extraction stage. Regression checks should cover the public parse result as well as the affected character mapping. Changes to field meanings, coordinate systems, CLI output or binding types require compatibility tests in the affected consumers.

## Planned boundaries

PDF writing, conversion exports, model management, assistant retrieval and business extraction should consume the shared engine through explicit library operations. Introduce a versioned document or operation schema when a second consumer needs a persistent interchange format. Include source identity, original page numbers, coordinates and optional confidence, and test serialization across supported versions.

A future API gateway owns authorization, quotas and job lifecycle. Workers receive a scoped document reference and a validated operation. Storage owns retention, tenant separation and deletion. The web app and SDKs consume the same operation results. Introduce a queued deployment only after a local operation works with a real input and output. [Layer and field inventory](FEATURE_CHECKLIST.md) · [Current deployment](DEPLOYMENT.md)
