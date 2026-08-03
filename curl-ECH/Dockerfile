# Stage 1: Build Environment
FROM alpine:latest AS builder

# Install essential build tools and dependencies
RUN apk add --no-cache \
    build-base \
    git \
    autoconf \
    automake \
    libtool \
    pkgconfig \
    perl \
    linux-headers \
    zlib-dev \
    libpsl-dev

WORKDIR /build

# Build OpenSSL from source 
# Modern OpenSSL natively supports ECH. We build it into a custom directory.
RUN git clone --depth 1 https://github.com/openssl/openssl.git && \
    cd openssl && \
    ./config --prefix=/opt/openssl --libdir=lib && \
    make -j$(nproc) && \
    make install_sw

# Build curl from source with ECH enabled
# The rpath LDFLAGS ensure curl knows where to find the custom OpenSSL libs at runtime.
RUN git clone --depth 1 https://github.com/curl/curl.git && \
    cd curl && \
    autoreconf -fi && \
    LDFLAGS="-Wl,-rpath,/opt/openssl/lib" ./configure \
        --with-openssl=/opt/openssl \
        --enable-ech \
        --prefix=/usr/local && \
    make -j$(nproc) && \
    make install

# Stage 2: Runtime Environment
FROM alpine:latest

# Install runtime dependencies required for HTTPS (certs) and compressed responses
RUN apk add --no-cache ca-certificates zlib libpsl libidn2

# Copy OpenSSL libraries and compiled curl binaries from the builder stage
COPY --from=builder /opt/openssl /opt/openssl
COPY --from=builder /usr/local /usr/local

# Sanity check: Ensure the build succeeded and 'ECH' appears in the features list
RUN curl -V | grep -i ECH

ENTRYPOINT ["curl"]
CMD ["--help"]

