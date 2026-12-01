# Deployment

## Local CPU processing

Use the existing Rust CLI, `pdfocr`, to process documents on the same machine as the input. A source build needs the Rust toolchain, C/C++ build tools, PDFium and the dependencies described in the build guide. Offline OCR needs locally installed traineddata for every requested language. The default Docker build includes English. Office inputs additionally need LibreOffice. [Source build guide](README.md#building) · [OCR configuration](docs/src/content/docs/pdfocr/guides/ocr.md)

From the repository root, build and check one page with its native text layer.

```sh
cargo build --locked --release -p pdfocr
./target/release/pdfocr parse demo/docs/apple-10k-2024.pdf --no-ocr --max-pages 1 --format json -q -o /tmp/pdfocr-page.json
python3 -c 'import json; p = json.load(open("/tmp/pdfocr-page.json"))["pages"]; assert len(p) == 1 and "Apple Inc." in p[0]["text"] and p[0]["text_items"]'
```

On the prepared Codex Linux environment, the installed version 2.21.3 passed the same parse and JSON assertions. When installing elsewhere, verify runtime library discovery with a real parse. `PDFIUM_LIB_PATH` can identify the directory containing the compatible native PDFium library. [Loader](crates/pdfium-sys/src/dynamic.rs)

## Self-hosted containers

From the repository root, build either the base CLI image or the full variant with Office conversion support. Supply a read-only input directory and write the result through stdout on the host. [Base image recipe](Dockerfile) · [Full image recipe](full.Dockerfile)

```sh
docker build -t docvanta-cli .
docker build -t docvanta-office -f full.Dockerfile .
docker run --rm --network none -v "$PWD/demo/docs:/input:ro" docvanta-cli \
  pdfocr parse /input/apple-10k-2024.pdf --no-ocr --max-pages 1 --format json -q > page.json
```

## Cloud and service scope

The same CLI image can run as a one-shot job on a controlled Linux container host, including a cloud VM with Docker. Copy an approved input to the host, mount it read-only, collect the output and remove temporary data according to the retention policy. Set CPU, memory and execution limits for the workload. The repo supplies image build/release workflows. A managed Docvanta API, AWS infrastructure, tenant storage and a Compose application remain planned. The initial milestone did not provision cloud infrastructure. [Image workflow](.github/workflows/release-docker.yml) · [Feature status](FEATURE_CHECKLIST.md)

An HTTP OCR endpoint is optional. Configuring one transfers rendered document regions or pages to that destination. Follow the adapter-specific model license and deployment instructions and restrict endpoint access. [OCR service guide](docs/src/content/docs/pdfocr/guides/server-usage.md) · [Model registry](MODEL_REGISTRY.md)
