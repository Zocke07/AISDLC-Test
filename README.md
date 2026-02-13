# ZT-AI-SDLC: Zero-Trust AI Software Development Life Cycle for Federated Edge AI Systems

## Thesis Framework Repository

**Title:** Integrating Zero-Trust Principles into the AI Software Development Life Cycle for Federated Edge AI Systems

**Framework Name:** ZT-AI-SDLC (Zero-Trust AI Software Development Life Cycle)

---

## Repository Structure

```
zt-ai-sdlc/
├── README.md                          # This file
├── ARCHITECTURE.md                    # Full architectural specification
├── THREAT_MODEL.md                    # Formal threat model
├── LIMITATIONS.md                     # Known limitations and weaknesses
├── agents/                            # Identity-aware SDLC agents
│   ├── agent-schema.yaml              # Agent identity + policy schema
│   ├── model-validator-agent.yaml     # Validates model integrity
│   ├── security-auditor-agent.yaml    # Audits trust violations
│   ├── aggregation-orchestrator.yaml  # Manages secure aggregation
│   ├── node-registrar-agent.yaml      # Manages node registration
│   └── qa-validation-agent.yaml       # Test and validation execution
├── policy_engine/                     # Zero-Trust policy enforcement
│   ├── policies/                      # Declarative policy definitions
│   └── enforcement/                   # Runtime enforcement code
├── trust_engine/                      # Continuous trust evaluation
├── federated/                         # Federated learning infrastructure
│   ├── aggregation/                   # Aggregation algorithms
│   ├── node/                          # Edge node components
│   ├── validation/                    # 6-gate validation pipeline
│   └── server/                        # Aggregation server
├── identity/                          # Identity and cryptography
├── experiments/                       # Automated experiment infrastructure
│   ├── docker/                        # Docker topology
│   ├── attacks/                       # Attack implementations
│   ├── configs/                       # Experiment configurations
│   └── metrics/                       # Measurement and analysis
├── baseline/                          # Baseline framework (no Zero-Trust)
├── datasets/                          # Dataset management
├── docs/                              # Research documentation templates
├── traceability/                      # Artifact traceability
└── workflows/                         # ZT-SDLC process workflows
```

## Quick Start

### Prerequisites
- Docker + Docker Compose with NVIDIA Container Toolkit
- NVIDIA RTX 4000 Ada (or compatible GPU with ≥16GB VRAM)
- Python 3.11.9+ (Python 3.11-3.13 supported)
- CUDA 12.x

### Run Experiments
```bash
# 1. Install dependencies (with CUDA 12.8 support)
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
pip install -r requirements.txt

# 2. Download and partition dataset
python datasets/download.py --dataset cicids2017
python datasets/partition.py --nodes 5 --strategy dirichlet --alpha 0.5

# 3. Run ZT-AI-SDLC experiment
python experiments/run_experiment.py --config experiments/configs/experiment_zt.yaml

# 4. Run baseline experiment  
python experiments/run_experiment.py --config experiments/configs/experiment_baseline.yaml

# 5. Compare results
python experiments/metrics/analyzer.py --zt results/zt/ --baseline results/baseline/
```

### Full Automated Pipeline
```bash
chmod +x experiments/run_all.sh
./experiments/run_all.sh
```

## Origin and Transformation

This framework is a research transformation of the AISDLC (AI-Assisted Software Development Life Cycle) framework. The original AISDLC provided document-centric, agent-mediated SDLC process governance for enterprise software development.

ZT-AI-SDLC preserves the structural patterns (agent roles, workflow orchestration, artifact traceability) while fundamentally transforming:

| Aspect | Original AISDLC | ZT-AI-SDLC |
|--------|-----------------|-------------|
| Runtime | LLM prompt instructions | Python + Docker executable |
| Identity | None (implicit trust) | Ed25519/X.509 cryptographic identity |
| Policy | Advisory anti-hallucination rules | Programmatic policy engine |
| Verification | Human-gated confirmation points | Automated continuous verification |
| Scope | Enterprise SDLC (PRD→FRD→SRD→AT) | Federated AI lifecycle (Spec→Train→Validate→Deploy) |
| Agents | Business personas (PM, BA, SA, SD) | Security-aware system actors (Validator, Auditor, Registrar) |
| Trust Model | High-trust with human gates | Zero-Trust with continuous re-verification |

## Components Removed from Original AISDLC

| Component | Reason for Removal |
|-----------|-------------------|
| PM/PO Agent | Product management irrelevant to federated AI research |
| BA Agent | Business stakeholder management is enterprise-only |
| Dev Agent | Generic development role replaced by domain-specific agents |
| Frontend rules | No frontend development in edge AI simulation |
| Reverse engineering guides | DCB case study unrelated to thesis |
| Enterprise prompt templates | E-commerce, banking scenarios not applicable |
| Sprint PRD templates | Sprint planning not applicable to research |
| Change request management | Enterprise change management not needed |
| Stakeholder confirmation templates | No enterprise stakeholders |
| Requirements validation reports | Enterprise requirements process removed |
| Token optimization strategy | Not relevant to executable framework |
| LLM tool integration guide | Framework is now executable, not prompt-based |

## Components Retained and Transformed

| Original | Transformed Into | Justification |
|----------|-----------------|---------------|
| SA Agent (Amanda) | Model Validator Agent | Analytical role preserved, domain changed |
| SD Agent (Marcus) | Aggregation Orchestrator Agent | Architecture role maps to aggregation design |
| QA Agent (Quincy) | QA Validation Agent | Testing role maps to model validation testing |
| Anti-hallucination rules | Zero-speculation verification policy | "Never trust, always verify" maps to ZT |
| Document traceability chain | Artifact provenance chain | Structural pattern preserved |
| Workflow templates | Secure lifecycle workflows | Process orchestration pattern preserved |
| Agent YAML schema | Agent identity schema (with crypto) | Declarative config extended with identity |

## Comparison Baseline

Standard Federated Learning pipeline (FedAvg) without Zero-Trust layer — same model, same dataset, same topology, same attacks. See [baseline/README.md](baseline/README.md).

## Reproducibility

All experiments are deterministic (seeded), containerized, and executable via a single script. Results are logged to `results/` with full provenance metadata.
