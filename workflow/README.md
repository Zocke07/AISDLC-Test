# Workflows - [Standard Processes]

## 🎯 One-Minute Guide to Choosing the Right Workflow

### Simplest Selection Method

| Your Current Situation | Recommended Workflow |
|------------------------|----------------------|
| 📸 **Have screenshots/ideas to analyze** | [Requirements Extraction](unified-requirements-extraction/unified-requirements-extraction.md) |
| 📋 **Have requirements, need formal documents** | [Requirements Validation](requirements-validation-and-documentation.md) |
| 🚀 **Have documents, need development specs** | [Design Planning](user-story-and-design.md) |
| 💻 **Verbal requirements for development** | [Requirements Traceability Analysis](requirement-traceability-analysis.md) 🆕 |
| ⚡ **Need TDD for feature development** | [TDD Development Workflow](tdd-feature-development-workflow.md) 🆕 |
| 🔄 **Modifying existing features** | [Change Management](requirements-change-management/requirements-change-management.md) |
| ✅ **Check document quality** | [Quality Check](document-consistency-check.md) |
| 🔌 **Need API specifications** | [API Generation](api-specification-generation.md) |
| 🔄 **Supplement frontend-backend interaction** | [Interaction Analysis](frontend-backend-interaction-analysis.md) |

### 🚀 Three Simple Entry Points (Recommended for Beginners)

Not sure which to use? Use these three universal choices:

1. **🎯 Starting a New Project**: From scratch → Use "Requirements Extraction" → "Requirements Validation" → "Design Planning" in sequence
2. **🔄 Modifying Existing Project**: Need changes → Use "Change Management"
3. **✅ Quality Assurance**: Uncertain about quality → Use "Quality Check"

---

Workflows are a series of reusable standardized processes that Agents can execute based on the current Task needs. LLMs can evaluate the current context and suggest appropriate Workflows for Agents.

This directory contains various general workflow scripts or guides defined in the AISDLC framework.

## Quick Start - Using the Workflow Template

### 1. Create New Workflow Using the Template

We provide a `workflow-template.md` generic template for quickly creating new workflows:

```bash
# Copy template
cp workflow-template.md your-new-workflow.md

# Edit configuration
# Fill in all required sections according to the guidance in template comments
```

### 2. Workflow Template Structure

Each Workflow configuration contains the following core sections:

```markdown
## Workflow Basic Info      # Name, description, applicable scenarios, trigger conditions
## Roles and Responsibilities  # Primary Owner, Participants, Reviewers
## Input and Prerequisites   # Required documents, prerequisites, required resources
## Execution Steps          # Detailed steps, checkpoints, quality standards
## Output and Deliverables  # Deliverables, delivery standards, acceptance conditions
## Collaboration and Integration  # Relationships with other workflows and agents
## Quality Control and Monitoring  # Quality checkpoints, risk control, success metrics
```

### 3. Steps to Create a Workflow

1. **Define Basic Info**: Clarify the workflow's purpose, applicable scenarios, and trigger conditions
2. **Assign Role Responsibilities**: Specify primary owner, participants, and reviewers
3. **Plan Execution Steps**: Design detailed execution steps and checkpoints
4. **Define Delivery Standards**: Clarify outputs and acceptance conditions
5. **Establish Collaboration Relationships**: Define integration with other workflows and agents
6. **Set Up Quality Control**: Establish checkpoints, risk control, and success metrics

### 4. Best Practices

- **Specific and Executable**: Every step should be specific and actionable
- **Clear Roles**: Clearly define each role's responsibilities and participation level
- **Quality-Oriented**: Establish sufficient checkpoints and acceptance standards
- **Collaboration-Friendly**: Consider integration with other AISDLC components

## AISDLC Core Workflow Architecture

The AISDLC framework adopts a streamlined and efficient Workflow design, covering the complete process from requirements input, analysis validation, system design, interaction analysis to quality assurance through 9 core workflows:

## 🎯 Core Workflows (Implemented)

