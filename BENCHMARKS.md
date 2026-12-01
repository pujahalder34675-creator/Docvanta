# Docvanta benchmarks

## Native text baseline

Measured on 2026-12-01 from `3145b47` using a Linux x86-64 debug build, system Tesseract, PDFium chromium/8172, a four-core CPU quota and a 32 GiB memory limit. The fixture is `integration_tests_data/sample.pdf` (SHA-256 `229defbb0cee6f02673a5cde290d0673e75a0dc31cec43989c8ab2a4eca7e1bb`). OCR is disabled. The benchmark checks the native text and positioned items on every run.

From the repository root, select the built executable explicitly.

```sh
python3 scripts/benchmark_native_text.py --binary ./target/debug/pdfocr
```

| Measurement | Result |
| --- | --- |
| Five samples, milliseconds | 102.12, 48.71, 48.53, 63.72, 53.15 |
| Median end-to-end latency | 53.15 ms |
| Maximum child process RSS on Linux | 37,912 KiB |

One untimed warm-up precedes five measured fresh CLI processes. Each sample includes executable startup, PDF loading, text extraction and JSON output. Validation is outside the timed interval. Runs shared a development machine with other tests. This baseline characterizes one fixture and build profile.

## Acceptance and future measurements

| Scope | First acceptance measure |
| --- | --- |
| A01 native extraction | Exact text on authored literal and ligature regression cases, retained page identity and nonempty geometry. Record a regression for every known corruption. |
| A02–A03 English CPU OCR | Recognize the labeled receipt tokens on both scanned PDF and image inputs. Check that no-OCR extraction from the same scan has zero native text. |
| Broader OCR quality | Report CER and WER by language, script and scan condition with dataset revision, rights and sample count. Set corpus thresholds before evaluating new routing or model changes. |
| Tables, layout and business extraction | Use labeled cells, reading order and field values. Track structure accuracy and matching source references separately. |
| Performance changes | Compare the same build profile, hardware, inputs, worker count and OCR mode. Record latency, throughput and peak memory. Cloud cost or GPU utilization needs an actual deployment or device. |

The existing `run_benchmarks.sh` supports external suites that require additional data and harnesses. Previously published upstream scores have separate provenance. No competitor or model-quality benchmark was reproduced in this increment. [Benchmark runner](run_benchmarks.sh) · [Research](RESEARCH.md)
