# Workflows - [General Steps]

## 🎯 One-Minute Guide to Choosing the Right Workflow

### The Simplest Way to Choose

| Your Current Situation | Recommended Workflow |
|------------|-------------|
| 📸 **Have screenshots/ideas to analyze** | [Requirements Extraction](unified-requirements-extraction/unified-requirements-extraction.md) |
| 📋 **Have requirements, need formal documents** | [Requirements Validation](requirements-validation-and-documentation.md) |
| 🚀 **Have documents, need development specs** | [Design Planning](user-story-and-design.md) |
| 💻 **Informal requirements to develop** | [Requirements Traceability Analysis](requirement-traceability-analysis.md) 🆕 |
| ⚡ **Want to develop features using TDD** | [TDD Development Workflow](tdd-feature-development-workflow.md) 🆕 |
| 🔄 **Need to modify existing features** | [Change Management](requirements-change-management/requirements-change-management.md) |
| ✅ **Check document quality** | [Quality Check](document-consistency-check.md) |
| 🔌 **Need API specifications** | [API Generation](api-specification-generation.md) |
| 🔄 **Supplement frontend-backend interaction** | [Interaction Analysis](frontend-backend-interaction-analysis.md) |

### 🚀 Three Simple Entry Points (Recommended for Beginners)

Not sure which one to use? Try these three universal choices:

1. **🎯 Starting a New Project**: From scratch → Use "Requirements Extraction" → "Requirements Validation" → "Design Planning" in sequence
2. **🔄 Modifying Existing Projects**: Need changes → Use "Change Management"
3. **✅ Quality Assurance**: Unsure about quality → Use "Quality Check"

---

Workflows are a series of reusable standardized processes that can be executed by Agents based on the needs of the current Task. LLMs can evaluate the current context and recommend suitable Workflows to Agents.

This directory contains various general workflow scripts or guides defined in the AISDLC framework.

## Quick Start - Using Workflow Templates

### 1. Creating a New Workflow Using the General Template

We provide a `workflow-template.md` general template to help you quickly create new workflows:

```bash
# Copy the template
cp workflow-template.md your-new-workflow.md

# Edit configuration
# Follow the comments in the template to fill in all required sections
```

### 2. Workflow Template Structure

Each Workflow configuration contains the following core sections:

```markdown
## Workflow Basic Information  # Name, description, applicable scenarios, trigger conditions
## Roles and Responsibilities  # Primary Owner, Participants, Reviewers
## Inputs and Prerequisites    # Required documents, prerequisites, required resources
## Execution Steps             # Detailed steps, checkpoints, quality standards
## Outputs and Deliverables    # Deliverables, delivery standards, acceptance criteria
## Collaboration and Integration  # Relationships with other workflows and agents
## Quality Control and Monitoring  # Quality checkpoints, risk control, success metrics
```

### 3. Steps to Create a Workflow

1. **Define Basic Information**: Clarify the workflow's purpose, applicable scenarios, and trigger conditions
2. **Assign Roles and Responsibilities**: Designate primary owners, participants, and reviewers
3. **Plan Execution Steps**: Design detailed execution steps and checkpoints
4. **Define Delivery Standards**: Clarify outputs and acceptance criteria
5. **Establish Collaboration Relationships**: Define integration with other workflows and agents
6. **Set Up Quality Control**: Establish checkpoints, risk control, and success metrics

### 4. Best Practices

- **Specific and Actionable**: Each step should be specific and executable
- **Clear Roles**: Clearly define each role's responsibilities and level of participation
- **Quality-Oriented**: Establish sufficient checkpoints and acceptance criteria
- **Collaboration-Friendly**: Consider integration with other AISDLC components

## AISDLC Core Workflow Architecture

The AISDLC framework adopts a streamlined and efficient Workflow design, covering the complete process from requirements input, analysis and validation, system design, interaction analysis, to quality assurance through 9 core workflows:

## 🎯 Core Workflows (Implemented)

### 1. 📱 Unified Requirements Extraction (unified-requirements-extraction/unified-requirements-extraction.md)
**Applicable Scenarios**: Initial requirements analysis process supporting multiple input formats
- **Input Types**: Plain text, screenshots only (PPT/Figma), screenshots + text, mixed input
- **Core Features**: Intelligent screenshot analysis, "Ask When Uncertain" principle, enhanced human-AI collaboration
- **Key Capabilities**:
  - Single screenshot → Infer complete functional modules
  - Multiple screenshots → Identify relationships (related processes/independent requirements)
  - Intelligent missing information identification and proactive questioning
  - 4 mandatory human-AI confirmation points to ensure accurate understanding

