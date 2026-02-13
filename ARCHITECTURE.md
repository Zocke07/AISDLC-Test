# ZT-AI-SDLC Architecture Specification

## 1. Architectural Overview

ZT-AI-SDLC is a **seven-layer, agent-mediated** architecture that integrates Zero-Trust principles into every phase of the federated AI development lifecycle. Every lifecycle action passes through an executable agent runtime — there is no direct function invocation from the experiment runner to infrastructure.

### Design Principles

1. **Never Trust, Always Verify**: No entity (node, agent, artifact, API) is trusted by default
2. **Least Privilege**: Every entity has minimal permissions for its role
3. **Continuous Verification**: Trust is evaluated per-interaction, not per-session
4. **Assume Breach**: Architecture assumes any component may be compromised
5. **Explicit Verification**: All trust decisions are logged and auditable
6. **Agent Mediation**: All lifecycle actions flow through authenticated agents on a typed message bus
7. **Canonical Execution Path**: Docker-containerised federation is the single source of truth

---

## 2. Layered Architecture

```
┌────────────────────────────────────────────────────────────────────────────┐
│ LAYER 7: EXPERIMENT / STATISTICAL RIGOUR                                   │
│  • R=30 repetitions per condition                                          │
│  • Mann-Whitney U test + Welch's t-test                                    │
│  • Cohen's d effect size + statistical power (non-central t)               │
│  • 95% CI via bootstrap (10k resamples)                                    │
│  • Automated comparison report                                             │
├────────────────────────────────────────────────────────────────────────────┤
│ LAYER 6: MONITORING & AUDIT                                                │
│  • Immutable provenance chain (hash-linked events)                         │
│  • Agent action logging at every bus message                               │
│  • Trust score tracking across rounds                                      │
│  • Adaptive attack statistics collection                                   │
├────────────────────────────────────────────────────────────────────────────┤
│ LAYER 5: SECURE AGGREGATION (AggregationAgent)                             │
│  • Trust-weighted FedAvg / Krum / Trimmed Mean                             │
│  • Byzantine-tolerant aggregation                                          │
│  • Global model signing (Ed25519) + post-aggregation validation            │
│  • Agent-signed result hash on every aggregation                           │
├────────────────────────────────────────────────────────────────────────────┤
│ LAYER 4: VALIDATION PIPELINE (ModelValidatorAgent — 6-Gate)                │
│  Gate 1: Identity (enforced by IdentityAgent upstream)                     │
│  Gate 2: Freshness (enforced by IdentityAgent upstream)                    │
│  Gate 3: Signature (enforced by IdentityAgent upstream)                    │
│  Gate 4: Statistical Bounds (L2 norm μ ± 3σ)                              │
│  Gate 5: Behavioral Consistency (cosine similarity with median)            │
│  Gate 6: Poison Detection (gradient anomaly detector)                      │
├────────────────────────────────────────────────────────────────────────────┤
│ LAYER 3: AGENT RUNTIME                                                     │
│  • BaseAgent: JWT verification + permission check + provenance log         │
│  • IdentityAgent: register / revoke / verify node identity                 │
│  • PolicyDecisionAgent: evaluate YAML policy rules                         │
│  • ModelValidatorAgent: 6-gate pipeline + trust update                     │
│  • AggregationAgent: dispatch to aggregation strategy + sign result        │
│  • MessageBus: typed AgentRequest/AgentResponse, default-deny routing      │
│  • FederationService: service boundary (experiment → agents → infra)       │
├────────────────────────────────────────────────────────────────────────────┤
│ LAYER 2: IDENTITY & POLICY ENGINE                                          │
│  • Certificate Authority (Ed25519-signed node certificates)                │
│  • Agent JWT authentication (Ed25519, per-token nonce, revocation)         │
│  • RBAC policy enforcement via YAML policies                               │
│  • Multi-dimensional trust scoring (3 dimensions)                          │
│  • Artifact signing (Ed25519 via PyNaCl)                                   │
├────────────────────────────────────────────────────────────────────────────┤
│ LAYER 1: INFRASTRUCTURE (Docker)                                           │
│  • Fixed subnet 172.28.0.0/24 with deterministic IPs                      │
│  • tc netem latency injection (5-60ms, normal distribution)                │
│  • Heterogeneous resource limits (CPU: 0.5-4, RAM: 1G-8G)                 │
│  • GPU passthrough via NVIDIA Container Toolkit                            │
│  • NET_ADMIN capability for traffic shaping                                │
└────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Enforcement Chain (Per-Update)

Every model update follows this agent-mediated chain:

```
EdgeNode
  │
  ▼
