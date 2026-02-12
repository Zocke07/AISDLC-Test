# ZT-AI-SDLC Workflows

Operational workflows that govern the Zero-Trust AI Software Development
Life Cycle. Each workflow defines the sequence of agent actions, policy
evaluations, and trust operations for a specific SDLC phase.

## Workflow Index

| # | Workflow | Phase | Primary Agent |
|---|----------|-------|---------------|
| 1 | [Node Registration](node-registration-workflow.md) | Setup | Node Registrar |
| 2 | [Federated Training Round](federated-training-round.md) | Execution | Aggregation Orchestrator |
| 3 | [Update Validation](update-validation-workflow.md) | Execution | Model Validator |
| 4 | [Model Deployment](model-deployment-workflow.md) | Release | Aggregation Orchestrator |
| 5 | [Security Audit](security-audit-workflow.md) | Continuous | Security Auditor |

## Workflow Design Principles

1. **Default Deny**: Every action requires explicit authorization
2. **Least Privilege**: Agents only access resources needed for their specific role
3. **Continuous Verification**: Trust is re-evaluated at every step
4. **Assume Breach**: Each workflow includes failure/compromise recovery paths
5. **Immutable Audit**: Every workflow step is recorded in the provenance chain
