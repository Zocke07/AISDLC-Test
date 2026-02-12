# AI Collaboration Framework Quick Reference Guide

> **Last Updated**: 2025-11-09
> **Purpose**: Provide quick comparison of AI-assisted development frameworks to help select suitable tool combinations

---

## 📊 Four-Framework Positioning Matrix

| Framework | Core Positioning | Analogy | Main Problem Solved |
|-----------|-----------------|---------|---------------------|
| **Spec-Kit** | AI Development Tool Chain | Universal Power Tool Box (DeWalt, Makita) | How to **interact efficiently with AI** |
| **OpenSpec** | Specification State Management System | Git Version Control System | How to **atomically manage changes** |
| **AISDLC** | AI Development Lifecycle Framework | Precision Factory Production Line (Toyota Production System) | How to **organize AI collaboration and governance** |
| **BMAD-METHOD** | Adaptive Collaboration Framework | Flexible Expert Consulting Team (McKinsey) | How to **maximize flexibility and collaboration depth** |


---

## 🎯 Use Case Comparison

| Scenario | Spec-Kit | OpenSpec | AISDLC | BMAD | Recommended Combination | Recommendation Rationale |
|----------|---------|---------|--------|------|------------------------|-------------------------|
| **Personal Small Projects** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | Spec-Kit + OpenSpec | Spec-Kit provides fast CLI tools and development environment (Dev Container), OpenSpec provides clear change management. This combination is efficient without being overly complex. BMAD's Quick Flow mode is usable but the overall framework is slightly heavy for small projects, AISDLC's complete process is too heavy for small projects. |
| **Enterprise Projects** | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | AISDLC 2.0 (Integrating all four) | Enterprise projects need complete role definitions, process standards, and quality assurance (AISDLC governance layer), clear state and change management (OpenSpec state layer), powerful tool chain and automation (Spec-Kit tool layer), and deep collaboration and Token optimization (BMAD collaboration layer + Document Sharding). Integrating all four provides the most complete enterprise solution, meeting audit, collaboration, quality, efficiency, and other multi-faceted requirements. |
| **Rapid Prototyping** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐ | Spec-Kit or BMAD (Quick Flow) | The focus of prototyping is speed. Spec-Kit's CLI tools can be used immediately, supporting seamless switching between 14+ AI agents. BMAD's Quick Flow Track provides lightweight process (Tech-Spec only), suitable for rapid iteration. OpenSpec's change management is not necessary in the prototype stage, AISDLC's complete process will slow down iteration. |
| **Projects Requiring Strict Auditing** | ⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | AISDLC 2.0 (Enhanced AISDLC + OpenSpec) | Projects with strict auditing need complete document traceability chain (PRD→FRD→SRD→AT), mandatory anti-hallucination rules, multi-Agent cross-validation, and atomized change history records. AISDLC's mandatory rules are more suitable for audit requirements than BMAD's C.O.R.E. principles. Integrating AISDLC traceability chain + OpenSpec change management + Spec-Kit CI/CD automatic verification provides the most complete audit evidence chain. |
| **Multi-Role Collaboration Projects** | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | BMAD + AISDLC | Multi-role collaboration needs clear role definitions, standardized workflows, clear output standards, and human-AI collaboration confirmation points. BMAD's 19+ specialized Agents and Party Mode provide deep collaboration mechanisms, AISDLC provides structured processes and quality assurance. Combining both provides both flexible real-time collaboration and rigorous process standards. Integrating Spec-Kit CLI tools can automate collaboration processes, OpenSpec's change management makes cross-role change reviews clearer. |
| **Open Source Contributions** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | Spec-Kit + OpenSpec (+ BMAD modularization) | The key to open source contributions is low-barrier onboarding and clear change proposals. Spec-Kit's Dev Container lets contributors complete environment setup in 5 minutes, OpenSpec's changes folder concept naturally fits GitHub PR workflow. BMAD's modular design and slash commands are also friendly, but the overall learning curve is steeper. AISDLC's complete roles and processes have too high a learning cost for open source contributors. |
| **Frequent Requirements Changes** | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | BMAD + OpenSpec + AISDLC | Frequent changes need atomized change management (OpenSpec changes objectification), flexible process adaptation (BMAD scale adaptation), and complete impact analysis (AISDLC requirements change management workflow). BMAD's Party Mode can quickly assess change impacts, the scale-adaptive system can adjust process depth based on change size. This combination makes each change independently reviewable and rollback-able while maintaining agility, avoiding change conflicts and omissions. |
| **API Development Projects** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | AISDLC 2.0 | API development needs mandatory API specification documents, complete test chains (unit tests, integration tests, acceptance tests), clear version management. AISDLC's API specification templates and test traceability chains are core advantages, BMAD's Document Sharding is effective for large API document collections (saving 90%+ tokens). Integrating OpenSpec's change management can clearly track API version evolution, Spec-Kit's CI/CD can automatically verify API specification consistency. |
| **Large Complex Systems**<br>(40k+ tokens) | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | BMAD + AISDLC 2.0 | The core challenge of large complex systems is the Token cost and processing efficiency issues caused by massive document volumes. **BMAD's Document Sharding technology** is a key advantage, saving 90%+ tokens in the implementation phase (only loading relevant Epic shards). The 19+ specialized Agent system is suitable for handling multi-domain complexity (frontend, backend, database, security, etc.). Integrating AISDLC's document traceability chain ensures traceability of complex systems, OpenSpec's change management handles frequent architectural evolution, Spec-Kit provides automated tool chains. |
| **Innovative/Exploratory Projects** | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ | BMAD | Innovative projects are characterized by unclear requirements, needing lots of trial and error and creative ideation. **BMAD's C.O.R.E. philosophy** (promoting deep thinking through guiding questions) and **Party Mode** (multi-Agent real-time brainstorming) are most suitable for such scenarios. The scale-adaptive system allows processes to dynamically adjust as requirement clarity evolves. AISDLC's fixed processes limit exploration space, Spec-Kit provides tool support but lacks creative collaboration mechanisms, OpenSpec's change management has limited value when requirements are unstable. Optionally integrate Spec-Kit's CLI tools to improve efficiency. |
| **Expert Teams**<br>(Deep Customization Needs) | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | BMAD (+ Selective integration of others) | Expert teams want AI as an assistant rather than a process executor, needing high customization capabilities. **BMAD's Update-Safe Customization** (bmad/ vs bmd/ separation) ensures customizations are protected during framework updates. 19+ specialized Agents can be expanded as needed, modular design (BMM, BMB, CIS) allows selective activation. Expert teams can flexibly integrate specific functions from other frameworks based on BMAD: integrate AISDLC anti-hallucination rules when rigor is needed, integrate OpenSpec when change management is needed, integrate Spec-Kit when automation is needed. |

