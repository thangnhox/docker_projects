# Stage 1: Build Environment
FROM alpine:latest AS builder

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
    libpsl-dev \
    libidn2-dev

WORKDIR /build

# Build OpenSSL from source (native ECH + native QUIC/HTTP3 support)
RUN git clone --depth 1 https://github.com/openssl/openssl.git && \
    cd openssl && \
    ./config --prefix=/opt/openssl --libdir=lib && \
    make -j$(nproc) && \
    make install_sw

ENV PKG_CONFIG_PATH=/opt/openssl/lib/pkgconfig

# Build nghttp2 (HTTP/2 support)
RUN git clone --depth 1 https://github.com/nghttp2/nghttp2.git && \
    cd nghttp2 && \
    autoreconf -fi && \
    ./configure --prefix=/usr/local --enable-lib-only && \
    make -j$(nproc) && \
    make install

# Build ngtcp2 (QUIC transport implementation, using OpenSSL as crypto backend)
RUN git clone --depth 1 https://github.com/ngtcp2/ngtcp2.git && \
    cd ngtcp2 && \
    autoreconf -fi && \
    ./configure --prefix=/usr/local \
        --enable-lib-only \
        --with-openssl \
        PKG_CONFIG_PATH=/opt/openssl/lib/pkgconfig && \
    make -j$(nproc) && \
    make install

# Build nghttp3 (HTTP/3 framing layer; QUIC transport comes from OpenSSL itself)
RUN git clone --depth 1 --recurse-submodules --shallow-submodules \
    https://github.com/ngtcp2/nghttp3.git && \
    cd nghttp3 && \
    autoreconf -fi && \
    ./configure --prefix=/usr/local --enable-lib-only && \
    make -j$(nproc) && \
    make install

# Build libssh2 (scp/sftp support)
RUN git clone --depth 1 https://github.com/libssh2/libssh2.git && \
    cd libssh2 && \
    autoreconf -fi && \
    ./configure --prefix=/usr/local \
        --with-crypto=openssl \
        --with-libssl-prefix=/opt/openssl && \
    make -j$(nproc) && \
    make install

# Build curl from source with ECH, HTTP2, HTTP3, and SSH enabled
RUN git clone --depth 1 https://github.com/curl/curl.git && \
    cd curl && \
    autoreconf -fi && \
    LDFLAGS="-Wl,-rpath,/opt/openssl/lib -Wl,-rpath,/usr/local/lib -L/opt/openssl/lib -L/usr/local/lib" \
    CPPFLAGS="-I/opt/openssl/include -I/usr/local/include" \
    ./configure \
        --with-openssl=/opt/openssl \
        --enable-ech \
        --with-openssl-quic \
        --with-ngtcp2=/usr/local \
        --with-nghttp2=/usr/local \
        --with-nghttp3=/usr/local \
        --with-libssh2=/usr/local \
        --prefix=/usr/local && \
    make -j$(nproc) && \
    make install

# Stage 2: Runtime Environment
FROM alpine:latest

RUN apk add --no-cache ca-certificates zlib libpsl libidn2

COPY --from=builder /opt/openssl /opt/openssl
COPY --from=builder /usr/local /usr/local

ENV LD_LIBRARY_PATH=/usr/local/lib:/opt/openssl/lib

# Sanity check: ensure ECH, HTTP2, and HTTP3 all show up
RUN curl -V | grep -i ECH && curl -V | grep -i HTTP2 && curl -V | grep -i HTTP3

ENTRYPOINT ["curl"]
CMD ["--help"]
