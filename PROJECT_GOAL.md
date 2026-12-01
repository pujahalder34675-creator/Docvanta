# Docvanta

Docvanta is a document intelligence platform under development on top of the local `pdfocr` engine. Its first job is to return trustworthy text and structure from a document, with enough source geometry for a reader to check the result on the original page.

| User | Intended workflow |
| --- | --- |
| Document operator | Read, search, correct, convert, assemble and redact PDFs. Recover text from scans while preserving the original document. |
| Business team | Extract typed fields and tables, inspect low-confidence values, approve corrections and export validated records. |
| Researcher | Search and compare documents, ask questions with citations, and inspect the page or region behind each answer. |
| Developer | Use the same processing engine through a local CLI, SDK, browser, REST or MCP. Choose local or explicitly configured remote inference. |

The release priorities are OCR, layout and tables, searchable PDFs, PDF utilities, conversion, a working web workspace, business extraction, cited document chat, developer APIs, batch operation, deployment and security. Handwriting, chart reconstruction, editable layout fidelity and fine-tuning need separate measured acceptance. The checklist records each capability at its demonstrated maturity. [Feature checklist](FEATURE_CHECKLIST.md)

The local engine should work on ordinary CPUs after installation. Remote providers and cloud storage require an explicit choice. A commercial release also requires dependency and model rights, secure handling of uploaded documents, reproducible quality and cost measurements, and exercised installation and recovery. Source documents may be used for training only with explicit authorization.

The platform name is Docvanta. Existing package names, imports, ABI symbols and CLI commands continue to use `pdfocr`. The repository retains its upstream attribution. [Repository history](README.md) · [Development milestones](PROJECT_STATUS_AND_TASK.md)
