# Browsh Dockerfile with multi-arch support (amd64 + arm64)
#
# Build:
#   docker buildx build --platform linux/amd64,linux/arm64 -t browsh:local --load .
#   (or just: docker build -t browsh:local .  on a native arm64/amd64 host)
#
# Run:
#   docker run --rm -it browsh:local

FROM debian:bookworm-slim

ARG BROWSH_VERSION=1.8.0
# TARGETARCH is set automatically by docker buildx: "amd64" or "arm64"
ARG TARGETARCH

ENV DEBIAN_FRONTEND=noninteractive

# Firefox-ESR provides the headless browser Browsh drives.
# ca-certificates + curl are needed to fetch the browsh binary.
RUN apt-get update && apt-get install -y --no-install-recommends \
        firefox-esr \
        curl \
        ca-certificates \
        dbus-x11 \
    && rm -rf /var/lib/apt/lists/*

# Map Docker's TARGETARCH to Browsh's release naming (amd64/arm64 match already)
RUN set -eux; \
    case "${TARGETARCH}" in \
        amd64) BROWSH_ARCH="linux_amd64" ;; \
        arm64) BROWSH_ARCH="linux_arm64" ;; \
        *) echo "Unsupported architecture: ${TARGETARCH}" && exit 1 ;; \
    esac; \
    curl -fsSL -o /tmp/browsh.deb \
        "https://github.com/browsh-org/browsh/releases/download/v${BROWSH_VERSION}/browsh_${BROWSH_VERSION}_${BROWSH_ARCH}.deb"; \
    apt-get update && apt-get install -y --no-install-recommends /tmp/browsh.deb; \
    rm -rf /tmp/browsh.deb /var/lib/apt/lists/*

# Run as non-root
RUN useradd -m browshuser
USER browshuser
WORKDIR /home/browshuser

ENTRYPOINT ["browsh"]
