# STRIDE Threat Checklist — Adapted for Kubernetes MLOps

Salvaged from the original AISDLC repository's `agent/general/rules/threat_model/SOFTWARE_THREAT_CHECKLIST.md` and adapted for Kubernetes-based Zero-Trust MLOps context.

## Spoofing
- [ ] Service-to-service identity spoofing (K8s ServiceAccount impersonation)
- [ ] CI pipeline identity spoofing (forged pipeline credentials)
- [ ] Edge node impersonation (fake node joining cluster)
- [ ] Model artifact provenance spoofing (unsigned model claiming trusted origin)
- [ ] Container image source spoofing (image from unauthorized registry)
- [ ] SPIFFE SVID forgery attempt

## Tampering
- [ ] Model artifact modification post-training (bit-flip, weight injection)
- [ ] Container image layer tampering (post-build modification)
- [ ] Training data poisoning via shared PVC access
- [ ] ConfigMap/Secret modification by unauthorized entity
- [ ] Kubernetes manifest tampering (in-flight mutation)
- [ ] Audit log tampering or deletion

## Repudiation
- [ ] Deployment actions without audit trail
- [ ] Model promotion without approval record
- [ ] Training job execution without identity binding
- [ ] Policy change without change log
- [ ] Cross-namespace access without flow log

## Information Disclosure
- [ ] Training data exfiltration via network egress
- [ ] Model weights extraction from inference endpoint
- [ ] Secret/credential exposure via environment variable leaking
- [ ] Kubernetes API responses revealing cluster topology
- [ ] GPU memory leakage between workloads

## Denial of Service
- [ ] Resource exhaustion via unquota'd pods
- [ ] Training job monopolizing GPU
- [ ] Inference endpoint overload without rate limiting
- [ ] PVC storage exhaustion
- [ ] Kubernetes API server overload via watch storms

## Elevation of Privilege
- [ ] Container escape to host (privileged container, hostPath mount)
- [ ] RBAC escalation (self-modifying RoleBinding)
- [ ] Service account token with excessive scope
- [ ] Pod with hostNetwork/hostPID gaining cluster-level access
- [ ] Init container escalation attack
