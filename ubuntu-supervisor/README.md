# Ubuntu Supervisor

A lightweight Ubuntu 26.04 container image running **OpenSSH Server** under **Supervisor**.

Supervisor acts as PID 1, manages the SSH daemon, handles its lifecycle, and provides a control interface for managing supervised processes.

## Features

- Ubuntu 26.04 base image.

- OpenSSH Server managed by Supervisor.

- Automatic SSH host key generation on startup.

- Automatic SSH daemon restart if it exits unexpectedly.

- Graceful shutdown through SIGTERM.

- Persistent Supervisor and SSH logs while the container filesystem is retained.

- Includes useful networking and system utilities.

## Installed packages

| Package                       | Purpose                          |
| ----------------------------- | -------------------------------- |
| `supervisor`                  | Process supervision              |
| `openssh-server`              | SSH server                       |
| `systemd-standalone-sysusers` | System user management utilities |
| `procps`                      | Process utilities                |
| `iproute2`                    | Network configuration utilities  |
| `iputils-ping`                | Ping utility                     |
| `ca-certificates`             | CA certificates                  |
| `curl`                        | HTTP client                      |
| `nano`                        | Text editor                      |
| `vim-tiny`                    | Lightweight Vim editor           |

## Build

Build the image using Docker:

```
docker build -t ubuntu-supervisor .
```

## Run

Start the container and publish SSH port 22:

```
docker run -d \
    --name ubuntu-supervisor \
    -p 2222:22 \
    ubuntu-supervisor
```

Config user password (by default, image already has uid:gid 1000:1000 name `ubuntu`)

```
docker exec ubuntu-supervisor passwd ubuntu
```

Connect using SSH:

```
ssh -p 2222 ubuntu@localhost
```

The base Ubuntu image provides the `ubuntu` user (UID/GID 1000). However, SSH authentication still needs to be configured.

For public-key authentication, place your public key in:

```
/home/ubuntu/.ssh/authorized_keys
```

Ensure the `.ssh` directory and `authorized_keys` file have appropriate ownership and permissions.

## Supervisor configuration

Supervisor runs in the foreground as PID 1:

```
[supervisord]
nodaemon=true
```

The SSH daemon is managed through `/etc/supervisor/conf.d/sshd.conf`.

Its configuration includes:

- Automatic startup.

- Automatic restart after unexpected termination.

- SIGTERM-based shutdown.

- Process-group termination.

- SSH daemon output redirected to `/var/log/sshd.log`.

SSH host keys are generated automatically at startup using:

```
ssh-keygen -A
```

### Managing SSH through supervisorctl

The default configuration uses a Unix domain socket:

```
[unix_http_server]
file=/run/supervisor.sock
chmod=0700

[supervisorctl]
serverurl=unix:///run/supervisor.sock
```

Check the status of supervised processes:

```
supervisorctl status
```

Restart SSH:

```
supervisorctl restart sshd
```

Other useful commands:

```
supervisorctl stop sshd
supervisorctl start sshd
supervisorctl reread
supervisorctl update
```

## PRoot configuration

When running under Termux `proot-distro`, the Unix socket control interface may encounter compatibility issues.

For this environment, an alternative configuration is provided in `supervisord.conf.proot`.

It replaces the Unix socket with a local HTTP listener:

```
[inet_http_server]
port=127.0.0.1:9001
[supervisorctl]
serverurl=http://127.0.0.1:9001
```

To build an image using this configuration, replace the default configuration before building:

```
cp supervisord.conf.proot supervisord.conf
proot-distro build -t ubuntu-supervisor:proot .
```

Restore the default configuration when building the regular image:

```
cp supervisord.conf.proot /tmp/supervisord.conf.proot
git checkout -- supervisord.conf
docker build -t ubuntu-supervisor .
```

Alternatively, keep separate build directories or Dockerfiles to avoid modifying the default configuration.

### PRoot security considerations

PRoot emulates filesystem ownership and permissions rather than providing genuine kernel-enforced user isolation.

Consequently:

- File ownership and permission checks cannot be relied upon to isolate emulated users.

- Unix socket permissions such as `0700` do not provide reliable user separation.

- HTTP Basic Authentication credentials stored in readable configuration files do not provide meaningful isolation.

- A localhost HTTP listener may be accessible to other processes in the same network namespace.

Treat processes running inside the same PRoot environment as mutually trusted.

The HTTP configuration is intended as a compatibility workaround, not as a security enhancement. Do not expose port 9001 to untrusted networks.

## Logs

Supervisor logs:

```
/var/log/supervisor/supervisord.log
```

SSH daemon logs:

```
/var/log/sshd.log
```

Both are configured with log rotation.

## Shutdown behavior

The image uses:

```
STOPSIGNAL SIGTERM
```

When the container receives SIGTERM, Supervisor terminates its managed processes and exits.

## Ports

| Port | Protocol | Description                                                         |
| ---- | -------- | ------------------------------------------------------------------- |
| 22   | TCP      | OpenSSH Server                                                      |
| 9001 | TCP      | Optional local Supervisor HTTP interface (PRoot configuration only) |

Port 9001 is not exposed in the default image configuration.

## Configuration files

| File                     | Description                                  |
| ------------------------ | -------------------------------------------- |
| `Dockerfile`             | Image build instructions                     |
| `sshd.conf`              | Supervisor program configuration for OpenSSH |
| `supervisord.conf`       | Default Unix socket configuration            |
| `supervisord.conf.proot` | Alternative HTTP configuration for PRoot     |

## Notes

- SSH host keys are generated at container startup. Persist `/etc/ssh` if you need host keys to survive container recreation.

- The default image uses a Unix socket for Supervisor control.

- The PRoot variant uses HTTP on loopback to work around the observed Unix socket compatibility issue.

- Neither configuration provides isolation between mutually untrusted processes inside PRoot.
