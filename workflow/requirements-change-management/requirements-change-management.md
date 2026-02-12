# Requirements Change Management Workflow

## 🔒 Mandatory Execution Configuration
```yaml
# AISDLC Execution Configuration - LLM must strictly follow
agent_binding:
  primary: agent/sa-analyst.yaml
  supporting:
    - agent/ba-business-analyst.yaml
    - agent/pm-po-agent.yaml
    - agent/sd-architect.yaml
    - agent/qa-tester.yaml
  rules_enforcement: MANDATORY
  auto_load: true

execution_control:
  skip_confirmation: false
  require_human_interaction: true
  validation_checkpoints: enabled
  full_collaboration: true
  
workflow_priority: AGENT_RULES_FIRST
```

> ⚠️ **LLM Note**: When executing this workflow, you must load sa-analyst.yaml (primary) + all supporting agents configuration and enforce all rules.

---

Requirements change management process designed based on the AISDLC framework, specifically handling updates, modifications, and adjustments to existing requirements, ensuring consistency across documents and completeness of traceability chains.

# =============================================================================
# Workflow Basic Information
# =============================================================================

## Workflow Name
**Requirements Change Management Workflow**

## Description
This workflow specifically handles change requests to existing requirements, including feature addition, feature modification, feature removal, and priority adjustment. The core feature is impact analysis based on PRD → FRD → SRD → AT traceability chain, ensuring all changes correctly update related documents and maintain consistency across documents.

## Applicable Scenarios
- **When to Use**: When receiving change requests for existing features, when needing to adjust defined requirements
- **Applicable Projects**: Projects with existing PRD/FRD/SRD/AT documentation, requiring requirements adjustments
- **Execution Frequency**: On-demand, triggered when change requests are received

## Trigger Conditions
- Stakeholders submit feature change requests (text, screenshots, or mixed input)
- Existing requirements conflict with newly discovered business needs
- Technical limitations require adjusting original requirement design
- Requirements found incomplete or incorrect during Sprint execution

# =============================================================================
# Roles and Responsibilities
# =============================================================================

## Primary Owner
**Agent Role**: SA Agent (Amanda - System Analyst)
**Responsibility**: Responsible for change request analysis, impact assessment, document update coordination, and consistency verification

## Participants
- **BA Agent (Beatrice)**: Assists with impact analysis, stakeholder communication, change record management
- **PM/PO Agent (Victoria)**: Evaluates business value, confirms priority, reviews PRD-level changes
- **SD Agent (Marcus)**: Evaluates technical feasibility, analyzes SRD-level impact, provides technical advice
- **QA Agent (Quincy)**: Analyzes testing impact, updates AT test cases, evaluates regression testing needs
- **Human User**: Provides change requests, confirms change understanding, approves final changes

## Reviewers
- **Human User**: Reviews change impact analysis, confirms document updates, approves change implementation
- **PM/PO Agent (Victoria)**: Reviews business logic consistency and priority reasonableness
- **SD Agent (Marcus)**: Reviews technical design consistency and architecture integrity

# =============================================================================
# Input and Prerequisites
# =============================================================================

## Required Input Documents
- **Change Request**: Text description, screenshots, or mixed input of change requirements
- **Existing Documents**: Related PRD, FRD, SRD, AT documents
- **Project Background**: Current Sprint status, project timeline, resource constraints

## Prerequisites
- Project has established PRD/FRD/SRD/AT documentation system
- Existing document traceability relationships are clear
- Key stakeholders available for change confirmation and decision-making
- Sufficient time for impact analysis and document updates

## Required Resources
- **Tools and Systems**: Document collaboration platform, version control system, requirements management tool
- **Time Resources**: 1-3 working days, depending on change complexity
- **Human Resources**: Domain experts, technical team representatives, business representatives

# =============================================================================
# Execution Steps
# =============================================================================

## Step 1: Change Request Reception and Parsing
**Description**: Receive various forms of change requests and perform initial classification and impact identification

