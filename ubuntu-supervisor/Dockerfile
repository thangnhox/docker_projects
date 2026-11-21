
FROM ubuntu:26.04

ENV DEBIAN_FRONTEND=noninteractive
ENV TZ=Asia/Ho_Chi_Minh

RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        supervisor \
        openssh-server \
        systemd-standalone-sysusers \
        procps \
        iproute2 \
        iputils-ping \
        ca-certificates \
        curl \
        nano \
        vim-tiny && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

RUN mkdir -p \
        /run/sshd \
        /var/log/supervisor \
        /etc/supervisor/conf.d

COPY supervisord.conf /etc/supervisor/supervisord.conf
COPY sshd.conf /etc/supervisor/conf.d/sshd.conf

EXPOSE 22

STOPSIGNAL SIGTERM

CMD ["/usr/bin/supervisord", "-n", "-c", "/etc/supervisor/supervisord.conf"]
