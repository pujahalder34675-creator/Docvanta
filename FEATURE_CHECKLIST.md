# Docvanta feature checklist

Each ID tracks one requested capability. Keep IDs stable and update the row when evidence changes. **NOT STARTED** means delivery of the named scope is outstanding. **IN PROGRESS** includes partial implementations with work remaining. **IMPLEMENTED** requires a working code path. **TESTED** requires recorded acceptance evidence. **PRODUCTION READY** additionally requires release, security, operational and licensing review. Use **EXPERIMENTAL** for research integrations and **BLOCKED** for a named external dependency. See [test evidence](TEST_REPORT.md) and [current work](PROJECT_STATUS_AND_TASK.md).

The 443 module rows preserve the order of the product brief. The cross-module contracts below cover additional requirements. Shared feature IDs can use the same underlying implementation. A cell marked “—” has no verified implementation evidence in this inventory.

## A · Advanced OCR engine

| ID | Feature | Status | Evidence or remaining scope |
|---|---|---|---|
| A01 | Native PDF text extraction | IMPLEMENTED | `crates/pdfocr/src/extract.rs` reads PDFium glyphs, geometry and mappings. |
| A02 | Scanned PDF OCR | IMPLEMENTED | `crates/pdfocr/src/ocr/tesseract.rs` recognizes rendered pages on CPU. |
| A03 | Image-to-text recognition | IMPLEMENTED | `crates/pdfocr/src/image_pdf.rs` adapts image input for the same parser and OCR stages. |
| A04 | Handwritten text recognition | NOT STARTED | — |
| A05 | Printed text recognition | IMPLEMENTED | `crates/pdfocr/src/ocr/tesseract.rs` recognizes rendered pages on CPU. |
| A06 | Automatic language detection | NOT STARTED | — |
| A07 | Mixed-language document recognition | IMPLEMENTED | `crates/pdfocr/src/ocr/tesseract.rs` accepts a plus-separated set of caller-selected tessdata languages. |
| A08 | Multilingual OCR | IMPLEMENTED | `crates/pdfocr/src/ocr/tesseract.rs` accepts a plus-separated set of caller-selected tessdata languages. |
| A09 | Hindi OCR | IN PROGRESS | `crates/pdfocr/src/ocr/tesseract.rs` accepts installed tessdata language codes. A labeled recognition corpus for this scope remains pending. |
| A10 | Bengali OCR | IN PROGRESS | `crates/pdfocr/src/ocr/tesseract.rs` accepts installed tessdata language codes. A labeled recognition corpus for this scope remains pending. |
| A11 | Tamil OCR | IN PROGRESS | `crates/pdfocr/src/ocr/tesseract.rs` accepts installed tessdata language codes. A labeled recognition corpus for this scope remains pending. |
| A12 | Telugu OCR | IN PROGRESS | `crates/pdfocr/src/ocr/tesseract.rs` accepts installed tessdata language codes. A labeled recognition corpus for this scope remains pending. |
| A13 | Gujarati OCR | IN PROGRESS | `crates/pdfocr/src/ocr/tesseract.rs` accepts installed tessdata language codes. A labeled recognition corpus for this scope remains pending. |
| A14 | Punjabi OCR | IN PROGRESS | `crates/pdfocr/src/ocr/tesseract.rs` accepts installed tessdata language codes. A labeled recognition corpus for this scope remains pending. |
| A15 | Other supported international languages | IN PROGRESS | `crates/pdfocr/src/ocr/tesseract.rs` accepts installed tessdata language codes. A labeled recognition corpus for this scope remains pending. |
| A16 | Right-to-left language support | IN PROGRESS | `crates/pdfocr/src/bidi.rs` handles bidirectional reconstruction. RTL OCR accuracy needs measurement. |
| A17 | Vertical text recognition | IN PROGRESS | `crates/pdfocr/src/ocr/ocria/page.rs` handles tall/rotated line crops, perspective and orientation heuristics. Validate end-to-end coverage on labeled pages. |
| A18 | Rotated text recognition | IN PROGRESS | `crates/pdfocr/src/ocr/ocria/page.rs` handles tall/rotated line crops, perspective and orientation heuristics. Validate end-to-end coverage on labeled pages. |
| A19 | Low-resolution image OCR | NOT STARTED | — |
| A20 | Blurry document enhancement | NOT STARTED | — |
| A21 | Automatic image deskewing | NOT STARTED | — |
| A22 | Automatic page orientation correction | IN PROGRESS | `crates/pdfocr/src/ocr/ocria/page.rs` handles tall/rotated line crops, perspective and orientation heuristics. Validate end-to-end coverage on labeled pages. |
| A23 | Perspective correction | IN PROGRESS | `crates/pdfocr/src/ocr/ocria/page.rs` handles tall/rotated line crops, perspective and orientation heuristics. Validate end-to-end coverage on labeled pages. |
| A24 | Noise removal | NOT STARTED | — |
| A25 | Background cleanup | NOT STARTED | — |
| A26 | Contrast enhancement | NOT STARTED | — |
| A27 | Adaptive image preprocessing | NOT STARTED | — |
| A28 | Word-level confidence scores | IMPLEMENTED | `crates/pdfocr/src/ocr/tesseract.rs` reports normalized word confidence. |
| A29 | Character-level confidence scores where supported | NOT STARTED | — |
| A30 | Line-level confidence scores | IN PROGRESS | `crates/pdfocr/src/ocr/ocria/rec.rs` computes a recognition score. Cross-backend line-level semantics need validation. |
| A31 | Automatic OCR error detection | NOT STARTED | — |
| A32 | Dictionary-assisted correction | NOT STARTED | — |
| A33 | Low-confidence region reprocessing | IN PROGRESS | `crates/pdfocr/src/ocr/ocria/mod.rs` routes scripts and retries low-confidence recognition within one model family. General backend routing and fallback remain open. |
| A34 | Region-specific OCR | IMPLEMENTED | `crates/pdfocr/src/parser.rs` and `stages.rs` select regions/pages for OCR. |
| A35 | Selective OCR | IMPLEMENTED | `crates/pdfocr/src/parser.rs` and `stages.rs` select regions/pages for OCR. |
| A36 | Automatic OCR model selection | IN PROGRESS | `crates/pdfocr/src/ocr/ocria/mod.rs` routes scripts and retries low-confidence recognition within one model family. General backend routing and fallback remain open. |
| A37 | Multi-model OCR fallback | IN PROGRESS | `crates/pdfocr/src/ocr/ocria/mod.rs` routes scripts and retries low-confidence recognition within one model family. General backend routing and fallback remain open. |
| A38 | Native text and OCR result merging | IMPLEMENTED | `crates/pdfocr/src/ocr_merge.rs` merges PDF and recognized items using page geometry. |
| A39 | Parallel OCR processing | IMPLEMENTED | `crates/pdfocr/src/stages.rs` exposes the bounded OCR work window. |
| A40 | Searchable PDF generation | NOT STARTED | — |

## B · Intelligent document understanding