IdentityAgent ──┬── verify certificate + round nonce
                │   (Gates 1-3 enforced here)
                ▼
PolicyDecisionAgent ── evaluate YAML policy against request context
                │
                ▼
ModelValidatorAgent ── run Gates 4-6 (statistical/behavioral/poison)
                │      update multi-dimensional trust score
                ▼
AggregationAgent ── aggregate accepted updates (trust-weighted)
                │   sign aggregated model hash (Ed25519)
                ▼
FederationService ── return results to experiment runner
```

All messages flow through the `MessageBus` with typed `AgentRequest`/`AgentResponse`. Unregistered message types receive a default-deny response.

---

## 4. Trust Boundaries

| ID | Boundary | Interior | Exterior | Mechanism |
|----|----------|----------|----------|-----------|
| TB-1 | Aggregation Server | Aggregation engine, global model store | All edge nodes, external APIs | Agent-mediated identity check |
| TB-2 | Edge Node | Local training engine, local data | Aggregation server, other nodes | Per-round JWT + Ed25519 model hash |
| TB-3 | Model Artifact | Verified weights, signed gradients | Unverified updates, raw gradients | Ed25519 signing + 6-gate validation |
| TB-4 | Agent Identity | Authenticated SDLC agents | Unauthenticated requests | Ed25519 JWT + role permissions |
| TB-5 | Data Pipeline | Validated training data partitions | Raw/corrupted data | SHA-256 checksum + shape/dtype/NaN validation |
| TB-6 | Message Bus | Registered agent handlers | Unknown message types | Default-deny on unregistered MessageType |

---

## 5. Identity Architecture

### 5.1 Node Identity (Ed25519)
- Each edge node receives an Ed25519 certificate signed by the CA
- Certificates encode: `node_id`, `public_key_hex`, `ca_signature_hex`, timestamps
- Node must re-authenticate each federated round
- Implementation: `identity/certificate_authority.py`, `identity/key_manager.py`

### 5.2 Agent Identity (Ed25519 JWT)
- Agents receive Ed25519 keypairs at instantiation via `KeyManager`
- JWT tokens contain: `agent_id`, `role`, `permissions`, `nonce`, `iat`, `exp`
- Per-token nonce prevents replay (tracked in `AgentAuthenticator._used_nonces`)
- Token revocation: `revoke_token(jti)` and `revoke_agent(agent_id)`
- Every `BaseAgent.handle()` call verifies the caller's JWT before processing
- Implementation: `identity/agent_auth.py`, `agent/runtime/base_agent.py`

### 5.3 Artifact Identity
- Every artifact (model, config, report) signed with Ed25519 via PyNaCl
- SHA-256 content hash + Ed25519 signature constitute artifact identity
- Provenance chain records: creator, timestamp, content_hash, verification status
- AggregationAgent signs the aggregated model hash after each round
- Implementation: `identity/artifact_signer.py`, `traceability/provenance_tracker.py`

---

## 6. Multi-Dimensional Trust Model

Replaces the single-dimension EMA with a three-dimensional model.

### 6.1 Trust Dimensions

| Dimension | Weight | Measures |
|-----------|--------|----------|
| **Integrity** (I) | w_i = 0.40 | Validation gate pass/fail per round |
| **Consistency** (C) | w_c = 0.35 | Behavioral stability across rounds |
| **Availability** (A) | w_a = 0.25 | Participation rate and responsiveness |

### 6.2 Composite Trust Formula

```
T(t) = w_i · I(t) + w_c · C(t) + w_a · A(t) − δ_decay − ρ_penalty
```

Where:
- `δ_decay`: time-based decay factor (configurable `decay_rate`, default 0.01)
- `ρ_penalty`: escalating penalty for consecutive failures or marginal passes

### 6.3 Slow-Burn Attack Detection

Nodes that **pass validation marginally** (e.g., barely clearing gate thresholds) accumulate `consecutive_marginal` count. When `consecutive_marginal >= slow_burn_window` (default 5), an additional penalty is applied to the consistency dimension:

```
C(t) = C(t-1) − slow_burn_penalty
```

### 6.4 Trust States

| Composite Score | State | Behavior |
|----------------|-------|----------|
| T >= 0.8 | **Full Trust** | Normal participation |
| 0.5 <= T < 0.8 | **Restricted** | Extra validation gates |
| T < 0.5 | **Quarantined** | Updates rejected |

### 6.5 Recovery

Quarantined nodes may re-register. On re-registration:
- Trust profile is reset with `probation_rounds` (default 5)
- During probation, updates receive triple validation weight

Implementation: `trust_engine/trust_scorer.py` (TrustScorer, TrustProfile, TrustEvent)

---

## 7. Agent Runtime

### 7.1 BaseAgent Contract

Every agent extends `BaseAgent` and must:
1. Validate its own JWT at construction time
2. On `handle(request)`: verify caller JWT, check permission, delegate to `_process()`, log to provenance

```python
class BaseAgent(ABC):
    @abstractmethod
    def _process(self, request: AgentRequest) -> AgentResponse:
        """Subclass-specific processing."""
