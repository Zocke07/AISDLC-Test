# Migration Summary — 9-Point Audit Remediation

## Audit → Implementation Mapping

| # | Finding | Status | Key Changes |
|---|---------|--------|-------------|
| 1 | **Agent Layer — Decorative YAML** | **FIXED** | Created `agent/runtime/` with 4 executable Python agents (`IdentityAgent`, `PolicyDecisionAgent`, `ModelValidatorAgent`, `AggregationAgent`) inheriting from `BaseAgent` (JWT verification + permission enforcement). `MessageBus` with typed `AgentRequest`/`AgentResponse` and 12 canonical `MessageType` values. Default-deny routing. |
| 2 | **ZT = Validation Pipeline, Not Architecture** | **FIXED** | Created `services/federation_service.py` as the **only** interface between `run_experiment.py` and infrastructure. Full enforcement chain: Identity → Policy → Validation → Aggregation. Experiment runner **never** calls validation, aggregation, or identity functions directly. Every lifecycle action issues an `AgentRequest` on the bus. |
| 3 | **Docker Federation Decorative** | **FIXED** | Rewrote `docker-compose.yml` with fixed subnet `172.28.0.0/24`, deterministic IPs, `NET_ADMIN` capability, `entrypoint.sh` applying `tc qdisc add dev ... root netem delay ... distribution normal`. Heterogeneous resource limits: 0.5–4 CPUs, 1G–8G RAM. Both Dockerfiles copy `agent/`, `services/` directories and install `iproute2`. |
| 4 | **Trust Model Insufficient** | **FIXED** | Rewrote `trust_engine/trust_scorer.py` with 3-dimensional model: integrity ($w=0.40$), consistency ($w=0.35$), availability ($w=0.25$). Slow-burn detection via `consecutive_marginal` counter. Time-based decay. Failure escalation with probation support. `TrustProfile` dataclass replaces single float. |
| 5 | **No Adaptive Attacker** | **FIXED** | Created `experiments/attacks/adaptive_attack.py` with `AdaptiveByzantineAttack`: warmup phase (honest for N rounds), trust-monitoring magnitude adaptation, self-preservation threshold, directional perturbation. Wired into both experiment configs and docker-compose (node-2 = attacker). |
| 6 | **R=5 with No Statistical Rigor** | **FIXED** | `R=30` in both YAML configs. Rewrote `experiments/metrics/analyzer.py` with `scipy`: Mann-Whitney U test, Welch's t-test, Cohen's d effect size, statistical power via non-central t-distribution, 95% bootstrap CI (10k resamples). `ComparisonResult` dataclass contains all metrics. |
| 7 | **Dataset Not Automated** | **FIXED** | Rewrote `datasets/download.py` with `ensure_dataset()` that returns bool (never crashes). `sha256_file()` + `verify_preprocessed()` checks: existence → load → shape → dtype → NaN-free → checksum match against `checksums.json`. |
| 8 | **Ed25519 Identity Decorative** | **FIXED** | Rewrote all 4 identity modules to use `PyNaCl` (`nacl.signing.SigningKey/VerifyKey`): `key_manager.py` (Ed25519 key generation/persistence), `agent_auth.py` (Ed25519-signed JWTs, per-token nonce, revocation), `artifact_signer.py` (Ed25519 artifact signatures), `certificate_authority.py` (CA signs certificates with Ed25519). |
| 9 | **Two Divergent Execution Paths** | **FIXED** | Docker is the canonical path. `run_all.sh` defaults to `--docker` (compose up with `--abort-on-container-exit`). `--local` is fallback for structural validation. Experiment runner uses `FederationService` as single entry point regardless of execution mode. |

---

## New Files Created

