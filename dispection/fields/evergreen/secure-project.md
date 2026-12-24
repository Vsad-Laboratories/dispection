# Secure Project — Project Security Hardening

When users request security hardening, follow this structured approach:

## Step 1: Asset Inventory and Threat Modeling

- Identify all external-facing services, APIs, and data stores
- Map data flows: where data enters, is stored, and leaves the system
- Note compliance requirements (GDPR, HIPAA, PCI‑DSS) that apply
- Document the attack surface: public endpoints, internal services, third‑party integrations

## Step 2: Apply Defense‑in‑Depth Controls

- **Authentication**: Use bcrypt/argon2; enforce MFA where possible; never store plaintext passwords
- **Authorization**: Least‑privilege access controls; RBAC or ABAC; explicit deny rules
- **Input validation**: Server‑side validation on all user‑provided data; use schema validation (Zod, Pydantic, marshmallow)
- **Output encoding**: Encode before HTML/JS/SQL output; prevent XSS, SQL injection
- **Security headers**: Content‑Security‑Policy, X‑Content‑Type‑Options, X‑Frame‑Options, HSTS, Referrer‑Policy
- **Transport security**: TLS 1.3 everywhere; enable HSTS with `includeSubDomains`; enforce HTTPS
- **Dependency security**: Regular `npm audit` / `safety check` / `pip audit`; keep lockfiles up to date; fix high/critical vulnerabilities promptly
- **Secret management**: Use environment variables, secret vault (HashiCorp Vault, AWS Secrets Manager); never commit keys, passwords, or tokens to version control

## Step 3: Hardening Checklist

- [ ] All secrets stored in vault / env vars, never in code
- [ ] TLS enabled with HSTS and perfect forward secrecy
- [ ] Input validation on all public endpoints
- [ ] Security headers present and correctly configured
- [ ] CSP policy in place (restrictive but functional)
- [ ] Rate limiting on auth and public APIs
- [ ] WAF or WAF‑like rules deployed
- [ ] Logging of security‑relevant events (no secrets in logs)
- [ ] Incident response plan documented and tested

## Step 4: Verify and Report

- Run security‑focused scans (dependabot, Snyk, OWASP ZAP) after changes
- Confirm no new high/critical vulnerabilities introduced
- Report exactly what changed: files modified, controls added/removed, before/after scan results
- Schedule follow‑up: quarterly review of security posture

## Guiding Principle

> Security is a process, not a product. Harden proportionally to the project's risk profile and compliance requirements.

**Never assume "it won't happen here"** — adopt the mindset that a breach is possible and prepare accordingly.