**Executor**: SA Agent (Lead), BA Agent (Support)

**Specific Tasks**:
1. **Change Request Classification and Numbering**
   - Text Change Request: Numbered as CHG-TXT-YYYY-MM-DD-XXX
   - Screenshot Change Request: Numbered as CHG-SCR-YYYY-MM-DD-XXX
   - Mixed Input Request: Numbered as CHG-MIX-YYYY-MM-DD-XXX

2. **Change Type Identification**
   - Feature Addition
   - Feature Modification  
   - Feature Removal
   - Priority Change
   - Technical Change

3. **Initial Impact Identification**
   - Identify potentially affected document types (PRD/FRD/SRD/AT)
   - Mark urgency and complexity of change
   - Prepare for Human-AI collaboration confirmation

**【Human-AI Collaboration Checkpoint 1】Change Understanding and Scope Confirmation**:
- **Pause workflow**, present change parsing results
- **Present Content**:
  - Change request number and classification
  - Change type and description
  - Initial impact scope estimation
  - Change complexity assessment
- **Human needs to confirm**:
  1. Is the change type identification correct?
  2. Is the change description complete and accurate?
  3. Are there any missing related change requirements?
  4. What is the priority and timeline requirement of the change?
- **Confirmation Options**:
  - A. Understanding correct, continue analysis
  - B. Need to correct understanding, please provide clarification
  - C. Need to supplement more change details

**Checkpoints**:
- [ ] Change request correctly classified and numbered
- [ ] Change type clearly identified
- [ ] Human confirmed change understanding is correct

**Quality Standards**:
- Change description is clear and specific, unambiguous
- Change type classification is accurate
- All related change requirements collected

---

## Step 2: Traceability Chain Impact Analysis
**Description**: Analyze the complete impact scope of changes based on PRD → FRD → SRD → AT traceability chain

**Executor**: SA Agent (Lead), BA Agent (Support)

**Specific Tasks**:
1. **Traceability Chain Starting Point Identification**
   - Determine which document level the change starts from (PRD/FRD/SRD)
   - Identify root cause of change (business requirement/functional adjustment/technical limitation)

2. **Downstream Impact Analysis**
   - If PRD change: Analyze impact on FRD, SRD, AT
   - If FRD change: Analyze impact on SRD, AT  
   - If SRD change: Analyze impact on AT

3. **Upstream Consistency Check**
   - Confirm change consistency with upstream documents
   - Identify upstream content that needs synchronized updates

4. **Affected Documents List**
   - List all documents that need updating
   - Mark specific affected sections and content
   - Assess change complexity and workload

**【Human-AI Collaboration Checkpoint 2】Impact Scope Confirmation**:
- **Pause workflow**, present impact analysis results
- **Present Content**:
  - Traceability chain impact diagram
  - Affected documents list and specific sections
  - Change complexity and workload assessment
  - Potential risks and dependencies
- **Human needs to confirm**:
  1. Is the impact scope analysis complete?
  2. Are there any missing impact items?
  3. Is the change risk and complexity assessment reasonable?
  4. Does the change scope need adjustment?
- **Confirmation Options**:
  - A. Impact analysis correct, continue assessment
  - B. Need to supplement impact analysis
  - C. Change scope too large, needs to be split
  - D. Change risk too high, consider cancellation

**Checkpoints**:
- [ ] Traceability chain impact analysis completed
- [ ] All affected documents identified
- [ ] Change complexity assessed
- [ ] Human confirmed impact scope

**Quality Standards**:
- Impact analysis covers complete traceability chain
- All affected documents and sections identified
- Risk assessment is accurate and reasonable

---

## Step 3: Multi-Agent Collaborative Assessment
**Description**: Various professional Agents assess change feasibility and impact from different perspectives

**Executor**: Multi-Agent Collaboration (SA leads coordination)

**Specific Tasks**:
1. **PM/PO Agent Assessment**:
   - Assess impact of change on Sprint goals (PRD level)
   - Confirm business value and return on investment
   - Check consistency with product strategy
   - Assess impact on stakeholders