| ID | Feature | Status | Evidence or remaining scope |
|---|---|---|---|
| B01 | Advanced document layout detection | IN PROGRESS | `crates/pdfocr/src/projection.rs` reconstructs columns. Complex layouts need a labeled evaluation. |
| B02 | Reading-order reconstruction | IMPLEMENTED | `crates/pdfocr/src/layout.rs` emits blocks in reading order. |
| B03 | Multi-column document understanding | IN PROGRESS | `crates/pdfocr/src/projection.rs` reconstructs columns. Complex layouts need a labeled evaluation. |
| B04 | Heading and subheading detection | IMPLEMENTED | `crates/pdfocr/src/markdown_layout/headings.rs` classifies heading levels. |
| B05 | Paragraph reconstruction | IMPLEMENTED | `crates/pdfocr/src/markdown_layout/paragraphs.rs` reconstructs paragraphs. |
| B06 | List recognition | IMPLEMENTED | `crates/pdfocr/src/markdown_layout/lists.rs` identifies list items and nesting. |
| B07 | Footnote recognition | NOT STARTED | — |
| B08 | Header and footer detection | IMPLEMENTED | `crates/pdfocr/src/markdown_layout/repetition.rs` identifies running headers, footers and page number patterns. |
| B09 | Watermark classification | NOT STARTED | — |
| B10 | Page number recognition | IMPLEMENTED | `crates/pdfocr/src/markdown_layout/repetition.rs` identifies running headers, footers and page number patterns. |
| B11 | Automatic document classification | NOT STARTED | — |
| B12 | Key-value pair extraction | NOT STARTED | — |
| B13 | Form field recognition | IN PROGRESS | `crates/pdfocr/src/types.rs` exposes embedded PDF form fields. Recognition from untagged pages/scans remains open. |
| B14 | Checkbox recognition | IN PROGRESS | `crates/pdfocr/src/types.rs` exposes embedded PDF form fields. Recognition from untagged pages/scans remains open. |
| B15 | Signature region detection | NOT STARTED | — |
| B16 | Stamp detection | NOT STARTED | — |
| B17 | Barcode recognition | NOT STARTED | — |
| B18 | QR code recognition | NOT STARTED | — |
| B19 | Figure detection | IMPLEMENTED | `crates/pdfocr/src/figure_cluster.rs` groups figure primitives. |
| B20 | Caption extraction | NOT STARTED | — |
| B21 | Document section recognition | IN PROGRESS | `crates/pdfocr/src/stages.rs` reads existing outlines. Deriving sections for untagged documents remains open. |
| B22 | Bounding-box-based visual grounding | IMPLEMENTED | `crates/pdfocr/src/layout.rs` exposes block boxes and source text-item indices. |
| B23 | Document structure tree generation | IN PROGRESS | `crates/pdfium/src/struct_tree.rs` reads an existing tagged structure tree. General tree synthesis remains open. |
| B24 | Cross-page content reconstruction | NOT STARTED | — |
| B25 | Document element relationship extraction | IN PROGRESS | `crates/pdfocr/src/types.rs` and `layout.rs` expose text confidence and selected source links. Coverage varies by element. |
| B26 | Confidence scoring for extracted elements | IN PROGRESS | `crates/pdfocr/src/types.rs` and `layout.rs` expose text confidence and selected source links. Coverage varies by element. |

## C · Advanced table recognition

| ID | Feature | Status | Evidence or remaining scope |
|---|---|---|---|
| C01 | Bordered table extraction | IMPLEMENTED | `crates/pdfocr/src/markdown_layout/tables.rs` uses layout and rule geometry. |
| C02 | Borderless table extraction | IMPLEMENTED | `crates/pdfocr/src/markdown_layout/tables.rs` uses layout and rule geometry. |
| C03 | Nested table recognition | NOT STARTED | — |
| C04 | Complex table reconstruction | IN PROGRESS | `crates/pdfocr/src/table_model/` reconstructs grids. Complex layouts require numeric fidelity and structure evaluation. |
| C05 | Merged-cell recognition | IMPLEMENTED | `crates/pdfocr/src/table_model/mod.rs` decodes spans and header rows into structured cells. |
| C06 | Row-span recognition | IMPLEMENTED | `crates/pdfocr/src/table_model/mod.rs` decodes spans and header rows into structured cells. |
| C07 | Column-span recognition | IMPLEMENTED | `crates/pdfocr/src/table_model/mod.rs` decodes spans and header rows into structured cells. |
| C08 | Multi-page table merging | NOT STARTED | — |
| C09 | Table header recognition | IMPLEMENTED | `crates/pdfocr/src/table_model/mod.rs` decodes spans and header rows into structured cells. |
| C10 | Rotated table recognition | NOT STARTED | — |
| C11 | Handwritten table recognition where supported | NOT STARTED | — |
| C12 | Scanned table extraction | NOT STARTED | — |
| C13 | Table structure correction | IMPLEMENTED | `crates/pdfocr/src/markdown_layout/table_fix.rs` applies automatic repairs. |
| C14 | Table editing and manual correction | NOT STARTED | — |
| C15 | Table-to-Excel conversion | NOT STARTED | — |
| C16 | Table-to-CSV conversion | NOT STARTED | — |
| C17 | Table-to-JSON conversion | IMPLEMENTED | `crates/pdfocr/src/layout.rs` serializes structured table headers, rows and spans with layout output. |
| C18 | Table-to-HTML conversion | NOT STARTED | — |
| C19 | Table-to-Markdown conversion | IMPLEMENTED | `crates/pdfocr/src/markdown_layout/tables.rs` and the Markdown writer emit tables. |
| C20 | Preservation of numerical values and relationships | IN PROGRESS | `crates/pdfocr/src/table_model/` reconstructs grids. Complex layouts require numeric fidelity and structure evaluation. |
| C21 | Table confidence scoring | NOT STARTED | — |

## D · Charts, diagrams and mathematical documents

| ID | Feature | Status | Evidence or remaining scope |
|---|---|---|---|
| D01 | Bar chart recognition | NOT STARTED | — |
| D02 | Line chart recognition | NOT STARTED | — |
| D03 | Pie chart recognition | NOT STARTED | — |
| D04 | Scatter plot recognition | NOT STARTED | — |
| D05 | Chart title extraction | NOT STARTED | — |
| D06 | Axis label extraction | NOT STARTED | — |
| D07 | Legend recognition | NOT STARTED | — |
| D08 | Chart data reconstruction where reliably possible | NOT STARTED | — |
| D09 | Chart-to-CSV export | NOT STARTED | — |
| D10 | Chart-to-JSON export | NOT STARTED | — |
| D11 | Diagram detection | NOT STARTED | — |
| D12 | Flowchart recognition | NOT STARTED | — |
| D13 | Flowchart relationship extraction | NOT STARTED | — |
| D14 | Mathematical equation detection | IN PROGRESS | `crates/pdfocr/src/tex_math/` reconstructs supported native PDF math. Broader visual/scan recognition and fidelity need evaluation. |
| D15 | Mathematical expression recognition | IN PROGRESS | `crates/pdfocr/src/tex_math/` reconstructs supported native PDF math. Broader visual/scan recognition and fidelity need evaluation. |
| D16 | LaTeX generation | IN PROGRESS | `crates/pdfocr/src/tex_math/` reconstructs supported native PDF math. Broader visual/scan recognition and fidelity need evaluation. |
| D17 | Inline mathematics recognition | IN PROGRESS | `crates/pdfocr/src/tex_math/` reconstructs supported native PDF math. Broader visual/scan recognition and fidelity need evaluation. |
| D18 | Scientific document parsing | NOT STARTED | — |
| D19 | Research paper structure extraction | NOT STARTED | — |
| D20 | Figure and equation numbering | NOT STARTED | — |
| D21 | Chemical formula recognition where supported | NOT STARTED | — |

