FROM ubuntu:24.04

# Install required dependencies
RUN apt-get update && apt-get install -y \
    curl \
    bash \
    && rm -rf /lib/apt/lists/*

# Install Google Antigravity CLI natively
RUN curl -fsSL https://antigravity.google/cli/install.sh | bash

# Add agy binary to the path
ENV PATH="/root/.local/bin:${PATH}"

WORKDIR /workspace
ENTRYPOINT ["agy"]