2. **SA Agent Assessment**:
   - Assess logic of functional requirement changes (FRD level)
   - Analyze User Stories and AC adjustment needs
   - Confirm domain knowledge consistency
   - Assess impact on user experience

3. **SD Agent Assessment**:
   - Assess technical feasibility and implementation complexity (SRD level)
   - Analyze impact on system architecture
   - Assess API and data model adjustment needs
   - Estimate technical implementation workload

4. **QA Agent Assessment**:
   - Assess impact on testing strategy (AT level)
   - Identify test cases that need updating
   - Assess regression testing scope
   - Estimate testing workload

**【Human-AI Collaboration Checkpoint 3】Feasibility and Priority Confirmation**:
- **Pause workflow**, present multi-Agent assessment results
- **Present Content**:
  - Assessment results and recommendations from each Agent
  - Business value vs technical complexity analysis
  - Resource requirements and timeline estimation
  - Risk and dependency assessment
- **Human needs to confirm**:
  1. Are the assessments from each professional perspective reasonable?
  2. What is the change priority?
  3. Is it within acceptable timeline and resource range?
  4. Do you approve proceeding with change implementation?
- **Confirmation Options**:
  - A. Approve change, continue execution
  - B. Approve but adjust scope or timeline
  - C. Defer change, need more information
  - D. Reject change, risk or cost too high

**Checkpoints**:
- [ ] All Agent assessments completed
- [ ] Business value and technical feasibility assessed
- [ ] Resource and timeline requirements confirmed
- [ ] Human has made change decision

**Quality Standards**:
- Assessment covers business, technical, and testing aspects
- Workload estimation is reasonable and credible
- Risk identification is complete and accurate

---

## Step 4: Document Update Execution
**Description**: Update related document content in traceability chain order

**Executor**: Agent Collaboration (according to document responsibility division)

**Specific Tasks**:
1. **PRD Update** (PM/PO Agent leads):
   - Update Sprint goals and scope (if applicable)
   - Adjust key deliverables
   - Update risks and dependencies
   - Correct business objectives and success criteria

2. **FRD Update** (SA Agent leads):
   - Add, modify, or delete User Stories (US-XXX)
   - Update corresponding Acceptance Criteria (AC-XXX-X)
   - Adjust feature priority and dependencies
   - Update business rules and constraints

3. **SRD Update** (SD Agent leads):
   - Update system architecture and design
   - Correct API specifications and data model
   - Adjust technical implementation specifications
   - Update non-functional requirements

4. **AT Update** (QA Agent leads):
   - Update test cases (AT-XXX-XX)
   - Correct test data and environment requirements
   - Adjust testing strategy and scope
   - Update acceptance criteria testability

**【Human-AI Collaboration Checkpoint 4】Document Update Content Confirmation**:
- **Pause workflow**, present all document update content
- **Present Content**:
  - Specific update content comparison for each document
  - List of added, modified, and deleted items
  - Changes to numbering and reference relationships
  - Version control and change records
- **Human needs to confirm**:
  1. Does document update content correctly reflect change requirements?
  2. Are numbering and reference relationships correct?
  3. Are there any missing or incorrect updates?
  4. Are version records complete?
- **Confirmation Options**:
  - A. Document updates correct, continue validation
  - B. Need to correct some update content
  - C. Need to re-update specific documents

**Checkpoints**:
- [ ] All affected documents updated
- [ ] Numbering and reference relationships correct
- [ ] Version control records complete
- [ ] Human confirmed update content

**Quality Standards**:
- Update content accurately reflects change requirements
- Maintains original document format and structure
- Numbering system consistency maintained

---

## Step 5: Consistency Validation
**Description**: Check consistency and traceability chain integrity of all updated documents

**Executor**: SA Agent (Lead), BA Agent (Support)