| File | Purpose |
|------|---------|
| `agent/__init__.py` | Package init for agent module |
| `agent/runtime/__init__.py` | Exports all agent classes + message bus types |
| `agent/runtime/base_agent.py` | Abstract agent with JWT verify + permission + provenance |
| `agent/runtime/message_bus.py` | MessageType enum, AgentRequest/Response, MessageBus |
| `agent/runtime/identity_agent.py` | Node register/revoke/verify via CA + KeyManager |
| `agent/runtime/policy_decision_agent.py` | YAML policy evaluation via PolicyEngine |
| `agent/runtime/model_validator_agent.py` | 6-gate pipeline + trust scoring |
| `agent/runtime/aggregation_agent.py` | Dispatch to aggregation strategy + Ed25519 signing |
| `services/__init__.py` | Package init for services module |
| `services/federation_service.py` | Service boundary: experiment → agents → infrastructure |
| `experiments/attacks/adaptive_attack.py` | Adaptive Byzantine attacker |
| `experiments/docker/entrypoint.sh` | tc netem traffic shaping at container startup |

## Files Rewritten

| File | Key Changes |
|------|-------------|
| `identity/key_manager.py` | HMAC → Ed25519 (PyNaCl SigningKey/VerifyKey) |
| `identity/agent_auth.py` | HMAC JWT → Ed25519 JWT, nonce replay protection, revocation |
| `identity/artifact_signer.py` | Placeholder → Ed25519 signing/verification |
| `identity/certificate_authority.py` | Placeholder → Ed25519-signed node certificates |
| `trust_engine/trust_scorer.py` | Single EMA → 3-dimensional trust (integrity/consistency/availability) |
| `experiments/metrics/analyzer.py` | Basic stats → scipy (Mann-Whitney U, Cohen's d, power, CI) |
| `datasets/download.py` | Manual → automated with SHA-256 verification pipeline |
| `experiments/run_experiment.py` | Direct function calls → FederationService.validate_and_aggregate() |
| `experiments/run_all.sh` | Placeholder → Docker-canonical with --docker/--local modes |
| `federated/validation/validation_pipeline.py` | Standalone → agent-mediated (Gates 1-3 upstream, 4-6 here) |
| `traceability/provenance_tracker.py` | Fixed auto-genesis for agent event logging |
| `experiments/configs/experiment_zt.yaml` | R=30, multi-dim trust params, adaptive attacker |
| `experiments/configs/experiment_baseline.yaml` | R=30, adaptive attacker |
| `experiments/docker/docker-compose.yml` | Fixed subnet, tc netem, heterogeneous resources |
| `experiments/docker/Dockerfile.aggregator` | Added iproute2, agent/, services/ copies |
| `experiments/docker/Dockerfile.edge_node` | Added iproute2, agent/, services/ copies |
| `requirements.txt` | Added PyNaCl>=1.5.0, scipy>=1.11.0 |
| `ARCHITECTURE.md` | Full rewrite: 7-layer model, agent chain, trust formula, directory tree |

## Cross-Module Fixes Applied

| Issue | Fix |
|-------|-----|
| `PolicyEngine()` called with no args | Added `policy_dir=` parameter from config |
| `PolicyRequest` wrong field names | Mapped to actual dataclass fields (`agent_id`, `action`, `resource`, `node_id`) |
| Aggregation functions received `List` not `Dict` | Pass `updates` dict directly |
| `trust_weighted_aggregate` got nonexistent `node_ids` kwarg | Removed; pass `updates` and `trust_weights` as dicts |
| Aggregation result treated as dict (`.values()`) | Changed to `.flatten()` (result is `np.ndarray`) |
| ArtifactSigner missing orchestrator key | Register orchestrator Ed25519 key at FederationService init |
| Orchestrator missing registrar/validator permissions | Added `register_node`, `verify_attestation`, `execute_validation_suite`, etc. to orchestrator role |
| JWT nonce consumed at agent construction → all subsequent handle() calls fail | Added `consume_nonce=False` for token reuse scenarios |
| ProvenanceTracker crash on agent event logging | Auto-genesis chain creation in `record_event()` |

## Dependencies Added

```
PyNaCl>=1.5.0    # Ed25519 via libsodium
scipy>=1.11.0    # Mann-Whitney U, non-central t, bootstrap
```
