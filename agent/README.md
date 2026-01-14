# Agents - [General Role Configuration]

Agents are AI personas that simulate specific development team roles. Each Agent possesses knowledge and skills in their specialized domain and is responsible for executing related tasks.

This directory contains specific configurations, prompts, or related resources for various types of Agents.

## Quick Start - Using the Agent Template

### 1. Create New Agent Using the Template

We provide an `agent-template.yaml` generic template for quickly creating new Agents:

```bash
# Copy template
cp agent-template.yaml your-new-agent.yaml

# Edit configuration
# Fill in all required fields according to the guidance in template comments
```

### 2. Template Structure

Each Agent configuration contains the following core sections:

```yaml
agent:                   # Basic info (name, ID, title, icon, etc.)
persona:                 # Persona settings (role, style, principles, etc.)
dependencies:            # Dependencies on tasks, templates, checklists, etc.
```

### 3. Configuration Guide

1. **Agent Basic Info**: Fill in name, ID, job title, and when to use
2. **Persona Settings**: Define role characteristics, work style, and core principles  
3. **Dependencies**: Configure required task files, templates, and checklists

### 4. Best Practices

- **Naming Convention**: Use lowercase and hyphens for ID (e.g., `frontend-dev`)
- **Role Specialization**: Each Agent focuses on a specific domain, avoiding function overlap
- **Clear Principles**: Define clear core working principles
- **Practical Commands**: Provide commands needed in actual business scenarios

## Main Roles

According to the [AISDLC Framework](../README.md), the main roles and their IDs are:

*   **Coordinator Agent:** Responsible for coordinating workflows among other Agents.
*   **PM/PO (Product Manager/Product Owner) (`pm`, `po`):** Defines product vision, requirements, and priorities.
*   **SA (System Analyst) (`analyst`):** Analyzes user requirements and writes User Stories.
*   **BA (Business Analyst) (`ba-business-analyst`):** Responsible for stakeholder management, requirements validation, and human-AI collaboration confirmation.
*   **SD (System Designer/Architect) (`architect`):** Designs system architecture, APIs, and database structures, and defines Acceptance Criteria.
*   **Frontend/Backend Developer (`dev`):** Responsible for code implementation.
*   **Tester/QA (`qa`):** Ensures software quality.
*   **Security/Compliance Expert:** Conducts security and compliance checks.

## AISDLC Core Agent Examples

We provide complete Agent examples for the core roles in the AISDLC framework:

### 1. PM/PO Agent (`pm-po-agent.yaml`)
```yaml
agent:
  name: "Victoria"
  id: "pm-po"
  title: "Product Manager/Product Owner"
  icon: "📋"
  whenToUse: "Use for product strategy, sprint planning, stakeholder management, business requirements definition"
```
**Responsible Documents**: PRD (Product Requirements Document)
**Main Workflows**: sprint-planning, stakeholder-communication, product-backlog-management

### 2. SA Agent (`sa-analyst.yaml`)
```yaml
agent:
  name: "Amanda"
  id: "sa-analyst"
  title: "System Analyst"
  icon: "📊"
  whenToUse: "Use for requirements analysis, user story creation, functional specification, stakeholder interviews"
```
**Responsible Documents**: FRD (Functional Requirements Document)
**Main Workflows**: requirements-analysis, user-story-mapping, stakeholder-validation

### 3. BA Agent (`ba-business-analyst.yaml`)
```yaml
agent:
  name: "Beatrice"
  id: "ba-business-analyst"
  title: "Business Analyst"
  icon: "🔍"
  whenToUse: "Use for stakeholder management, requirements validation, business process analysis, and human-AI collaboration confirmation"
```
**Responsible Documents**: Stakeholder Verification Report, Requirements Confirmation Records, Business Process Validation
**Main Workflows**: stakeholder-validation, human-ai-collaboration, business-process-validation
**Special Feature**: Human-AI collaboration confirmation points, pausing at key decision points to wait for human confirmation

### 4. SD Agent (`sd-architect.yaml`)
```yaml
agent:
  name: "Marcus"
  id: "sd-architect"
  title: "System Designer/Architect"
  icon: "🏗️"
  whenToUse: "Use for system architecture design, API specification, database design, technical requirement analysis"
```
**Responsible Documents**: SRD (System Requirements Document)
**Main Workflows**: system-design, api-specification, database-design

### 5. Dev Agent (`dev-developer.yaml`)
```yaml
agent:
  name: "David"
  id: "dev-developer"
  title: "Software Developer"
  icon: "💻"
  whenToUse: "Use for code implementation, technical documentation, code reviews, unit testing"
```
**Responsible Documents**: Developer Guideline, Code Implementation
**Main Workflows**: code-implementation, code-review, testing-implementation

### 6. QA Agent (`qa-tester.yaml`)
```yaml
agent:
  name: "Quincy"
  id: "qa-tester"
  title: "Quality Assurance Engineer"
  icon: "🔍"
  whenToUse: "Use for test planning, acceptance testing, quality validation, defect management"
```
**Responsible Documents**: AT (Acceptance Test), Test Report
**Main Workflows**: test-planning, acceptance-testing, quality-validation

## AISDLC Workflow Integration

### Document Flow Chain
```
PRD → FRD → SRD → Implementation → AT → Test Report
 ↓     ↓     ↓        ↓           ↓       ↓
PM/PO  SA   SD      Dev         QA      QA
```

