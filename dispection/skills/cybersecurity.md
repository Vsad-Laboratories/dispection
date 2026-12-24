# Cybersecurity

## Overview
Cybersecurity protects systems, networks, and data from digital attacks, unauthorized access, damage, or theft. It spans preventive detection, response, and recovery across software, hardware, and human factors. Agents must follow secure coding, threat modeling, and compliance best practices.

## Core Concepts
- **Threat Modeling**: Identify assets, threat actors, attack vectors; STRIDE (Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege).
- **Authentication & Authorization**: Passwords, MFA, OAuth 2.0, OpenID Connect, RBAC, ABAC, least-privilege principle.
- **Encryption**: Symmetric (AES-256, ChaCha20), asymmetric (RSA-4096, ECC P-256/ECDSA), hashing (SHA-256, BLAKE3), key management (KMS, HashiCorp Vault).
- **Network Security**: Firewalls, IDS/IPS, VPN, TLS 1.3, mutual TLS, network segmentation, zero trust.
- **Common Vulnerabilities**: OWASP Top 10 (Injection, XSS, CSRF, broken authentication, sensitive data exposure, XML External Entities, broken access control, security misconfiguration, XSS, insecure deserialization), SSTI, command injection.
- **Incident Response**: Preparation, detection, containment, eradication, recovery, lessons learned; NIST SP 800-61.
- **Compliance**: GDPR, HIPAA, PCI-DSS, SOC 2, ISO 27001; data residency, breach notification.

## Essential Tools & Technologies
- **Static Analysis**: SonarQube, Bandit, Semgrep, Snyk, OWASP Dependency-Check.
- **Dynamic Analysis**: OWASP ZAP, Burp Suite, Snyk test, RIPS.
- **Container Security**: Trivy, Anchore, Docker Bench, Clair, Grype.
- **Secret Management**: HashiCorp Vault, AWS Secrets Manager, Azure Key Vault, 1Password CLI.
- **Vulnerability Scanning**: Nessus, OpenVAS, Qualys, Qualys DSPM.
- **SIEM**: Splunk, Elastic SIEM, Wazuh, Sentinel, QRadar.
- **Endpoint Protection**: CrowdStrike, SentinelOne, Carbon Black, OS built-in AV.
- **Penetration Testing**: Metasploit, Nmap, Nikto, SQLmap, Bloodhound.

## Best Practices
- Adopt "security by design": integrate threat modeling early in the SDLC.
- Keep dependencies updated; use SBOM (Software Bill of Materials) and automate updates.
- Enforce least-privilege access for users, services, and containers.
- Rotate and revoke secrets regularly; never hardcode credentials in code or configs.
- Use HTTPS everywhere; enforce HSTS, perfect forward secrecy, secure cookie flags (SameSite, Secure).
- Log security-relevant events with sufficient detail (but avoid logging secrets).
- Perform regular security training and phishing simulations for teams.

## Common Patterns & Architectures
- **Zero Trust Architecture**: Verify every request as if it originates from an open network; micro-segmentation, continuous authentication.
- **Defense in Depth**: Multiple layers of security (network, host, application, data).
- **Secure SDLC (SSDLC)**: Security requirements → design review → code review → testing → deployment → monitoring.
- **DevSecOps**: Shift-left security; automated scanning in CI/CD pipelines; policy-as-code (OPA, Sentinel).
- **Zero-Knowledge Proofs & Privacy-Preserving Computation**: MPC, federated learning, differential privacy.

## Learning Resources
- **OWASP Top 10**: Latest list and cheat sheets.
- **SANS Institute**: Training courses (SEC401, SEC504).
- **TryHackMe**: Interactive cybersecurity learning paths.
- **PentesterLab**: Vulnerable web apps for practice.
- **NIST Cybersecurity Framework**: Core functions and implementation examples.

## Agent Workflow Guidelines
1. **Threat model the feature/service**: Identify assets, data flows, potential attackers, and impact of compromise.
2. **Write secure code**: Input validation, output encoding, parameterized queries, avoid eval/exec.
3. **Run automated security scans** as part of CI/CD: dependency checks, static analysis, container scanning.
4. **Manage secrets securely**: Use vault/KMS; never commit keys, tokens, or passwords to repos.
5. **Hardening**: Apply security headers (CSP, HSTS, X-Content-Type-Options, Referrer-Policy), enable HTTPS.
6. **Prepare incident response steps**: Define communication channels, containment playbooks, and post‑mortem process.
7. **Compliance checks**: Map controls to required standards; generate audit artifacts.

## Do's and Don'ts
- ✅ Do treat every user input as untrusted; validate and sanitize at the boundary.
- ✅ Do use established security libraries and frameworks rather than building crypto from scratch.
- ❌ Don't store passwords or secrets in plain text or environment files checked into git.
- ❌ Don't rely on security through obscurity; assume the attacker knows your architecture.