# Zero-Trust Enforcement Architecture (ZTEA) — Architecture Design

## 1. System Overview

The ZTEA applies Zero-Trust principles to a Kubernetes-native MLOps pipeline targeting edge AI deployment. Zero-Trust in this context means:

- **Never trust, always verify**: Every entity (pod, pipeline, service) must present a verifiable identity before any action.
- **Least privilege**: Every identity receives the minimum permissions required for its specific function.
- **Explicit trust boundaries**: Namespaces define trust zones; every cross-boundary interaction is policy-gated.
- **Continuous verification**: Identity and policy checks occur at every stage, not just at the perimeter.

---

## 2. Trust Boundaries

```
┌─────────────────────────────────────────────────────────────────────┐
│ TB-0: External (Untrusted)                                         │
│  ┌──────────────┐                                                  │
│  │ Developer     │                                                  │
│  │ Workstation   │─── TB-1 ───┐                                    │
│  └──────────────┘             │                                    │
│                    ┌──────────▼──────────┐                         │
│                    │ TB-1: CI/CD System  │                         │
│                    │ (Tekton Pipeline)   │                         │
│                    └────────┬────────────┘                         │
│                             │ TB-2                                  │
│              ┌──────────────┼──────────────┐                       │
│              ▼              ▼              ▼                        │
│  ┌────────────────┐ ┌────────────┐ ┌────────────────┐             │
│  │ TB-2a:         │ │ TB-2b:     │ │ TB-2c:         │             │
│  │ Container      │ │ Model      │ │ Training       │             │
│  │ Registry       │ │ Registry   │ │ Cluster        │             │
│  │ (Harbor)       │ │ (MLflow)   │ │ (ns: training) │             │
│  └───────┬────────┘ └─────┬──────┘ └───────┬────────┘             │
│          │ TB-3           │ TB-3           │ TB-3                   │
│          └────────────────┼────────────────┘                       │
│                           ▼                                        │
│              ┌────────────────────────┐                            │
│              │ TB-3: Staging          │                            │
│              │ (ns: staging)          │                            │
│              └───────────┬────────────┘                            │
│                          │ TB-4                                     │
│              ┌───────────▼────────────┐                            │
│              │ TB-4: Edge Deployment  │                            │
│              │ (ns: edge-node-{1..N}) │                            │
│              │ Inference Services     │                            │
│              └────────────────────────┘                            │
└─────────────────────────────────────────────────────────────────────┘
```

### Trust Boundary Definition Table

| Boundary ID | From | To | Enforcement Mechanism | Verification |
|---|---|---|---|---|
| TB-1 | Developer workstation | CI/CD system | SSH key + GPG commit signing + OIDC authentication | Commit signature verification at pipeline entry |
| TB-2 | CI/CD pipeline | Registry / Training cluster | Short-lived OIDC tokens (Workload Identity) | Token audience + scope validation per pipeline stage |
| TB-3 | Registry / Training | Staging namespace | Image signature verification (Cosign) + model hash validation | Admission controller blocks unsigned artifacts |
| TB-4 | Staging | Edge namespaces | mTLS + NetworkPolicy + per-node SPIFFE identity | Runtime attestation before edge deployment |

**Core invariant**: Every boundary crossing requires (1) identity presentation, (2) policy evaluation, (3) audit log entry. No implicit trust propagation.

---

## 3. Identity Model

| Entity | Identity Type | Identity Provider | Credential Format | Lifetime |
|---|---|---|---|---|
| Human developer | OIDC subject | External IdP (Keycloak/Dex) | JWT with `sub` claim | Session-scoped (8h max) |
| CI pipeline | K8s ServiceAccount + OIDC | K8s TokenRequest API | Projected SA token | Pipeline-run scoped (bound, 15min) |
| Training pod | K8s ServiceAccount | K8s API server | Bound SA token | Pod lifetime |
| Inference service | SPIFFE SVID | SPIRE Server | X.509 SVID (mTLS) | Auto-rotated (1h TTL) |
| Edge node (simulated) | SPIFFE SVID + node attestation | SPIRE Server (k8s_psat) | X.509 SVID | Auto-rotated (1h TTL) |
| Model artifact | Content-addressable hash + Cosign sig | Sigstore / private key | OCI signature manifest | Immutable (digest-bound) |
| Container image | Image digest + Cosign signature | Harbor + Sigstore | OCI signature | Immutable (digest-bound) |

### SPIFFE ID Schema

```
spiffe://ztea-thesis.local/ns/<namespace>/sa/<service-account>
```

Examples:
- `spiffe://ztea-thesis.local/ns/training/sa/training-job`
- `spiffe://ztea-thesis.local/ns/edge-node-1/sa/inference-server`
- `spiffe://ztea-thesis.local/ns/cicd/sa/tekton-pipeline`

---

## 4. Policy Enforcement

### 4.1 RBAC Strategy

| Namespace | ServiceAccount | Allowed Verbs | Target Resources | Deny |
|---|---|---|---|---|
| `cicd` | `tekton-pipeline` | create, get | Jobs in `training`; push to Harbor | No access to `edge-*` namespaces |
| `training` | `training-job` | get (datasets), create (model artifacts) | PVCs, ConfigMaps in `training` only | No network egress except model registry |
| `staging` | `staging-deployer` | create, update Deployments | `staging` namespace only | No access to `training` secrets |
| `edge-node-N` | `inference-server` | get (model), serve (inference) | Read-only model PVC | No cluster-wide access, no internet egress |