### 2. ✅ Requirements Validation and Documentation (requirements-validation-and-documentation.md)
**Applicable Scenarios**: Deep validation of requirements and generation of standard PRD/FRD documents
- **Validation Levels**: Requirements completeness → Business logic → Technical feasibility → Priority ranking
- **Core Features**: Layered validation mechanism, multi-Agent collaborative validation, human decision confirmation
- **Key Capabilities**:
  - Systematic requirements completeness checking
  - Business process and value validation
  - Technical feasibility pre-assessment
  - Generate formal documents compliant with AISDLC standards

### 3. 📋 User Story and System Design (user-story-and-design.md)  
**Applicable Scenarios**: Transform validated requirements into executable implementation plans
- **Output Content**: Epic decomposition, User Stories, Acceptance Criteria, SRD documents, Development plans
- **Core Features**: User value-driven, technical implementation feasibility, complete development guidance
- **Key Capabilities**:
  - Standardized conversion from requirements → User Stories
  - Detailed acceptance criteria definition (Given-When-Then)
  - System architecture and API design
  - Executable development plan formulation

### 4. 🔄 Requirements Change Management (requirements-change-management/requirements-change-management.md)
**Applicable Scenarios**: Handle change requests for existing requirements, ensuring consistency of document updates
- **Input Types**: Text change requirements, screenshot changes, mixed input change requests
- **Core Features**: Traceability chain integrity, 6-stage human-AI collaboration, multi-dimensional impact analysis
- **Key Capabilities**:
  - PRD → FRD → SRD → AT complete traceability chain impact analysis
  - Multi-Agent collaborative assessment (SA, BA, PM/PO, SD, QA)
  - 6 human-AI collaboration confirmation points to ensure accurate change understanding
  - Document consistency verification and conflict detection
  - Complete change records and decision tracking

### 5. 📋 API Specification Generation and Update (api-specification-generation.md)
**Applicable Scenarios**: Ensure every API has complete and standardized specification documentation
- **Input Sources**: SRD documents, related User Stories, Acceptance Criteria, Acceptance Tests
- **Core Features**: One API per independent file, strict template compliance, bidirectional relationship tracking
- **Key Capabilities**:
  - Automatically scan SRD to identify API definitions and specification completeness
  - Extract requirements information from User Story/AC/AT to generate API specifications
  - Generate independent specification files for each API (API_[Module]_[Endpoint].md)
  - Establish bidirectional relationships and traceability chains between API files and SRD
  - API index management and document quality verification mechanism

### 6. ✅ Document Consistency Check (document-consistency-check.md)
**Applicable Scenarios**: Ensure all project documents maintain high consistency and complete traceability chains
- **Input Sources**: All project documents (PRD, FRD, SRD, API specifications, AT, etc.)
- **Core Features**: Comprehensive checking, systematic verification, quality quantitative assessment, repair guidance
- **Key Capabilities**:
  - Requirements traceability chain integrity verification (PRD→FRD→SRD→API→AT)
  - Cross-reference and internal link validity checking
  - In-depth content description consistency analysis
  - Format standard compliance verification
  - Generate detailed quality reports and repair suggestions

### 7. 🔄 Frontend-Backend Interaction Analysis (frontend-backend-interaction-analysis.md)
**Applicable Scenarios**: Supplement and enhance frontend-backend collaboration process descriptions in SRD documents
- **Input Sources**: Existing SRD documents, FRD documents, User Stories, API specification documents
- **Core Features**: Sequence diagram generation, state synchronization strategy, exception handling design, SRD enhancement
- **Key Capabilities**:
  - Generate Mermaid interaction sequence diagrams from business processes
  - Design API call timing and dependencies
  - Plan frontend state management and synchronization strategies
  - Improve exception handling and fault tolerance mechanisms
  - Update frontend-backend interaction flow sections in SRD documents

### 8. 📋 Requirements Traceability Analysis (requirement-traceability-analysis.md)
**Applicable Scenarios**: Precisely map user's informal requirement descriptions to specific features in project documents
- **Input Sources**: User requirement descriptions, project document structure (PRD/FRD/SRD/AT)
- **Core Features**: Requirement mapping confirmation, complete traceability chain establishment, clear development scope definition
- **Key Capabilities**:
  - User requirement parsing and feature search mapping
  - PRD→FRD→SRD→AT complete traceability chain establishment
  - Multiple match handling and user confirmation mechanism
  - Clear development scope and deliverable definition
  - Requirements traceability matrix establishment and risk identification