## E · Complete PDF manipulation toolkit

| ID | Feature | Status | Evidence or remaining scope |
|---|---|---|---|
| E01 | Merge PDFs | NOT STARTED | — |
| E02 | Split PDFs | NOT STARTED | — |
| E03 | Extract selected pages | NOT STARTED | — |
| E04 | Delete pages | NOT STARTED | — |
| E05 | Reorder pages | NOT STARTED | — |
| E06 | Rotate pages | NOT STARTED | — |
| E07 | Crop pages | NOT STARTED | — |
| E08 | Compress PDFs | NOT STARTED | — |
| E09 | Optimize PDF images | NOT STARTED | — |
| E10 | Remove unnecessary metadata | NOT STARTED | — |
| E11 | Edit document metadata | NOT STARTED | — |
| E12 | Add page numbers | NOT STARTED | — |
| E13 | Add watermarks | NOT STARTED | — |
| E14 | Remove user-created watermarks where technically supported and authorized | NOT STARTED | — |
| E15 | Password-protect PDFs | NOT STARTED | — |
| E16 | Remove PDF passwords with valid authorization | NOT STARTED | — |
| E17 | Encrypt PDFs | NOT STARTED | — |
| E18 | Repair supported damaged PDFs | IN PROGRESS | `crates/pdfocr/src/acroform_repair.rs` repairs selected orphaned form widgets while parsing. Durable repaired output remains open. |
| E19 | Create PDFs from images | IN PROGRESS | `crates/pdfocr/src/image_pdf.rs` creates intermediate PDFs from supported images. A user-facing artifact export remains open. |
| E20 | Convert scanned documents into searchable PDFs | NOT STARTED | Tracked with A40. Acceptance requires a searchable text layer aligned to the original raster. |
| E21 | Fill PDF forms | NOT STARTED | — |
| E22 | Create basic PDF forms | NOT STARTED | — |
| E23 | Highlight text | NOT STARTED | — |
| E24 | Underline text | NOT STARTED | — |
| E25 | Strike through text | NOT STARTED | — |
| E26 | Add annotations | NOT STARTED | — |
| E27 | Add comments | NOT STARTED | — |
| E28 | Draw shapes | NOT STARTED | — |
| E29 | Add text overlays | NOT STARTED | — |
| E30 | Add images | NOT STARTED | — |
| E31 | Add signature images | NOT STARTED | — |
| E32 | Flatten annotations and forms | NOT STARTED | — |
| E33 | Compare PDF documents | NOT STARTED | — |
| E34 | Detect differences between document versions | NOT STARTED | — |
| E35 | Extract embedded attachments | NOT STARTED | — |
| E36 | Add supported attachments | NOT STARTED | — |
| E37 | Permanent text redaction | NOT STARTED | — |
| E38 | Permanent image-region redaction | NOT STARTED | — |
| E39 | Sensitive information detection | NOT STARTED | — |
| E40 | Batch PDF operations | NOT STARTED | — |

## F · Document conversion engine

| ID | Feature | Status | Evidence or remaining scope |
|---|---|---|---|
| F01 | PDF to Word | NOT STARTED | — |
| F02 | PDF to Excel | NOT STARTED | — |
| F03 | PDF to PowerPoint with supported content preservation | NOT STARTED | — |
| F04 | PDF to HTML | NOT STARTED | — |
| F05 | PDF to Markdown | IMPLEMENTED | `crates/pdfocr/src/markdown_layout/` emits layout-aware Markdown. |
| F06 | PDF to JSON | IMPLEMENTED | `crates/pdfocr/src/output/` serializes parsed pages as JSON or plain text. |
| F07 | PDF to XML | NOT STARTED | — |
| F08 | PDF to CSV | NOT STARTED | — |
| F09 | PDF to plain text | IMPLEMENTED | `crates/pdfocr/src/output/` serializes parsed pages as JSON or plain text. |
| F10 | PDF to PNG | IMPLEMENTED | `crates/pdfocr/src/stages.rs` renders page screenshots. |
| F11 | PDF to JPEG | NOT STARTED | — |
| F12 | PDF to TIFF | NOT STARTED | — |
| F13 | PDF to SVG where technically appropriate | NOT STARTED | — |
| F14 | PDF to LaTeX | NOT STARTED | — |
| F15 | PDF to searchable PDF | NOT STARTED | Tracked with A40. Acceptance requires a searchable text layer aligned to the original raster. |
| F16 | Word to PDF | IN PROGRESS | `crates/pdfocr/src/conversion.rs` converts supported Office inputs to intermediate PDFs using LibreOffice. A user-facing artifact export remains open. |
| F17 | Excel to PDF | IN PROGRESS | `crates/pdfocr/src/conversion.rs` converts supported Office inputs to intermediate PDFs using LibreOffice. A user-facing artifact export remains open. |
| F18 | PowerPoint to PDF | IN PROGRESS | `crates/pdfocr/src/conversion.rs` converts supported Office inputs to intermediate PDFs using LibreOffice. A user-facing artifact export remains open. |
| F19 | HTML to PDF | NOT STARTED | — |
| F20 | Markdown to PDF | NOT STARTED | — |
| F21 | Text to PDF | NOT STARTED | — |
| F22 | Images to PDF | IN PROGRESS | `crates/pdfocr/src/image_pdf.rs` creates intermediate PDFs from supported images. A user-facing artifact export remains open. |
| F23 | Scanned document to editable text | IMPLEMENTED | `crates/pdfocr/src/parser.rs` and `output/text.rs` produce editable text from recognized pages. |
| F24 | Scanned document to editable Word | NOT STARTED | — |
| F25 | Scanned tables to Excel | NOT STARTED | — |
| F26 | Batch document conversion | IN PROGRESS | `crates/pdfocr/src/main.rs` has batch parsing. General conversion-to-file workflows remain open. |
| F27 | Custom output formatting | NOT STARTED | — |

## G · AI document assistant

