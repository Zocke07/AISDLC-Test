# ZT-AI-SDLC Architecture Specification

## 1. Architectural Overview

ZT-AI-SDLC is a six-layer architecture that integrates Zero-Trust principles into every phase of the federated AI development lifecycle.

### Design Principles

1. **Never Trust, Always Verify**: No entity (node, agent, artifact, API) is trusted by default
2. **Least Privilege**: Every entity has minimal permissions for its role
3. **Continuous Verification**: Trust is evaluated per-interaction, not per-session
4. **Assume Breach**: Architecture assumes any component may be compromised
5. **Explicit Verification**: All trust decisions are logged and auditable

---

## 2. Layered Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│ LAYER 6: MONITORING & AUDIT                                             │
│  • Runtime model drift detection                                        │
│  • Immutable audit logging                                              │
│  • Trust score visualization                                            │
│  • Anomaly alerting                                                     │
├─────────────────────────────────────────────────────────────────────────┤
│ LAYER 5: SECURE AGGREGATION                                             │
│  • Trust-weighted FedAvg / Krum / Trimmed Mean                          │
│  • Byzantine-tolerant aggregation                                       │
│  • Global model signing + post-aggregation validation                   │
├─────────────────────────────────────────────────────────────────────────┤
│ LAYER 4: VALIDATION PIPELINE (6-Gate)                                   │
│  Gate 1: Identity  →  Gate 2: Freshness  →  Gate 3: Signature  →       │
│  Gate 4: Statistical Bounds  →  Gate 5: Behavioral Consistency  →       │
│  Gate 6: Poison Detection                                               │
├─────────────────────────────────────────────────────────────────────────┤
│ LAYER 3: FEDERATED TRAINING                                             │
│  • N Docker-containerized edge nodes                                    │
│  • Local training on partitioned data                                   │
│  • Signed gradient/model update submission                              │
│  • Heartbeat + re-authentication per round                              │
├─────────────────────────────────────────────────────────────────────────┤
│ LAYER 2: IDENTITY & POLICY ENGINE                                       │
│  • Certificate Authority (node X.509 certs)                             │
│  • Agent JWT authentication                                             │
│  • RBAC policy enforcement                                              │
│  • Trust threshold management                                           │
│  • Artifact signing (Ed25519)                                           │
├─────────────────────────────────────────────────────────────────────────┤
│ LAYER 1: INFRASTRUCTURE                                                 │
│  • Docker network with mTLS overlay                                     │
│  • GPU passthrough (RTX 4000 Ada via nvidia-docker)                     │
│  • Encrypted artifact storage                                           │
│  • Resource isolation per container                                     │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Trust Boundaries

| ID | Boundary | Interior | Exterior | Mechanism |
|----|----------|----------|----------|-----------|
| TB-1 | Aggregation Server | Aggregation engine, global model store | All edge nodes, external APIs | mTLS + certificate pinning |
| TB-2 | Edge Node | Local training engine, local data | Aggregation server, other nodes | Per-round token + model hash |
| TB-3 | Model Artifact | Verified weights, signed gradients | Unverified updates, raw gradients | Crypto signing + Byzantine validation |
| TB-4 | Agent Identity | Authenticated SDLC agents | Unauthenticated requests | JWT + role-based policy |
| TB-5 | Data Pipeline | Validated training data partitions | Raw/corrupted data | Schema validation + integrity hash |
| TB-6 | API Gateway | Authorized API calls | All external requests | OAuth 2.0 + rate limiting + signing |

---

## 4. Identity Architecture

### 4.1 Node Identity
- Each edge node receives an X.509 certificate from the aggregation server's CA
- Certificates are short-lived (valid for experimental duration only)
- Node must re-authenticate each federated round with signed heartbeat

### 4.2 Agent Identity
- SDLC agents receive Ed25519 keypairs at instantiation
- JWT tokens encode: agent_id, role, permitted_actions, expiry
- Tokens are validated at every Policy Enforcement Point