### 9. ⚡ TDD Feature Development Workflow (tdd-feature-development-workflow.md)
**Applicable Scenarios**: Test-driven development for single features, ensuring code quality and specification compliance
- **Input Sources**: User Story, Acceptance Criteria, PRD/FRD/SRD documents
- **Core Features**: Complete TDD cycle, specification verification gate, test file lifecycle management
- **Key Capabilities**:
  - Requirements tracing and document verification (mandatory prerequisite)
  - Red-Green-Refactor complete cycle execution
  - 100% Acceptance Criteria coverage
  - Quality control and compliance checking
  - AT test documentation preparation and test report generation

## 🤝 Support Documents

### Human-AI Collaboration Protocol (human-collaboration-protocol.md)
- **Standardized Human-AI Interaction Formats**: Ensure consistency across all confirmation points
- **Proactive Questioning Mechanism**: Define when Agents must seek human guidance
- **Collaboration Record Standards**: Complete decision process tracking
- **Quality Assurance Mechanism**: Continuous optimization of collaboration effectiveness

### Requirements Analysis Template (unified-requirements-extraction/templates/requirement-analysis-template.md)
- **Standardized Record Format**: Unified requirements analysis result recording
- **Special Scenario Templates**: Dedicated templates for screenshots only, mixed input, etc.
- **Quality Checklist**: Ensure completeness of the analysis process
- **Traceability Information Management**: Establish complete traceability chains

## Workflow and Agent Integration

### Agent-Workflow Correspondence

| Agent Role | Primary Workflows | Collaborative Workflows | Key Responsibilities |
|-----------|-------------------|------------------|----------|
| **SA Agent (Amanda)** | unified-requirements-extraction<br/>requirements-validation-and-documentation<br/>user-story-and-design<br/>requirement-traceability-analysis<br/>document-consistency-check | *Leads all core processes* | Requirements understanding, document writing, human-AI collaboration coordination, requirements traceability matrix establishment, document consistency check coordination |
| **BA Agent (Beatrice)** | human-collaboration-protocol | unified-requirements-extraction<br/>requirements-validation-and-documentation | Human-AI collaboration confirmation, stakeholder verification |
| **PM/PO Agent (Victoria)** | Business value assessment | unified-requirements-extraction<br/>requirements-validation-and-documentation<br/>user-story-and-design<br/>requirement-traceability-analysis | PRD collaboration, priority confirmation, business value guidance, feature scope assessment |
| **SD Agent (Marcus)** | user-story-and-design (system design portion)<br/>api-specification-generation<br/>frontend-backend-interaction-analysis<br/>document-consistency-check (technical content) | requirements-validation-and-documentation<br/>user-story-and-design<br/>api-specification-generation<br/>frontend-backend-interaction-analysis<br/>tdd-feature-development-workflow<br/>document-consistency-check | Technical feasibility assessment, system architecture design, SRD writing, API specification generation and maintenance, frontend-backend interaction flow design, code quality review, technical document consistency check |
| **Dev Agent** | tdd-feature-development-workflow | requirement-traceability-analysis<br/>tdd-feature-development-workflow | TDD development cycle execution, code quality assurance, development process coordination, technical implementation |
| **QA Agent (Quincy)** | Acceptance criteria definition<br/>document-consistency-check (test content) | user-story-and-design<br/>api-specification-generation<br/>tdd-feature-development-workflow<br/>requirement-traceability-analysis<br/>document-consistency-check | Test scenario identification, acceptance criteria testability verification, API specification testability confirmation, AT test document preparation, test report generation, test document consistency check |

### Collaboration Workflow Chain

#### 🛣️ Best Path for Starting from Scratch

```mermaid
graph LR
    A[📱 Ideas/Screenshots] --> B[Requirements Extraction]
    B --> C[Requirements Validation]
    C --> D[Design Planning]
    D --> E[🎯 Start Development]

    F[🔄 Change Requirements] --> G[Change Management]
    G --> H[Quality Check]
    H --> E

    style A fill:#e1f5fe
    style E fill:#e8f5e8
    style F fill:#fff3e0
    style G fill:#ffecb3
    style H fill:#f3e5f5
```