| ID | Feature | Status | Evidence or remaining scope |
|---|---|---|---|
| G01 | Chat with one PDF | NOT STARTED | — |
| G02 | Chat with multiple PDFs | NOT STARTED | — |
| G03 | Chat with Word documents | NOT STARTED | — |
| G04 | Chat with Excel documents | NOT STARTED | — |
| G05 | Chat with scanned documents | NOT STARTED | — |
| G06 | Document question answering | NOT STARTED | — |
| G07 | Page-level citations | IN PROGRESS | `crates/pdfocr/src/types.rs` records source pages and the parser can render citation screenshots. Grounded assistant citations remain open. |
| G08 | Bounding-box-level source references | IN PROGRESS | `crates/pdfocr/src/layout.rs` supplies geometry and item indices. Assistant citations remain open. |
| G09 | Automatic document summarization | NOT STARTED | — |
| G10 | Section-specific summarization | NOT STARTED | — |
| G11 | Document translation | NOT STARTED | — |
| G12 | Keyword extraction | NOT STARTED | — |
| G13 | Semantic search | NOT STARTED | — |
| G14 | Full-text search | IN PROGRESS | `crates/pdfocr/src/search.rs` provides phrase matching over page text. A collection retrieval index remains open. |
| G15 | Hybrid search | NOT STARTED | — |
| G16 | Document comparison | NOT STARTED | — |
| G17 | Information extraction | NOT STARTED | — |
| G18 | Custom JSON schema extraction | NOT STARTED | — |
| G19 | Research document analysis | NOT STARTED | — |
| G20 | Conversation history | NOT STARTED | — |
| G21 | Document collections | NOT STARTED | — |
| G22 | Cross-document question answering | NOT STARTED | — |
| G23 | Retrieval-augmented generation | NOT STARTED | — |
| G24 | Embedding model integration | NOT STARTED | — |
| G25 | Vector database integration | NOT STARTED | — |
| G26 | Local LLM support | NOT STARTED | — |
| G27 | External LLM provider support | NOT STARTED | — |
| G28 | Streaming responses | NOT STARTED | — |
| G29 | AI-generated structured reports | NOT STARTED | — |
| G30 | Export AI responses | NOT STARTED | — |

## H · Business document automation

| ID | Feature | Status | Evidence or remaining scope |
|---|---|---|---|
| H01 | Invoices | NOT STARTED | — |
| H02 | Receipts | NOT STARTED | — |
| H03 | Bank statements | NOT STARTED | — |
| H04 | Financial reports | NOT STARTED | — |
| H05 | Purchase orders | NOT STARTED | — |
| H06 | Sales orders | NOT STARTED | — |
| H07 | Delivery notes | NOT STARTED | — |
| H08 | Shipping documents | NOT STARTED | — |
| H09 | Resume and CV documents | NOT STARTED | — |
| H10 | Employment documents | NOT STARTED | — |
| H11 | Contracts | NOT STARTED | — |
| H12 | Agreements | NOT STARTED | — |
| H13 | Insurance documents | NOT STARTED | — |
| H14 | Tax documents | NOT STARTED | — |
| H15 | Identity documents with appropriate privacy safeguards | NOT STARTED | — |
| H16 | Academic certificates | NOT STARTED | — |
| H17 | Question papers | NOT STARTED | — |
| H18 | Application forms | NOT STARTED | — |
| H19 | Custom business forms | NOT STARTED | — |
| H20 | Automatic document type classification | NOT STARTED | — |
| H21 | Configurable extraction schemas | NOT STARTED | — |
| H22 | Field mapping | NOT STARTED | — |
| H23 | Field validation | NOT STARTED | — |
| H24 | Date normalization | NOT STARTED | — |
| H25 | Currency normalization | NOT STARTED | — |
| H26 | Numerical validation | NOT STARTED | — |
| H27 | Duplicate detection | NOT STARTED | — |
| H28 | Confidence scoring | NOT STARTED | — |
| H29 | Manual correction | NOT STARTED | — |
| H30 | Human approval workflows | NOT STARTED | — |
| H31 | Custom extraction templates | NOT STARTED | — |
| H32 | Reusable processing pipelines | NOT STARTED | — |
| H33 | Bulk extraction | NOT STARTED | — |
| H34 | Excel report generation | NOT STARTED | — |
| H35 | JSON report generation | NOT STARTED | — |
| H36 | CSV report generation | NOT STARTED | — |
| H37 | Workflow history | NOT STARTED | — |

## I · Complete web application

| ID | Feature | Status | Evidence or remaining scope |
|---|---|---|---|
| I01 | Homepage | IN PROGRESS | `wasm-demo-site/index.html` provides a responsive single-PDF file picker/drop area and views of real parsed Markdown source or JSON. Platform integration remains open. |
| I02 | User registration | NOT STARTED | — |
| I03 | User login | NOT STARTED | — |
| I04 | User dashboard | NOT STARTED | — |
| I05 | Drag-and-drop document uploads | IN PROGRESS | `wasm-demo-site/index.html` provides a responsive single-PDF file picker/drop area and views of real parsed Markdown source or JSON. Platform integration remains open. |
| I06 | Multiple document uploads | NOT STARTED | — |
| I07 | Document library | NOT STARTED | — |
| I08 | Folder management | NOT STARTED | — |
| I09 | Document search | NOT STARTED | — |
| I10 | Interactive PDF viewer | NOT STARTED | — |
| I11 | Page thumbnails | NOT STARTED | — |
| I12 | Zoom and navigation | NOT STARTED | — |
| I13 | Document selection | IN PROGRESS | `wasm-demo-site/index.html` provides a responsive single-PDF file picker/drop area and views of real parsed Markdown source or JSON. Platform integration remains open. |
| I14 | OCR text overlays | NOT STARTED | — |
| I15 | Bounding-box visualization | NOT STARTED | — |
| I16 | Side-by-side original and extracted content | NOT STARTED | — |
| I17 | Interactive table preview | NOT STARTED | — |
| I18 | Manual OCR correction | NOT STARTED | — |
| I19 | Markdown preview | IN PROGRESS | `wasm-demo-site/index.html` provides a responsive single-PDF file picker/drop area and views of real parsed Markdown source or JSON. Platform integration remains open. |
| I20 | JSON preview | IN PROGRESS | `wasm-demo-site/index.html` provides a responsive single-PDF file picker/drop area and views of real parsed Markdown source or JSON. Platform integration remains open. |
| I21 | PDF editing workspace | NOT STARTED | — |
| I22 | Document conversion workspace | NOT STARTED | — |
| I23 | AI chat interface | NOT STARTED | — |
| I24 | Business extraction workspace | NOT STARTED | — |
| I25 | Batch processing dashboard | NOT STARTED | — |
| I26 | Real-time processing progress | NOT STARTED | — |
| I27 | Processing cancellation | NOT STARTED | — |
| I28 | Processing history | NOT STARTED | — |
| I29 | Failed job retry | NOT STARTED | — |
| I30 | Export manager | NOT STARTED | — |
| I31 | Download manager | NOT STARTED | — |
| I32 | User preferences | NOT STARTED | — |
| I33 | Dark mode | NOT STARTED | — |
| I34 | Light mode | NOT STARTED | — |
| I35 | Workspace management | NOT STARTED | — |
| I36 | Team collaboration | NOT STARTED | — |
| I37 | Administration dashboard | NOT STARTED | — |
| I38 | Usage monitoring | NOT STARTED | — |
| I39 | Subscription management | NOT STARTED | — |
| I40 | Accessibility | NOT STARTED | — |
| I41 | Responsive mobile layout | IN PROGRESS | `wasm-demo-site/index.html` provides a responsive single-PDF file picker/drop area and views of real parsed Markdown source or JSON. Platform integration remains open. |

