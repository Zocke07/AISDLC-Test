# ZT-AI-SDLC Threat Model

## Methodology

This threat model follows STRIDE (Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege) applied to each trust boundary defined in the architecture.

---

## Threat Catalog

### T-1: Model Poisoning

| Attribute | Detail |
|-----------|--------|
| **STRIDE Category** | Tampering |
| **Attack Vector** | Compromised edge node submits poisoned gradients to shift the global model toward attacker's objective (targeted misclassification or overall accuracy degradation) |
| **Trust Boundary Violated** | TB-2 (Edge Node), TB-3 (Model Artifact) |
| **Attack Variants** | Label-flipping: Swap labels on local training data; Gradient scaling: Amplify gradient magnitude to dominate aggregation; Backdoor injection: Embed trigger pattern |
| **ZT Detection** | Gate 4 (statistical bounds — norm exceeds μ±3σ), Gate 6 (cosine similarity anomaly with median gradient) |
| **ZT Mitigation** | Byzantine-tolerant aggregation (Krum/Trimmed Mean), trust score downgrade, exclusion from aggregation |
| **Baseline Behavior** | FedAvg averages all updates including poisoned — no detection or mitigation |

### T-2: Compromised Node

| Attribute | Detail |
|-----------|--------|
| **STRIDE Category** | Spoofing + Tampering |
| **Attack Vector** | Attacker gains control of a legitimate edge node (e.g., container escape, credential theft) and impersonates it |
| **Trust Boundary Violated** | TB-2 (Edge Node) |
| **Attack Variants** | Full takeover: Attacker controls all node behavior; Partial compromise: Attacker modifies only gradient computation |
| **ZT Detection** | Gate 5 (behavioral consistency — sudden deviation from historical update pattern) |
| **ZT Mitigation** | Certificate revocation, node quarantine (trust score < 0.5), mandatory re-registration with fresh identity |
| **Baseline Behavior** | No node identity — no mechanism to detect or respond to compromise |

### T-3: Artifact Tampering

| Attribute | Detail |
|-----------|--------|
| **STRIDE Category** | Tampering + Repudiation |
| **Attack Vector** | Man-in-the-middle modifies model weights, configuration files, or reports during transmission between components |
| **Trust Boundary Violated** | TB-3 (Model Artifact) |
| **ZT Detection** | Signature verification failure at PEP-4 (artifact publication gate) |
| **ZT Mitigation** | Ed25519 signing of all artifacts + SHA-256 content hash; broken signature = artifact rejected |
| **Baseline Behavior** | No artifact signing — tampering goes undetected |

### T-4: Unauthorized API Access

| Attribute | Detail |
|-----------|--------|
| **STRIDE Category** | Spoofing + Elevation of Privilege |
| **Attack Vector** | Attacker forges or steals API credentials to access aggregation server APIs (model download, update submission, status query) |
| **Trust Boundary Violated** | TB-6 (API Gateway) |
| **ZT Detection** | Invalid/expired token at PEP-6; anomalous request pattern (rate, source, action) |
| **ZT Mitigation** | mTLS + OAuth 2.0 + request signing + rate limiting; compromised tokens are short-lived |
| **Baseline Behavior** | No API authentication beyond basic connectivity — full access with network access |

### T-5: Rogue Agent Insertion

| Attribute | Detail |
|-----------|--------|
| **STRIDE Category** | Spoofing + Elevation of Privilege |
| **Attack Vector** | Attacker injects an unauthorized SDLC agent that issues commands (e.g., "approve this model", "register this node") using fabricated credentials |
| **Trust Boundary Violated** | TB-4 (Agent Identity) |
| **ZT Detection** | Unrecognized agent JWT at PEP-5; role not in whitelist; action exceeds permissions |
| **ZT Mitigation** | Agent JWT verification + role whitelist + action audit log |
| **Baseline Behavior** | No agent identity concept — any component can issue any command |

### T-6: Sybil Attack