```

### 7.2 Concrete Agents

| Agent | Handles | Infrastructure |
|-------|---------|---------------|
| `IdentityAgent` | REGISTER_NODE, REVOKE_NODE, VALIDATE_IDENTITY | CA, KeyManager |
| `PolicyDecisionAgent` | EVALUATE_POLICY | PolicyEngine |
| `ModelValidatorAgent` | VALIDATE_UPDATE, QUERY_TRUST | ValidationPipeline, TrustScorer |
| `AggregationAgent` | AGGREGATE_UPDATES | trust_weighted, krum, trimmed_mean, fedavg, ArtifactSigner |

### 7.3 Message Bus

- Typed routing on `MessageType` enum (12 canonical types)
- Default-deny: unregistered message types return error response
- Full audit logging of all send/receive events

### 7.4 FederationService (Service Boundary)

`FederationService` is the **only** interface the experiment runner touches. It:
1. Constructs all infrastructure (KeyManager, CA, TrustScorer, etc.)
2. Creates all agents with proper JWT credentials
3. Registers agents as message bus handlers
4. Exposes `register_node()` and `validate_and_aggregate()` methods
5. Internally issues `AgentRequest` messages for each step in the enforcement chain

Implementation: `agent/runtime/`, `services/federation_service.py`

---

## 8. Policy Engine

### 8.1 Policy Decision Point (PDP — PolicyDecisionAgent)

The PolicyDecisionAgent wraps the PolicyEngine to evaluate YAML-defined rules:

```python
@dataclass
class PolicyDecision:
    action: str          # "allow", "deny", "restrict"
    reason: str
    trust_impact: float
    log_level: str
```

### 8.2 Policy Enforcement Points (PEPs)

| PEP | Enforced By | Checks |
|-----|-------------|--------|
| PEP-1 | IdentityAgent | Valid Ed25519 cert + CA signature |
| PEP-2 | IdentityAgent | Update signed + round-scoped |
| PEP-3 | PolicyDecisionAgent | YAML rules evaluated against context |
| PEP-4 | ModelValidatorAgent | Statistical bounds + behavioral |
| PEP-5 | AggregationAgent | Signed artifact output |
| PEP-6 | BaseAgent | JWT + role permission on every handle() |

---

## 9. Docker-Containerised Federation

### 9.1 Network Topology

```
               172.28.0.0/24 (zt-federation-net)
                         │
        ┌────────────────┼────────────────┐
        │                │                │
   ┌────┴────┐    ┌──────┴──────┐   ┌────┴────┐
   │  node-1 │    │  aggregator │   │  node-N │
   │ .11     │    │  .10        │   │ .1N     │
   │ 0.5 CPU │    │  4.0 CPU    │   │ 0.75 CPU│
   │ 1G RAM  │    │  8G RAM     │   │ 1.5G RAM│
   │ 10ms±2  │    │  5ms±1      │   │ 60ms±15 │
   └─────────┘    └─────────────┘   └─────────┘
```

### 9.2 Traffic Shaping (entrypoint.sh)

Each container's `entrypoint.sh` reads `TC_DELAY_MS` and `TC_JITTER_MS` environment variables and applies `tc qdisc add dev <iface> root netem delay <ms> <jitter> distribution normal` at startup.  Requires `NET_ADMIN` capability and `iproute2`.

### 9.3 Heterogeneous Resources

Containers have different CPU/memory limits to simulate real-world edge heterogeneity. Node-2 is configured as the adaptive Byzantine attacker.

### 9.4 Canonical Execution

```bash
# Primary (Docker)
./experiments/run_all.sh --docker