## J · Developer platform

| ID | Feature | Status | Evidence or remaining scope |
|---|---|---|---|
| J01 | REST API | IN PROGRESS | The OCR adapters in `ocr/` expose task-specific HTTP routes. The Docvanta document API surface remains open. |
| J02 | OpenAPI specification | IN PROGRESS | The OCR adapters in `ocr/` expose task-specific HTTP routes. The Docvanta document API surface remains open. |
| J03 | Interactive API documentation | IN PROGRESS | The OCR adapters in `ocr/` expose task-specific HTTP routes. The Docvanta document API surface remains open. |
| J04 | API playground | NOT STARTED | — |
| J05 | MCP server for AI agents | NOT STARTED | — |
| J06 | API key generation | NOT STARTED | — |
| J07 | API key management | NOT STARTED | — |
| J08 | API authentication | NOT STARTED | — |
| J09 | API rate limiting | NOT STARTED | — |
| J10 | Synchronous processing endpoints | IN PROGRESS | The OCR adapters in `ocr/` expose task-specific HTTP routes. The Docvanta document API surface remains open. |
| J11 | Asynchronous processing endpoints | NOT STARTED | — |
| J12 | Batch processing endpoints | NOT STARTED | — |
| J13 | Processing status endpoints | NOT STARTED | — |
| J14 | Cancellation endpoints | NOT STARTED | — |
| J15 | Webhook notifications | NOT STARTED | — |
| J16 | Configurable extraction schemas | NOT STARTED | — |
| J17 | Python SDK | TESTED | `packages/python/tests/` passed 49 Linux cases, including parse, CLI, worker pool and screenshots. See [TEST_REPORT.md](TEST_REPORT.md). |
| J18 | TypeScript SDK | TESTED | `packages/node/tests/` passed 29 Linux cases, including ESM, CJS, CLI and worker pool. One platform-specific case skipped. See [TEST_REPORT.md](TEST_REPORT.md). |
| J19 | Rust SDK improvements | IN PROGRESS | `crates/pdfocr/src/lib.rs` and `main.rs` expose library and CLI entry points. Additional improvements need scoped acceptance. |
| J20 | Browser SDK improvements | IN PROGRESS | `packages/wasm/` and `crates/pdfocr-wasm/` provide a browser SDK. Additional Docvanta API improvements remain open. |
| J21 | WebAssembly support | TESTED | Hosted `ci-wasm.yml` validated web, Node, bundler and browser/edge targets on the audited baseline. See [TEST_REPORT.md](TEST_REPORT.md). |
| J22 | CLI improvements | IN PROGRESS | `crates/pdfocr/src/lib.rs` and `main.rs` expose library and CLI entry points. Additional improvements need scoped acceptance. |
| J23 | LangChain integration | NOT STARTED | — |
| J24 | LlamaIndex integration | NOT STARTED | — |
| J25 | RAG pipeline integration | NOT STARTED | — |
| J26 | Docker deployment support | IN PROGRESS | `Dockerfile`, `full.Dockerfile` and `ocr/` package the engine and OCR adapters. Deployment of the full platform remains open. |
| J27 | Self-hosted deployment support | IN PROGRESS | `Dockerfile`, `full.Dockerfile` and `ocr/` package the engine and OCR adapters. Deployment of the full platform remains open. |
| J28 | Developer tutorials | IN PROGRESS | `docs/src/` and SDK READMEs cover the existing parser. Tutorials and examples for new interfaces remain open. |
| J29 | Working integration examples | IN PROGRESS | `docs/src/` and SDK READMEs cover the existing parser. Tutorials and examples for new interfaces remain open. |

## K · AI model research and optimization

