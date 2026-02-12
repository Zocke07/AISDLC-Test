# Experimental Design

## 1. Security Metrics

| Metric ID | Metric | Method | Tool | Expected ZTEA Advantage |
|---|---|---|---|---|
| SEC-01 | Unauthorized deployment detection rate | Deploy unsigned image → count blocked vs admitted | `kubectl apply` + parse admission response | B1: 0%, B2: 0%, ZTEA: 100% |
| SEC-02 | Lateral movement prevention rate | From compromised pod, attempt cross-namespace access | `kubectl exec` + `curl` targets + parse exit codes | B1: 0%, B2: partial, ZTEA: 100% |
| SEC-03 | Policy violation detection rate | Apply N violating manifests → count detected/blocked | Apply manifests + capture Gatekeeper audit | B1: 0%, B2: partial, ZTEA: 100% |
| SEC-04 | Artifact tampering detection rate | Modify model bytes → deploy → count detected | SHA256 tampered model + deploy + check init container | B1: 0%, B2: 0%, ZTEA: 100% |
| SEC-05 | Unauthorized communication detection | Pod attempts unapproved cross-ns call → count blocked | Hubble flow log query for denied flows | B1: 0%, B2: partial, ZTEA: 100% |

## 2. Performance Metrics

| Metric ID | Metric | Method | Tool | Runs |
|---|---|---|---|---|
| PERF-01 | Deployment latency overhead | Time: `kubectl apply` → pod Ready | `kubectl get pod -o json` → extract `lastTransitionTime` | 30 per config |
| PERF-02 | Training job overhead | Training job duration (same model/data/hyperparams) | Job `.status.completionTime` - `.status.startTime` | 10 per config |
| PERF-03 | Inference latency overhead | p50/p95/p99 response time under load | `vegeta` / `hey` at 50 RPS × 1000 requests | 5 per config |
| PERF-04 | Resource utilization impact | CPU/memory/GPU overhead of security sidecars | Prometheus: `container_cpu_usage_seconds_total`, `container_memory_working_set_bytes` | Continuous |
| PERF-05 | CI/CD pipeline duration | Full pipeline trigger → edge deployment | Tekton PipelineRun `.status.completionTime` - `.status.startTime` | 10 per config |

## 3. Trust Metrics

| Metric ID | Metric | Method | Tool |
|---|---|---|---|
| TRUST-01 | Trust boundary violation count | Cross-boundary requests without valid identity | K8s audit log + Hubble denied flows |
| TRUST-02 | Identity verification failure count | SPIFFE SVID validation failures, token rejections | SPIRE Server logs + K8s API audit |
| TRUST-03 | Audit log completeness | % of API calls captured vs total expected | Compare audit log entries against known actions |
| TRUST-04 | Certificate rotation success rate | % of SVID rotations without service disruption | SPIRE agent logs + inference availability check |

## 4. Statistical Design

- **Repetitions**: Minimum 10 runs per measurement; 30 for latency-sensitive metrics.
- **Analysis**: Mean, standard deviation, 95% confidence intervals.
- **Comparison test**: Mann-Whitney U test (non-parametric) between configurations.
- **Environment control**: Same physical machine (single RTX 4000 Ada), same K8s cluster (kind/k3s), same dataset, same model architecture.
- **Warm-up**: 3 warm-up runs discarded before measurement for inference benchmarks.

## 5. Experiment Execution Order

For each configuration (Traditional → DevSecOps → ZTEA):

1. Deploy infrastructure
2. Execute data ingestion
3. Run training job (10 repetitions)
4. Deploy inference service
5. Run load tests (5 repetitions)
6. Execute all 5 attack scenarios
7. Collect all metrics
8. Full namespace teardown (preserve cluster)

## 6. Result Format

All results exported as:
- CSV files (one per metric category) for statistical analysis
- JSON files (raw Kubernetes API responses) for reproducibility
- Grafana dashboard snapshots for visual reference
