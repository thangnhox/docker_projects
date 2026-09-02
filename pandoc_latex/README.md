# pandoc-latex

A document conversion container built on pandoc, XeTeX, and LibreOffice,
with a compiled helper binary for JSON <-> Excel conversion.

## Build

    docker build -t pandoc_latex .

The build is multi-stage:
1. **builder** (`python:3.12-alpine`) — installs pandas/openpyxl/pyinstaller
   and compiles `convert.py` into a single standalone binary (`json-excel`).
2. **runtime** (`alpine:latest`) — installs pandoc, XeTeX, LibreOffice, and
   copies only the compiled `json-excel` binary from the builder stage.
   No Python interpreter, pip, or compiler toolchain ships in the final image.

## Usage

The container's entrypoint is `pandoc`, so any pandoc-supported conversion
works directly:

    docker run --rm -v "$PWD":/data pandoc_latex input.md -o output.docx
    docker run --rm -v "$PWD":/data pandoc_latex input.docx -o output.md
    docker run --rm -v "$PWD":/data pandoc_latex input.md -o output.pdf

### Word / PowerPoint (native pandoc support)

- Markdown, HTML, LaTeX, reStructuredText, etc. <-> **.docx**
- Markdown <-> **.pptx** (basic slide generation)
- Anything <-> PDF (via XeTeX)

### Spreadsheets (.xlsx) — via LibreOffice

Pandoc has no concept of spreadsheets, so `.xlsx` conversions go through
LibreOffice. Override the entrypoint to call `soffice`:

    # xlsx -> csv
    docker run --rm -v "$PWD":/data --entrypoint soffice pandoc_latex \
      --headless --convert-to csv /data/input.xlsx

    # csv -> xlsx
    docker run --rm -v "$PWD":/data --entrypoint soffice pandoc_latex \
      --headless --convert-to xlsx /data/input.csv

    # docx -> xlsx / xlsx -> docx
    docker run --rm -v "$PWD":/data --entrypoint soffice pandoc_latex \
      --headless --convert-to xlsx /data/input.docx

### JSON <-> Excel — via the compiled `json-excel` binary

Override the entrypoint to call `json-excel` directly:

    # json -> xlsx
    docker run --rm -v "$PWD":/data --entrypoint json-excel pandoc_latex \
      /data/input.json /data/output.xlsx

    # xlsx -> json
    docker run --rm -v "$PWD":/data --entrypoint json-excel pandoc_latex \
      /data/input.xlsx /data/output.json

`json-excel` uses `pandas.json_normalize` under the hood, so:
- Flat and moderately nested JSON (objects with nested objects) flattens
  into dotted column names (e.g. `address.city`).
- Deeply nested structures or arrays-of-objects within records may need
  pre-flattening before conversion — irregular JSON does not map cleanly
  to a rectangular spreadsheet.
- A single top-level JSON object (not a list) is treated as one row.

## Notes

- `.xlsx` round-tripping through Markdown/JSON is inherently lossy:
  formulas, multiple sheets, and cell formatting do not survive.
- Use `pandoc` directly for `.docx`/`.pptx`, `soffice --headless` for
  `.xlsx`/`.xls`/`.ods`/general Office conversions, and `json-excel` for
  JSON <-> Excel.
- Image size is dominated by LibreOffice (~500MB+) and TeX packages, not
  by the compiled `json-excel` binary, which is a few MB.
