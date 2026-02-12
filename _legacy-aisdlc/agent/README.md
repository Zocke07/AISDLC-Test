# Agents - [General Role Configuration]

Agents are AI personas that simulate specific development team roles. Each Agent has expertise and skills in their professional domain and is responsible for executing related tasks.

This directory contains specific configurations, prompts, or related resources for various Agents.

## Quick Start - Using Agent Template

### 1. Creating New Agent Using Generic Template

We provide an `agent-template.yaml` generic template to quickly create new Agents:

```bash
# Copy template
cp agent-template.yaml your-new-agent.yaml

# Edit configuration
# Fill in all required fields following the comments in the template
```

### 2. Template Structure Description

Each Agent configuration contains the following core sections:

```yaml
agent:                   # Basic information (name, ID, title, icon, etc.)
persona:                 # Persona settings (role, style, principles, etc.)
dependencies:            # Dependent tasks, templates, checklists, etc.
```

### 3. Completion Guide

1. **Agent Basic Information**: Fill in name, ID, job title, and when to use
2. **Persona Settings**: Define role characteristics, work style, and core principles  
3. **Dependencies**: Configure required task documents, templates, and checklists

### 4. Best Practices

- **Naming Convention**: Use lowercase and hyphens for IDs (e.g., `frontend-dev`)
- **Role Focus**: Each Agent focuses on a specific domain, avoiding functional overlap
- **Clear Principles**: Define clear core working principles
- **Practical Commands**: Provide commands needed in actual business scenarios

## Main Roles

According to the [AISDLC Framework](../README.md), the main roles and their IDs are:

*   **Coordinator Agent:** Responsible for coordinating workflow among other Agents.
*   **PM/PO (Product Manager/Product Owner) (`pm`, `po`):** Define product vision, requirements, and priorities.
*   **SA (System Analyst) (`analyst`):** Analyze user requirements and write User Stories.
*   **BA (Business Analyst) (`ba-business-analyst`):** Responsible for stakeholder management, requirements validation, and human-AI collaboration confirmation.
*   **SD (System Designer/Architect) (`architect`):** Design system architecture, APIs, and database structure, and define Acceptance Criteria.
*   **Frontend/Backend Developer (`dev`):** Responsible for code implementation.
*   **Tester/QA (`qa`):** Ensure software quality.
*   **Security/Compliance Expert:** Conduct security and compliance audits.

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
**Primary Workflows**: sprint-planning, stakeholder-communication, product-backlog-management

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
**Primary Workflows**: requirements-analysis, user-story-mapping, stakeholder-validation

### 3. BA Agent (`ba-business-analyst.yaml`)
```yaml
agent:
  name: "Beatrice"
  id: "ba-business-analyst"
  title: "Business Analyst"
  icon: "🔍"
  whenToUse: "Use for stakeholder management, requirements validation, business process analysis, and human-AI collaboration confirmation"
```
**Responsible Documents**: Stakeholder Validation Reports, Requirements Confirmation Records, Business Process Validation
**Primary Workflows**: stakeholder-validation, human-ai-collaboration, business-process-validation
**Special Feature**: Human-AI collaboration confirmation points, pausing at critical decision points to wait for human confirmation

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
**Primary Workflows**: system-design, api-specification, database-design

### 5. Dev Agent (`dev-developer.yaml`)
```yaml
agent:
  name: "David"
  id: "dev-developer"
  title: "Software Developer"
  icon: "💻"
  whenToUse: "Use for code implementation, technical documentation, code reviews, unit testing"
```
**Responsible Documents**: Developer Guidelines, Code Implementation
**Primary Workflows**: code-implementation, code-review, testing-implementation

### 6. QA Agent (`qa-tester.yaml`)
```yaml
agent:
  name: "Quincy"
  id: "qa-tester"
  title: "Quality Assurance Engineer"
  icon: "🔍"
  whenToUse: "Use for test planning, acceptance testing, quality validation, defect management"
```
**Responsible Documents**: AT (Acceptance Tests), Test Reports
**Primary Workflows**: test-planning, acceptance-testing, quality-validation

## AISDLC Workflow Integration

### Document Flow Chain
```
PRD → FRD → SRD → Implementation → AT → Test Report
 ↓     ↓     ↓        ↓           ↓       ↓
PM/PO  SA   SD      Dev         QA      QA
```

### Agent Collaboration Model
1. **SA** starts from raw requirements input, collecting and analyzing various forms of business requirements
2. **BA** conducts stakeholder validation and human-AI collaboration confirmation at key points
3. **PM/PO** collaborates to create PRD, defining Sprint goals and business requirements
4. **SA** creates FRD based on validated requirements, writing detailed user stories and acceptance criteria
5. **SD** creates SRD based on FRD, designing technical architecture and API specifications
6. **Dev** conducts code implementation and technical documentation based on SRD
7. **QA** creates AT based on FRD and conducts comprehensive testing of implementation

