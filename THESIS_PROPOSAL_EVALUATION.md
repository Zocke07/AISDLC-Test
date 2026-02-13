# Thesis Proposal: Integrating Zero-Trust Principles into the AI Software Development Life Cycle for Federated Edge AI Systems

**Candidate:** [Name]  
**Program:** Master of Science in Computer Science  
**Date:** February 2026  
**Document Purpose:** Initial advisor meeting — project motivation, direction, and scope

---

## 1. Problem Statement

The integration of large language models (LLMs) into software development workflows introduces a class of security risks that existing governance frameworks do not address. Current AI coding assistants operate with implicit trust: once configured, they execute with the full privileges of the development environment, generate artifacts without integrity guarantees, and produce outputs that are not subject to continuous policy evaluation.

When these AI agents are deployed in federated or edge computing environments — on-device coding assistants, embedded LLMs, resource-constrained edge nodes — the security challenges intensify. Edge nodes may be physically exposed, intermittently connected, and unable to rely on centralized policy enforcement.

**No existing framework systematically applies Zero Trust security principles to AI-assisted software development, and none addresses the specific constraints of federated edge deployment.**

### Problem Space Visualization

```
┌─────────────────────────────────────────────────────────────────────┐
│                    CURRENT STATE (GAP)                              │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  AI Coding Assistants          Existing SDLC Frameworks             │
│  ────────────────────          ────────────────────────             │
│  • Implicit trust              • Microsoft SDL                      │
│  • No per-action policy        • NIST SSDF                          │
│  • No integrity guarantees     • Traditional AISDLC                 │
│  • Monolithic deployment       • Cloud-centric only                 │
│                                                                     │
│                    ❌ NO SOLUTION ADDRESSES:                        │
│                                                                     │
│   1. Continuous verification of AI agents in SDLC                   │
│   2. Cryptographic traceability for AI-generated artifacts          │
│   3. Federated/edge deployment with local enforcement               │
│   4. Formal security governance for LLM-assisted development        │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘

              ↓ ZT-AISDLC ADDRESSES THIS GAP ↓
```

---

## 2. Motivation

### 2.1 AI in Software Development Is Now Mainstream

Tools like GitHub Copilot, Amazon CodeWhisperer, and open-source LLMs (Llama, CodeLlama, DeepSeek Coder, StarCoder) are now routinely used in professional software development. These tools generate code, write tests, produce documentation, and participate in design decisions — yet they operate without formal security governance.

### 2.2 Existing Frameworks Do Not Address This Gap

Current security frameworks for software development include:

- **Microsoft SDL:** Security activities integrated into SDLC phases through manual gates and developer trust.
- **NIST SSDF (SP 800-218):** Practices for software supply chain security with role-based compliance.
- **Emerging AI SDLC frameworks (AISDLC, BMAD):** Focus on productivity and workflow orchestration, not security.

None of these frameworks treat AI agents as untrusted principals, model SDLC phases as security perimeters, provide cryptographic traceability for AI-generated artifacts, or address federated/edge deployment constraints.

### 2.3 The Federated Edge Dimension

AI model deployment is shifting from centralized cloud APIs toward on-device and edge inference. In these environments, multiple autonomous nodes run independent models, no single point of trust authority exists, network partitions may occur, and resource constraints limit the complexity of security enforcement. This creates a need for lightweight, decentralized Zero Trust enforcement.

### 2.4 Zero Trust as a Security Paradigm

Zero Trust architecture (NIST SP 800-207) is built on the principle that no entity should be implicitly trusted. While extensively applied to enterprise network security, its application to software development lifecycle governance — and specifically to AI agent governance in federated environments — remains unexplored.

---

## 3. Proposed Solution: ZT-AISDLC

**ZT-AISDLC (Zero Trust AI Software Development Life Cycle)** is a security governance framework organized around four pillars:

