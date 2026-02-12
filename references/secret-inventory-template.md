# Secret & Key Inventory Template — Kubernetes MLOps Context

Adapted from the original AISDLC repository's `agent/general/rules/key_rules/KEY_INVENTORY.md`.

## Inventory

| ID | Secret Type | Purpose | Storage Mechanism | Rotation Policy | Owner |
|---|---|---|---|---|---|
| KEY-001 | Cosign signing key | Sign container images and model artifacts | K8s Secret (encrypted at rest) or Vault | Annual or on compromise | CI/CD pipeline |
| KEY-002 | Harbor registry credentials | Push/pull container images | K8s Secret (projected volume) | 90-day rotation | CI/CD SA |
| KEY-003 | MLflow API token | Log experiments, register models | K8s Secret | Per-pipeline-run (ephemeral) | Training Job SA |
| KEY-004 | MinIO access key | Store/retrieve model artifacts | K8s Secret | 90-day rotation | MLflow server |
| KEY-005 | PostgreSQL credentials | MLflow metadata storage | Sealed Secret | 90-day rotation | MLflow server |
| KEY-006 | SPIRE Server root CA | Issue SVID certificates | SPIRE internal (HSM-backed if available) | Annual | Cluster admin |
| KEY-007 | K8s API server CA cert | TLS for API server | kubeadm-managed | Cluster lifecycle | Cluster admin |
| KEY-008 | Tekton webhook secret | Verify Git webhook payloads | K8s Secret | On repository change | CI/CD pipeline |
| KEY-009 | Grafana admin password | Dashboard access | K8s Secret | On initial setup | Operations |
| KEY-010 | Prometheus scrape auth | Authenticated metrics collection | K8s Secret | 90-day rotation | Monitoring SA |

## Secret Scanning Patterns

From the original `CHECK_KEY_RULES.md`, adapted:

```regex
# Kubernetes service account tokens
eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9\.

# AWS access keys
AKIA[0-9A-Z]{16}

# Private key PEM headers
-----BEGIN (RSA |EC |)PRIVATE KEY-----

# High-entropy strings (potential secrets)
[A-Za-z0-9+/]{40,}={0,2}

# Kubeconfig files
certificate-authority-data:\s*[A-Za-z0-9+/=]+
client-certificate-data:\s*[A-Za-z0-9+/=]+
client-key-data:\s*[A-Za-z0-9+/=]+
```
