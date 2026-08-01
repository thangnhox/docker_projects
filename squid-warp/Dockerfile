FROM ubuntu/squid:latest

# Avoid prompts during installation
ENV DEBIAN_FRONTEND=noninteractive

# Install dependencies, curl, gpg, and supervisor
RUN apt-get update && apt-get install -y \
    curl \
    gnupg \
    lsb-release \
    supervisor \
    iptables \
    && rm -rf /var/lib/apt/lists/*

# Add Cloudflare GPG key and repository
# Add Cloudflare GPG key and repository (fixed)
RUN mkdir -p /usr/share/keyrings \
    && curl -fsSL https://pkg.cloudflareclient.com/pubkey.gpg \
        | gpg --dearmor -o /usr/share/keyrings/cloudflare-warp-archive-keyring.gpg \
    && echo "deb [signed-by=/usr/share/keyrings/cloudflare-warp-archive-keyring.gpg] https://pkg.cloudflareclient.com/ $(lsb_release -cs) main" \
        > /etc/apt/sources.list.d/cloudflare-client.list

# Install Cloudflare WARP
RUN apt-get update && apt-get install -y cloudflare-warp && rm -rf /var/lib/apt/lists/*

# Expose Squid proxy port
EXPOSE 3128

# Copy configuration files
COPY squid.conf /etc/squid/squid.conf
COPY supervisord.conf /etc/supervisor/conf.d/supervisord.conf
COPY entrypoint.sh /entrypoint.sh

COPY warp-init.sh /usr/local/bin/warp-init.sh
COPY start-squid.sh /usr/local/bin/start-squid.sh

RUN chmod +x /usr/local/bin/warp-init.sh \
    /usr/local/bin/start-squid.sh

RUN chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]