```mermaid
flowchart TB
       subgraph ZT[ZT-AISDLC Framework]
              direction TB
              subgraph Pillars[Core Pillars]
                     direction LR
                     S["Subjects<br/>AI agents or humans treated as untrusted principals. Each has explicit identity, capabilities, and constraints; access is earned, not assumed."]
                     B["Trust Boundaries<br/>SDLC phases treated as security perimeters. Moving between phases requires explicit checks (policies, approvals, prerequisites)."]
                     A["Artifacts<br/>Development outputs (requirements, designs, code, tests) treated as security-critical records. They must be traceable and integrity‑protected."]
              end
              E["API Enforcement Layer<br/>The control point where every action is verified against policy and logged. It enforces decisions consistently across the system."]
       end

       S --> E
       B --> E
       A --> E
```

The core idea: **every action by any AI agent triggers identity verification, policy evaluation, integrity checking, and audit logging.** Trust is never assumed and must be continuously earned.

### Zero Trust Enforcement Flow

```mermaid
flowchart TB
       A["Step 1: AI agent asks to do something"]
       A -->|"Request"| PDP["Step 2: Policy check<br/>Who are you?<br/>Are you allowed?<br/>Is this safe now?<br/>Boundary rules met?"]
       PDP -->|"Decision"| PEP["Step 3: Enforce the decision<br/>Allow or block<br/>Add limits if needed<br/>Write to audit log"]
       PEP -->|"If allowed"| R["Step 4: Resource is used<br/>(Artifact or Service)"]

       N["Rule: Every request is checked every time"]
       N -.-> PDP
```

---

## 4. Research Objectives

### 4.1 Primary Objective

Design, implement, and empirically evaluate a Zero Trust security framework for AI-assisted software development in federated edge environments.

### 4.2 Research Questions

| RQ | Question | Type |
|---|---|---|
| RQ1 | How can Zero Trust principles be systematically adapted for AI-assisted SDLC in federated edge environments? | Design |
| RQ2 | What is the performance overhead of Zero Trust enforcement on resource-constrained edge nodes running local LLMs? | Empirical |
| RQ3 | How effective is cryptographic hash-chain traceability for detecting artifact tampering across federated nodes? | Empirical |
| RQ4 | What AI-specific and edge-specific threats exist in SDLC, and to what extent can Zero Trust controls mitigate them? | Design + Empirical |
| RQ5 | How does ZT-AISDLC compare to baseline approaches (NIST SSDF, Microsoft SDL) in federated edge deployment scenarios? | Empirical |

---

## 5. Expected Contributions

| # | Contribution | Nature |
|---|---|---|
| C1 | Zero Trust subject model for AI agents — first formalization of AI agents as Zero Trust principals with per-action verification | Conceptual |
| C2 | Trust boundary architecture for SDLC — first model of SDLC phases as security perimeters with API-enforced policies | Conceptual |
| C3 | Lightweight API enforcement optimized for edge constraints | Implementation |
| C4 | Federated cryptographic traceability — hash-chain artifact integrity across distributed nodes | Implementation |
| C5 | AI-specific and edge-specific threat taxonomy extending STRIDE | Conceptual |
| C6 | Virtual laboratory methodology — reproducible federated edge testbed with real open-source LLMs | Methodological |

**Where the novelty lies:** Not in any individual technique (hashing, policy engines, and ABAC are established), but in the **systematic integration** of these techniques into a coherent Zero Trust governance model for AI-assisted development. This is appropriate for a Master's thesis, where novel synthesis is valued alongside original invention.

---

## 6. Planned Evaluation Approach

The framework will be evaluated through a **virtual laboratory** using real AI models running locally. This methodology is standard in distributed systems research and does not require IRB approval (no human participants).

Three experiments are planned, each addressing a specific research question:

| Experiment | Focus | What It Will Show |
|---|---|---|
| A: Performance | RQ2 | Whether Zero Trust enforcement introduces acceptable latency overhead |
| B: Integrity | RQ3 | Whether cryptographic verification reliably detects tampering across nodes |
| C: Threats | RQ4 | Whether ZT-AISDLC improves detection of LLM-specific attacks (OWASP Top 10) |

Each experiment will compare ZT-AISDLC against established baselines (direct LLM access, NIST SSDF-inspired and Microsoft SDL-inspired patterns, garak) using appropriate statistical tests with effect size reporting and confidence intervals.

**Infrastructure:** Docker-based simulation of a 6-node federated architecture (1 cloud + 5 edge nodes) running open-source LLMs on an Nvidia RTX 4000 Ada GPU (20GB VRAM).