| ID | Feature | Status | Evidence or remaining scope |
|---|---|---|---|
| K01 | OCR | IN PROGRESS | `crates/pdfocr/src/ocr/` and `table_model/` supply baselines. See [model registry](MODEL_REGISTRY.md) for evaluation scope. |
| K02 | Handwriting recognition | NOT STARTED | — |
| K03 | Document layout detection | NOT STARTED | — |
| K04 | Table recognition | IN PROGRESS | `crates/pdfocr/src/ocr/` and `table_model/` supply baselines. See [model registry](MODEL_REGISTRY.md) for evaluation scope. |
| K05 | Mathematical expression recognition | NOT STARTED | — |
| K06 | Chart understanding | NOT STARTED | — |
| K07 | Document classification | NOT STARTED | — |
| K08 | Document embeddings | NOT STARTED | — |
| K09 | Document question answering | NOT STARTED | — |
| K10 | Vision-language understanding | NOT STARTED | — |
| K11 | Official GitHub repository | IN PROGRESS | See [MODEL_REGISTRY.md](MODEL_REGISTRY.md) for model-specific evidence and outstanding disclosures. |
| K12 | Official Hugging Face model link | IN PROGRESS | See [MODEL_REGISTRY.md](MODEL_REGISTRY.md) for model-specific evidence and outstanding disclosures. |
| K13 | Model architecture | IN PROGRESS | See [MODEL_REGISTRY.md](MODEL_REGISTRY.md) for model-specific evidence and outstanding disclosures. |
| K14 | Parameter count where published | IN PROGRESS | See [MODEL_REGISTRY.md](MODEL_REGISTRY.md) for model-specific evidence and outstanding disclosures. |
| K15 | Model size | IN PROGRESS | See [MODEL_REGISTRY.md](MODEL_REGISTRY.md) for model-specific evidence and outstanding disclosures. |
| K16 | License | IN PROGRESS | See [MODEL_REGISTRY.md](MODEL_REGISTRY.md) for model-specific evidence and outstanding disclosures. |
| K17 | Commercial usage restrictions | IN PROGRESS | See [MODEL_REGISTRY.md](MODEL_REGISTRY.md) for model-specific evidence and outstanding disclosures. |
| K18 | Training code availability | NOT STARTED | — |
| K19 | Training dataset availability | NOT STARTED | — |
| K20 | Evaluation dataset availability | NOT STARTED | — |
| K21 | Hardware requirements | IN PROGRESS | See [MODEL_REGISTRY.md](MODEL_REGISTRY.md) for model-specific evidence and outstanding disclosures. |
| K22 | CPU support | IN PROGRESS | See [MODEL_REGISTRY.md](MODEL_REGISTRY.md) for model-specific evidence and outstanding disclosures. |
| K23 | GPU support | IN PROGRESS | See [MODEL_REGISTRY.md](MODEL_REGISTRY.md) for model-specific evidence and outstanding disclosures. |
| K24 | Quantization support | NOT STARTED | — |
| K25 | Fine-tuning support | NOT STARTED | — |
| K26 | Accuracy benchmarks | NOT STARTED | — |
| K27 | Inference speed | NOT STARTED | — |
| K28 | Integration complexity | NOT STARTED | — |
| K29 | Model downloading | IMPLEMENTED | `crates/pdfocr/src/models.rs` supports downloading, checking digests and listing the installed Ocria package. |
| K30 | Model version management | IN PROGRESS | `crates/pdfocr/src/models.rs` accepts its pinned package version. Independent multi-version management remains open. |
| K31 | Integrity verification | IMPLEMENTED | `crates/pdfocr/src/models.rs` supports downloading, checking digests and listing the installed Ocria package. |
| K32 | Model caching | IMPLEMENTED | `crates/pdfocr/src/models.rs` supports downloading, checking digests and listing the installed Ocria package. |
| K33 | Model discovery | IMPLEMENTED | `crates/pdfocr/src/models.rs` supports downloading, checking digests and listing the installed Ocria package. |
| K34 | Model configuration | IMPLEMENTED | `crates/pdfocr/src/ocr/ocria/` loads and runs the configured ONNX recognition package on CPU. |
| K35 | Model loading | IMPLEMENTED | `crates/pdfocr/src/ocr/ocria/` loads and runs the configured ONNX recognition package on CPU. |
| K36 | Model unloading | NOT STARTED | — |
| K37 | Model fallback | IN PROGRESS | `crates/pdfocr/src/ocr/ocria/mod.rs` routes scripts and retries low-confidence recognition within one model family. General backend routing and fallback remain open. |
| K38 | Automatic model routing | IN PROGRESS | `crates/pdfocr/src/ocr/ocria/mod.rs` routes scripts and retries low-confidence recognition within one model family. General backend routing and fallback remain open. |
| K39 | CPU inference | IMPLEMENTED | `crates/pdfocr/src/ocr/ocria/` loads and runs the configured ONNX recognition package on CPU. |
| K40 | GPU inference | IN PROGRESS | Some adapters in `ocr/` accept GPU settings. Per-model accelerator qualification remains open. |
| K41 | ONNX integration where appropriate | IMPLEMENTED | `crates/pdfocr/src/ocr/ocria/` loads and runs the configured ONNX recognition package on CPU. |
| K42 | Model quantization | NOT STARTED | — |
| K43 | Memory optimization | NOT STARTED | — |
| K44 | Fine-tuning pipeline | NOT STARTED | — |
| K45 | Dataset preparation pipeline | IN PROGRESS | `scripts/create-dataset.sh` supports evaluation data preparation. Training consent, licensing, splits and leakage checks remain open. |
| K46 | Evaluation pipeline | IN PROGRESS | `run_benchmarks.sh` and `dataset_eval_utils/` implement parts of a document evaluation harness. Model-specific evaluations remain open. |
| K47 | Experiment tracking | NOT STARTED | — |
| K48 | Model regression testing | NOT STARTED | — |

## L · Performance engineering

| ID | Feature | Status | Evidence or remaining scope |
|---|---|---|---|
| L01 | Multithreaded processing | IMPLEMENTED | `crates/pdfocr/src/stages.rs` schedules parallel OCR work across pages. |
| L02 | Multiprocess processing | IMPLEMENTED | `packages/python/pdfocr/_pool.py` and `packages/node/src/pool.ts` provide worker processes, concurrency, timeouts and worker replacement. |
| L03 | Persistent workers | IMPLEMENTED | `packages/python/pdfocr/_pool.py` and `packages/node/src/pool.ts` provide worker processes, concurrency, timeouts and worker replacement. |
| L04 | Parallel page processing | IMPLEMENTED | `crates/pdfocr/src/stages.rs` schedules parallel OCR work across pages. |
| L05 | Parallel document processing | IMPLEMENTED | `packages/python/pdfocr/_pool.py` and `packages/node/src/pool.ts` provide worker processes, concurrency, timeouts and worker replacement. |
| L06 | Efficient memory management | IN PROGRESS | `crates/pdfocr/src/stages.rs` bounds OCR work in flight. Whole-system resource limits need qualification. |
| L07 | Lazy loading | NOT STARTED | — |
| L08 | Streaming document processing | IN PROGRESS | `crates/pdfocr/src/parser.rs` provides bounded batch sessions over page ranges. Verify end-to-end large-file resource and streaming behavior. |
| L09 | Large-document processing | IN PROGRESS | `crates/pdfocr/src/parser.rs` provides bounded batch sessions over page ranges. Verify end-to-end large-file resource and streaming behavior. |
| L10 | Page-level caching | NOT STARTED | — |
| L11 | Document-level caching | NOT STARTED | — |
| L12 | Model caching | IMPLEMENTED | Shared with K32. The model store in `crates/pdfocr/src/models.rs` reuses installed packages. |
| L13 | Incremental processing | NOT STARTED | — |
| L14 | Duplicate processing avoidance | IN PROGRESS | `crates/pdfocr/src/extract.rs` deduplicates image bytes within a parse. Cross-document, persistent result caching remains open. |
| L15 | Content-hash-based caching | IN PROGRESS | `crates/pdfocr/src/extract.rs` deduplicates image bytes within a parse. Cross-document, persistent result caching remains open. |
| L16 | Resource-aware scheduling | NOT STARTED | — |
| L17 | CPU/GPU workload routing | NOT STARTED | — |
| L18 | Dynamic batch sizing | NOT STARTED | — |
| L19 | Processing timeouts | IMPLEMENTED | `packages/python/pdfocr/_pool.py` and `packages/node/src/pool.ts` provide worker processes, concurrency, timeouts and worker replacement. |
| L20 | Worker recovery | IMPLEMENTED | `packages/python/pdfocr/_pool.py` and `packages/node/src/pool.ts` provide worker processes, concurrency, timeouts and worker replacement. |
| L21 | Automatic retry | IN PROGRESS | `crates/pdfocr/src/ocr/http_simple.rs` retries transient OCR failures. Durable job retry belongs to the service layer. |
| L22 | Backpressure | IN PROGRESS | `crates/pdfocr/src/stages.rs` bounds OCR work in flight. Whole-system resource limits need qualification. |
| L23 | Resource usage monitoring | IN PROGRESS | `dataset_eval_utils/src/pdfocr_eval/benchmark.py` measures latency and memory during evaluation. Broader telemetry and profiling remain open. |
| L24 | Performance profiling | IN PROGRESS | `dataset_eval_utils/src/pdfocr_eval/benchmark.py` measures latency and memory during evaluation. Broader telemetry and profiling remain open. |
| L25 | Memory leak detection | NOT STARTED | — |

## M · Production backend and infrastructure