---

## 🏗️ Architecture Layer View

```
┌─────────────────────────────────────────────┐
│  Strategy Layer: Planning Track & Methodology │
│  - Scale Adaptation (Quick/Standard/Enterprise) │
│  - Four-Phase Methodology                    │
│  🎯 BMAD Primary Layer                       │
├─────────────────────────────────────────────┤
│  Governance Layer: Project Governance & Lifecycle │
│  - Role Definition, Process Standards, Quality │
│  📊 AISDLC Primary Layer                     │
├─────────────────────────────────────────────┤
│  Collaboration Layer: Multi-Agent Collaboration │
│  - Party Mode, C.O.R.E. Philosophy           │
│  - 19+ Specialized Agents                    │
│  🤝 BMAD Primary Layer                       │
├─────────────────────────────────────────────┤
│  State Layer: State Management & Change Control │
│  - specs/changes Separation, Atomic Changes  │
│  🔄 OpenSpec Primary Layer                   │
├─────────────────────────────────────────────┤
│  Tool Layer: Tool Chain & Automation         │
│  - CLI Tools, CI/CD, Dev Container           │
│  🔧 Spec-Kit Primary Layer                   │
├─────────────────────────────────────────────┤
│  Efficiency Layer: Token Optimization & Doc Sharding │
│  - Document Sharding (90%+ Savings)          │
│  - On-Demand Loading Strategy                │
│  ⚡ BMAD Primary Layer                       │
├─────────────────────────────────────────────┤
│  Execution Layer: AI Agent Execution Engine  │
│  - Gemini CLI, Claude Code, OpenAI API...    │
│  🤖 Shared Dependency Layer for All Four     │
└─────────────────────────────────────────────┘