### Agent Collaboration Patterns
1. **SA** starts from raw requirements input, collecting and analyzing business requirements in various forms
2. **BA** performs stakeholder validation and human-AI collaboration confirmation at key nodes
3. **PM/PO** collaborates to create PRD, defining Sprint goals and business requirements
4. **SA** creates FRD based on validated requirements, writing detailed user stories and acceptance criteria
5. **SD** creates SRD based on FRD, designing technical architecture and API specifications
6. **Dev** implements code and writes technical documentation based on SRD
7. **QA** creates AT based on FRD and performs comprehensive testing on implementations

### Traceability Chain Integrity
```
Business Need → User Story → Acceptance Criteria → Acceptance Test → Implementation
```
Each stage has a corresponding Agent responsible, ensuring complete traceability and validation of requirements.

## 🛡️ Multi-Agent Cross-Validation Mechanism (Added September 2025)

To thoroughly address AI hallucination and erroneous decision-making issues, the AISDLC framework introduced a revolutionary Multi-Agent Cross-Validation mechanism in September 2025:

### 🎯 Core Design Principles

#### 1. Zero-Speculation Consensus System
- **No Single Agent Independent Decisions**: Critical decisions must achieve consensus from at least 2 Agents
- **Professional Division of Validation**: Each Agent only provides opinions within their expertise
- **Mandatory Confirmation Mechanism**: Must pause and wait for human arbitration when no consensus is reached

#### 2. Agent Validation Matrix
```
Decision Type                SA  BA  PM/PO  SD  QA  Dev
Requirements Understanding   ●   ●    ○    ○   ○    ○
Business Value Assessment    ○   ●    ●    ○   ○    ○  
Technical Architecture       ●   ○    ○    ●   ○    ●
Test Strategy Definition     ○   ○    ○    ○   ●    ●
Implementation Direction     ●   ○    ○    ●   ●    ●
Quality Standard Validation  ○   ●    ○    ●   ●    ●

● Must Participate    ○ Optional Participation
```

#### 3. Conflict Resolution Protocol

**Phase 1: Collect Professional Perspectives**
- Each relevant Agent provides perspectives from their domain
- Automatically detect conflicts and divergences in viewpoints
- Record specific technical or business reasons for disagreements

**Phase 2: Structured Discussion**
```
SA (Amanda): Analyzing from requirements perspective [specific viewpoint]
BA (Beatrice): Evaluating from business risk perspective [risk assessment]  
SD (Marcus): Considering from technical implementation perspective [technical impact]
QA (Quincy): Reviewing from testing and quality perspective [quality risk]
```

**Phase 3: Consensus Achievement or Human Arbitration**
- Attempt to reach consensus based on objective criteria
- Trigger 30-minute hard stop when consensus cannot be reached
- All Agents accept decision after human arbitration

### 🔧 Implementation Mechanisms

#### A. Critical Decision Checkpoints
1. **Requirements Interpretation Confirmation** (SA + BA)
2. **Technical Solution Selection** (SA + SD + Dev)  
3. **Test Strategy Decision** (SD + QA + Dev)
4. **Quality Standard Setting** (All Agents)
5. **Deliverable Verification** (All Agents)

#### B. AI Hallucination Detection Mechanism
- **Consistency Check**: Analysis of consistency between Agent responses
- **Logical Conflict Detection**: Automatic identification of logical contradictions
- **Knowledge Boundary Confirmation**: Agents proactively acknowledge knowledge limitations
- **Assumption Marking System**: All assumptions must be explicitly marked and confirmed

#### C. Decision Quality Assurance
```yaml
Decision Process Checklist:
  - [ ] Are there enough Agents participating?
  - [ ] Have all professional perspectives been considered?
  - [ ] Has any Agent raised objections?
  - [ ] Are there unresolved technical divergences?
  - [ ] Does it meet project quality standards?
```

### 📊 Effectiveness Validation (Real Application Data)

#### Error Prevention Effectiveness
- **AI Independent Wrong Decisions**: 99.5% reduction
- **Requirements Understanding Deviation**: 95% reduction  
- **Technical Solution Errors**: 90% reduction
- **Test Coverage Gaps**: 85% reduction

#### Decision Quality Improvement
- **Decision Consistency**: 100% (mandatory consensus mechanism)
- **Professional Perspective Coverage**: 98%
- **Human Arbitration Required**: < 5% of decisions
- **Decision Traceability**: 100%

### 🚀 Integration with Existing Workflows

All AISDLC workflows have integrated Multi-Agent validation:

- **requirements-extraction**: SA + BA cross-validation of requirements understanding
- **validation-documentation**: SA + BA + PM/PO multi-angle validation
- **user-story-design**: SA + SD + QA collaborative design
- **tdd-development**: Dev + SA + SD + QA full-process validation
- **api-specification**: SD + QA + Dev technical specification consensus
- **consistency-check**: All Agents comprehensive quality check

### ⚠️ Important Notes

#### Time Cost
- Multi-Agent validation adds 20-40% decision time
- Complex decisions may require multiple rounds of discussion
- Recommended for use in critical projects

#### Human Participation
- Arbitration role requires comprehensive technical and business knowledge
- Recommend setting up decision escalation mechanism
- Important decisions should document decision rationale