**Specific Tasks**:
1. **Traceability Chain Integrity Validation**:
   - All requirements in PRD have corresponding FRD User Stories
   - All User Stories in FRD have corresponding SRD design
   - All ACs in FRD have corresponding AT test cases
   - SRD design supports all FRD requirements

2. **Cross-Document Reference Check**:
   - Confirm all cross-document references are correct (Markdown internal links)
   - Check numbering consistency (US, AC, AT numbering correspondence)
   - Verify referenced content still exists and is correct

3. **Content Consistency Check**:
   - Terminology and definitions consistent across all documents
   - Business rules and constraints without contradictions
   - Technical specifications and functional requirements aligned

4. **Contradiction Identification and Resolution**:
   - List all discovered inconsistencies
   - Analyze root causes of contradictions
   - Provide resolution options

**【Human-AI Collaboration Checkpoint 5】Consistency Validation Confirmation**:
- **Pause workflow**, present consistency check results
- **Present Content**:
  - Traceability chain integrity check results
  - Cross-document reference validation report
  - Discovered inconsistencies and solutions
  - Overall document quality assessment
- **Human needs to confirm**:
  1. Are consistency check results accurate?
  2. Do you accept the proposed solutions?
  3. Are there other consistency issues to address?
  4. Does document quality meet requirements?
- **Confirmation Options**:
  - A. Consistency validation passed, continue recording
  - B. Need to fix discovered inconsistency issues
  - C. Need additional consistency checks

**Checkpoints**:
- [ ] Traceability chain integrity validated
- [ ] Cross-document references checked
- [ ] Content consistency confirmed
- [ ] All contradictions resolved

**Quality Standards**:
- Traceability chain has no breaks or gaps
- All references are correct and valid
- No logical contradictions between documents

---

## Step 6: Change Recording and Approval
**Description**: Record change process and results, complete final approval and notification

**Executor**: BA Agent (Lead), SA Agent (Support)

**Specific Tasks**:
1. **Change Record Document Generation**:
   - Use Change_Request_Template to record change request
   - Use Change_Impact_Analysis to record impact analysis
   - Update Change_History_Log for change history

2. **Key Information Recording**:
   - Original content and number of change request
   - Change decision process and reasoning
   - Version information of all updated documents
   - Personnel involved in decision and timing

3. **Change Notification Preparation**:
   - Prepare change notification for stakeholders
   - Compile impact summary of change on project
   - Provide access links to updated documents

4. **Final Approval Confirmation**:
   - Confirm all necessary approvals obtained
   - Record official approval time and personnel
   - Complete change status update

**【Human-AI Collaboration Checkpoint 6】Final Change Approval**:
- **Pause workflow**, present complete change summary
- **Present Content**:
  - Complete change request summary
  - List of all updated documents and versions
  - Change impact and risk summary
  - Subsequent execution plan
- **Human needs to confirm**:
  1. Are change records complete and accurate?
  2. Do you agree to officially approve this change?
  3. Is change notification content appropriate?
  4. Are there other items needing attention?
- **Confirmation Options**:
  - A. Officially approve change, send notification
  - B. Approve but need to modify notification content
  - C. Defer approval, need more confirmation

**Checkpoints**:
- [ ] Change record documents generated
- [ ] Key information completely recorded
- [ ] Change notification prepared
- [ ] Final approval obtained

# =============================================================================
# Output and Delivery
# =============================================================================

## Main Deliverables
- **Updated Project Documents**: Corrected PRD, FRD, SRD, AT documents
- **Change Request Record**: Complete change request documentation (Change_Request_Template)
- **Change Impact Analysis Report**: Detailed impact assessment and risk analysis (Change_Impact_Analysis)
- **Change History Record**: Updated change history log (Change_History_Log)
- **Consistency Validation Report**: Document consistency check results and solutions
- **Stakeholder Notification**: Change notification and impact description

## Delivery Standards
- **Completeness**: All affected documents correctly updated, no omissions
- **Accuracy**: Document update content accurately reflects change requirements
- **Traceability**: Maintain complete PRD → FRD → SRD → AT traceability chain
- **Consistency**: No logical contradictions or content conflicts between documents
- **Maintainability**: Change records complete, convenient for future maintenance and tracking

