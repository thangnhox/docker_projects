# ==========================================
# Stage 1: Build Environment and Toolchain Compilation
# ==========================================
FROM ubuntu:24.04 AS builder

ENV DEBIAN_FRONTEND=noninteractive

# Install dependencies required for building the toolchain
RUN apt-get update && apt-get install -y \
    build-essential clang flex bison g++ gawk \
    gettext git libncurses5-dev libssl-dev \
    python3-setuptools rsync swig unzip zlib1g-dev file wget \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m -s /bin/bash builder \
    && chown -R builder:builder /home/builder

USER builder
WORKDIR /home/builder

# Clone the repository and checkout 25.12.2
RUN git clone https://git.openwrt.org/openwrt/openwrt.git \
    && cd openwrt \
    && git checkout v25.12.2

WORKDIR /home/builder/openwrt

RUN ./scripts/feeds update -a && ./scripts/feeds install -a

COPY --chown=builder:builder Config .config

RUN make defconfig
RUN make download -j$(nproc)
RUN make toolchain/install -j$(nproc) || make toolchain/install -j1 V=s

# Create a symlink to the dynamic toolchain folder so we can easily add it to PATH later
RUN cd staging_dir && ln -s toolchain-* toolchain-current

# ==========================================
# Stage 2: Standalone Toolchain Image
# ==========================================
FROM ubuntu:24.04 AS toolchain

ENV DEBIAN_FRONTEND=noninteractive

# Install common development tools you might need when cross-compiling your own software
RUN apt-get update && apt-get install -y \
    build-essential make git cmake pkg-config file wget curl \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Create a standard user for development
RUN useradd -m -s /bin/bash dev && \
    mkdir -p /opt/openwrt && \
    chown -R dev:dev /opt/openwrt

USER dev
WORKDIR /home/dev

# Copy the compiled staging_dir (which contains both host tools and the cross-compiler)
COPY --from=builder --chown=dev:dev /home/builder/openwrt/staging_dir /opt/openwrt/staging_dir

# Set the essential OpenWrt environment variables globally for the image
ENV STAGING_DIR="/opt/openwrt/staging_dir"
ENV PATH="/opt/openwrt/staging_dir/host/bin:/opt/openwrt/staging_dir/toolchain-current/bin:${PATH}"

# Default to opening a bash shell
CMD ["/bin/bash"]