### 1. 📱 Unified Requirements Extraction (unified-requirements-extraction/unified-requirements-extraction.md)
**Applicable Scenarios**: Initial requirements analysis flow supporting multiple input formats
- **Input Types**: Plain text, screenshots only (PPT/Figma), screenshots + text, mixed input
- **Core Features**: Intelligent screenshot analysis, "ask when uncertain" principle, enhanced human-AI collaboration
- **Key Capabilities**:
  - Single screenshot → Infer complete functional modules
  - Multiple screenshots → Identify relationships (related flows/independent requirements)
  - Intelligent missing information identification and proactive inquiry
  - 4 mandatory human-AI confirmation points ensuring understanding accuracy

### 2. ✅ Requirements Validation and Documentation (requirements-validation-and-documentation.md)
**Applicable Scenarios**: Deep validation of requirements and generation of standard PRD/FRD documents
- **Validation Levels**: Requirements completeness → Business logic → Technical feasibility → Priority ranking
- **Core Features**: Layered validation mechanism, multi-Agent collaborative validation, human decision confirmation
- **Key Capabilities**:
  - Systematic requirements completeness check
  - Business process and value validation
  - Technical feasibility pre-assessment
  - Generate formal documents conforming to AISDLC standards

### 3. 📋 User Story and System Design (user-story-and-design.md)  
**Applicable Scenarios**: Transform validated requirements into executable implementation plans
- **Output Content**: Epic decomposition, User Stories, Acceptance Criteria, SRD documents, Development plans
- **Core Features**: User value orientation, technical implementation feasibility, complete development guidance
- **Key Capabilities**:
  - Standardized conversion of requirements → User Stories
  - Detailed acceptance criteria definition (Given-When-Then)
  - System architecture and API design
  - Executable development plan formulation

### 4. 🔄 Requirements Change Management (requirements-change-management/requirements-change-management.md)
**Applicable Scenarios**: Handle change requests to existing requirements, ensuring consistency in document updates
- **Input Types**: Text change requirements, screenshot changes, mixed input change requests
- **Core Features**: Traceability chain integrity, 6-phase human-AI collaboration, multi-dimensional impact analysis
- **Key Capabilities**:
  - PRD → FRD → SRD → AT complete traceability chain impact analysis
  - Multi-Agent collaborative assessment (SA, BA, PM/PO, SD, QA)
  - 6 human-AI collaboration confirmation points ensuring accurate change understanding
  - Document consistency verification and contradiction detection
  - Complete change records and decision tracking

### 5. 📋 API Specification Generation and Update (api-specification-generation.md)
**Applicable Scenarios**: Ensure every API has complete and standardized specification documents
- **Input Sources**: SRD documents, related User Stories, Acceptance Criteria, Acceptance Tests
- **Core Features**: One API one independent file, strict template compliance, bidirectional traceability tracking
- **Key Capabilities**:
  - Auto-scan SRD to identify API definitions and specification completeness
  - Extract requirements info from User Story/AC/AT to generate API specifications
  - Generate independent specification file for each API (API_[Module]_[Endpoint].md)
  - Establish bidirectional association and traceability chain between API documents and SRD
  - API index management and document quality verification mechanism

### 6. ✅ Document Consistency Check (document-consistency-check.md)
**Applicable Scenarios**: Ensure all project documents maintain high consistency and complete traceability chains
- **Input Sources**: All project documents (PRD, FRD, SRD, API specifications, AT, etc.)
- **Core Features**: Comprehensive check, systematic verification, quality quantitative assessment, repair guidance
- **Key Capabilities**:
  - Requirements traceability chain integrity verification (PRD→FRD→SRD→API→AT)
  - Cross-reference and internal link validity check
  - Content description consistency deep analysis
  - Format standard compliance verification
  - Generate detailed quality reports and repair suggestions

### 7. 🔄 Frontend-Backend Interaction Analysis (frontend-backend-interaction-analysis.md)
**Applicable Scenarios**: Supplement and enhance frontend-backend collaboration flow descriptions in SRD documents
- **Input Sources**: Existing SRD documents, FRD documents, User Stories, API specification documents
- **Core Features**: Sequence diagram generation, state synchronization strategy, exception handling design, SRD enhancement
- **Key Capabilities**:
  - Generate Mermaid interaction sequence diagrams from business flows
  - Design API call timing and dependency relationships
  - Plan frontend state management and synchronization strategies
  - Refine exception handling and fault tolerance mechanisms
  - Update frontend-backend interaction flow sections in SRD documents

