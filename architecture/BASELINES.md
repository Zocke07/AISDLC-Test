# Comparative Baseline Frameworks

## Overview

Three configurations are deployed on the same Kubernetes cluster with identical MLOps workloads. The only variable is the security architecture.

---

## Baseline 1: Traditional MLOps Pipeline (No Zero-Trust)

### Description
Standard Kubernetes MLOps deployment with no security hardening. Represents the "tutorial-level" setup that most ML teams deploy.

### Characteristics
- Single default namespace (or flat namespace model) for all components
- No NetworkPolicies (implicit allow-all)
- No image signing or verification
- No admission controllers
- Default service account with automounted token
- No SPIFFE/SPIRE
- No mTLS between services
- No Falco or runtime monitoring
- No model artifact signing
- Secrets in environment variables or plain ConfigMaps

### Real-World Equivalent
Comparable to: default Kubeflow Pipelines deployment, MLflow on vanilla Kubernetes, any quickstart MLOps tutorial.

### Justification
This represents the most common real-world MLOps deployment pattern. Provides a clean baseline to measure both the security improvement and the performance overhead introduced by Zero-Trust mechanisms.

---

## Baseline 2: DevSecOps-Style Pipeline

### Description
Same pipeline with conventional security hardening. Security-aware but NOT Zero-Trust.

### Characteristics
- Namespace separation exists
- Basic RBAC (coarse-grained: one ClusterRole per team)
- Trivy image scanning (scan-and-warn, not block)
- Secrets in Kubernetes Secrets (base64, not encrypted at rest, not rotated)
- No service mesh / no mTLS
- No admission controllers beyond PodSecurity (baseline, not restricted)
- No runtime monitoring (Falco, Hubble)
- No SPIFFE identities
- NetworkPolicies exist but coarse (allow within namespace, deny cross-namespace)
- No model artifact signing or verification

### Real-World Equivalent
Comparable to: AWS EKS security best practices (baseline tier), Azure AKS default security configuration, OWASP DevSecOps Maturity Model level 2.

### Justification
Represents the "security-aware but not Zero-Trust" approach. Critical for demonstrating that Zero-Trust provides measurably more protection than conventional DevSecOps — this distinction is the core thesis contribution.

---

## Proposed: ZTEA (Zero-Trust Enforcement Architecture)

### Description
Full Zero-Trust enforcement across the ML lifecycle.

### Characteristics
See `architecture/ARCHITECTURE.md` for complete specification.

---

## Comparison Matrix

| Feature | Traditional (B1) | DevSecOps (B2) | ZTEA (Proposed) |
|---|---|---|---|
| Namespace isolation | No | Yes (coarse) | Yes (fine-grained, per-stage) |
| RBAC | Default SA | Coarse ClusterRoles | Fine-grained per-SA per-namespace |
| NetworkPolicy | None | Basic (namespace-level) | Default-deny + explicit allow-list |
| Image signing | None | None | Cosign + admission enforcement |
| Model signing | None | None | Cosign + custom verification |
| Service mesh / mTLS | None | None | Cilium + SPIRE |
| Admission control | None | PodSecurity (baseline) | Gatekeeper + Cosign + PodSecurity (restricted) |
| Runtime monitoring | None | None | Falco + Hubble |
| Secret management | Env vars | K8s Secrets (base64) | Sealed Secrets/Vault + projected tokens |
| Identity model | Shared SA | Per-team SA | Per-pod SPIFFE SVID |
| Audit logging | K8s default | K8s default | RequestResponse-level + Falco |