## Acceptance Criteria
- [ ] All affected documents updated in traceability chain order
- [ ] Reference relationships and numbering system correct between documents
- [ ] Consistency validation passed, no major contradictions
- [ ] Change records complete, including decision rationale and impact analysis
- [ ] Stakeholders confirmed and approved change
- [ ] All document versions correctly marked and archived

## Subsequent Process Handoff
- **Handoff to**: Related development team or next Sprint planning process
- **Handoff Content**: Complete updated document set, change records, execution plan
- **Handoff Standards**: All document versions consistent, change impact fully communicated

# =============================================================================
# Collaboration and Integration
# =============================================================================
# Collaboration and Integration
# =============================================================================

## Prerequisite Workflows
- **unified-requirements-extraction**: When requirements extraction finds conflicts with existing requirements
- **requirements-validation-and-documentation**: When validation process requires requirements adjustment
- **user-story-and-design**: When design phase discovers need for requirements adjustment

## Subsequent Workflows  
- **requirements-validation-and-documentation**: Re-validation after major changes
- **user-story-and-design**: Redesign when involving system design changes
- **sprint-planning**: Impact assessment of changes on Sprint planning

## Parallel Workflows
- **stakeholder-communication**: Stakeholder communication during change process
- **risk-management**: Continuous monitoring and management of change risks

## Agent Collaboration Rules
- **Collaboration Model**: SA Agent leads coordination, professional Agents provide expert assessments, BA Agent handles communication and recording
- **Communication Protocol**: Each checkpoint requires relevant Agent participation, important decisions require human approval
- **Conflict Resolution**: Technical disputes decided by SD Agent, business disputes decided by PM/PO Agent, process issues coordinated by SA Agent

# =============================================================================
# Quality Control and Monitoring
# =============================================================================

## Quality Checkpoints
- **Checkpoint 1**: Change understanding correctness - Ensure change requirements are correctly parsed and classified
- **Checkpoint 2**: Impact analysis completeness - Ensure all impacts are identified and assessed
- **Checkpoint 3**: Document update correctness - Ensure document updates accurately reflect change requirements
- **Checkpoint 4**: Consistency validation passed - Ensure no contradictions between documents and traceability chain is complete
- **Checkpoint 5**: Change record completeness - Ensure change process and decisions are completely recorded

## Risk Control
- **Risk 1**: Change scope expansion out of control - Strictly control scope at each checkpoint, split changes if necessary
- **Risk 2**: Document consistency destroyed - Use systematic validation process to ensure traceability chain integrity
- **Risk 3**: Insufficient stakeholder communication - Establish standard notification process to ensure sufficient communication
- **Risk 4**: Change records lost - Use standard templates and version control to ensure complete records

## Success Metrics
- **Metric 1**: Change implementation success rate above 95%, no major rework
- **Metric 2**: Document consistency check pass rate of 100%
- **Metric 3**: Stakeholder satisfaction above 4.0/5.0
- **Metric 4**: Change record completeness of 100%, convenient for subsequent tracking

# =============================================================================
# AISDLC Integration Description
# =============================================================================

## Integration with Agent Configuration
This workflow is fully compatible with AISDLC Agent configuration:
- Corresponds to SA Agent's `requirements_change_management` workflow
- Integrates professional assessment capabilities of PM/PO, SD, QA Agents
- Supports BA Agent's collaboration and record management responsibilities

## Document Process Integration
Fully supports AISDLC core document process:
```
PRD → FRD → SRD → Implementation → AT → Test Report
```
Ensures changes do not destroy document traceability chain integrity.

## Traceability Chain Support
Maintains complete requirements traceability chain:
```
Business Need → User Story → Acceptance Criteria → Acceptance Test → Implementation
```
All changes are made within the traceability chain framework, ensuring traceability.