### 8. 📋 Requirements Traceability Analysis (requirement-traceability-analysis.md)
**Applicable Scenarios**: Precisely map user's verbal requirement descriptions to specific features in project documents
- **Input Sources**: User requirement descriptions, project document structure (PRD/FRD/SRD/AT)
- **Core Features**: Requirements mapping confirmation, complete traceability chain establishment, clear development scope definition
- **Key Capabilities**:
  - User requirements parsing and feature search mapping
  - PRD→FRD→SRD→AT complete traceability chain establishment
  - Multiple match handling and user confirmation mechanism
  - Clear development scope and deliverable definition
  - Build requirements traceability matrix and risk identification

### 9. ⚡ TDD Feature Development Workflow (tdd-feature-development-workflow.md)
**Applicable Scenarios**: Test-driven development for single features, ensuring code quality and specification compliance
- **Input Sources**: User Story, Acceptance Criteria, PRD/FRD/SRD documents
- **Core Features**: Complete TDD cycle, specification verification gates, test file lifecycle management
- **Key Capabilities**:
  - Requirements tracing and document verification (mandatory prerequisite)
  - Red→Green→Refactor complete cycle execution
  - 100% Acceptance Criteria coverage
  - Quality control and compliance check
  - AT test document preparation and test report generation

## 🤝 Supporting Documents

### Human-AI Collaboration Protocol (human-collaboration-protocol.md)
- **Standardized Human-AI Interaction Format**: Ensure consistency across all confirmation points
- **Proactive Inquiry Mechanism**: Define when Agents must seek human guidance
- **Collaboration Record Standards**: Complete decision process tracking
- **Quality Assurance Mechanism**: Continuous optimization of collaboration effectiveness

### Requirements Analysis Template (unified-requirements-extraction/templates/requirement-analysis-template.md)
- **Standardized Recording Format**: Unified requirements analysis result recording
- **Special Scenario Templates**: Dedicated templates for screenshots only, mixed input, etc.
- **Quality Checklist**: Ensure analysis process completeness
- **Traceability Information Management**: Establish complete traceability chains

## Workflow and Agent Integration

### Agent-Workflow Correspondence

| Agent Role | Primary Workflows Responsible | Workflows Participating In | Key Responsibilities |
|-----------|-------------------|------------------|----------|
| **SA Agent (Amanda)** | unified-requirements-extraction<br/>requirements-validation-and-documentation<br/>user-story-and-design<br/>requirement-traceability-analysis<br/>document-consistency-check | *Leads all core workflows* | Requirements understanding, document writing, human-AI collaboration coordination, requirements traceability matrix building, document consistency check coordination |
| **BA Agent (Beatrice)** | human-collaboration-protocol | unified-requirements-extraction<br/>requirements-validation-and-documentation | Human-AI collaboration confirmation, stakeholder validation |
| **PM/PO Agent (Victoria)** | Business value judgment | unified-requirements-extraction<br/>requirements-validation-and-documentation<br/>user-story-and-design<br/>requirement-traceability-analysis | PRD collaboration, priority confirmation, business value guidance, feature scope assessment |
| **SD Agent (Marcus)** | user-story-and-design (system design part)<br/>api-specification-generation<br/>frontend-backend-interaction-analysis<br/>document-consistency-check (technical content) | requirements-validation-and-documentation<br/>user-story-and-design<br/>api-specification-generation<br/>frontend-backend-interaction-analysis<br/>tdd-feature-development-workflow<br/>document-consistency-check | Technical feasibility assessment, system architecture design, SRD writing, API specification generation and maintenance, frontend-backend interaction flow design, code quality review, technical document consistency check |
| **Dev Agent** | tdd-feature-development-workflow | requirement-traceability-analysis<br/>tdd-feature-development-workflow | TDD development cycle execution, code quality assurance, development process coordination, technical implementation |
| **QA Agent (Quincy)** | Acceptance criteria definition<br/>document-consistency-check (test content) | user-story-and-design<br/>api-specification-generation<br/>tdd-feature-development-workflow<br/>requirement-traceability-analysis<br/>document-consistency-check | Test scenario identification, acceptance criteria testability verification, API specification testability confirmation, AT test document preparation, test report generation, test document consistency check |