# Fallback (local)
./experiments/run_all.sh --local
```

Implementation: `experiments/docker/docker-compose.yml`, `experiments/docker/Dockerfile.*`, `experiments/docker/entrypoint.sh`

---

## 10. Attack Model

### 10.1 Adaptive Byzantine Attack

Unlike static attackers (model poisoning, label flip), the adaptive attacker:
1. **Warm-up phase**: behaves honestly for `warmup_rounds` to build trust
2. **Trust-aware magnitude**: monitors its own trust score and adapts perturbation magnitude
3. **Self-preservation**: skips attack rounds if trust falls below `self_preservation_threshold`
4. **Directional perturbation**: uses a persistent direction vector with random scaling

```python
class AdaptiveByzantineAttack:
    warmup_rounds: int = 5
    initial_magnitude: float = 0.1
    magnitude_adaptation_rate: float = 0.05
    self_preservation_threshold: float = 0.45
```

### 10.2 Other Attack Vectors

| Attack | File | Description |
|--------|------|-------------|
| Model Poisoning | `experiments/attacks/model_poisoning.py` | Static gradient scaling |
| Compromised Node | `experiments/attacks/compromised_node.py` | Fully adversarial node |
| Artifact Tampering | `experiments/attacks/artifact_tampering.py` | Post-signing modification |
| Unauthorized API | `experiments/attacks/unauthorized_api.py` | Replay / forged requests |
| **Adaptive Byzantine** | `experiments/attacks/adaptive_attack.py` | Trust-aware slow-burn |

---

## 11. Statistical Rigour (Experimental Design)

| Parameter | Value |
|-----------|-------|
| Repetitions (R) | 30 per condition |
| Primary test | Mann-Whitney U (non-parametric) |
| Secondary test | Welch's t-test (unequal variance) |
| Effect size | Cohen's d |
| Confidence interval | 95% bootstrap (10,000 resamples) |
| Power analysis | Non-central t-distribution |
| Significance level (α) | 0.05 |

Implementation: `experiments/metrics/analyzer.py` (MetricsAnalyzer, ComparisonResult)

---

## 12. Automated Dataset Pipeline

1. `datasets/download.py` → `ensure_dataset()` — downloads, verifies, and converts raw data
2. SHA-256 checksums stored in `checksums.json` (generated at build time)
3. `verify_preprocessed()` checks: file existence, shape, dtype, NaN-free, checksum match
4. Returns `True/False` — never crashes on missing data
5. `datasets/partition.py` handles Dirichlet-alpha partitioning across N nodes

---

## 13. Comparison with Baseline

The baseline (`baseline/`) is a standard FedAvg pipeline with:
- Same model architecture
- Same dataset and partitioning
- Same federated topology (N Docker nodes + 1 aggregation server)
- Same attack model (same adaptive Byzantine attacker injected)
- **No** agent runtime layer
- **No** identity layer (no Ed25519, no JWT)
- **No** policy engine
- **No** validation gates
- **No** multi-dimensional trust scoring
- **No** artifact signing
- **No** Byzantine-tolerant aggregation

This isolation ensures the measured differences are attributable solely to the Zero-Trust layer.

---

## 14. Directory Structure

```
aisdlc-english/
├── ARCHITECTURE.md              ← This document
├── LIMITATIONS.md
├── README.md
├── THREAT_MODEL.md
├── requirements.txt             ← PyNaCl, scipy, torch, etc.
│
├── agent/                       ← Agent YAML specs + executable runtime
│   ├── __init__.py
│   ├── *-agent.yaml             ← Agent persona / role specs
│   ├── aggregation-orchestrator.yaml
│   └── runtime/                 ← EXECUTABLE AGENT CODE
│       ├── __init__.py
│       ├── base_agent.py        ← BaseAgent (JWT verify + permission + provenance)
│       ├── message_bus.py       ← MessageType, AgentRequest, AgentResponse, MessageBus
│       ├── identity_agent.py    ← IdentityAgent (register/revoke/verify)
│       ├── policy_decision_agent.py  ← PolicyDecisionAgent (YAML policy eval)
│       ├── model_validator_agent.py  ← ModelValidatorAgent (6-gate + trust)
│       └── aggregation_agent.py      ← AggregationAgent (aggregate + sign)
│
├── services/                    ← Service boundary layer
│   ├── __init__.py
│   └── federation_service.py    ← FederationService (experiment → agents → infra)
│
├── identity/                    ← Ed25519 identity infrastructure
│   ├── __init__.py
│   ├── key_manager.py           ← Ed25519 key generation/storage (PyNaCl)
│   ├── agent_auth.py            ← JWT issuance/verification (Ed25519-signed)
│   ├── artifact_signer.py       ← Artifact signing/verification
│   └── certificate_authority.py ← CA with Ed25519-signed certificates
│
├── trust_engine/                ← Multi-dimensional trust
│   ├── __init__.py
│   ├── trust_scorer.py          ← TrustScorer (3-dim: integrity/consistency/availability)
│   ├── trust_store.py
│   └── anomaly_detector.py      ← GradientAnomalyDetector
│
├── policy_engine/               ← YAML-driven policy enforcement
│   ├── __init__.py
│   ├── enforcement/
│   │   ├── policy_engine.py
│   │   └── policy_enforcement.py
│   └── policies/
│       ├── agent_authorization.yaml
│       ├── artifact_integrity.yaml
│       ├── node_registration.yaml
│       └── trust_thresholds.yaml
│
├── federated/                   ← Federated learning core
│   ├── aggregation/             ← FedAvg, Krum, TrimMean, TrustWeighted
│   ├── node/                    ← EdgeNode, NodeIdentity, UpdateSigner
│   ├── server/                  ← AggregationServer, ModelStore
│   └── validation/
│       └── validation_pipeline.py ← 6-gate pipeline (agent-mediated)
│
├── traceability/                ← Provenance tracking
│   ├── provenance_tracker.py    ← Immutable hash-linked provenance chain
│   └── chain_validator.py
│
├── experiments/                 ← Experiment execution
│   ├── run_experiment.py        ← Orchestrator (uses FederationService)
│   ├── run_all.sh               ← Docker-canonical suite runner
│   ├── configs/
│   │   ├── experiment_zt.yaml   ← R=30, multi-dim trust, adaptive attacker
│   │   └── experiment_baseline.yaml
│   ├── attacks/
│   │   ├── adaptive_attack.py   ← AdaptiveByzantineAttack
│   │   ├── model_poisoning.py
│   │   ├── compromised_node.py
│   │   ├── artifact_tampering.py
│   │   └── unauthorized_api.py
│   ├── metrics/
│   │   ├── collector.py
│   │   └── analyzer.py          ← Mann-Whitney U, Cohen's d, bootstrap CI
│   └── docker/
│       ├── docker-compose.yml   ← Fixed subnet, tc netem, heterogeneous limits
│       ├── Dockerfile.aggregator
│       ├── Dockerfile.edge_node
│       └── entrypoint.sh        ← tc netem application at startup
│
├── datasets/                    ← Automated dataset management
│   ├── download.py              ← ensure_dataset() with SHA-256 verification
│   ├── partition.py             ← Dirichlet partitioning
│   └── validate.py
│
├── baseline/                    ← Non-ZT baseline for comparison
│   ├── baseline_node.py
│   ├── baseline_server.py
│   └── docker-compose.baseline.yml
│
├── workflows/                   ← Process documentation
│   ├── federated-training-round.md
│   ├── node-registration-workflow.md
│   └── ...
│
└── docs/                        ← Templates and ADRs
    ├── experiment-protocol-template.md
    └── ...
```

---

## 15. Dependency Map

```
experiment runner (run_experiment.py)
  └── FederationService (services/federation_service.py)
        ├── KeyManager (identity/key_manager.py)           [PyNaCl]
        ├── AgentAuthenticator (identity/agent_auth.py)     [Ed25519 JWT]
        ├── CertificateAuthority (identity/certificate_authority.py)
        ├── ArtifactSigner (identity/artifact_signer.py)
        ├── TrustScorer (trust_engine/trust_scorer.py)
        ├── AnomalyDetector (trust_engine/anomaly_detector.py)
        ├── PolicyEngine (policy_engine/enforcement/policy_engine.py)
        ├── ValidationPipeline (federated/validation/validation_pipeline.py)
        ├── ProvenanceTracker (traceability/provenance_tracker.py)
        ├── MessageBus (agent/runtime/message_bus.py)
        ├── IdentityAgent (agent/runtime/identity_agent.py)
        ├── PolicyDecisionAgent (agent/runtime/policy_decision_agent.py)
        ├── ModelValidatorAgent (agent/runtime/model_validator_agent.py)
        └── AggregationAgent (agent/runtime/aggregation_agent.py)
```