#### Core Workflow Process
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

#### Human-AI Collaboration Process
```mermaid
graph TD
    F[Agent Analysis] --> G{Uncertain Content?}
    G -->|Yes| H[Proactively Ask Human]
    G -->|No| I[Continue Processing]
    H --> J[Human Confirmation]
    J --> K[Update Understanding]
    K --> I
    I --> L[Output Results]
```

#### Complete End-to-End Process
```
Input → Extraction → Validation → Design → Development → Testing
 ↓       ↓           ↓           ↓        ↓             ↓
Screenshot Requirements  PRD    User    Code          AT
Text       Report       FRD    Story                 Test
```

## Document Workflow Integration

Workflows fully integrate AISDLC's document-driven development process:

### Core Document Process
```
PRD → FRD → SRD → API Specs → Implementation → AT → Test Report
 ↓     ↓     ↓      ↓             ↓           ↓       ↓
PM/PO  SA   SD    SD(mandatory)  Dev         QA      QA
```

**API Specification Document Notes**:
- **Mandatory Requirement**: When the system includes APIs, the [API Specification Template](../docs_template/srd/API_Specification_Template.md) must be used
- Serves as a necessary supplement to SRD documents, providing complete RESTful API specifications
- **Must Include**: Authentication mechanisms, request parameters, response formats, status codes, and other detailed specifications
- **Purpose**: Ensure frontend-backend development consistency, provide standard basis for API testing and integration

### Traceability Chain Support
```
Business Need → User Story → Acceptance Criteria → Acceptance Test → Implementation
```

Each Workflow ensures:
- **Clear Input Documents**: Clearly define required prerequisite documents
- **Standard Output Documents**: Clearly specify output document types and quality requirements
- **Complete Traceability Chain**: Ensure requirements can be traced from business needs to implementation

## 🎯 Practical Application Scenarios

### Scenario 1: Requirements Analysis with Screenshots Only
**Input**: 3 PPT screenshots (login page, list page, detail page)
```
1. SA Agent executes unified-requirements-extraction
   - Intelligently analyze UI elements and process relationships in 3 screenshots
   - Infer core requirements like user authentication, data management
   - Verify understanding accuracy through 4 human-AI confirmation points
   - Output: Requirements extraction report, human-AI collaboration record

2. SA Agent executes requirements-validation-and-documentation  
   - Deep verification of inferred requirements completeness
   - Assess technical feasibility and business value
   - Generate standard PRD and FRD documents
   - Output: Formal requirements documents, validation report

3. SA+SD Agent executes user-story-and-design
   - Convert to executable User Stories
   - Design system architecture and API specifications
   - Develop development plan and resource allocation
   - Output: User Stories, SRD, development plan
```

### Scenario 2: New Feature Development with Mixed Input
**Input**: Figma design mockups + business requirements text description
```
1. unified-requirements-extraction (SA leads)
   - Analyze Figma design mockup interaction logic
   - Integrate text requirements with visual design
   - Identify missing information and proactively ask questions
   - Confirm requirement mapping relationships

2. requirements-validation-and-documentation (Multi-Agent collaboration)
   - SA: Requirements completeness validation
   - BA: Business process confirmation  
   - PM/PO: Business value assessment
   - SD: Technical feasibility analysis

3. user-story-and-design (SA+SD collaboration)
   - Establish Epic and User Stories
   - Define Given-When-Then acceptance criteria
   - Design technical architecture and data models
   - Plan Sprint and release schedule
```

### Scenario 3: Requirements Change and Iteration Optimization
**Input**: Existing feature screenshots + change requirement description
```
1. unified-requirements-extraction
   - Analyze existing features and change requirements
   - Identify impact scope and dependencies
   - Confirm change understanding through human-AI collaboration

2. requirements-validation-and-documentation
   - Assess change impact on existing system
   - Validate change business value and technical feasibility
   - Update related PRD/FRD documents

3. user-story-and-design  
   - Adjust related User Stories
   - Update system design and API specifications
   - Develop incremental development plan
```

## 🔍 Feature Capabilities Showcase

### Intelligent Screenshot Analysis
- **Single Screenshot Deep Analysis**: Infer complete feature requirements and business logic from UI
- **Multiple Screenshot Correlation Identification**: Automatically determine if it's a complete flow or independent features
- **Missing Process Supplement Inference**: Infer potential missing pages and features based on screenshots

