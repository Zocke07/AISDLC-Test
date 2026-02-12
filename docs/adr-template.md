# Architecture Decision Record Template

## ADR-{NUMBER}: {TITLE}

### Status

{Proposed | Accepted | Deprecated | Superseded}

### Context

{What is the issue that we're seeing that is motivating this decision?}

### Decision

{What is the change that we're proposing or that was made?}

### Consequences

**Positive:**
- {benefit 1}
- {benefit 2}

**Negative:**
- {cost 1}
- {cost 2}

**Risks:**
- {risk 1}

### Alternatives Considered

| Alternative | Pros | Cons | Rejected Because |
|------------|------|------|-----------------|
| {alt 1} | {pro} | {con} | {reason} |
| {alt 2} | {pro} | {con} | {reason} |

---

## ADR-001: Use EMA for Trust Scoring

### Status
Accepted

### Context
Need a trust scoring mechanism that balances historical behavior with recent
observations. Must be computationally lightweight for per-round evaluation.

### Decision
Use Exponential Moving Average (EMA): T(t) = α·T(t-1) + (1-α)·V(t) with α=0.7.

### Consequences
**Positive:** Simple, interpretable, no training data needed, computationally trivial.
**Negative:** No multi-dimensional trust; single scalar may miss nuanced patterns.
**Risks:** α=0.7 may cause slow recovery for falsely accused nodes.

### Alternatives Considered
| Alternative | Pros | Cons | Rejected Because |
|------------|------|------|-----------------|
| Beta reputation | Bayesian, handles uncertainty | Complex, parameterization harder | Overkill for 5-node simulation |
| Neural trust | Learns complex patterns | Needs training data, black box | Circular: who validates the trust model? |

---

## ADR-002: HMAC-SHA256 Instead of Ed25519

### Status
Accepted (with explicit limitation)

### Context
Ed25519 provides proper asymmetric digital signatures but adds dependency
complexity. Research focus is on architectural integration, not cryptographic
implementation.

### Decision
Use HMAC-SHA256 as a functional stand-in for Ed25519 signatures. Document
this as an explicit limitation.

### Consequences
**Positive:** Simpler implementation, no external crypto library dependency.
**Negative:** Symmetric key (shared secret) vs. asymmetric (public/private). Not production-ready.
**Risks:** Reviewers may criticize. Mitigated by: explicit documentation in LIMITATIONS.md.

### Alternatives Considered
| Alternative | Pros | Cons | Rejected Because |
|------------|------|------|-----------------|
| Ed25519 (PyNaCl) | Production-grade | Additional dependency, key management complexity | Scope creep |
| RSA-2048 | Widely understood | Slow, large keys | Inappropriate for per-round signing |

---

## ADR-003: Docker-Based Edge Simulation

### Status
Accepted (with explicit limitation)

### Context
Real distributed edge deployment requires multiple physical machines.
Research constraint: single machine with RTX 4000 Ada.

### Decision
Simulate edge nodes as Docker containers sharing a single GPU via nvidia-docker.

### Consequences
**Positive:** Reproducible, deterministic topology, single-machine deployment.
**Negative:** GPU contention artifacts, no real network latency, container scheduling overhead.
**Risks:** Latency measurements include Docker overhead that doesn't exist in real deployments.

### Alternatives Considered
| Alternative | Pros | Cons | Rejected Because |
|------------|------|------|-----------------|
| Process-based simulation | Simpler | No isolation | Doesn't model real deployment |
| Cloud multi-VM | Realistic network | Expensive, non-deterministic | Budget constraint |
