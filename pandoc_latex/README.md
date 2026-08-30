# pandoc-latex

A pandoc + LaTeX (XeTeX) + LibreOffice container for document conversion,
including Microsoft Office formats.

## Build

    docker build -t pandoc_latex .

## Usage

The container's entrypoint is `pandoc`, so any pandoc-supported conversion
works directly:

    docker run --rm -v "$PWD":/data pandoc_latex input.md -o output.docx
    docker run --rm -v "$PWD":/data pandoc_latex input.docx -o output.md
    docker run --rm -v "$PWD":/data pandoc_latex input.md -o output.pdf

### Supported natively by pandoc (no extra step needed)

- Markdown, HTML, LaTeX, reStructuredText, etc. <-> **.docx**
- Markdown <-> **.pptx** (basic slide generation)
- Anything <-> PDF (via XeTeX)

Pandoc reads and writes `.docx` and `.pptx` directly — this covers most
"Word doc" and basic "PowerPoint" use cases without any extra tooling.

### Spreadsheets (.xlsx) — pandoc can't do this

Pandoc has no concept of spreadsheets (cells, sheets, formulas), so `.xlsx`
is not a pandoc format. LibreOffice is included in the image for this case.
Override the entrypoint to call `soffice` instead of `pandoc`:

    # xlsx -> csv/html/md-friendly formats
    docker run --rm -v "$PWD":/data --entrypoint soffice pandoc_latex \
      --headless --convert-to csv /data/input.xlsx

    # csv -> xlsx
    docker run --rm -v "$PWD":/data --entrypoint soffice pandoc_latex \
      --headless --convert-to xlsx /data/input.csv

    # docx -> xlsx / xlsx -> docx (format conversion within Office suite)
    docker run --rm -v "$PWD":/data --entrypoint soffice pandoc_latex \
      --headless --convert-to xlsx /data/input.docx

For `md -> xlsx`, there's no direct route — convert markdown tables to CSV
first (or via pandoc to `.html`, then LibreOffice `.html -> .xlsx`), since
markdown itself has no tabular data model beyond simple pipe tables.

## Notes

- `.xlsx` round-tripping through Markdown is lossy: formulas, multiple
  sheets, and cell formatting will not survive either direction.
- Use `pandoc` directly for `.docx`/`.pptx`; use `soffice --headless` for
  anything involving `.xlsx`, `.xls`, `.ods`, or general Office format
  conversion (docx <-> odt, ppt <-> pptx, etc.).
- Image size is larger with LibreOffice included (~500MB+). If you never
  need `.xlsx`, drop `libreoffice` from the Dockerfile and keep the
  original pandoc-only setup.