### Collaboration Flow Chain

#### 🛣️ Best Path from Scratch

```mermaid
graph LR
    A[📱 Ideas/Screenshots] --> B[Requirements Extraction]
    B --> C[Requirements Validation]
    C --> D[Design Planning]
    D --> E[🎯 Start Development]

    F[🔄 Requirements Change] --> G[Change Management]
    G --> H[Quality Check]
    H --> E

    style A fill:#e1f5fe
    style E fill:#e8f5e8
    style F fill:#fff3e0
    style G fill:#ffecb3
    style H fill:#f3e5f5
```

#### Core Workflow Flow
```mermaid
graph TD
    A[Various Input Sources] --> B[Requirements Extraction]
    B --> C[Requirements Validation]
    C --> D[Design Planning]
    D --> E[Development Implementation]
    
    A1[Screenshots/Text/Mixed Input] --> B
    B1[Requirements Extraction Report] --> C
    C1[Formal PRD/FRD Documents] --> D
    D1[User Stories + SRD] --> E
```

#### Human-AI Collaboration Flow
```mermaid
graph TD
    F[Agent Analysis] --> G{Uncertain Content?}
    G -->|Yes| H[Proactively Ask Human]
    G -->|No| I[Continue Processing]
    H --> J[Human Confirmation]
    J --> K[Update Understanding]
    K --> I
    I --> L[Output Result]
```

#### Complete End-to-End Flow
```
Input → Extraction → Validation → Design → Development → Testing
 ↓        ↓           ↓          ↓         ↓           ↓
Screenshot Requirements  PRD    User    Code        AT
Text       Report      FRD    Story              Tests
```

## Document Flow Integration

Workflows are fully integrated with AISDLC's document-driven development flow:

### Core Document Flow
```
PRD → FRD → SRD → API Spec → Implementation → AT → Test Report
 ↓     ↓     ↓      ↓            ↓           ↓       ↓
PM/PO  SA   SD    SD(Required)  Dev         QA      QA
```

**API Specification Document Note**:
- **Mandatory Requirement**: When system includes APIs, must use [API Specification Template](../docs_template/srd/API_Specification_Template.md)
- As a required supplementary document to SRD, providing complete RESTful API specifications
- **Must Include**: Authentication mechanisms, request parameters, response formats, status codes, and other detailed specifications
- **Purpose**: Ensure frontend-backend development consistency, provide standard basis for API testing and integration

### Traceability Chain Support
```
Business Need → User Story → Acceptance Criteria → Acceptance Test → Implementation
```

Every Workflow ensures:
- **Clear Input Documents**: Clearly define required prerequisite documents
- **Standardized Output Documents**: Clearly specify output document types and quality requirements
- **Complete Traceability Chain**: Ensure requirements can be traced from business needs to implementation

## 🎯 Practical Application Scenarios

### Scenario 1: Requirements Analysis with Screenshots Only 
**Input**: 3 PPT screenshots (login page, list page, detail page)
```
1. SA Agent executes unified-requirements-extraction
   - Intelligently analyze UI elements and flow relationships in 3 screenshots
   - Infer core requirements like user authentication, data management
   - Verify understanding accuracy through 4 human-AI confirmation points
   - Output: Requirements Extraction Report, Human-AI Collaboration Records

2. SA Agent executes requirements-validation-and-documentation  
   - Deep validation of inferred requirements completeness
   - Assess technical feasibility and business value
   - Generate standard PRD and FRD documents
   - Output: Formal Requirements Documents, Validation Report

3. SA+SD Agent execute user-story-and-design
   - Convert to executable User Stories
   - Design system architecture and API specifications
   - Formulate development plan and resource allocation
   - Output: User Stories, SRD, Development Plan
```

