# AI-Assisted Software Development Life Cycle (AISDLC) Framework

## ⚠️ **Important: Read Before Use**

**Every AI conversation session must start with project integration!**
Using without integration = Wasted Tokens + Incorrect Results

→ Please read the 30-second Quick Integration Guide first ←

---

## 🛡️ **Anti-Hallucination Rules (Mandatory)**

**AISDLC Framework's Highest Priority Principle: Rather Leave Blank Than Fabricate**

When using this framework, all AI outputs must strictly follow anti-hallucination rules:

### Core Rules
- ✅ **Fact Checking**: Must perform fact checks before answering; no assumptions, speculation, or self-created content allowed
- ✅ **Strict Source Adherence**: Only use explicitly provided or verifiable data
- ✅ **Zero Speculation Principle**: Must immediately stop and ask humans when any assumption is needed
- ✅ **Show Evidence**: All inferences must cite their sources
- ✅ **Honestly Declare Uncertainty**: When information is insufficient, directly state "insufficient data" or "I cannot confirm"
- ✅ **Maintain Semantic Consistency**: Do not rewrite or expand user's original meaning

### 📋 Quick Check
Before using the framework, confirm:
- [ ] Have you loaded `AISDLC_INIT.md` (includes anti-hallucination rules loading)
- [ ] Did you see the "Anti-hallucination rules enabled" confirmation message
- [ ] Do you understand the core principle "Rather leave blank than fabricate"

**Detailed Documentation**:
- 📋 [ANTI_HALLUCINATION_CHECKLIST.md](./ANTI_HALLUCINATION_CHECKLIST.md) - Execution Checklist
- ⚙️ [anti-hallucination-rules.yaml](./anti-hallucination-rules.yaml) - Global Rules Configuration

---

## 🚀 30-Second Quick Integration to Any Project

### Step 1: Integrate Framework into Project (Recommended: Git Submodule)
```bash
# Recommended method: Use git submodule
cd your-project/
git submodule add <AISDLC-repo-url> aisdlc

# Or direct copy (suitable for quick testing)
```

### Step 2: Load Configuration
```
Please load the aisdlc/AISDLC_INIT.md file to establish on-demand workflow-agent mapping relationships
```
(If using direct copy method, the path is `AISDLC_INIT.md`)

### Step 3: Start Using
```
Execute [workflow-name] workflow to analyze my requirements:
[Paste your screenshots or requirements description]
```


> 💡 **Need more help?**
 [INTEGRATION_GUIDE.md](./INTEGRATION_GUIDE.md)

---

### 📚 Related Documentation
- **📖 Quick Start Guide**: [prompts/START.md](./prompts/START.md)
- **📋 Usage Examples Collection**: [prompts/EXAMPLES.md](./prompts/EXAMPLES.md)
- **🔗 Workflow Prompts**: [prompts/workflow-prompts/](./prompts/workflow-prompts/)

---

## 📋 AISDLC Framework Introduction

This project aims to define a structured framework that leverages Large Language Models (LLM) and AI Agents to assist various phases of the Software Development Life Cycle (SDLC).

## Core Concepts

This framework is based on three core pillars: `Agents`, `Workflows`, and `Docs`.

![AISDLC Framework Diagram](./overview.png)
*(The image above is a visual representation of this framework)*

### 1. Agents - [Universal Role Settings]

Agents are AI personas that simulate specific development team roles. Each Agent possesses knowledge and skills in their specialized domain and is responsible for executing related tasks.

**Main roles include:**

*   **Coordinator Agent:** Responsible for coordinating the workflow of other Agents.
*   **PM/PO (Product Manager/Product Owner):** Defines product vision, requirements, and priorities.
*   **SA (System Analyst):** Analyzes user requirements, writes User Stories.
*   **BA (Business Analyst):** Responsible for stakeholder management, requirements validation, and human-AI collaboration confirmation.
*   **SD (System Designer/Architect):** Designs system architecture, APIs, and database structures, and defines Acceptance Criteria.
*   **Frontend/Backend Developer:** Responsible for code implementation.
*   **Tester/QA:** Ensures software quality.
*   **Security/Compliance Expert:** Conducts security and compliance audits.

### 2. Workflows - [Universal Steps]