### Enhanced Human-AI Collaboration
- **Proactive Questioning Mechanism**: Ask immediately when encountering uncertain content, avoiding incorrect speculation
- **Standardized Confirmation Format**: Unified option presentation and impact analysis
- **Complete Collaboration Records**: All decision processes are traceable and reviewable

### Zero-Omission Validation System
- **Multi-Level Validation**: Completeness, business logic, technical feasibility comprehensive verification
- **Multi-Agent Collaboration**: Sufficient verification from various professional perspectives
- **Human Final Confirmation**: Human oversight at critical decision points

## 📁 Current Directory Structure

```
workflow/
├── README.md                                    # This document, system description and usage guide
├── workflow-template.md                         # General workflow creation template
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
│       └── requirement-analysis-template.md     # Requirements analysis result record template
│
├── requirements-change-management/              # Requirements change management module
│   ├── requirements-change-management.md        # Requirements change management workflow
│   └── templates/                               # Change management related templates
│       ├── Change_Request_Template.md
│       ├── Change_Impact_Analysis_Template.md
│       ├── Change_Approval_Record_Template.md
│       └── Change_History_Log_Template.md
│
└── 🤝 Support Documents
    └── human-collaboration-protocol.md          # Human-AI collaboration standard protocol
```

## 🎯 Key Features

### ✅ Implemented Features
- [x] **Multi-Input Support**: Full coverage for screenshots only, text only, and mixed input
- [x] **Intelligent Screenshot Analysis**: UI element identification, process inference, business logic analysis
- [x] **Enhanced Human-AI Collaboration**: 22+ confirmation points ensure understanding accuracy
- [x] **"Ask When Uncertain"**: Proactive questioning mechanism avoids incorrect speculation
- [x] **Layered Validation System**: Comprehensive validation of completeness, business logic, and technical feasibility
- [x] **Standard Document Generation**: PRD/FRD/SRD/API specifications compliant with AISDLC standards
- [x] **Complete Traceability Chain**: Full traceability from input source to final implementation
- [x] **API Specification Automation**: Automatic scanning, generation, and updating of API specification files
- [x] **Document Consistency Assurance**: Systematic checking, quality assessment, repair guidance
- [x] **🆕 Implementation-Document Consistency Verification**: Mandatory post-development retrospective verification of implementation-document consistency
- [x] **🆕 Intelligent Test File Management**: Standardized file naming, lifecycle tracking, automated cleanup

### 🔄 Workflow Advantages
1. **Streamlined and Efficient**: 9 core workflows cover complete requirements-to-implementation and maintenance process
2. **Zero-Omission Design**: Multi-level validation ensures accurate and complete requirements understanding  
3. **Human-AI Collaboration**: Mandatory human confirmation at critical decision points, preventing AI independent speculation
4. **Standardized Output**: Unified document formats and quality standards
5. **Flexible Input**: Support for various input formats, specially optimized for screenshot processing
6. **Complete API Specifications**: Ensure every API has standardized detailed specifications
7. **Quality Assurance**: Comprehensive document consistency checking and continuous improvement mechanism
8. **🆕 Consistency Guarantee**: Mandatory post-development verification of implementation-document complete consistency
9. **🆕 Automated File Management**: Intelligent test file lifecycle management, keeping projects clean

## ⚠️ Important Notes

### Human-AI Collaboration Requirements
1. **Mandatory Confirmation Points**: All confirmation points marked with 🔴 must wait for human confirmation
2. **No Speculation Allowed**: Agents must ask when encountering uncertain content, independent speculation is prohibited
3. **Complete Records**: All human-AI collaboration processes must be recorded in detail in the requirement-analysis-template
4. **Decision Transparency**: Provide humans with sufficient analysis processes and option impact analysis

### Quality Control Standards  
1. **Input Validation**: All input sources must undergo parsing validation and human confirmation
2. **Requirements Traceability**: Establish complete traceability chain from input source to final implementation
3. **Multi-Level Validation**: Comprehensive validation of completeness, business logic, and technical feasibility
4. **Document Standards**: Strictly follow AISDLC PRD/FRD/SRD template formats

### Special Scenario Handling
1. **Screenshots Only Input**: Use special analysis templates, focus on inferring missing information
2. **Information Conflicts**: Record conflict content in detail, resolve through human-AI collaboration
3. **Complex Processes**: Appropriately split into multiple confirmation points to avoid information overload
4. **Change Requirements**: Maintain change records, assess impact on existing requirements