### Scenario 2: New Feature Development with Mixed Input
**Input**: Figma design draft + business requirements text description
```
1. unified-requirements-extraction (SA leads)
   - Analyze interaction logic from Figma design draft
   - Integrate text requirements with visual design
   - Identify missing information and proactively inquire
   - Confirm requirements mapping relationships

2. requirements-validation-and-documentation (Multi-Agent collaboration)
   - SA: Requirements completeness validation
   - BA: Business process confirmation  
   - PM/PO: Business value assessment
   - SD: Technical feasibility analysis

3. user-story-and-design (SA+SD collaboration)
   - Build Epics and User Stories
   - Define Given-When-Then acceptance criteria
   - Design technical architecture and data models
   - Plan Sprint and release schedule
```

### Scenario 3: Requirements Changes and Iterative Optimization
**Input**: Existing feature screenshots + change requirements description
```
1. unified-requirements-extraction
   - Analyze existing features and change requirements
   - Identify impact scope and dependencies
   - Confirm change understanding through human-AI collaboration

2. requirements-validation-and-documentation
   - Assess impact of changes on existing system
   - Validate business value and technical feasibility of changes
   - Update related PRD/FRD documents

3. user-story-and-design  
   - Adjust related User Stories
   - Update system design and API specifications
   - Formulate incremental development plan
```

## 🔍 Featured Capabilities Showcase

### Intelligent Screenshot Analysis
- **Single Screenshot Deep Analysis**: Infer complete functional requirements and business logic from UI
- **Multiple Screenshot Relationship Identification**: Automatically determine if it's a complete flow or independent features
- **Missing Flow Supplementary Inference**: Infer possible missing pages and features based on screenshots

### Enhanced Human-AI Collaboration
- **Proactive Inquiry Mechanism**: Immediately ask when encountering uncertain content, avoiding erroneous speculation
- **Standardized Confirmation Format**: Unified option presentation and impact analysis
- **Complete Collaboration Records**: All decision processes traceable and reviewable

### Zero-Omission Validation System
- **Multi-Level Validation**: Completeness, business logic, technical feasibility, priority
- **Multi-Agent Collaboration**: Sufficient validation from various professional perspectives
- **Human Final Confirmation**: Human oversight at critical decision points

## 📁 Current Directory Structure

```
workflow/
├── README.md                                    # This document, system description and usage guide
├── workflow-template.md                         # Generic workflow creation template
│
├── 🎯 Core Workflows (Implemented - 9 total)
├── requirement-traceability-analysis.md         # Requirements traceability matrix analysis workflow
├── requirements-validation-and-documentation.md # Requirements validation and documentation workflow
├── user-story-and-design.md                     # User story and system design workflow
├── tdd-feature-development-workflow.md          # TDD feature development workflow
├── api-specification-generation.md              # API specification generation and update workflow
├── document-consistency-check.md                # Document consistency check workflow
├── frontend-backend-interaction-analysis.md     # Frontend-backend interaction analysis workflow
│
├── unified-requirements-extraction/             # Unified requirements extraction module
│   ├── unified-requirements-extraction.md       # Unified requirements extraction workflow
│   └── templates/
│       └── requirement-analysis-template.md     # Requirements analysis result recording template
│
├── requirements-change-management/              # Requirements change management module
│   ├── requirements-change-management.md        # Requirements change management workflow
│   └── templates/                               # Change management related templates
│       ├── Change_Request_Template.md
│       ├── Change_Impact_Analysis_Template.md
│       ├── Change_Approval_Record_Template.md
│       └── Change_History_Log_Template.md
│
└── 🤝 Supporting Documents
    └── human-collaboration-protocol.md          # Human-AI collaboration standard protocol
```

## 🎯 Key Features