Workflows are a series of reusable standardized processes that Agents can execute based on current task needs. LLM can evaluate the current context and suggest appropriate Workflows to Agents.

**Common Workflows include:**

*   Reverse-generate existing project documents
*   New feature analysis
*   New feature development
*   Requirements change management
*   API specification generation and updates
*   Security audits
*   Compliance audits

### 3. Docs (Documents) - [Project Related]

Docs are the core deliverables and context of the project. All development processes revolve around a series of standardized documents, which serve as the foundation for communication and handover between Agents.

**Main document flow:**

1.  **PRD (Product Requirements Document):** Produced by PM/PO, describes the product's business requirements and goals.
2.  **FRD (Functional Requirements Document):** Written by SA based on PRD, refined into specific User Stories and functional specifications. At this stage, BA conducts stakeholder validation and human-AI collaboration confirmation, keeping only the latest version to reflect current requirements.
3.  **SRD (System Requirements Document):** Written by SD based on FRD, contains technical implementation details such as Use Cases, API Schema, database structures, etc., serving as the basis for development and testing.
4.  **API Specification Document:** **Mandatory output** when the system contains APIs, each API has its own detailed specification document, strictly following standard templates, and establishing complete traceability with requirements documents.

This document-centric approach ensures that every stage of the development process has clear records and basis, from `DESIGN` -> `IMPLEMENT` -> `TEST` -> `MAINTAIN`.

### 🔄 Framework Operation Mechanism

The AISDLC framework operates through the following collaborative process:

```mermaid
graph TD
    A[User Input<br/>Screenshots/Text/Requirements] --> B[Prompt Templates]
    B --> C[Trigger Workflow]
    C --> D{Workflow<br/>Dispatches Agents}
    D --> E[SA Agent]
    D --> F[BA Agent]
    D --> G[SD Agent]
    D --> H[QA Agent]
    E --> I[Use Document Templates]
    F --> I
    G --> I
    H --> I
    I --> J[Produce Standard Documents<br/>PRD/FRD/SRD/AT]
    J --> K[Traceability Chain Verification]
    K --> L[Deliver Results]
```

**Core Process Description:**

1. **User Trigger**: Submit requirements through Prompt templates (screenshots, text, or mixed input)
2. **Workflow Activation**: Automatically select the corresponding Workflow based on requirement type
3. **Agent Collaboration**: Workflow dispatches related Agents to work collaboratively
4. **Document Production**: Agents use standard templates to generate standardized documents
5. **Quality Assurance**: Multi-layer verification mechanisms ensure document consistency and accuracy

