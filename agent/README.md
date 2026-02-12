# ZT-AI-SDLC Agents

## Overview

Agents in ZT-AI-SDLC are **identity-aware system actors** that perform specific roles in the federated AI development lifecycle. Unlike the original AISDLC (where agents were LLM personas), ZT-AI-SDLC agents are:

1. **Cryptographically identified** — each agent has an Ed25519 keypair and a JWT
2. **Role-bound** — RBAC policies restrict each agent to its authorized actions
3. **Audited** — every agent action is logged with provenance metadata
4. **Trust-evaluated** — agent trust scores degrade on policy violations

## Agent Roster

| Agent | ID | Role | Key Responsibilities |
|-------|-----|------|---------------------|
| Model Validator | `model-validator` | Validates model integrity and training quality | Post-aggregation validation, drift detection, poisoning artifact check |
| Security Auditor | `security-auditor` | Audits trust violations and security events | Log analysis, violation flagging, compliance reporting |
| Aggregation Orchestrator | `aggregation-orchestrator` | Manages secure aggregation lifecycle | Round coordination, gate orchestration, global model management |
| Node Registrar | `node-registrar` | Manages node identity lifecycle | Certificate issuance, revocation, re-registration, attestation |
| QA Validation | `qa-validation` | Executes validation test suites | Model accuracy testing, regression testing, attack resilience testing |

## Agent Identity Schema

See `agent-schema.yaml` for the canonical schema defining agent identity, role, permissions, and policy bindings.

## Transformation from Original AISDLC

| Original Agent | New Agent | Transformation Rationale |
|---------------|-----------|------------------------|
| SA Agent (Amanda) — System Analyst | Model Validator | Analytical verification role preserved; domain changed from requirements to model integrity |
| SD Agent (Marcus) — System Architect | Aggregation Orchestrator | Architecture/orchestration role preserved; domain changed from system design to aggregation management |
| QA Agent (Quincy) — QA Tester | QA Validation | Testing role directly maps to model validation testing |
| *(New)* | Security Auditor | No equivalent in original — new role required for ZT audit |
| *(New)* | Node Registrar | No equivalent in original — new role required for node identity management |
| PM/PO (Victoria) | *Removed* | Product management has no role in research framework |
| BA (Beatrice) | *Removed* | Business stakeholder management not applicable |
| Dev (David) | *Removed* | Generic development replaced by specialized agents |
