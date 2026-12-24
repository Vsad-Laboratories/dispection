# Cloud and DevOps Engineering

## Overview
Cloud and DevOps engineering combines cloud platform services (AWS, Azure, GCP) with DevOps practices (CI/CD, automation, observability) to deliver scalable, reliable, and secure software systems. Agents work with infrastructure as code, container orchestration, monitoring, and collaborative delivery pipelines.

## Core Concepts
- **Cloud Services**: Compute (VMs, containers, serverless), storage (object, block, file), databases (managed SQL, NoSQL, data lakes), networking (VPC, subnets, load balancers, DNS), security (IAM, KMS, WAF).
- **Infrastructure as Code (IaC)**: Declarative (Terraform, Pulumi, CloudFormation, ARM) and imperative (Python/Boto3, bash scripts); state management, drift detection.
- **CI/CD Pipelines**: Source code management (Git), build (Jenkins, GitHub Actions, GitLab CI, CircleCI), test (unit, integration, contract), deploy (blue‑green, canary, rolling), approvals, artifacts.
- **Containerization**: Docker (images, containers, Dockerfile, docker-compose), OCI compliance, layer caching, image signing.
- **Orchestration**: Kubernetes (pods, deployments, services, ingress, ConfigMaps, Secrets, HPA, CRDs), Helm charts, Kustomize, OpenShift.
- **Observability**: Metrics (Prometheus, Grafana), logs (ELK/EFK, Loki, Fluent Bit), traces (OpenTelemetry, Jaeger, Zipkin), alerting (Alertmanager, PagerDuty).
- **Infrastructure Patterns**: Blue‑green deployments, canary releases, rolling updates, GitOps (Argo CD, Flux), sidecar pattern, sidecar injector.

## Essential Tools & Technologies
- **Cloud Providers**: AWS (EC2, ECS, EKS, Lambda, RDS, S3, IAM, CloudFormation), Azure (VMs, AKS, Functions, Cosmos DB, Azure DevOps), GCP (Compute Engine, GKE, Cloud Functions, Cloud Storage, Terraform).
- **Container Runtime**: containerd, CRI, nerdctl, Docker Engine.
- **CI/CD Tools**: GitHub Actions, GitLab CI, Jenkins, Argo CD, Flux, Spinnaker, Tekton.
- **Orchestration**: kubectl, k9s, Helm, kustomize, Rancher, OpenShift.
- **Monitoring & Logging**: Prometheus + Grafana, Loki, Tempo, Thanos, Cortex, Elastic Stack, OpenTelemetry Collector.
- **Secret Management**: HashiCorp Vault, AWS Secrets Manager, Azure Key Vault, Doppler, Doppler.
- **Infrastructure Tools**: Terraform, OpenTofu, Pulumi, Crossplane, Terragrunt, cdk8s.

## Best Practices
- Version‑control all IaC; treat configs as code (review, CI checks).
- Use immutable infrastructure: replace rather than modify running resources.
- Adopt least‑privilege IAM policies; regularly audit permissions.
- Keep container images minimal (distroless, alpine); scan for vulnerabilities.
- Implement health checks (liveness, readiness, startup) and graceful shutdown handling.
- Centralize logging and metrics; correlate traces across services.
- Automate cost monitoring and alerts for unexpected spend.

## Common Patterns & Architectures
- **Twelve‑Factor App**: Codebase, dependencies, config, back services, build/output/run, concurrency, disposability, dev/prod parity, logs, admin processes.
- **GitOps**: Desired state in Git; automated reconciliation via controllers (Argo CD, Flux).
- **Service Mesh**: Istio, Linkerd, Consul Connect for traffic management, mTLS, observability.
- **Serverless / FaaS**: Event‑driven functions; cold start mitigation, vendor‑lock‑in considerations.
- **Multi‑cloud / Hybrid‑cloud**: Terraform workspaces, Terragrunt modules, cloud‑agnostic APIs.

## Learning Resources
- **AWS Certified Solutions Architect** – official learning path.
- **Kubernetes The Hard Way** – hands‑on CNCF guide.
- **The DevOps Handbook** – culture, automation, measurement, sharing.
- **HashiCorp Learn** – Terraform, Vault, Consul tutorials.
- **CNCF Landscape** – up‑to‑date landscape of cloud‑native tools.

## Agent Workflow Guidelines
1. **Define requirements**: scalability, budget, compliance, latency, team expertise.
2. **Choose cloud provider and services** matching needs; consider multi‑cloud constraints.
3. **Provision infrastructure with IaC**: Terraform plan/apply with workspace per environment.
4. **Containerize application**: Write minimal Dockerfile; multi‑stage builds; .dockerignore.
5. **Set up CI/CD pipeline**: GitHub Actions or GitLab CI that builds, tests, pushes image, and deploys.
6. **Deploy to Kubernetes**: Apply manifests or Helm chart; use Argo CD for GitOps.
7. **Configure observability**: Deploy Prometheus, Loki, OpenTelemetry Collector; define dashboards and alerts.
8. **Iterate**: Monitor cost, performance, and security; adjust IaC and pipeline as needed.

## Do's and Don'ts
- ✅ Do use environment variables / secret stores for sensitive config; never bake secrets into images.
- ✅ Do keep pipelines idempotent; re‑running should produce same state.
- ❌ Don't commit IaC state files to version control; use remote backends (S3, Azure Blob, GCS).
- ❌ Don't ignore drift detection; regularly run `terraform plan` to detect configuration drift.