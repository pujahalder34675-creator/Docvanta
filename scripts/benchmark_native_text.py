"""Measure one local native-text CLI parse, including startup and JSON output."""

import argparse
import json
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", default="pdfocr", help="pdfocr executable to measure")
    args = parser.parse_args()
    fixture = Path(__file__).resolve().parents[1] / "integration_tests_data" / "sample.pdf"
    elapsed_ms = []
    with tempfile.TemporaryDirectory() as directory:
        output = Path(directory) / "result.json"
        command = [args.binary, "parse", str(fixture), "--no-ocr", "--format", "json",
                   "--num-workers", "1", "-q", "-o", str(output)]
        for iteration in range(6):
            output.unlink(missing_ok=True)
            start = time.perf_counter()
            subprocess.run(command, check=True)
            elapsed = (time.perf_counter() - start) * 1000
            result = json.loads(output.read_text(encoding="utf-8"))
            pages = result["pages"]
            if result["total_pages"] != 1 or len(pages) != 1:
                raise ValueError("Expected a single parsed page")
            if "Sample PDF" not in " ".join(pages[0]["text"].split()) or not pages[0]["text_items"]:
                raise ValueError("Native text or its positioned items are missing")
            if iteration:
                elapsed_ms.append(round(elapsed, 2))
    metrics = {"samples_ms": elapsed_ms, "median_ms": statistics.median(elapsed_ms)}
    if sys.platform.startswith("linux"):
        import resource

        metrics["max_child_rss_kib"] = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
    print(json.dumps(metrics))


if __name__ == "__main__":
    main()