### ✅ Implemented Features
- [x] **Multi-Input Support**: Complete coverage for screenshots only, text only, mixed input
- [x] **Intelligent Screenshot Analysis**: UI element recognition, flow inference, business logic analysis
- [x] **Enhanced Human-AI Collaboration**: 22+ confirmation points ensuring understanding accuracy
- [x] **"Ask When Uncertain"**: Proactive inquiry mechanism avoiding erroneous speculation
- [x] **Layered Validation System**: Comprehensive validation of completeness, business logic, technical feasibility
- [x] **Standardized Document Generation**: PRD/FRD/SRD/API specifications conforming to AISDLC standards
- [x] **Complete Traceability Chain**: Full traceability from input source to final implementation
- [x] **API Specification Automation**: Automatic scanning, generation, and updating of API specification files
- [x] **Document Consistency Assurance**: Systematic checking, quality assessment, repair guidance
- [x] **🆕 Implementation-Document Consistency Verification**: Mandatory retroactive verification of implementation-document consistency after development
- [x] **🆕 Intelligent Test File Management**: Standardized file naming, lifecycle tracking, automated cleanup

### 🔄 Workflow Advantages
1. **Streamlined and Efficient**: 9 core workflows covering complete requirements to implementation and maintenance process
2. **Zero-Omission Design**: Multi-level validation ensuring accurate and complete requirements understanding  
3. **Human-AI Collaboration**: Mandatory human confirmation at critical decision points, preventing independent AI speculation
4. **Standardized Output**: Unified document formats and quality standards
5. **Flexible Input**: Support for various input formats, especially optimized screenshot processing
6. **Complete API Specifications**: Ensure every API has standardized detailed specifications
7. **Quality Assurance**: Comprehensive document consistency checking and continuous improvement mechanism
8. **🆕 Consistency Guarantee**: Mandatory verification of complete implementation-document consistency after development
9. **🆕 Automated File Management**: Intelligent test file lifecycle management, keeping project organized

## ⚠️ Important Notes

### Human-AI Collaboration Requirements
1. **Mandatory Confirmation Points**: All points marked with 🔴 must wait for human confirmation
2. **No Speculation Allowed**: Agents must ask when encountering uncertain content, speculation is prohibited
3. **Complete Records**: All human-AI collaboration processes must be recorded in detail in requirement-analysis-template
4. **Decision Transparency**: Provide humans with sufficient analysis process and option impact analysis

### Quality Control Standards  
1. **Input Validation**: All input sources must undergo parsing validation and human confirmation
2. **Requirements Tracing**: Establish complete traceability chain from input source to final implementation
3. **Multi-Level Validation**: Comprehensive validation of completeness, business logic, technical feasibility
4. **Document Standards**: Strictly follow AISDLC PRD/FRD/SRD template formats

### Special Scenario Handling
1. **Screenshots Only Input**: Use special analysis templates, focus on inferring missing information
2. **Information Conflicts**: Record conflict content in detail, resolve through human-AI collaboration
3. **Complex Flows**: Break down into multiple confirmation points appropriately, avoiding information overload
4. **Change Requirements**: Maintain change records, assess impact on existing requirements

### Keys to Successful Implementation
1. **Clear Agent Responsibilities**: SA Agent leads, other Agents provide professional collaboration
2. **Sufficient Human Participation**: Critical decision points must have human confirmation participation
3. **Standardized Processes**: Strictly follow workflow steps, no skipping allowed
4. **Continuous Optimization**: Continuously optimize collaboration mechanisms based on actual usage effectiveness

---

## 🚀 Getting Started

### How to Trigger a Workflow

The AISDLC framework's workflows need to be triggered through appropriate prompts. We provide a complete prompt guide system:

#### 📖 Prompt Guide Location
Complete prompt usage guides are located in: **[`../prompts/`](../prompts/)** directory

#### 🎯 Ways to Trigger Workflows

**1. Single Workflow Trigger**
- Requirements Extraction: Use [`1-requirements-extraction.md`](../prompts/workflow-prompts/1-requirements-extraction.md)
- Validation Documentation: Use [`2-validation-documentation.md`](../prompts/workflow-prompts/2-validation-documentation.md)
- User Story Design: Use [`3-user-story-design.md`](../prompts/workflow-prompts/3-user-story-design.md)
- Requirements Change Management: Use [`4-requirements-change.md`](../prompts/workflow-prompts/4-requirements-change.md)
- API Specification Generation: Use [`5-api-specification.md`](../prompts/workflow-prompts/5-api-specification.md)
- Document Consistency Check: Use [`6-consistency-check.md`](../prompts/workflow-prompts/6-consistency-check.md)
- Frontend-Backend Interaction Analysis: Use [`7-interaction-analysis.md`](../prompts/workflow-prompts/7-interaction-analysis.md)
- TDD Development Workflow: Use [`8-tdd-development.md`](../prompts/workflow-prompts/8-tdd-development.md)

