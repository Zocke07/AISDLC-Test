# Requirements Change Management Workflow

## 🔒 Mandatory Execution Configuration
```yaml
# AISDLC Execution Configuration - LLM Must Strictly Follow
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

> ⚠️ **LLM Notice**: When executing this workflow, you must load sa-analyst.yaml (primary) + all supporting agents configurations and enforce all rules.

---

A requirements change management process designed based on the AISDLC framework, specifically handling updates, modifications, and adjustments to existing requirements, ensuring consistency between documents and integrity of the traceability chain.

# =============================================================================
# Workflow Basic Information
# =============================================================================

## Workflow Name
**Requirements Change Management Workflow**

## Description
This workflow specifically handles change requests for existing requirements, including feature additions, feature modifications, feature removals, and priority adjustments. The core feature is conducting impact analysis based on the PRD → FRD → SRD → AT traceability chain, ensuring all changes correctly update related documents and maintain consistency between documents.

## Applicable Scenarios
- **When to Use**: When receiving change requests for existing features, when adjustments to defined requirements are needed
- **Applicable Projects**: Projects with existing PRD/FRD/SRD/AT documents that require requirements adjustments
- **Execution Frequency**: On-demand execution, triggered when change requests are received

## Trigger Conditions
- Stakeholders submit feature change requests (text, screenshots, or mixed input)
- Existing requirements conflict with newly discovered business needs
- Technical limitations require adjustments to original requirement designs
- Incomplete or incorrect requirements discovered during Sprint execution

# =============================================================================
# Roles and Responsibilities
# =============================================================================

## Primary Owner
**Agent Role**: SA Agent (Amanda - System Analyst)
**Responsibility**: Responsible for change request analysis, impact assessment, document update coordination, and consistency verification

## Participants
- **BA Agent (Beatrice)**: Assists with impact analysis, stakeholder communication, change record management
- **PM/PO Agent (Victoria)**: Evaluates business value, confirms priorities, reviews PRD-level changes
- **SD Agent (Marcus)**: Assesses technical feasibility, analyzes SRD-level impacts, provides technical recommendations
- **QA Agent (Quincy)**: Analyzes testing impacts, updates AT test cases, evaluates regression testing requirements
- **Human User**: Provides change requests, confirms change understanding, approves final changes

## Reviewers
- **Human User**: Reviews change impact analysis, confirms document updates, approves change implementation
- **PM/PO Agent (Victoria)**: Reviews business logic consistency and priority reasonableness
- **SD Agent (Marcus)**: Reviews technical design consistency and architecture integrity

# =============================================================================
# Inputs and Prerequisites
# =============================================================================

## Required Input Documents
- **Change Request**: Text descriptions, screenshots, or mixed input change requirements
- **Existing Documents**: Related PRD, FRD, SRD, AT documents
- **Project Background Information**: Current Sprint status, project timeline, resource constraints

## Prerequisites
- Project has established PRD/FRD/SRD/AT document system
- Traceability chain relationships of existing documents are clear
- Key stakeholders are available for change confirmation and decision-making
- Sufficient time for impact analysis and document updates

## Required Resources
- **Tools and Systems**: Document collaboration platform, version control system, requirements management tools
- **Time Resources**: 1-3 business days, depending on change complexity
- **Human Resources**: Domain experts, technical team representatives, business representatives

# =============================================================================
# Execution Steps
# =============================================================================

## Step 1: Change Request Receipt and Parsing
**Description**: Receive change requests in various forms and perform initial classification and impact identification

**Executor**: SA Agent (Lead), BA Agent (Support)

**Specific Tasks**:
1. **Change Request Classification and Numbering**
   - Text change requests: Numbered as CHG-TXT-YYYY-MM-DD-XXX
   - Screenshot change requests: Numbered as CHG-SCR-YYYY-MM-DD-XXX
   - Mixed input requests: Numbered as CHG-MIX-YYYY-MM-DD-XXX

2. **Change Type Identification**
   - Feature Addition
   - Feature Modification  
   - Feature Removal
   - Priority Change
   - Technical Change

3. **Initial Impact Identification**
   - Identify potentially affected document types (PRD/FRD/SRD/AT)
   - Mark urgency and complexity of the change
   - Prepare for human-AI collaboration confirmation

**[Human-AI Collaboration Checkpoint 1] Change Understanding and Scope Confirmation**:
- **Pause the process**, present change parsing results
- **Present Content**:
  - Change request number and classification
  - Change type and description
  - Initial impact scope estimation
  - Change complexity assessment
- **Human Needs to Confirm**:
  1. Is the change type identification correct?
  2. Is the change description complete and accurate?
  3. Are there any missing related change requirements?
  4. What is the priority and timeline requirement for the change?
- **Confirmation Options**:
  - A. Understanding is correct, continue analysis
  - B. Need to correct understanding, please provide clarification
  - C. Need to supplement more change details

**Checkpoints**:
- [ ] Change request has been correctly classified and numbered
- [ ] Change type has been clearly identified
- [ ] Human has confirmed change understanding is correct

**Quality Standards**:
- Change description is clear and specific, without ambiguity
- Change type classification is accurate
- All related change requirements have been collected

---

## Step 2: Traceability Chain Impact Analysis
**Description**: Analyze the complete impact scope of changes based on the PRD → FRD → SRD → AT traceability chain

**Executor**: SA Agent (Lead), BA Agent (Support)

**Specific Tasks**:
1. **Traceability Chain Starting Point Identification**
   - Determine which document level the change starts from (PRD/FRD/SRD)
   - Identify the root cause of the change (business requirement/functional adjustment/technical limitation)

2. **Downstream Impact Analysis**
   - If PRD change: Analyze impacts on FRD, SRD, AT
   - If FRD change: Analyze impacts on SRD, AT  
   - If SRD change: Analyze impacts on AT

3. **Upstream Consistency Check**
   - Confirm consistency of changes with upstream documents
   - Identify upstream content that needs synchronized updates

4. **Affected Document List**
   - List all documents that need updates
   - Mark specific affected sections and content
   - Assess change complexity and workload

**[Human-AI Collaboration Checkpoint 2] Impact Scope Confirmation**:
- **Pause the process**, present impact analysis results
- **Present Content**:
  - Traceability chain impact diagram
  - Affected document list and specific sections
  - Change complexity and workload assessment
  - Potential risks and dependencies
- **Human Needs to Confirm**:
  1. Is the impact scope analysis complete?
  2. Are there any missing impact items?
  3. Is the risk and complexity assessment reasonable?
  4. Does the change scope need adjustment?
- **Confirmation Options**:
  - A. Impact analysis is correct, continue assessment
  - B. Need to supplement impact analysis
  - C. Change scope is too large, needs to be split
  - D. Change risk is too high, consider cancellation

**Checkpoints**:
- [ ] Traceability chain impact analysis completed
- [ ] All affected documents identified
- [ ] Change complexity assessed
- [ ] Human has confirmed impact scope

**Quality Standards**:
- Impact analysis covers the complete traceability chain
- All affected documents and sections identified
- Risk assessment is accurate and reasonable

---

## Step 3: Multi-Agent Collaborative Assessment
**Description**: Each specialized Agent evaluates the feasibility and impact of changes from different perspectives

**Executor**: Multi-Agent Collaboration (SA leads coordination)

**Specific Tasks**:
1. **PM/PO Agent Assessment**:
   - Evaluate change impact on Sprint goals (PRD level)
   - Confirm business value and return on investment
   - Check alignment with product strategy
   - Assess impact on stakeholders

2. **SA Agent Assessment**:
   - Evaluate logical consistency of functional requirement changes (FRD level)
   - Analyze User Stories and AC adjustment requirements
   - Confirm domain knowledge consistency
   - Assess impact on user experience

3. **SD Agent Assessment**:
   - Evaluate technical feasibility and implementation complexity (SRD level)
   - Analyze impact on system architecture
   - Assess API and data model adjustment requirements
   - Estimate technical implementation workload

4. **QA Agent Assessment**:
   - Evaluate impact on testing strategy (AT level)
   - Identify test cases that need updates
   - Assess regression testing scope
   - Estimate testing workload

**[Human-AI Collaboration Checkpoint 3] Feasibility and Priority Confirmation**:
- **Pause the process**, present multi-Agent assessment results
- **Present Content**:
  - Assessment results and recommendations from each Agent
  - Business value vs. technical complexity analysis
  - Resource requirements and timeline estimation
  - Risk and dependency assessment
- **Human Needs to Confirm**:
  1. Are the assessments from each professional perspective reasonable?
  2. What is the priority of the change?
  3. Is it within acceptable timeline and resource constraints?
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

**Executor**: Agent collaboration (according to document responsibility division)

**Specific Tasks**:
1. **PRD Update** (PM/PO Agent leads):
   - Update Sprint goals and scope (if applicable)
   - Adjust key deliverables
   - Update risks and dependencies
   - Correct business objectives and success criteria

2. **FRD Update** (SA Agent leads):
   - Add, modify, or delete User Stories (US-XXX)
   - Update corresponding Acceptance Criteria (AC-XXX-X)
   - Adjust feature priorities and dependencies
   - Update business rules and constraints

3. **SRD Update** (SD Agent leads):
   - Update system architecture and design
   - Correct API specifications and data models
   - Adjust technical implementation specifications
   - Update non-functional requirements

4. **AT Update** (QA Agent leads):
   - Update test cases (AT-XXX-XX)
   - Correct test data and environment requirements
   - Adjust testing strategy and scope
   - Update testability of acceptance criteria

**[Human-AI Collaboration Checkpoint 4] Document Update Content Confirmation**:
- **Pause the process**, present all document update content
- **Present Content**:
  - Specific update content comparison for each document
  - List of added, modified, and deleted items
  - Numbering and reference relationship changes
  - Version control and change records
- **Human Needs to Confirm**:
  1. Does the document update content correctly reflect the change requirements?
  2. Are the numbering and reference relationships correct?
  3. Are there any missing or incorrect updates?
  4. Are the version records complete?
- **Confirmation Options**:
  - A. Document updates are correct, continue verification
  - B. Need to correct some update content
  - C. Need to re-update specific documents

**Checkpoints**:
- [ ] All affected documents have been updated
- [ ] Numbering and reference relationships are correct
- [ ] Version control records are complete
- [ ] Human has confirmed update content

**Quality Standards**:
- Update content accurately reflects change requirements
- Maintains original document format and structure
- Numbering system consistency maintained

---

## Step 5: Consistency Verification
**Description**: Check consistency and traceability chain integrity of all updated documents

**Executor**: SA Agent (Lead), BA Agent (Support)

**Specific Tasks**:
1. **Traceability Chain Integrity Verification**:
   - Requirements in PRD have corresponding FRD User Stories
   - User Stories in FRD have corresponding SRD designs
   - ACs in FRD have corresponding AT test cases
   - SRD designs support all FRD requirements

2. **Cross-Document Reference Check**:
   - Confirm all cross-document references are correct (Markdown internal links)
   - Check numbering consistency (US, AC, AT numbering correspondence)
   - Verify referenced content still exists and is correct

3. **Content Consistency Check**:
   - Terminology and definitions are consistent across all documents
   - Business rules and constraints have no contradictions
   - Technical specifications and functional requirements correspond

4. **Contradiction Identification and Resolution**:
   - List all discovered inconsistencies
   - Analyze root causes of contradictions
   - Provide solution options

**[Human-AI Collaboration Checkpoint 5] Consistency Verification Confirmation**:
- **Pause the process**, present consistency check results
- **Present Content**:
  - Traceability chain integrity check results
  - Cross-document reference verification report
  - Discovered inconsistencies and solutions
  - Overall document quality assessment
- **Human Needs to Confirm**:
  1. Are the consistency check results accurate?
  2. Do you accept the proposed solutions?
  3. Are there other consistency issues that need attention?
  4. Does the document quality meet requirements?
- **Confirmation Options**:
  - A. Consistency verification passed, continue recording
  - B. Need to fix discovered inconsistency issues
  - C. Need additional consistency checks

**Checkpoints**:
- [ ] Traceability chain integrity verified
- [ ] Cross-document references checked
- [ ] Content consistency confirmed
- [ ] All contradictions resolved

**Quality Standards**:
- Traceability chain has no breaks or omissions
- All references are correct and valid
- No logical contradictions between documents

---

## Step 6: Change Record and Approval
**Description**: Record the change process and results, complete final approval and notification

**Executor**: BA Agent (Lead), SA Agent (Support)

**Specific Tasks**:
1. **Change Record Document Generation**:
   - Use Change_Request_Template to record change requests
   - Use Change_Impact_Analysis to record impact analysis
   - Update Change_History_Log to record change history

2. **Key Information Recording**:
   - Original content and number of change request
   - Change decision process and rationale
   - Version information of all updated documents
   - Personnel involved in decision-making and timestamps

3. **Change Notification Preparation**:
   - Prepare change notifications for stakeholders
   - Compile summary of change impact on the project
   - Provide access links to updated documents

4. **Final Approval Confirmation**:
   - Confirm all necessary approvals have been obtained
   - Record formal approval time and personnel
   - Complete change status update

**[Human-AI Collaboration Checkpoint 6] Final Change Approval**:
- **Pause the process**, present complete change summary
- **Present Content**:
  - Complete change request summary
  - List of all updated documents and versions
  - Change impact and risk summary
  - Follow-up execution plan
- **Human Needs to Confirm**:
  1. Are the change records complete and accurate?
  2. Do you agree to formally approve this change?
  3. Is the change notification content appropriate?
  4. Are there other matters that need attention?
- **Confirmation Options**:
  - A. Formally approve change, send notification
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
- **Change Request Record**: Complete change request document (Change_Request_Template)
- **Change Impact Analysis Report**: Detailed impact assessment and risk analysis (Change_Impact_Analysis)
- **Change History Record**: Updated change history log (Change_History_Log)
- **Consistency Verification Report**: Document consistency check results and solutions
- **Stakeholder Notification**: Change notification and impact explanation

## Delivery Standards
- **Completeness**: All affected documents have been correctly updated, no omissions
- **Accuracy**: Document update content accurately reflects change requirements
- **Traceability**: Maintains complete PRD → FRD → SRD → AT traceability chain
- **Consistency**: No logical contradictions or content conflicts between documents
- **Maintainability**: Change records are complete, facilitating future maintenance and tracking

## Acceptance Criteria
- [ ] All affected documents have been updated in traceability chain order
- [ ] Document reference relationships and numbering systems are correct
- [ ] Consistency verification passed, no major contradictions
- [ ] Change records are complete, including decision rationale and impact analysis
- [ ] Stakeholders have confirmed and approved the change
- [ ] All document versions have been correctly marked and archived

## Follow-up Process Handover
- **Handover To**: Relevant development team or next Sprint planning process
- **Handover Content**: Complete updated document set, change records, execution plan
- **Handover Standards**: All document versions are consistent, change impacts have been fully communicated

# =============================================================================
# Collaboration and Integration
# =============================================================================

## Preceding Workflows
- **unified-requirements-extraction**: When requirements extraction discovers conflicts with existing requirements
- **requirements-validation-and-documentation**: When requirements need adjustment during validation process
- **user-story-and-design**: When requirement adjustments are needed during design phase

## Subsequent Workflows  
- **requirements-validation-and-documentation**: Re-validation after major changes
- **user-story-and-design**: Redesign when system design changes are involved
- **sprint-planning**: Impact assessment of changes on Sprint planning

## Parallel Workflows
- **stakeholder-communication**: Stakeholder communication during change process
- **risk-management**: Continuous monitoring and management of change risks

## Agent Collaboration Rules
- **Collaboration Mode**: SA Agent leads coordination, each specialized Agent provides professional assessment, BA Agent handles communication and records
- **Communication Protocol**: Each checkpoint requires relevant Agent participation, important decisions require human approval
- **Conflict Resolution**: Technical disputes decided by SD Agent, business disputes decided by PM/PO Agent, process issues coordinated by SA Agent

# =============================================================================
# Quality Control and Monitoring
# =============================================================================

## Quality Checkpoints
- **Checkpoint 1**: Change understanding correctness - Ensure change requirements are correctly parsed and classified
- **Checkpoint 2**: Impact analysis completeness - Ensure all impacts are identified and assessed
- **Checkpoint 3**: Document update correctness - Ensure document updates accurately reflect change requirements
- **Checkpoint 4**: Consistency verification passed - Ensure no contradictions between documents and traceability chain is complete
- **Checkpoint 5**: Change record completeness - Ensure change process and decisions are completely recorded

## Risk Control
- **Risk 1**: Uncontrolled scope expansion - Strictly control scope at each checkpoint, split changes if necessary
- **Risk 2**: Document consistency damage - Use systematic verification process to ensure traceability chain integrity
- **Risk 3**: Insufficient stakeholder communication - Establish standard notification process to ensure adequate communication
- **Risk 4**: Change record loss - Use standard templates and version control to ensure complete records

## Success Metrics
- **Metric 1**: Change implementation success rate reaches 95% or above, no major rework
- **Metric 2**: Document consistency check pass rate reaches 100%
- **Metric 3**: Stakeholder satisfaction reaches 4.0/5.0 or above
- **Metric 4**: Change record completeness reaches 100%, facilitating subsequent tracking

# =============================================================================
# AISDLC Integration Description
# =============================================================================

## Integration with Agent Configuration
This workflow is fully compatible with AISDLC Agent configurations:
- Corresponds to SA Agent's `requirements_change_management` workflow
- Integrates professional assessment capabilities of PM/PO, SD, QA Agents
- Supports BA Agent's collaboration and record management responsibilities

## Document Flow Integration
Fully supports AISDLC's core document flow:
```
PRD → FRD → SRD → Implementation → AT → Test Report
```
Ensures changes do not break the integrity of the document traceability chain.

## Traceability Chain Support
Maintains complete requirements traceability chain:
```
Business Need → User Story → Acceptance Criteria → Acceptance Test → Implementation
```
All changes are made within the traceability chain framework, ensuring traceability.