### 4.2 Admission Controllers

| Controller | Purpose | Implementation |
|---|---|---|
| OPA Gatekeeper | Policy-as-Code enforcement | Rego policies: image whitelist, required labels, resource limits, no privileged containers |
| Cosign Webhook | Image signature verification | Block unsigned images from Harbor |
| PodSecurity Admission | Baseline pod security | `restricted` profile on all namespaces |

### 4.3 OPA/Gatekeeper Policy Set

| Policy ID | Constraint | Enforced At |
|---|---|---|
| ZT-IMG-001 | All images must originate from `harbor.ztea-thesis.local` | CREATE Pod |
| ZT-IMG-002 | All images must have valid Cosign signature | CREATE Pod |
| ZT-IMG-003 | No `:latest` tags — digest references only | CREATE Pod |
| ZT-NET-001 | Default-deny NetworkPolicy per namespace | Namespace creation |
| ZT-NET-002 | Explicit allow-list for cross-namespace traffic | Per-service NetworkPolicy |
| ZT-SEC-001 | No privileged containers, no hostPID/hostNetwork | CREATE Pod |
| ZT-SEC-002 | Read-only root filesystem required | CREATE Pod |
| ZT-SEC-003 | Service account token automount disabled by default | CREATE Pod |
| ZT-RES-001 | CPU/memory limits mandatory | CREATE Pod |
| ZT-MOD-001 | Model artifacts must have SHA256 manifest | Custom webhook at inference deployment |

### 4.4 Runtime Verification

| Mechanism | Tool | Purpose |
|---|---|---|
| Syscall monitoring | Falco | Detect unexpected process execution, file access, network connections |
| Network enforcement | Cilium + Hubble | L3/L4/L7 network policies; detect lateral movement |
| Audit logging | K8s Audit Policy (RequestResponse) | All API server interactions captured |

---

## 5. Continuous Verification Points

| Stage | Verification Action | Enforcer | Failure Mode |
|---|---|---|---|
| Code commit | GPG signature check | Git platform | Reject unsigned commits |
| CI build | SAST, secret scan, dependency scan | Tekton + Trivy + Gitleaks | Pipeline fails |
| Container build | Base image sig check, Trivy critical=0 | Tekton Task | Pipeline fails |
| Container push | Cosign sign, push to Harbor | Tekton + Cosign | Unsigned rejected |
| Model training | Isolated namespace, output hash computation | K8s Job + custom sidecar | No data exfiltration (NetworkPolicy) |
| Model packaging | Cosign sign model, SLSA provenance | Tekton Task | Unsigned model rejected |
| Staging deploy | Gatekeeper: image sig + model sig + pod security | OPA + Cosign Webhook | Deployment blocked |
| Edge rollout | SPIFFE verification, node attestation, model integrity | SPIRE + init container | Pod fails to start |
| Runtime | Continuous Falco + Hubble monitoring | Falco + Cilium | Alert + optional termination |

---

## 6. MLOps Pipeline Architecture

```
┌─────────────┐    ┌──────────────┐    ┌──────────────┐
│ Data Source  │───▶│ Training Job │───▶│ Model Store  │
│ (PVC/S3)    │    │ (K8s Job,    │    │ (MLflow +    │
│             │    │  GPU node)   │    │  MinIO)      │
└─────────────┘    └──────────────┘    └──────┬───────┘
                                              │
┌─────────────┐    ┌──────────────┐    ┌──────▼───────┐
│ Edge Node   │◀───│ Staging      │◀───│ Container    │
│ (ns: edge-  │    │ (ns: staging)│    │ Build + Sign │
│  node-N)    │    │              │    │ (Tekton)     │
└─────────────┘    └──────────────┘    └──────────────┘
```

### Stage Details

| Stage | Technology | Namespace | GPU | Network Policy |
|---|---|---|---|---|
| Data Ingestion | K8s Job, torchvision download, SHA256 validation | `training` | No | Egress: dataset CDN only |
| Training | PyTorch ResNet-18, K8s Job | `training` | RTX 4000 Ada (1) | Egress: MLflow only |
| Model Storage | MLflow + MinIO + PostgreSQL | `mlops` | No | Ingress: training, cicd |
| Containerization | Kaniko (in-cluster build), Trivy scan | `cicd` | No | Egress: Harbor only |
| CI/CD | Tekton Pipelines | `cicd` | No | Egress: Harbor, training, staging |
| Edge Deployment | K8s Deployment, init container model pull | `edge-node-{1..N}` | Optional | Ingress: inference only |
| Monitoring | Prometheus, Grafana, Falco, Hubble | `monitoring` | No | Ingress: all namespaces (metrics) |

### Datasets

| Dataset | Citation | Size | Classes | Use |
|---|---|---|---|---|
| CIFAR-10 | Krizhevsky, A. (2009). Learning Multiple Layers of Features from Tiny Images. | 60,000 images (32x32) | 10 | Primary experiments |
| Fashion-MNIST | Xiao, H., Rasul, K., & Vollgraf, R. (2017). Fashion-MNIST: a Novel Image Dataset for Benchmarking Machine Learning Algorithms. | 70,000 images (28x28) | 10 | Cross-validation |