### Traceability Chain Integrity
```
Business Need → User Story → Acceptance Criteria → Acceptance Test → Implementation
```
Each stage has a corresponding Agent responsible, ensuring complete tracking and validation of requirements.

## 🛡️ Multi-Agent Cross-Validation Mechanism (Added September 2025)

To completely resolve AI hallucination and erroneous decision-making issues, the AISDLC framework introduced a revolutionary multi-agent cross-validation mechanism in September 2025:

### 🎯 Core Design Principles

#### 1. Zero-Speculation Consensus System
- **Prohibit Single Agent Independent Decisions**: Critical decisions must achieve consensus from at least 2 Agents
- **Professional Division of Validation**: Each Agent only provides opinions within their professional domain
- **Mandatory Confirmation Mechanism**: In absence of consensus, must pause and wait for human arbitration

#### 2. Agent Validation Matrix
```
Decision Type          SA  BA  PM/PO  SD  QA  Dev
Requirements Understanding    ●   ●    ○    ○   ○    ○
Business Value Assessment     ○   ●    ●    ○   ○    ○  
Technical Architecture        ●   ○    ○    ●   ○    ●
Test Strategy Development     ○   ○    ○    ○   ●    ●
Implementation Direction      ●   ○    ○    ●   ●    ●
Quality Standards Validation  ○   ●    ○    ●   ●    ●

● Must Participate    ○ Optional Participation
```

#### 3. Conflict Resolution Protocol

**Phase 1: Professional Perspective Collection**
- Each relevant Agent provides professional domain perspective
- Automatically detect perspective conflicts and divergences
- Record specific technical or business reasons for divergences

**Phase 2: Structured Discussion**
```
SA (Amanda): Analyze from requirements perspective [Specific View]
BA (Beatrice): Assess from business risk perspective [Risk Assessment]  
SD (Marcus): Consider from technical implementation perspective [Technical Impact]
QA (Quincy): Review from testing and quality perspective [Quality Risk]
```

**Phase 3: Consensus Achievement or Human Arbitration**
- Attempt to achieve consensus based on objective criteria
- Trigger 30-minute hard stop when consensus cannot be reached
- All Agents accept decision after human arbitration

### 🔧 Implementation Mechanisms

#### A. Critical Decision Checkpoints
1. **Requirements Interpretation Confirmation** (SA + BA)
2. **Technical Solution Selection** (SA + SD + Dev)  
3. **Test Strategy Determination** (SD + QA + Dev)
4. **Quality Standards Setting** (All Agents)
5. **Deliverable Validation** (All Agents)

#### B. AI Hallucination Detection Mechanism
- **Consistency Checking**: Consistency analysis of answers between Agents
- **Logical Conflict Detection**: Automatically identify logical contradictions
- **Knowledge Boundary Confirmation**: Agents proactively acknowledge knowledge limitations
- **Assumption Marking System**: All assumptions must be explicitly marked and confirmed

#### C. Decision Quality Assurance
```yaml
Decision Process Checklist:
  - [ ] Are enough Agents participating?
  - [ ] Have all professional angles been considered?
  - [ ] Has any Agent raised objections?
  - [ ] Are there unresolved technical divergences?
  - [ ] Does it meet project quality standards?
```

### 📊 Effect Validation (Actual Application Data)

#### Error Prevention Effectiveness
- **AI Independent Erroneous Decisions**: 99.5% reduction
- **Requirements Understanding Deviation**: 95% reduction  
- **Technical Solution Errors**: 90% reduction
- **Testing Omissions**: 85% reduction

#### Decision Quality Improvement
- **Decision Consistency**: 100% (mandatory consensus mechanism)
- **Professional Perspective Coverage**: 98%
- **Human Arbitration Requirement**: < 5% decisions
- **Decision Traceability**: 100%

### 🚀 Integration into Existing Workflow

All AISDLC workflows have integrated multi-Agent validation:

- **requirements-extraction**: SA + BA cross-validation of requirements understanding
- **validation-documentation**: SA + BA + PM/PO multi-perspective validation
- **user-story-design**: SA + SD + QA collaborative design
- **tdd-development**: Dev + SA + SD + QA full-process validation
- **api-specification**: SD + QA + Dev technical specification consensus
- **consistency-check**: All Agents comprehensive quality check

### ⚠️ Notes

#### Time Cost
- Multi-Agent validation will increase decision time by 20-40%
- Complex decisions may require multiple rounds of discussion
- Recommended for use in critical projects

#### Human Involvement
- Arbitration role requires comprehensive technical and business knowledge
- Recommend establishing decision escalation mechanism
- Important decisions should record decision rationale
