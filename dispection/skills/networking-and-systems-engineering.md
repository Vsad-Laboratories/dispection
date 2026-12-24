# Networking and Systems Engineering

## Overview
Networking and systems engineering focus on the design, implementation, operation, and optimization of computer networks and the underlying infrastructure that supports applications, services, and data flow. It spans LAN/WAN, routing, switching, protocols, network security, system administration, and large‑scale distributed systems.

## Core Concepts
- **OSI & TCP/IP Models**: Layers (Physical, Data‑Link, Network, Transport, Session, Presentation, Application); protocols (Ethernet, IP, TCP, UDP, ICMP, HTTP/HTTPS, DNS, DHCP, TLS).
- **Routing & Switching**: Static vs dynamic routing (OSPF, BGP, RIP), VLANs, VXLAN, STP, link aggregation, switch port modes.
- **IP Addressing & Subnetting**: IPv4 (CIDR, private ranges 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16), IPv6 (prefixes, autoconfiguration, anycast), NAT, NAT64.
- **Network Security**: Firewalls (stateful, next‑gen), ACLs, VPN (IPsec, WireGuard, OpenVPN), DDoS mitigation, IDS/IPS, zero‑trust architecture.
- **Load Balancing**: Layer 4 (TCP/UDP) vs Layer 7 (HTTP/HTTPS); round‑robin, least‑connections, IP hash, session stickiness, health checks.
- **DNS**: Recursive vs authoritative, resolution flow, DNS records (A, AAAA, CNAME, MX, TXT, SRV, CAA), DNSSEC, split‑horizon.
- **System Monitoring & Observability**: Prometheus + Grafana, netflow, sFlow, Zabbix, Nagios, SNMP, sFlow, Telemetry, OpenTelemetry.
- **Distributed Systems**: CAP theorem, consensus (Raft, Paxos), service discovery (Consul, etcd, Zookeeper), mesh (Istio, Linkerd), APIs, gRPC, Thrift.

## Essential Tools & Technologies
- **Cisco IOS/NX‑OS**: CLI configuration, routing policies, security features.
- **Juniper Junos**: Similar paradigm; set / show operational commands.
- **Linux Networking**: iproute2 (ip, tc), netfilter/iptables, nftables, systemd‑networkd, bond, bridge, VLAN tagging.
- **Packet Capture & Analysis**: tcpdump, Wireshark, tshark, Capsure, NetworkMiner.
- **Infrastructure as Code**: Ansible (network modules), Terraform (cloud networking), Pulumi, Nestify.
- **Service Mesh**: Istio (pilot, envoy), Linkerd (control plane, data plane), Consul Connect.
- **Cloud Networking**: VPC, subnets, route tables, security groups, NACLs, peering, Direct Connect, Cloud VPN, Transit Gateway.

## Best Practices
- **Document everything**: IP schemas, VLAN maps, AS numbers, change logs.
- **Adopt least‑privilege access**: Management planes, SSH keys, VPN MFA, role‑based ACLs.
- **Implement monitoring from day‑one**: Baselines for latency, packet loss, bandwidth, error rates.
- **Use IPv6 where feasible**: Future‑proofing; dual‑stack transition plans.
- **Automate routine tasks**: Interface config push, firmware upgrades, health checks.
- **Plan for failure**: Redundant paths, graceful degradation, failover testing.

## Common Patterns & Architectures
- **Three‑Tier Architecture**: Core, distribution, access layers (traditional campus/IDC).
- **Overlay Networks**: VXLAN, NVGRE, GRE for multi‑tenant/cloud environments.
- **Software‑Defined Networking (SDN)**: OpenFlow, OpenDaylight, ONOS, controller‑based traffic engineering.
- **Zero‑Trust Network Access (ZTNA)**: Verify every request, micro‑segmentation, identity‑based policies.
- **Content Delivery Networks (CDN)**: Edge caching, geo‑DNS, origin shielding, purge APIs.

## Learning Resources
- **Cisco Learning Network**: CCNA/CCNP/CCIE tracks, study materials, labs.
- **Network+ (CompTIA)**: Core networking concepts and terminology.
- **Kubernetes Networking**: "Kubernetes The Hard Way" covers CNI, services, ingress.
- **Paul distance's Blog**: Deep dives on BGP, OSPF, SD‑N, and real‑world operations.
- **OpenTelemetry Documentation**: Instrumenting services, metrics, traces.

## Agent Workflow Guidelines
1. **Map the topology**: Document all devices, links, IP ranges, and security zones.
2. **Select addressing scheme**: Plan IPv4/IPv6 subnets, consider growth, use CIDR calculators.
3. **Configure core routing**: Set up OSPF/BGP as appropriate; validate reachability.
4. **Apply security groups/ACLs**: Restrict traffic to least‑necessary ports/sources.
5. **Deploy monitoring stack**: Prometheus exporters on routers/switches; Grafana dashboards for uptime, utilization.
6. **Test failover**: Simulate link loss, path redundancy, BGP convergence.
7. **Automate deployments**: Use Ansible playbooks or Terraform modules for consistent network provisioning.

## Do's and Don'ts
- ✅ Do use descriptive names for VLANs, interfaces, and ACLs; avoid generic labels like "vlan1".
- ✅ Do keep firewall rules minimal and documented; audit regularly.
- ❌ Don't leave default credentials on network devices; change immediately.
- ❌ Don't ignore MTU considerations; path MTM discovery avoids fragmentation issues.