### Keys to Successful Implementation
1. **Clear Agent Responsibilities**: SA Agent leads, other Agents collaborate professionally
2. **Sufficient Human Participation**: Human confirmation participation required at critical decision points
3. **Process Standardization**: Strictly execute according to workflow steps, no skipping allowed
4. **Continuous Optimization**: Continuously optimize collaboration mechanisms based on actual usage effectiveness

---

## 🚀 Getting Started

### How to Trigger Workflows

AISDLC framework workflows need to be triggered through appropriate prompts. We provide a complete prompt guide system:

#### 📖 Prompt Guide Location
Complete prompt usage guide is located at: **[`../prompts/`](../prompts/)** directory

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

**Note**: `requirement-traceability-analysis` is an internal analysis process, automatically triggered by TDD development and other workflows, no manual execution required.

**2. Step-by-Step Workflow Trigger (Recommended for Beginners)**

Use the following workflow prompts in sequence to complete the full process:
1. Requirements Extraction: Use [`1-requirements-extraction.md`](../prompts/workflow-prompts/1-requirements-extraction.md)
2. Requirements Validation: Use [`2-validation-documentation.md`](../prompts/workflow-prompts/2-validation-documentation.md)
3. Design Planning: Use [`3-user-story-design.md`](../prompts/workflow-prompts/3-user-story-design.md)
4. API Specification: Use [`5-api-specification.md`](../prompts/workflow-prompts/5-api-specification.md)

### Quick Start Process
1. **Select Appropriate Prompt**: Go to [`prompts/`](../prompts/) directory and select suitable template based on requirements
2. **Prepare Input Materials**: Screenshots, text descriptions, or mixed input
3. **Use Prompt to Trigger**: Fill in materials according to template and trigger corresponding workflow
4. **Cooperate with Human-AI Collaboration**: Provide accurate confirmation and clarification at confirmation points
5. **Validate Final Output**: Ensure generated documents meet development needs

### Prompt-Workflow Correspondence Table

| Workflow | Prompt Location | Applicable Situation | Output Documents |
|----------|------------|----------|---------|
| unified-requirements-extraction | [`1-requirements-extraction.md`](../prompts/workflow-prompts/1-requirements-extraction.md) | Have screenshots or requirements to analyze | Requirements extraction report |
| requirements-validation-and-documentation | [`2-validation-documentation.md`](../prompts/workflow-prompts/2-validation-documentation.md) | Requirements extracted, need to validate and generate documents | PRD/FRD documents |
| user-story-and-design | [`3-user-story-design.md`](../prompts/workflow-prompts/3-user-story-design.md) | Have PRD/FRD, need to generate development specs | User Stories + SRD |
| requirements-change-management | [`4-requirements-change.md`](../prompts/workflow-prompts/4-requirements-change.md) | Existing requirements need changes | Change analysis report + updated documents |
| api-specification-generation | [`5-api-specification.md`](../prompts/workflow-prompts/5-api-specification.md) | API specifications need to be generated or updated | API specification document set + index |
| document-consistency-check | [`6-consistency-check.md`](../prompts/workflow-prompts/6-consistency-check.md) | Check project document consistency | Consistency check report + repair suggestions |
| frontend-backend-interaction-analysis | [`7-interaction-analysis.md`](../prompts/workflow-prompts/7-interaction-analysis.md) | SRD needs supplemental interaction flow descriptions | Updated SRD document + interaction sequence diagrams |
| tdd-feature-development | [`8-tdd-development.md`](../prompts/workflow-prompts/8-tdd-development.md) | Test-driven development for single feature | Test-driven implementation + specification compliance verification |
| Step-by-step complete process (first 5 workflows) | Use prompts 1-5 in sequence | Want to complete all steps at once | Complete document set + API specifications |

### Contact and Support
- **Prompt Usage Issues**: Refer to [`prompts/START.md`](../prompts/START.md) and [`prompts/EXAMPLES.md`](../prompts/EXAMPLES.md)
- **Workflow Execution Issues**: Refer to quality checkpoints and common issue handling in each workflow
- **Process Optimization**: Provide feedback based on human-collaboration-protocol
- **Template Customization**: Create dedicated workflows based on workflow-template

**Through this streamlined and efficient Workflow system combined with comprehensive Prompt guides, the AISDLC framework ensures high quality and human oversight from minimal input (such as a single screenshot) to complete development documentation, providing a reliable foundation for requirements analysis in software development.**


