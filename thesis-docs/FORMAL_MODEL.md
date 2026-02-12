# Formal System Model

## 1. System Model Definition

Let the system S be defined as a tuple:

**S = (N, E, I, P, V, A)**

Where:
- **N = {n₁, ..., nₖ}** — set of namespaces (trust zones): {cicd, training, mlops, staging, edge-node-1, ..., edge-node-m}
- **E = {e₁, ..., eⱼ}** — set of entities (pods, services, jobs, pipeline runs)
- **I: E → ID** — identity function mapping each entity to a verifiable identity (SPIFFE SVID, ServiceAccount token)
- **P = {p₁, ..., pₗ}** — set of policies (OPA Rego policies, NetworkPolicies, RBAC rules)
- **V: E × A → {allow, deny}** — verification function evaluating each action against applicable policies
- **A** — set of actions (deploy, communicate, access-artifact, serve-inference)

---

## 2. Trust Boundary Formalization

A trust boundary TB(i,j) between namespaces nᵢ and nⱼ is:

**TB(i,j) = {(eₐ, eᵦ, a) | eₐ ∈ nᵢ, eᵦ ∈ nⱼ, a ∈ A}**

The enforcement condition for any cross-boundary action:

**∀ (eₐ, eᵦ, a) ∈ TB(i,j): V(eₐ, a) = allow ⟺ I(eₐ) ∈ AuthZ(a, nⱼ) ∧ Verify(I(eₐ)) = true**

Where:
- AuthZ(a, nⱼ) returns the set of identities authorized for action a in namespace nⱼ
- Verify(id) validates the identity is not expired, not revoked, and cryptographically valid

---

## 3. Threat Model

### 3.1 Adversary Model

Dolev-Yao-style network attacker with:
- **Can** compromise any single component (CI pipeline, pod, service account)
- **Can** observe and inject network traffic within a single namespace
- **Cannot** compromise the Kubernetes API server itself
- **Cannot** compromise the SPIRE Server root key
- **Cannot** break standard cryptographic primitives (TLS 1.3, Ed25519, SHA-256)

### 3.2 STRIDE Mapping

| Threat | STRIDE Category | ZTEA Defense | Formal Property |
|---|---|---|---|
| Impersonate CI pipeline | Spoofing | SPIFFE SVID + workload attestation | ¬∃ e': I(e') = I(e_ci) ∧ e' ≠ e_ci |
| Modify model artifact | Tampering | Cosign signature + SHA256 hash | Verify(sig(m)) = true ⟺ m = m_original |
| Deny malicious deployment | Repudiation | K8s audit log (RequestResponse) | ∀ a ∈ A: ∃ log(a, I(e), t, result) |
| Access training data | Information Disclosure | NetworkPolicy + RBAC + namespace isolation | V(e_edge, access_data) = deny |
| Overwhelm inference | Denial of Service | Resource quotas + rate limiting | resources(e) ≤ quota(n_e) |
| Escalate to cluster-admin | Elevation of Privilege | Minimal RBAC + no privileged containers | privileges(e) ⊆ RBAC(I(e)) |

---

## 4. Assumptions

1. The Kubernetes API server is trusted and correctly implements RBAC.
2. The SPIRE Server runs in a hardened control plane with restricted access.
3. The container runtime (containerd) correctly enforces seccomp/AppArmor profiles.
4. Cryptographic primitives (TLS 1.3, Ed25519, SHA-256) are computationally secure.
5. The GPU driver (NVIDIA) does not introduce side channels relevant to this threat model.
6. NTP synchronization is correctly configured (required for certificate validation).
7. The attacker does not have physical access to the machine.

---

## 5. Security Guarantees

Given the above assumptions, ZTEA provides:

### G1: No Unauthorized Deployment
Any container image or model artifact without a valid Cosign signature from the authorized CI pipeline identity will be rejected at admission.

**Formal**: ∀ e ∈ E, deploy(e) ∈ A: V(e, deploy(e)) = allow → ∃ sig: Cosign.Verify(sig, I(e_ci)) = true

### G2: No Lateral Movement
Default-deny NetworkPolicies combined with mTLS ensure a compromised pod in nᵢ cannot communicate with pods in nⱼ unless explicitly allowed.

**Formal**: ∀ (eₐ, eᵦ, communicate) ∈ TB(i,j): V(eₐ, communicate) = allow → (eₐ, eᵦ) ∈ AllowList(nᵢ, nⱼ)

### G3: No Identity Spoofing
SPIFFE SVIDs bound to Kubernetes workload attestation prevent identity assumption.

**Formal**: ∀ e ∈ E: I(e) is unforgeable under SPIRE attestation

### G4: Full Auditability
Every API server action and cross-boundary network flow is logged.

**Formal**: ∀ a ∈ A executed by e ∈ E: ∃ entry ∈ AuditLog: entry.identity = I(e) ∧ entry.action = a ∧ entry.timestamp ∈ T

### G5: Artifact Integrity
Model artifacts and containers maintain integrity from build to edge.

**Formal**: ∀ artifact m: hash(m_deployed) = hash(m_built) ∧ Cosign.Verify(sig(m_deployed)) = true

---

## 6. Limitations

1. **No control plane protection.** If the API server or etcd is compromised, all guarantees collapse.
2. **No GPU side-channel defense.** Extracting model weights via CUDA memory timing is out of scope.
3. **No omnipotent insider defense.** Cannot defend against an actor with cluster-admin privileges.
4. **Simulated edge ≠ physical edge.** Namespace isolation does not replicate intermittent connectivity, physical tampering, or constrained compute.
5. **Single-cluster scope.** Multi-cluster federation and WAN-level Zero-Trust are not addressed.
6. **No data-in-use protection.** No Confidential Computing (TEE/SGX). Data protected in transit (mTLS) and at rest, but unencrypted during processing.