| Attribute | Detail |
|-----------|--------|
| **STRIDE Category** | Spoofing |
| **Attack Vector** | Attacker registers many fake nodes to gain majority influence in aggregation |
| **Trust Boundary Violated** | TB-1 (Aggregation Server), TB-2 (Edge Node) |
| **ZT Detection** | Certificate issuance rate monitoring; resource attestation check (Docker resource probing) |
| **ZT Mitigation** | CA-controlled certificate issuance; registration rate limiting; resource-proportional weighting |
| **Baseline Behavior** | No registration control — unlimited node addition possible |

### T-7: Free-Riding

| Attribute | Detail |
|-----------|--------|
| **STRIDE Category** | Information Disclosure (indirect — benefits without contributing) |
| **Attack Vector** | Node submits random, zero, or stale updates without performing genuine training (to receive global model updates without computational cost) |
| **Trust Boundary Violated** | TB-2 (Edge Node) |
| **ZT Detection** | Update utility scoring — cosine similarity with expected gradient direction near zero; performance contribution metric |
| **ZT Mitigation** | Trust score penalty; repeated free-riding leads to quarantine |
| **Baseline Behavior** | No detection — free-rider's random updates dilute aggregation quality |

### T-8: Model Inversion / Gradient Leakage

| Attribute | Detail |
|-----------|--------|
| **STRIDE Category** | Information Disclosure |
| **Attack Vector** | Curious aggregation server or eavesdropper reconstructs individual training data from shared gradients |
| **Trust Boundary Violated** | TB-3 (Model Artifact) |
| **ZT Detection** | Not directly detectable (privacy attack) |
| **ZT Mitigation** | Defense: differential privacy (calibrated noise). Note: DP is a complementary mechanism, not core ZT. This threat is acknowledged but not the primary experimental focus. |
| **Baseline Behavior** | Same vulnerability — gradients transmitted in plaintext |

### T-9: Byzantine Failure (Collusion)

| Attribute | Detail |
|-----------|--------|
| **STRIDE Category** | Denial of Service + Tampering |
| **Attack Vector** | Multiple compromised nodes coordinate to submit correlated poisoned updates that individually appear normal but collectively corrupt the global model |
| **Trust Boundary Violated** | TB-2 (Edge Node), TB-3 (Model Artifact) |
| **ZT Detection** | Byzantine-tolerant aggregation (Krum) detects >f faulty nodes where f < n/3; cross-node update correlation analysis |
| **ZT Mitigation** | Krum selection (chooses update closest to others); trust-weighted exclusion of consistently anomalous nodes |
| **Baseline Behavior** | FedAvg averages all — colluding nodes can dominate with sufficient fraction |

### T-10: Replay Attack

| Attribute | Detail |
|-----------|--------|
| **STRIDE Category** | Spoofing |
| **Attack Vector** | Attacker records a valid update from a previous round and replays it in a later round |
| **Trust Boundary Violated** | TB-2 (Edge Node) |
| **ZT Detection** | Gate 2 (freshness check — round nonce mismatch) |
| **ZT Mitigation** | Round-bound nonces embedded in signed updates; timestamp verification; rejected if nonce doesn't match current round |
| **Baseline Behavior** | No round binding — stale updates accepted as valid |

---

## Threat-to-Attack Mapping for Experiments

| Threat | Experimental Attack | Implementation |
|--------|-------------------|----------------|
| T-1 | Model Poisoning | `experiments/attacks/model_poisoning.py` — label-flip + gradient scaling |
| T-2 | Compromised Node | `experiments/attacks/compromised_node.py` — behavioral change mid-training |
| T-3 | Artifact Tampering | `experiments/attacks/artifact_tampering.py` — modify model weights in transit |
| T-4 | Unauthorized API | `experiments/attacks/unauthorized_api.py` — forged token submission |
| T-5 | Rogue Agent | `experiments/attacks/rogue_agent.py` — inject unauthorized commands |

---

## Scope Limitations

- **T-8 (Model Inversion)**: Acknowledged but not experimentally tested. Differential privacy is a complementary defense, not core Zero-Trust. Including DP would confound the ZT measurement.
- **T-6 (Sybil)**: Partially tested — registration rate limiting demonstrated but resource attestation in Docker is simulated, not hardware-based.
- **T-9 (Byzantine Collusion)**: Tested with f = 1 and f = 2 colluding nodes in a 5-node topology. Larger collusion fractions would require larger topologies.