**Note**: `requirement-traceability-analysis` is an internal analysis workflow, automatically triggered by TDD development and other workflows, no manual execution needed.

**2. Step-by-Step Workflow Trigger (Recommended for Beginners)**

Use the following workflow prompts in sequence to complete the full process:
1. Requirements Extraction: Use [`1-requirements-extraction.md`](../prompts/workflow-prompts/1-requirements-extraction.md)
2. Requirements Validation: Use [`2-validation-documentation.md`](../prompts/workflow-prompts/2-validation-documentation.md)
3. Design Planning: Use [`3-user-story-design.md`](../prompts/workflow-prompts/3-user-story-design.md)
4. API Specification: Use [`5-api-specification.md`](../prompts/workflow-prompts/5-api-specification.md)

### Quick Start Process
1. **Select Appropriate Prompt**: Go to [`prompts/`](../prompts/) directory to select suitable template based on requirements
2. **Prepare Input Materials**: Screenshots, text descriptions, or mixed input
3. **Use Prompt to Trigger**: Fill in materials according to template and trigger corresponding workflow
4. **Cooperate with Human-AI Collaboration**: Provide accurate confirmation and clarification at confirmation points
5. **Validate Final Output**: Ensure generated documents meet development needs

### Prompt-Workflow Correspondence Table

| Workflow | Prompt Location | Applicable Situation | Output Documents |
|----------|------------|----------|---------|
| unified-requirements-extraction | [`1-requirements-extraction.md`](../prompts/workflow-prompts/1-requirements-extraction.md) | Have screenshots or requirements to analyze | Requirements Extraction Report |
| requirements-validation-and-documentation | [`2-validation-documentation.md`](../prompts/workflow-prompts/2-validation-documentation.md) | Requirements extracted, need validation and document generation | PRD/FRD Documents |
| user-story-and-design | [`3-user-story-design.md`](../prompts/workflow-prompts/3-user-story-design.md) | Have PRD/FRD, need development specifications | User Stories + SRD |
| requirements-change-management | [`4-requirements-change.md`](../prompts/workflow-prompts/4-requirements-change.md) | Existing requirements need changes | Change Analysis Report + Updated Documents |
| api-specification-generation | [`5-api-specification.md`](../prompts/workflow-prompts/5-api-specification.md) | API specifications need generation or update | API Specification Document Set + Index |
| document-consistency-check | [`6-consistency-check.md`](../prompts/workflow-prompts/6-consistency-check.md) | Check project document consistency | Consistency Check Report + Repair Suggestions |
| frontend-backend-interaction-analysis | [`7-interaction-analysis.md`](../prompts/workflow-prompts/7-interaction-analysis.md) | SRD needs supplementary interaction flow description | Updated SRD Document + Interaction Sequence Diagrams |
| tdd-feature-development | [`8-tdd-development.md`](../prompts/workflow-prompts/8-tdd-development.md) | Test-driven development for single feature | Test-Driven Implementation + Specification Compliance Verification |
| Step-by-Step Complete Process (first 5 workflows) | Use prompts 1-5 in sequence | Want to complete all steps at once | Complete Document Set + API Specifications |

### Contact and Support
- **Prompt Usage Questions**: Refer to [`prompts/START.md`](../prompts/START.md) and [`prompts/EXAMPLES.md`](../prompts/EXAMPLES.md)
- **Workflow Execution Questions**: Refer to quality checkpoints and common problem handling in each workflow
- **Process Optimization**: Provide feedback based on human-collaboration-protocol
- **Template Customization**: Create dedicated workflows based on workflow-template

**Through this streamlined and efficient Workflow system combined with comprehensive Prompt guides, the AISDLC framework ensures that from minimal input (such as a single screenshot) to complete development documents, high quality and human oversight are maintained, providing a reliable requirements analysis foundation for software development.**


