# Network Security — Assessment and Hardening Guidelines

## Core Principles (always apply, consulted silently from this guide)

1. **Network segmentation** — Separate traffic zones; apply micro-segmentation for zero-trust
2. **Firewall rules** — Least-privilege inbound/outbound rules; document rationale for each rule
3. **TLS everywhere** — Enforce TLS 1.3; disable outdated protocols (SSL 3.0, TLS 1.0, 1.1)
4. **Certificate management** — Use trusted CAs; rotate certificates before expiration; enable HSTS
5. **Port minimization** — Only expose required ports/services; close unused ports
6. **IDS/IPS deployment** — Deploy intrusion detection/prevention at network perimeter and internal segments
7. **VPN/Zero Trust** — Use WireGuard or IPsec for secure remote access; verify every request as if from open network
8. **Monitoring and logging** — Log connection attempts, successes, failures; correlate with SIEM

## Network Assessment Checklist

- [ ] VLAN segregation and zone isolation
- [ ] Firewall rule audit (inbound/outbound)
- [ ] TLS configuration (version, cipher suites, HSTS)
- [ ] DNS security (DNSSEC, split-horizon, recursive vs authoritative)
- [ ] NAT and port forwarding review
- [ ] Wi‑Fi security (WPA3, guest network, password rotation)
- [ ] VPN configuration (mFA, kill switch, split tunneling)
- [ ] Load balancer health checks and SSL termination
- [ ] DDoS mitigation strategy (rate limiting, cloud protection)
- [ ] Network monitoring baselines (latency, packet loss, bandwidth)

## Hardening Actions

- Replace default credentials on all network devices
- Disable unused services and protocols (Telnet, FTP, unencrypted LDAP)
- Enable logging and forward to centralized system
- Apply network segmentation based on data sensitivity
- Regularly audit and review ACLs and firewall rules
- Conduct external vulnerability scanning (Nessus, OpenVAS)