### 4.3 Artifact Identity
- Every artifact (model, config, report) is signed by its creator
- SHA-256 content hash + Ed25519 signature constitute artifact identity
- Provenance chain records: creator_id, timestamp, input_hashes, verification_status

### 4.4 API Identity
- Inter-service communication uses mTLS client certificates
- API keys are node-specific and round-scoped
- Request signing prevents replay and tampering

---

## 5. Policy Engine

### 5.1 Policy Decision Point (PDP)
The PDP evaluates policy rules against request context:

```python
class PolicyDecision:
    action: str          # "allow", "deny", "restrict"
    reason: str          # Human-readable explanation
    trust_impact: float  # Impact on entity's trust score
    log_level: str       # "info", "warning", "critical"
```

### 5.2 Policy Enforcement Points (PEPs)

| PEP | Location | Enforces |
|-----|----------|----------|
| PEP-1 | Node Registration | Valid cert + attestation |
| PEP-2 | Update Submission | Signed + within bounds |
| PEP-3 | Aggregation Input | Non-poisoned + verified |
| PEP-4 | Artifact Publication | Signed by authorized agent |
| PEP-5 | Agent Action | Role-appropriate permissions |
| PEP-6 | API Request | Valid token + rate limit |
| PEP-7 | Model Deployment | Passes validation suite |

---

## 6. Continuous Verification Mechanisms

### 6.1 Per-Round Node Re-verification
Every federated round, each node must:
1. Send signed heartbeat with round nonce
2. Present valid (non-expired, non-revoked) certificate
3. Submit update within the current round's time window

### 6.2 Statistical Model Update Validation
Each gradient update is checked:
- L2 norm within `μ ± 3σ` of honest update norm distribution
- Cosine similarity with median update > threshold
- Not matching known poisoning signatures (scaling attack, label-flip pattern)

### 6.3 Trust Score Model

```
T_node(t) = α · T_node(t-1) + (1-α) · V(t)

Where:
  T_node(t) = trust score at round t
  α = 0.7 (decay factor, recent behavior weighted more)
  V(t) = verification outcome (1.0 = all gates passed, 0.0 = failed)

Thresholds:
  T ≥ 0.8  → Full participation
  0.5 ≤ T < 0.8 → Restricted (extra validation)
  T < 0.5  → Quarantined (updates rejected)
```

---

## 7. Secure Model Lifecycle

```
Phase 1: SPECIFICATION
  ├── Model architecture defined (signed by Architect agent)
  ├── Training hyperparameters specified
  └── Security constraints documented

Phase 2: DATA PARTITIONING
  ├── Dataset downloaded and verified (hash check)
  ├── Partitioned across N nodes (Dirichlet distribution)
  └── Partition manifests signed and stored

Phase 3: FEDERATED TRAINING (per round)
  ├── Global model distributed to authenticated nodes
  ├── Local training on private partition
  ├── Update signed by node private key
  ├── Update submitted through 6-gate validation
  ├── Trust-weighted aggregation
  └── Global model updated and signed

Phase 4: VALIDATION
  ├── Global model tested on held-out validation set
  ├── Comparison against performance baselines
  ├── Security audit (no poisoning leakage detected)
  └── Validation report signed by QA agent

Phase 5: DEPLOYMENT
  ├── Deployment manifest signed by Orchestrator
  ├── Model distributed to edge nodes
  └── Monitoring activated

Phase 6: MONITORING
  ├── Continuous accuracy monitoring
  ├── Trust score tracking
  ├── Anomaly detection
  └── Audit log review
```

---

## 8. Comparison with Baseline

The baseline is a standard FedAvg pipeline with:
- Same model architecture
- Same dataset and partitioning
- Same federated topology (N Docker nodes + 1 aggregation server)
- Same attack model (same attacks injected)
- **No** identity layer
- **No** policy engine
- **No** validation gates
- **No** trust scoring
- **No** artifact signing
- **No** Byzantine-tolerant aggregation

This isolation ensures the measured differences are attributable solely to the Zero-Trust layer.
