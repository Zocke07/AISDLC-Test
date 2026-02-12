# AISDLC Workflow Universal Template
# This template is designed for the AI Software Development Life Cycle framework
# When using this template, fill in each section following the comment guidance and remove unnecessary comments

# =============================================================================
# Workflow Basic Information
# =============================================================================

## Workflow Name
**[Enter workflow name, e.g., requirements-analysis, sprint-planning]**

## Description
[Detailed description of this workflow's purpose and function, e.g.,
This workflow is used to systematically analyze and collect business requirements, ensuring all stakeholders' needs are correctly understood and documented.]

## Applicable Scenarios
- **When to Use**: [When to use this workflow, e.g., when receiving new feature requirements or project kickoff]
- **Applicable Projects**: [Types of projects suitable, e.g., new feature development, system refactoring, requirements changes]
- **Execution Frequency**: [Execution frequency, e.g., at the start of each Sprint, on-demand, periodically]

## Trigger Conditions
- [Condition 1: e.g., PRD document completed and approved by PM/PO]
- [Condition 2: e.g., Stakeholders raise new feature requirements]
- [Condition 3: e.g., Project enters requirements analysis phase]

# =============================================================================
# Roles and Responsibilities
# =============================================================================

## Primary Owner
**Agent Role**: [Primary responsible Agent, e.g., SA, PM/PO, SD, Dev, QA]
**Responsibilities**: [Main responsibility description, e.g., responsible for entire workflow execution, coordination, and quality control]

## Participants
- **[Agent Role 1]**: [Participation responsibility, e.g., provide business context and requirements clarification]
- **[Agent Role 2]**: [Participation responsibility, e.g., provide technical feasibility assessment]
- **[Agent Role 3]**: [Participation responsibility, e.g., assist with requirements validation and test planning]

## Reviewers
- **[Reviewer Role 1]**: [Review focus, e.g., completeness and accuracy of business requirements]
- **[Reviewer Role 2]**: [Review focus, e.g., feasibility of technical implementation]

# =============================================================================
# Inputs and Prerequisites
# =============================================================================

## Required Input Documents
- **[Document Type 1]**: [Document description and requirements, e.g., PRD - Product Requirements Document, must include complete business objectives]
- **[Document Type 2]**: [Document description and requirements, e.g., Stakeholder list - includes contact information for all relevant personnel]

## Prerequisites
- [Prerequisite 1: e.g., Project scope clearly defined]
- [Prerequisite 2: e.g., Key stakeholders identified and available for interviews]
- [Prerequisite 3: e.g., Related historical documents and data prepared]

## Required Resources
- **Tools and Systems**: [Required tools, e.g., meeting systems, document collaboration platforms, requirements management tools]
- **Time Resources**: [Estimated time, e.g., 2-3 business days, including 4-6 hours of stakeholder interviews]
- **Human Resources**: [Required personnel support, e.g., domain experts, technical consultants]

# =============================================================================
# Execution Steps
# =============================================================================

## Step 1: [Step Name]
**Description**: [Detailed description of step content and objectives]

**Executor**: [Role responsible for execution]

**Specific Tasks**:
1. [Specific task 1, e.g., prepare stakeholder interview questionnaire]
2. [Specific task 2, e.g., schedule interview times and send invitations]
3. [Specific task 3, e.g., prepare related reference materials and background documents]

**Checkpoints**:
- [ ] [Check item 1, e.g., all stakeholders have confirmed interview times]
- [ ] [Check item 2, e.g., interview questionnaire has been reviewed by PM/PO]

**Quality Standards**:
- [Standard 1: e.g., questionnaire covers all key business areas]
- [Standard 2: e.g., interview scheduling considers all time zones and availability]

---

## Step 2: [Step Name]
**Description**: [Detailed description of step content and objectives]

**Executor**: [Role responsible for execution]

**Specific Tasks**:
1. [Specific task 1]
2. [Specific task 2]
3. [Specific task 3]

**Checkpoints**:
- [ ] [Check item 1]
- [ ] [Check item 2]

**Quality Standards**:
- [Standard 1]
- [Standard 2]

---

## Step N: [Final Step]
**Description**: [Final step description, typically summary and delivery]

**Executor**: [Role responsible for execution]

**Specific Tasks**:
1. [Summarize and organize all deliverables]
2. [Perform final quality check]
3. [Prepare deliverables and notify relevant personnel]

**Checkpoints**:
- [ ] [All deliverables completed and passed quality check]
- [ ] [Relevant Agents have received deliverables and confirmed]

# =============================================================================
# Outputs and Deliverables
# =============================================================================

## Main Deliverables
- **[Deliverable 1]**: [Deliverable description, e.g., FRD Document - contains complete functional requirements and user stories]
- **[Deliverable 2]**: [Deliverable description, e.g., Requirements Traceability Matrix - ensures all requirements have corresponding acceptance criteria]
- **[Deliverable 3]**: [Deliverable description, e.g., Stakeholder Interview Records - detailed documentation of all important discussions]

## Delivery Standards
- **Completeness**: [Completeness requirements, e.g., all identified requirements must have clear descriptions and acceptance criteria]
- **Accuracy**: [Accuracy requirements, e.g., requirement descriptions must align with stakeholder expectations]
- **Traceability**: [Traceability requirements, e.g., each requirement must be traceable to specific business objectives]
- **Testability**: [Testability requirements, e.g., all requirements must have executable acceptance criteria]

## Acceptance Conditions
- [ ] [Acceptance condition 1: e.g., all key stakeholders have confirmed requirements accuracy]
- [ ] [Acceptance condition 2: e.g., technical team has confirmed requirements feasibility]
- [ ] [Acceptance condition 3: e.g., QA team has confirmed acceptance criteria testability]

## Handoff to Next Workflow
- **Handoff To**: [Next workflow or Agent, e.g., SD Agent for system design]
- **Handoff Content**: [Content and information to hand off]
- **Handoff Standards**: [Conditions that must be met for handoff]

# =============================================================================
# Collaboration and Integration
# =============================================================================

## Prerequisite Workflows
- **[Prerequisite Workflow 1]**: [Relationship description, e.g., sprint-planning - provides Sprint goals and priorities]
- **[Prerequisite Workflow 2]**: [Relationship description, e.g., stakeholder-communication - ensures stakeholders are ready]

## Subsequent Workflows  
- **[Subsequent Workflow 1]**: [Relationship description, e.g., system-design - technical design based on requirements analysis results]
- **[Subsequent Workflow 2]**: [Relationship description, e.g., user-story-mapping - transform requirements into specific user stories]

## Parallel Workflows
- **[Parallel Workflow 1]**: [Parallel relationship description, e.g., stakeholder-validation - concurrent requirements validation]

## Agent Collaboration Rules
- **Collaboration Mode**: [Describe how Agents collaborate, e.g., SA leads, PM/PO provides business guidance, SD provides technical advice]
- **Communication Protocol**: [Communication rules and frequency, e.g., daily sync meetings, important decisions require all participants' confirmation]
- **Conflict Resolution**: [Mechanism for handling disagreements, e.g., technical disputes decided by SD, business disputes decided by PM/PO]

# =============================================================================
# Quality Control and Monitoring
# =============================================================================

## Quality Checkpoints
- **Checkpoint 1**: [Timing and standards, e.g., Check requirements collection completeness after Step 2]
- **Checkpoint 2**: [Timing and standards, e.g., Check all acceptance conditions before final delivery]

## Risk Control
- **Risk 1**: [Risk description and mitigation measures, e.g., Stakeholder non-cooperation - Communicate importance in advance and arrange backup plans]
- **Risk 2**: [Risk description and mitigation measures, e.g., Frequent requirement changes - Establish change control process]

## Success Metrics
- **Metric 1**: [Measurable success indicator, e.g., 95% of requirements need no major modifications in subsequent phases]
- **Metric 2**: [Measurable success indicator, e.g., Stakeholder satisfaction reaches 4.0/5.0 or above]

# =============================================================================
# Usage Instructions
# =============================================================================

## How to Use This Template
1. **Copy Template**: Copy this template and rename it (e.g., requirements-analysis-workflow.md)
2. **Fill in Basic Information**: Fill in name, description, and applicable scenarios based on specific workflow requirements
3. **Define Role Responsibilities**: Clarify primary owner, participants, and reviewers
4. **Design Execution Steps**: Plan detailed task content and checkpoints for each step
5. **Determine Delivery Standards**: Clarify outputs and acceptance conditions
6. **Establish Collaboration Relationships**: Define associations with other workflows and agents
7. **Remove Comments**: Clean up all instructional comments to keep documentation concise

## Best Practices
- **Be Specific**: Avoid abstract descriptions, provide concrete executable steps
- **Be Measurable**: All standards and conditions should be verifiable
- **Clarify Roles**: Each step must have a clear executor and responsible party
- **Quality-Oriented**: Establish adequate checkpoints and quality standards
- **Collaboration-Friendly**: Consider integration with other workflows and agents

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
This template is designed to be fully compatible with AISDLC Agent configuration:
- workflows can directly map to `supported_workflows` in agent configuration
- Role responsibilities correspond to agent's `collaboration_rules`
- Deliverables correspond to agent's `document_responsibilities`

## Document Workflow Integration
Workflows should support AISDLC's core document workflow:
```
PRD → FRD → SRD → Implementation → AT → Test Report
```

## Traceability Chain Support
Ensure workflow supports complete requirements traceability chain:
```
Business Need → User Story → Acceptance Criteria → Acceptance Test → Implementation
```