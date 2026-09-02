# ---- Stage 1: compile json<->xlsx converter into a standalone binary ----
FROM python:3.12-alpine AS builder

RUN apk add --no-cache gcc musl-dev

RUN pip install --no-cache-dir pandas openpyxl pyinstaller

WORKDIR /build
COPY convert.py .

RUN pyinstaller --onefile --name json-excel convert.py

# ---- Stage 2: runtime image ----
FROM alpine:latest

RUN apk add --no-cache \
    pandoc \
    weasyprint \
    texlive-xetex \
    texmf-dist-latexextra \
    texmf-dist-fontsextra \
    ttf-liberation \
    fontconfig \
    libreoffice

RUN fc-cache -fv

COPY --from=builder /build/dist/json-excel /usr/local/bin/json-excel

WORKDIR /data
ENTRYPOINT ["pandoc"]
