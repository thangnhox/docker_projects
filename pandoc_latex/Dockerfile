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

WORKDIR /data
ENTRYPOINT ["pandoc"]