### Research Methodology Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                    DESIGN-SCIENCE APPROACH                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  PHASE 1: DESIGN              PHASE 2: BUILD                    │
│  ────────────────             ────────────────                  │
│  • Framework specification    • Virtual laboratory              │
│  • Subject model (5 types)    • Docker infrastructure           │
│  • Trust boundaries (5)       • OPA policy engine               │
│  • Threat taxonomy            • Gateway implementation          │
│  • API enforcement model      • 6-node federation               │
│                                                                 │
│  PHASE 3: EVALUATE            PHASE 4: ANALYZE                  │
│  ────────────────             ────────────────                  │
│  • Experiment A (performance) • Statistical tests               │
│  • Experiment B (integrity)   • Effect size analysis            │
│  • Experiment C (threats)     • Baseline comparison             │
│  • 500+ iterations each       • Confidence intervals            │
│                                                                 │
│                  OUTPUT: Validated Framework                    │
│                  with Empirical Performance Claims              │
└─────────────────────────────────────────────────────────────────┘
```

---

## 7. Research Classification

**Primary:** Design-Science Research (Hevner et al., 2004) — an IT artifact (framework + prototype) designed to address an identified problem, evaluated empirically through comparative experiments.

**Secondary:** Empirical/Experimental — statistical hypothesis testing with comparative baselines and effect size reporting.

---

## 8. Scope and Boundaries

This thesis **will:**
- Propose and formally specify the ZT-AISDLC framework
- Implement a functional prototype with real AI models
- Evaluate performance, integrity, and threat detection empirically
- Compare against baseline approaches with statistical rigor

This thesis **will not:**
- Conduct a user study (developer usability is positioned as future work)
- Claim production-readiness or large-scale scalability (proof-of-concept scope)
- Provide formal security proofs (empirical evaluation only)
- Reproduce the full NIST SSDF or Microsoft SDL frameworks (baselines model their security architecture patterns, clearly disclosed)

---

## 9. Preliminary Literature Positioning

| Domain | Key References | Gap Addressed |
|---|---|---|
| Zero Trust Architecture | NIST SP 800-207 | Applied to network security, not SDLC governance |
| AI Security | OWASP LLM Top 10, MITRE ATLAS | Threat enumeration exists, but no enforcement framework for SDLC |
| Secure SDLC | Microsoft SDL, NIST SSDF (SP 800-218) | Process checklists, not continuous per-action enforcement |
| Federated/Edge AI | Federated Learning literature | Focus on model aggregation, not development lifecycle security |

**The intersection of all four domains is unexplored.** This thesis proposes to fill that gap.

---

## 10. Next Steps

1. **Advisor feedback** on scope, research questions, and evaluation approach
2. **Literature review** — identify 10–15 key related works across the four domains above
3. **Finalize experimental design** — confirm metrics, sample sizes, and baseline definitions
4. **Begin framework specification** — formalize subject model, trust boundaries, and threat taxonomy
5. **Set up virtual laboratory** — Docker infrastructure with AI models for initial prototyping

### Proposed Timeline (18 Weeks)

```
┌────────────────────────────────────────────────────────────────┐
│  WEEK  │  PHASE              │  DELIVERABLE                    │
├────────┼─────────────────────┼─────────────────────────────────┤
│  1-2   │  Literature Review  │  Annotated bibliography (15)    │
│  3-4   │  Framework Design   │  YAML specifications complete   │
│  5-7   │  Implementation     │  Virtual lab operational        │
│  8-9   │  Pilot Testing      │  Initial experiment runs        │
│  10-12 │  Experimentation    │  All 3 experiments complete     │
│  13-14 │  Analysis           │  Statistical analysis done      │
│  15-16 │  Thesis Writing     │  Draft chapters complete        │
│  17-18 │  Revision & Defense │  Final thesis + presentation    │
└────────┴─────────────────────┴─────────────────────────────────┘

        Key Milestones:
        • Week 4:  Framework specification review with advisor
        • Week 7:  Virtual lab demonstration
        • Week 12: Complete experimental results
        • Week 16: Thesis draft submission
        • Week 18: Defense
```

---

*Prepared for initial advisor discussion, February 2026.*
