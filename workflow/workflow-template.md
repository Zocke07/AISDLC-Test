# AISDLC Workflow General Template
# This template is applicable to the AI Software Development Life Cycle framework
# When using this template, please follow the comment guidelines to fill in each section, and remove unnecessary comments

# =============================================================================
# Workflow Basic Information
# =============================================================================

## Workflow Name
**[Enter workflow name, e.g.: requirements-analysis, sprint-planning]**

## Description
[Provide a detailed description of the purpose and function of this workflow, e.g.:
This workflow is used to systematically analyze and collect business requirements, ensuring that all stakeholders' needs are correctly understood and documented.]

## Applicable Scenarios
- **When to Use**: [When to use this workflow, e.g.: when receiving new feature requirements or project initiation]
- **Applicable Projects**: [Applicable project types, e.g.: new feature development, system refactoring, requirements changes]
- **Execution Frequency**: [Execution frequency, e.g.: at the start of each Sprint, on-demand, periodic execution]

## Trigger Conditions
- [Condition 1: e.g., PRD document is completed and approved by PM/PO]
- [Condition 2: e.g., stakeholders have raised new feature requirements]
- [Condition 3: e.g., project enters requirements analysis phase]

# =============================================================================
# Roles and Responsibilities
# =============================================================================

## Primary Owner
**Agent Role**: [Primary responsible Agent, e.g.: SA, PM/PO, SD, Dev, QA]
**Responsibility**: [Main responsibility description, e.g.: responsible for the entire process execution, coordination, and quality control]

## Participants
- **[Agent Role 1]**: [Participation responsibility, e.g.: provide business background and requirements clarification]
- **[Agent Role 2]**: [Participation responsibility, e.g.: provide technical feasibility assessment]
- **[Agent Role 3]**: [Participation responsibility, e.g.: assist with requirements validation and test planning]

## Reviewers
- **[Reviewer Role 1]**: [Review focus, e.g.: completeness and accuracy of business requirements]
- **[Reviewer Role 2]**: [Review focus, e.g.: feasibility of technical implementation]

# =============================================================================
# Inputs and Prerequisites
# =============================================================================

## Required Input Documents
- **[Document Type 1]**: [Document description and requirements, e.g.: PRD - Product Requirements Document, must include complete business objectives]
- **[Document Type 2]**: [Document description and requirements, e.g.: Stakeholder List - includes contact information for all relevant personnel]

## Prerequisites
- [Prerequisite 1: e.g., project scope has been clearly defined]
- [Prerequisite 2: e.g., key stakeholders have been identified and are available for interviews]
- [Prerequisite 3: e.g., relevant historical documents and data have been prepared]

## Required Resources
- **Tools and Systems**: [Required tools, e.g.: meeting system, document collaboration platform, requirements management tool]
- **Time Resources**: [Estimated time, e.g.: 2-3 working days, including 4-6 hours of stakeholder interviews]
- **Human Resources**: [Required personnel support, e.g.: domain experts, technical consultants]

# =============================================================================
# Execution Steps
# =============================================================================

## Step 1: [Step Name]
**Description**: [Detailed description of this step's content and objectives]

**Executor**: [Role responsible for execution]

**Specific Tasks**:
1. [Specific task 1, e.g.: prepare stakeholder interview questionnaire]
2. [Specific task 2, e.g.: schedule interview times and send invitations]
3. [Specific task 3, e.g.: prepare relevant reference materials and background documents]

**Checkpoints**:
- [ ] [Checkpoint 1, e.g.: all stakeholders have confirmed interview times]
- [ ] [Checkpoint 2, e.g.: interview questionnaire has been reviewed by PM/PO]

**Quality Standards**:
- [Standard 1: e.g., questionnaire covers all key business areas]
- [Standard 2: e.g., interview scheduling considers all time zones and availability]

---

## Step 2: [Step Name]
**Description**: [Detailed description of this step's content and objectives]

**Executor**: [Role responsible for execution]

**Specific Tasks**:
1. [Specific task 1]
2. [Specific task 2]
3. [Specific task 3]

**Checkpoints**:
- [ ] [Checkpoint 1]
- [ ] [Checkpoint 2]

**Quality Standards**:
- [Standard 1]
- [Standard 2]

---

## Step N: [Final Step]
**Description**: [Description of the final step, usually summary and delivery]

**Executor**: [Role responsible for execution]

**Specific Tasks**:
1. [Summarize and organize all outputs]
2. [Conduct final quality check]
3. [Prepare deliverables and notify relevant personnel]

**Checkpoints**:
- [ ] [All deliverables are completed and passed quality check]
- [ ] [Relevant Agents have received deliverables and confirmed]

# =============================================================================
# Outputs and Deliverables
# =============================================================================

## Main Deliverables
- **[Deliverable 1]**: [Deliverable description, e.g.: FRD document - contains complete functional requirements and user stories]
- **[Deliverable 2]**: [Deliverable description, e.g.: Requirements Traceability Matrix - ensures all requirements have corresponding acceptance criteria]
- **[Deliverable 3]**: [Deliverable description, e.g.: Stakeholder Interview Records - detailed records of all important discussions]

## Delivery Standards
- **Completeness**: [Completeness requirements, e.g.: all identified requirements must have clear descriptions and acceptance criteria]
- **Accuracy**: [Accuracy requirements, e.g.: requirement descriptions must align with stakeholder expectations]
- **Traceability**: [Traceability requirements, e.g.: each requirement must be traceable to specific business objectives]
- **Testability**: [Testability requirements, e.g.: all requirements must have executable acceptance criteria]

## Acceptance Conditions
- [ ] [Acceptance condition 1: e.g., all key stakeholders have confirmed the accuracy of requirements]
- [ ] [Acceptance condition 2: e.g., technical team has confirmed the feasibility of requirements]
- [ ] [Acceptance condition 3: e.g., QA team has confirmed the testability of acceptance criteria]

## Subsequent Process Handoff
- **Handoff To**: [Next workflow or Agent, e.g.: SD Agent for system design]
- **Handoff Content**: [Content and information to be handed off]
- **Handoff Standards**: [Conditions that must be met during handoff]

# =============================================================================
# Collaboration and Integration
# =============================================================================

## Preceding Workflows
- **[Preceding Workflow 1]**: [Relationship description, e.g.: sprint-planning - provides Sprint goals and priorities]
- **[Preceding Workflow 2]**: [Relationship description, e.g.: stakeholder-communication - ensures stakeholders are ready]

## Subsequent Workflows  
- **[Subsequent Workflow 1]**: [Relationship description, e.g.: system-design - technical design based on requirements analysis results]
- **[Subsequent Workflow 2]**: [Relationship description, e.g.: user-story-mapping - transform requirements into specific user stories]

## Parallel Workflows
- **[Parallel Workflow 1]**: [Parallel relationship description, e.g.: stakeholder-validation - concurrent requirements validation]

## Agent Collaboration Rules
- **Collaboration Mode**: [Describe how Agents collaborate, e.g.: SA leads, PM/PO provides business guidance, SD provides technical advice]
- **Communication Protocol**: [Communication rules and frequency, e.g.: daily sync meetings, important decisions require confirmation from all participants]
- **Conflict Resolution**: [Mechanism for handling disagreements, e.g.: technical disputes decided by SD, business disputes decided by PM/PO]

# =============================================================================
# Quality Control and Monitoring
# =============================================================================

## Quality Checkpoints
- **Checkpoint 1**: [Timing and standards, e.g.: check completeness of requirements collection after Step 2]
- **Checkpoint 2**: [Timing and standards, e.g.: check all acceptance conditions before final delivery]

## Risk Control
- **Risk 1**: [Risk description and mitigation measures, e.g.: stakeholder non-cooperation - communicate importance in advance and arrange backup plans]
- **Risk 2**: [Risk description and mitigation measures, e.g.: frequent requirements changes - establish change control process]

## Success Metrics
- **Metric 1**: [Measurable success metric, e.g.: 95% of requirements require no major modifications in subsequent phases]
- **Metric 2**: [Measurable success metric, e.g.: stakeholder satisfaction reaches 4.0/5.0 or above]

# =============================================================================
# Usage Instructions
# =============================================================================

## How to Use This Template
1. **Copy Template**: Copy this template and rename it (e.g.: requirements-analysis-workflow.md)
2. **Fill in Basic Information**: Fill in name, description, and applicable scenarios based on specific workflow needs
3. **Define Role Responsibilities**: Clarify the primary owner, participants, and reviewers
4. **Design Execution Steps**: Plan detailed task content and checkpoints for each step
5. **Determine Delivery Standards**: Clarify outputs and acceptance conditions
6. **Establish Collaboration Relationships**: Define relationships with other workflows and agents
7. **Remove Comments**: Clean up all instructional comments to keep the document concise

## Best Practices
- **Be Specific**: Avoid abstract descriptions, provide concrete executable steps
- **Be Measurable**: All standards and conditions should be verifiable
- **Clear Roles**: Each step should have a clear executor and responsible person
- **Quality Oriented**: Establish sufficient checkpoints and quality standards
- **Collaboration Friendly**: Consider integration with other workflows and agents

## Common Workflow Type Examples

### Requirements Management
- requirements-analysis (Requirements Analysis)
- user-story-mapping (User Story Mapping)
- stakeholder-validation (Stakeholder Validation)

### Project Management
- sprint-planning (Sprint Planning)
- product-backlog-management (Product Backlog Management)
- release-planning (Release Planning)

### Technical Implementation
- system-design (System Design)
- api-specification (API Specification)
- code-implementation (Code Implementation)

### Quality Assurance
- test-planning (Test Planning)
- acceptance-testing (Acceptance Testing)
- quality-validation (Quality Validation)

# =============================================================================
# AISDLC Integration Instructions
# =============================================================================

## Integration with Agent Configuration
This template is designed to be fully compatible with AISDLC's Agent configuration:
- workflows can directly correspond to `supported_workflows` in agent configuration
- role responsibilities correspond to agent's `collaboration_rules`
- deliverables correspond to agent's `document_responsibilities`

## Document Flow Integration
Workflows should support AISDLC's core document flow:
```
PRD → FRD → SRD → Implementation → AT → Test Report
```

## Traceability Chain Support
Ensure workflow supports the complete requirements traceability chain:
```
Business Need → User Story → Acceptance Criteria → Acceptance Test → Implementation
```