| ID | Feature | Status | Evidence or remaining scope |
|---|---|---|---|
| M01 | Reliable backend architecture | NOT STARTED | — |
| M02 | Database integration | NOT STARTED | — |
| M03 | Object storage integration | NOT STARTED | — |
| M04 | Local storage support | IN PROGRESS | `crates/pdfocr/src/parser.rs` supports local input paths. Persistent platform document storage remains open. |
| M05 | AWS S3-compatible storage | NOT STARTED | — |
| M06 | Document metadata management | IN PROGRESS | `crates/pdfocr/src/document_metadata.rs` extracts metadata. Durable document management remains open. |
| M07 | Background job processing | NOT STARTED | — |
| M08 | Distributed processing workers | NOT STARTED | — |
| M09 | Job prioritization | NOT STARTED | — |
| M10 | Job retries | NOT STARTED | — |
| M11 | Dead-letter queues | NOT STARTED | — |
| M12 | Processing cancellation | NOT STARTED | — |
| M13 | Multi-tenant isolation | NOT STARTED | — |
| M14 | User authentication | NOT STARTED | — |
| M15 | Role-based access control | NOT STARTED | — |
| M16 | Team workspaces | NOT STARTED | — |
| M17 | Audit logging | NOT STARTED | — |
| M18 | API usage tracking | NOT STARTED | — |
| M19 | Usage quotas | NOT STARTED | — |
| M20 | Subscription and billing integration | NOT STARTED | — |
| M21 | Secure payment provider integration | NOT STARTED | — |
| M22 | Monitoring | NOT STARTED | — |
| M23 | Error tracking | NOT STARTED | — |
| M24 | Backup and recovery | NOT STARTED | — |
| M25 | Database migrations | NOT STARTED | — |
| M26 | Health checks | IN PROGRESS | OCR adapters in `ocr/` expose health checks. Platform-wide readiness remains open. |
| M27 | Automated deployment | IN PROGRESS | `.github/workflows/release-*.yml` publishes packages and images. Platform deployment remains open. |
| M28 | Docker Compose deployment | NOT STARTED | — |
| M29 | AWS deployment | NOT STARTED | — |
| M30 | Self-hosted deployment | IN PROGRESS | `Dockerfile`, `full.Dockerfile` and `ocr/` package the engine and OCR adapters. Deployment of the full platform remains open. |

## N · Security and privacy

| ID | Feature | Status | Evidence or remaining scope |
|---|---|---|---|
| N01 | Secure document uploads | IN PROGRESS | `crates/pdfocr/src/ocr/ocria/serve.rs` caps uploads for the OCR endpoint. Apply validated limits and isolation across document ingress. |
| N02 | File type validation | IN PROGRESS | `crates/pdfocr/src/conversion.rs` identifies supported input types. Upload policy and validation remain open. |
| N03 | File size limits | IN PROGRESS | `crates/pdfocr/src/ocr/ocria/serve.rs` caps uploads for the OCR endpoint. Apply validated limits and isolation across document ingress. |
| N04 | Malformed PDF detection | IN PROGRESS | `crates/pdfium/src/document.rs` surfaces PDF open errors. Hostile input qualification remains open. |
| N05 | Sandboxed document processing | NOT STARTED | — |
| N06 | Protection against malicious document payloads | IN PROGRESS | `crates/pdfocr/src/ocr/image.rs` sets decoder limits in one path. Enforce resource limits for all supported formats and workers. |
| N07 | Protection against decompression bombs | IN PROGRESS | `crates/pdfocr/src/ocr/image.rs` sets decoder limits in one path. Enforce resource limits for all supported formats and workers. |
| N08 | Path traversal protection | NOT STARTED | — |
| N09 | SSRF protection | NOT STARTED | — |
| N10 | Injection protection | NOT STARTED | — |
| N11 | Cross-site scripting protection | IN PROGRESS | `wasm-demo-site/index.html` displays extracted content using text nodes. The production web app still needs security validation. |
| N12 | CSRF protection where applicable | NOT STARTED | — |
| N13 | Authentication security | NOT STARTED | — |
| N14 | Authorization testing | NOT STARTED | — |
| N15 | Tenant isolation testing | NOT STARTED | — |
| N16 | Secure API key storage | NOT STARTED | — |
| N17 | Encryption at rest | NOT STARTED | — |
| N18 | Encryption in transit | NOT STARTED | — |
| N19 | Configurable document retention | NOT STARTED | — |
| N20 | Automatic document deletion | NOT STARTED | — |
| N21 | User-requested document deletion | NOT STARTED | — |
| N22 | Sensitive information redaction | NOT STARTED | — |
| N23 | Secrets management | NOT STARTED | — |
| N24 | Dependency vulnerability scanning | NOT STARTED | `.github/workflows/zizmor.yml` audits workflow configuration. Dependency advisory coverage is a separate deliverable. |
| N25 | Software bill of materials | NOT STARTED | — |
| N26 | License compliance verification | IN PROGRESS | See [MODEL_REGISTRY.md](MODEL_REGISTRY.md) for model/code rights distinctions. Automating release-level license and notice checks remains open. |
| N27 | Secure processing logs | NOT STARTED | — |
| N28 | Security regression testing | IN PROGRESS | `tests/validate_cli_edges.py` exercises invalid/encrypted inputs. New service and isolation regressions remain open. |

## Cross-module acceptance contracts

These requirements apply even when an individual operation already works. The architecture, security policy and benchmark plan contain their implementation details.