**Detailed flowcharts refer to:**
- [Agent Collaboration Mode](./agent/README.md#agent-collaboration-mode)
- [Workflow Processes](./workflow/README.md)

## 🚀 Quick Workflow Selection Guide

| What You Have | What You Want | Which Workflow |
|--------------|---------------|----------------|
| Screenshots/Ideas | Requirements Analysis Report | [Unified Requirements Extraction](./prompts/workflow-prompts/1-requirements-extraction.md) |
| Requirements Report | Formal PRD/FRD | [Requirements Validation & Documentation](./prompts/workflow-prompts/2-validation-documentation.md) |
| PRD/FRD | Development Specifications | [User Story & System Design](./prompts/workflow-prompts/3-user-story-design.md) |
| Existing Requirements | Modify Requirements | [Requirements Change Management](./prompts/workflow-prompts/4-requirements-change.md) |
| SRD Document | API Specifications | [API Specification Generation & Update](./prompts/workflow-prompts/5-api-specification.md) |
| Project Documents | Inspection Report | [Document Consistency Check](./prompts/workflow-prompts/6-consistency-check.md) |
| SRD Missing Interaction Flow | Frontend-Backend Design | [Frontend-Backend Interaction Analysis](./prompts/workflow-prompts/7-interaction-analysis.md) |
| Want to Use TDD for Single Feature | Test-Driven Implementation | [TDD Development Workflow 🆕](./prompts/workflow-prompts/8-tdd-development.md) |

Complete Workflow list and detailed descriptions refer to: **[Workflow Overview](./workflow/README.md)**

---

## 🛡️ AI Hallucination Protection Mechanism (2025-09 Major Update)

The AISDLC framework has built-in comprehensive AI hallucination protection mechanisms to ensure accuracy and controllability in the development process:
**Quality Benefits**: 90% reduction in AI errors, 100% document consistency, complete human control
Detailed description refer to: [TDD Workflow Documentation](./workflow/tdd-feature-development-workflow.md)

### 📚 Related Resources
- **[Workflow Overview](./workflow/README.md)** - Complete Workflow Guide
- **[Workflow Prompts](./prompts/workflow-prompts/)** - 8 Trigger Templates
- **[Quick Start Guide](./prompts/START.md)** - First-time User Guide
- **[Usage Examples](./prompts/EXAMPLES.md)** - Practical Application Examples Collection


## 🎯 Core Workflows

### Requirements Management
- **[Requirements Change Management](./workflow/requirements-change-management/requirements-change-management.md)** - Traceability chain analysis, impact assessment, 6-stage collaboration
- **[Requirements Traceability Analysis](./workflow/requirement-traceability-analysis.md)** - PRD → FRD → SRD → AT completeness verification

### Development Collaboration
- **[Frontend-Backend Interaction Analysis](./workflow/frontend-backend-interaction-analysis.md)** - Sequence diagram generation, state synchronization, API timing
- **[TDD Development](./workflow/tdd-feature-development-workflow.md)** - Zero speculation, specification compliance, test management
- **[API Specification Management](./workflow/api-specification-generation.md)** - One API one document, bidirectional traceability chain
- **[Document Consistency Check](./workflow/document-consistency-check.md)** - Comprehensive check, priority grading

**Complete List**: [Workflow Overview](./workflow/README.md)

## 📖 Advanced Topics

- **[Multi-Repository Collaboration](./INTEGRATION_GUIDE.md#multi-repository-collaboration)** - Git Submodule Management Guide
- **[Agent Detailed Description](./agent/README.md)** - All Agent role definitions and configurations
- **[Document Templates](./docs_template/README.md)** - PRD, FRD, SRD and other standard templates
- **[General Security Inspection Rules Library](./agent/general/README.md)** - Key inventory/Secure code guidelines/Threat modeling (rules)

## 🧰 General Security Inspection Rules Library (`agent/general/rules/`)

This project includes a reusable "General Inspection Rules Library" to assist with:
- **Key/Certificate Inventory and Leak Evidence Scanning**
- **Secure Code and Configuration Guidelines Inspection**
- **Threat Modeling (STRIDE / OWASP Top 10) Exercise and Inspection**

### 1) Key Inventory and Evidence Scanning (`key_rules/`)

- **Rules Library**: `agent/general/rules/key_rules/CHECK_KEY_RULES.md` (Defines patterns for Scanner to find)
- **Inventory Checklist**: `agent/general/rules/key_rules/KEY_INVENTORY.md` (Owner fills Ground Truth)
- **Quick Prompt**: `agent/general/rules/key_rules/key_inventory_prompt.md`
- **Recommended Output**: `key_invetory_report.md` (Evidence list/report)

### 2) Secure Code and Configuration Guidelines (`code_security/`)

- **Secure Code Guidelines**: `agent/general/rules/code_security/secure_code_guidline.md`
- **Account/Password Design Guidelines**: `agent/general/rules/code_security/design_account_guidline.md`
- **Quick Prompt**: `agent/general/rules/code_security/code_security_prompt.md`
- **Recommended Output**: `check_secure_report.md`

### 3) Threat Modeling (`threat_model/`)

- **Checklist**: `agent/general/rules/threat_model/SOFTWARE_THREAT_CHECKLIST.md`
- **Interactive Exercise Prompt (Step-by-step)**: `agent/general/rules/threat_model/SOFTWARE_THREAT_PROMPT.md`
- **Quick Version Prompt (Design Phase)**: `agent/general/rules/threat_model/SOFTWARE_THREAT_SD_PROMPT.md`

---

## 📚 Further Reading

- **[AI Collaboration Framework Comparison Reference](./AI_Collaboration_Frameworks_Reference.md)** - Quick comparison guide for AI collaboration frameworks (AISDLC, Spec-Kit, OpenSpec, BMAD-METHOD)
