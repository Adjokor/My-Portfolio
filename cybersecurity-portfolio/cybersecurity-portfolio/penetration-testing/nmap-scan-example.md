# Nmap Scan Example

## Objective
Conducted a TCP SYN scan on a test server to identify open ports and running services.

## Command
```bash
nmap -sS -sV -T4 target-ip
```

## Results
- **Port 22 (SSH)** – Open, running OpenSSH 7.4
- **Port 80 (HTTP)** – Open, running Apache 2.4.6
- **Port 443 (HTTPS)** – Open, running nginx 1.14.0

## Notes
This scan was conducted on an authorized test environment.
