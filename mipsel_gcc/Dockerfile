FROM debian:bookworm-slim

ENV DEBIAN_FRONTEND=noninteractive

# Install MIPS Little-Endian cross compiler
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc-mipsel-linux-gnu \
    libc6-dev-mipsel-cross \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /work

# Direct entrypoint with essential static & MIPS32r2 flags baked in
ENTRYPOINT ["mipsel-linux-gnu-gcc", "-O2", "-static", "-march=mips32r2"]