| ID | Requirement | Status | Evidence or acceptance condition |
|---|---|---|---|
| X01 | Replaceable and benchmarkable OCR backends | IMPLEMENTED | The shared `OcrEngine` trait in `crates/pdfocr/src/ocr/mod.rs` is consumed by `stages.rs`. Benchmark evidence belongs in [BENCHMARKS.md](BENCHMARKS.md). |
| X02 | Document and element provenance | IN PROGRESS | Carry source document identity, page, geometry and available confidence through every transformation. Existing types in `crates/pdfocr/src/types.rs` and `layout.rs` cover selected outputs. |
| X03 | Reuse heuristic and learned table systems | IN PROGRESS | Validate new table operations against `markdown_layout/tables.rs` and `table_model/` before replacing either path. |
| X04 | Source and uncertainty for charts and equations | NOT STARTED | Record whether each recovered value was extracted or estimated. Omit unrecoverable values and preserve their source region. |
| X05 | PDF edit semantics and authorization | NOT STARTED | Label visual overlays and content edits accurately. Validate authorization when removing passwords or user-created marks. |
| X06 | Irreversible PDF redaction | NOT STARTED | Acceptance for E37–E38 and N22 includes inspecting the rewritten document for the original text and raster content. |
| X07 | Conversion fidelity and documented limits | IN PROGRESS | Verify fonts, links, reading order, formatting, images and tables on representative documents for each delivered format. |
| X08 | Document assistant grounding and abstention | NOT STARTED | For factual answers, return supporting document/page and source region when available. Abstain when the sources cannot substantiate an answer. |
| X09 | Document prompt-injection resistance | NOT STARTED | Treat document content as untrusted when testing instructions, tool boundaries and disclosure. |
| X10 | Business extraction approval and privacy | NOT STARTED | Protect sensitive identity records and present field-level uncertainty and human review for consequential decisions. |
| X11 | Working application controls | IN PROGRESS | The WASM demo parses real documents. Each new product control must reach a working backend or local engine and report real events. |
| X12 | Shared processing engine across interfaces | IN PROGRESS | Rust, Python, Node and WASM share engine/stage code. New API, MCP, assistant and web interfaces must preserve those semantics. |
| X13 | Commercial model and dataset qualification | IN PROGRESS | Populate K11–K28 for each evaluated model, record weight/data terms and hardware results, and review before distribution. See [MODEL_REGISTRY.md](MODEL_REGISTRY.md). |
| X14 | Ocria-nano improvement experiments | NOT STARTED | Evaluate its current CPU pipeline before replacement. Initial training scope is commercially compatible targeted fine-tuning. |
| X15 | Performance, accuracy and cost claims | IN PROGRESS | Record hardware, software versions, data rights, configurations, warmup, runs and comparable baselines. See [BENCHMARKS.md](BENCHMARKS.md). |
| X16 | Offline, cloud-independent core | IMPLEMENTED | The local parser uses PDFium and installed OCR dependencies. Preinstall the chosen models and runtime for offline inference. |
| X17 | Training only with explicit document authorization | NOT STARTED | Enforce an explicit authorization boundary for any future upload, evaluation or training pipeline. |
| X18 | Stable versioned internal and external interfaces | IN PROGRESS | Define schema and compatibility policy for the shared document representation, processing API and SDKs. Existing shared types live in `crates/pdfocr/src/types.rs`. |
| X19 | Cloud workload spending controls | NOT STARTED | Document budget alerts and resource limits before provisioning expensive workloads. |
| X20 | Comparative evaluation and release evidence | IN PROGRESS | Use licensed corpora, equivalent hardware, thresholds and reproducible raw results before any parity or production-readiness claim. |

## Existing capability coverage

Use the referenced entries for delivery status. The source locations distinguish functional paths from the broader Docvanta requirements they can support.

| Existing capability to preserve | Related entry | Repository evidence |
|---|---|---|
| Rust-based PDF parsing engine | A01 | `crates/pdfocr/src/parser.rs` |
| PDFium integration | A01 | `crates/pdfium/src/library.rs` |
| Native PDF text extraction | A01 | `crates/pdfocr/src/extract.rs` |
| Tesseract OCR | A02 | `crates/pdfocr/src/ocr/tesseract.rs` |
| Ocria-nano model integration | K35 | `crates/pdfocr/src/ocr/ocria/` |
| PaddleOCR integration | X01 | `ocr/paddleocr/server.py` |
| EasyOCR integration | X01 | `ocr/easyocr/server.py` |
| SuryaOCR integration | X01 | `ocr/suryaocr/server.py` |
| Additional HTTP-based OCR integrations | X01 | `crates/pdfocr/src/ocr/http_simple.rs` |
| Text bounding boxes | B22 | `crates/pdfocr/src/types.rs` |
| Spatial text reconstruction | B02 | `crates/pdfocr/src/projection.rs` |
| Table recognition | C01–C21 | `crates/pdfocr/src/table_model/` |
| Document layout recognition | B01 | `crates/pdfocr/src/layout.rs` |
| Markdown generation | F05 | `crates/pdfocr/src/markdown_layout/` |
| JSON generation | F06 | `crates/pdfocr/src/output/json.rs` |
| Plain-text generation | F09 | `crates/pdfocr/src/output/text.rs` |
| Image extraction | X02 | `crates/pdfocr/src/extract.rs` |
| Vector graphics extraction | X02 | `crates/pdfocr/src/types.rs` |
| PDF annotation extraction | X02 | `crates/pdfocr/src/types.rs` |
| AcroForm field extraction | B13 | `crates/pdfocr/src/acroform_repair.rs` |
| Document metadata extraction | M06 | `crates/pdfocr/src/document_metadata.rs` |
| Tagged PDF structure extraction | B23 | `crates/pdfium/src/struct_tree.rs` |
| Mathematical text processing | D14–D17 | `crates/pdfocr/src/tex_math/` |
| Document complexity detection | B01 | `crates/pdfocr/src/stages.rs` |
| Page screenshot generation | F10 | `crates/pdfocr/src/render.rs` |
| Batch parsing | F26 | `crates/pdfocr/src/main.rs` |
| Parallel processing | A39, L01–L05 | `crates/pdfocr/src/stages.rs` |
| Persistent worker processes | L03 | `packages/node/src/pool.ts` |
| Python bindings | J17 | `crates/pdfocr-python/` |
| Node.js and TypeScript bindings | J18 | `crates/pdfocr-napi/` |
| Rust library and CLI | J19, J22 | `crates/pdfocr/src/lib.rs` |
| WebAssembly browser support | J21 | `crates/pdfocr-wasm/` |
| Office document input conversion | F16–F18 | `crates/pdfocr/src/conversion.rs` |
| Docker configurations | J26 | `Dockerfile` |
| Automated GitHub Actions workflows | X20 | `.github/workflows/ci.yml` |
| Existing benchmark infrastructure | K46, X15 | `run_benchmarks.sh` |

## Shared representation and architecture

Refer to [ARCHITECTURE.md](ARCHITECTURE.md) for runtime boundaries. These references assign each requested layer and field to the tracking entries above.

| Required architecture layer | Entries |
|---|---|
| Document ingestion layer | A01, N01–N04 |
| PDF parsing engine | A01, B23 |
| Image preprocessing engine | A19–A27 |
| OCR inference engine | A02–A39, X01 |
| Model management layer | K29–K48 |
| Layout analysis engine | B01–B26 |
| Table recognition engine | C01–C21 |
| Chart and mathematics engine | D01–D21 |
| Document conversion engine | F01–F27 |
| PDF manipulation engine | E01–E40 |
| Document intelligence engine | B01–B26, G17–G19 |
| AI assistant and retrieval engine | G01–G30, X08–X09 |
| Business automation engine | H01–H37 |
| Shared document representation | X02, X18 |
| Processing and worker orchestration | A39, L01–L25, M07–M12 |
| API gateway | J01–J16 |
| Language bindings | J17–J22, X12 |
| Web application | I01–I41 |
| Storage infrastructure | M02–M06, N17–N21 |
| Testing and benchmark infrastructure | K46–K48, X15, X20 |

| Required representation field | Entries |
|---|---|
| Document metadata | M06, X02 |
| Pages | A01, X02 |
| Text blocks | B01–B06 |
| Words | A28, B22 |
| Characters where available | A01, A29 |
| Bounding boxes | B22, X02 |
| Fonts | A01, X07 |
| Images | E19, X02 |
| Tables | C01–C21 |
| Charts | D01–D10, X04 |
| Mathematical expressions | D14–D17, X04 |
| Form fields | B13–B14 |
| Annotations | E23–E27, X02 |
| Reading order | B02 |
| Confidence scores | A28–A30, B26, C21 |
| Source references | X02, G07–G08 |
