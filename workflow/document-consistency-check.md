# Document Consistency Check Workflow

## 🔒 Mandatory Execution Configuration
```yaml
# AISDLC Execution Configuration - LLM Must Strictly Follow
agent_binding:
  primary: agent/sa-analyst.yaml
  supporting:
    - agent/sd-architect.yaml
    - agent/qa-tester.yaml
  rules_enforcement: MANDATORY
  auto_load: true

execution_control:
  skip_confirmation: false
  require_human_interaction: true
  validation_checkpoints: enabled
  
workflow_priority: AGENT_RULES_FIRST
```

> ⚠️ **LLM Notice**: When executing this workflow, you must load sa-analyst.yaml (primary) + sd-architect.yaml + qa-tester.yaml (supporting) configurations and enforce all rules.

---

A document consistency check workflow designed based on the AISDLC framework, ensuring all project documents maintain high consistency, complete requirements traceability chain, and standardized format.

# =============================================================================
# Workflow Basic Information
# =============================================================================

## Workflow Name
**Document Consistency Check Workflow**

## Description
This workflow is used to systematically check and verify the consistency, completeness, and correctness of all documents in AISDLC projects. It scans all documents including PRD, FRD, SRD, API specifications, AT, etc., checks the completeness of requirements traceability chain, validity of cross-references, consistency of content descriptions, and generates detailed quality reports and improvement recommendations.

## Applicable Scenarios
- **Regular Quality Check**: Comprehensive check at the end of each Sprint or milestone
- **After Document Updates**: Ensure consistency maintenance when multiple documents are updated simultaneously
- **Pre-delivery Verification**: Document quality confirmation before important delivery milestones
- **New Team Member Onboarding**: Help new members understand document status and quality requirements
- **Compliance Review Preparation**: Prepare documents for external audits or compliance checks

## Trigger Conditions
- Important document updates completed (e.g., PRD, FRD revisions)
- Sprint cycle ends, preparing for next development phase
- Inconsistent content discovered between documents
- Requirements traceability relationships added or modified
- Preparing for important delivery or milestone checkpoints

# =============================================================================
# Roles and Responsibilities
# =============================================================================

## Primary Owner
**Agent Role**: SA Agent (Amanda - System Analyst)
**Responsibility**: Coordinate overall document consistency check, execute the process, and generate quality reports

## Participants
- **PM/PO Agent (Victoria)**: Provide business requirements priority guidance, confirm repair sequence for important inconsistency issues
- **SD Agent (Marcus)**: Assist with consistency check and repair recommendations for technical documents (SRD, API specifications)
- **QA Agent (Quincy)**: Verify consistency and testability of test-related documents (AT, Test Report)
- **Backend/Frontend Developer Agent**: Provide consistency verification from technical implementation perspective
- **Human User**: Confirm check results and repair priorities at key decision points

## Reviewers
- **Human User**: Review consistency check reports, confirm issue severity and repair strategies
- **PM/PO Agent (Victoria)**: Review business logic-related inconsistency issues
- **SD Agent (Marcus)**: Review technical specification-related inconsistency issues

# =============================================================================
# Inputs and Prerequisites
# =============================================================================

## Required Input Documents
- **Project Document Directory**: Complete project document structure
- **PRD Document Set**: All Product Requirements Documents
- **FRD Document Set**: All Functional Requirements Documents
- **SRD Document Set**: All System Requirements Documents
- **API Specification Document Set**: All API specification documents (if applicable)
- **AT Document Set**: All Acceptance Test documents
- **Change Records**: Recent document change history

## Prerequisites
- Project document basic structure has been established
- Main documents (PRD, FRD, SRD) have completed initial versions
- Document directory structure conforms to AISDLC standards
- Has permission to read all relevant documents

## Required Resources
- **Check Tools**: Document scanning and content analysis capabilities
- **Template Standards**: AISDLC document template specifications
- **Tracing Mechanism**: Requirements traceability chain verification mechanism
- **Reporting Tools**: Ability to generate detailed check reports

# =============================================================================
# Execution Steps
# =============================================================================

## Step 1: Document Inventory and Structure Check
**Description**: Scan and inventory all project documents, check directory structure and naming conventions

**Executor**: SA Agent (Lead)

**Specific Tasks**:
1. **Directory Structure Scan**
   - Scan the entire project document directory structure
   - Check if it conforms to AISDLC standard structure
   - Identify missing required directories or documents
   - Check if document naming follows conventions

2. **Document List Creation**
   - Create a complete document list
   - Record basic information for each document (filename, path, size, modification time)
   - Classify document types (PRD, FRD, SRD, API, AT, etc.)
   - Identify duplicate, orphan, or abnormal documents

3. **Required Documents Check**
   - Confirm existence of required documents based on project requirements
   - Check completeness of core documents (PRD, FRD, SRD)
   - Verify existence of API-related documents (if system includes APIs)
   - Check completeness of supporting documents

4. **Preliminary Format Standards Check**
   - Check if documents use correct template format
   - Verify correctness of Markdown syntax
   - Check document metadata (title, version, date, author)

**Checkpoints**:
- [ ] Project directory structure scanned and conforms to standards
- [ ] Document list created and fully classified
- [ ] Required document existence confirmed
- [ ] Preliminary format standards check completed

**Quality Standards**:
- Directory structure fully conforms to AISDLC standards
- All core document types have corresponding files
- Document naming conventions are uniform and clear

---

## Step 2: Requirements Traceability Chain Completeness Verification
**Description**: Check the complete requirements traceability chain from PRD to AT

**Executor**: SA Agent (Lead), QA Agent (Supporting)

**Specific Tasks**:
1. **Numbering System Check**
   - Check continuity and uniqueness of User Story numbers (US-XXX)
   - Verify Acceptance Criteria numbering format (AC-XXX-X)
   - Confirm Acceptance Test numbering correspondence (AT-XXX-XX)
   - Check consistency of API naming conventions

2. **Vertical Traceability Chain Verification**
   - PRD → FRD: Confirm all requirements in PRD have corresponding FRD descriptions
   - FRD → SRD: Verify all User Stories in FRD have corresponding technical designs
   - SRD → API Spec: Check all APIs in SRD have detailed specification documents
   - FRD → AT: Confirm all ACs in FRD have corresponding test cases

3. **Horizontal Association Check**
   - Check consistency of the same requirement across different documents
   - Verify dependency relationships between related requirements
   - Confirm impact scope tracking for requirement changes

4. **Traceability Matrix Update**
   - Create or update requirements traceability matrix
   - Identify missing traceability relationships
   - Record traceability chain break points

**【Human-AI Collaboration Checkpoint 1】Traceability Chain Issue Confirmation**:
- **Pause workflow**, present traceability chain check results
- **Present Content**:
  - Traceability chain completeness report: Complete and missing traceability relationships
  - Numbering system issues: Duplicate, missing, or incorrectly formatted numbers
  - Break point analysis: Specific traceability chain break locations and impacts
  - Repair recommendations: Specific repair solutions for each issue
- **Human Needs to Confirm**:
  1. Severity assessment of traceability chain breaks?
  2. Which issues need priority repair?
  3. Accept the recommended repair solutions?
  4. Are there other traceability relationships that need special attention?
- **Confirmation Options**:
  1. Confirm issue assessment, repair according to recommended priorities
  2. Adjust issue priorities, reorder repair sequence
  3. Temporarily accept some issues, focus on high-priority problems
  4. Need more detailed impact analysis before deciding

**Checkpoints**:
- [ ] Requirements numbering system check completed
- [ ] **Human user has confirmed traceability chain issue priorities**
- [ ] Vertical traceability chain completeness verified
- [ ] Traceability matrix updated

**Quality Standards**:
- Requirements traceability chain 95% or more complete
- **Traceability issues confirmed by human with repair plan**
- Numbering system unified with no duplicates

---

## Step 3: Cross-Reference Completeness Check
**Description**: Check internal links and cross-references between all documents

**Executor**: SA Agent (Lead)

**Specific Tasks**:
1. **Internal Link Scan**
   - Scan all Markdown link syntax
   - Check correctness of relative and absolute paths
   - Verify validity of anchor links (#section)
   - Identify all external links

2. **Cross-Reference Verification**
   - Check accuracy of inter-document references
   - Verify that referenced sections or paragraphs exist
   - Confirm consistency between referencing and referenced content
   - Check links for images, tables, and other resources

3. **Broken Link Detection**
   - Identify all invalid internal links
   - Detect links pointing to non-existent files or sections
   - Find breaks caused by path errors or filename changes
   - Record list of links that need repair

4. **Orphan Document Identification**
   - Find files not referenced by other documents
   - Identify potentially forgotten important documents
   - Check if link relationships need to be established

**Checkpoints**:
- [ ] All internal links scanned and verified
- [ ] Cross-reference accuracy checked
- [ ] Broken link list established
- [ ] Orphan documents identified

**Quality Standards**:
- Internal link validity rate 98% or higher
- All important documents have appropriate cross-references
- No orphan core documents

---

## Step 4: Content Consistency Deep Check
**Description**: Check consistency of the same concepts described across different documents

**Executor**: SA Agent (Lead), SD Agent (Technical Content), PM/PO Agent (Business Content)

**Specific Tasks**:
1. **Business Concept Consistency**
   - Check consistency of the same business requirements in PRD and FRD descriptions
   - Verify uniformity of business terminology usage
   - Confirm consistency of business process descriptions
   - Check consistency of user role definitions

2. **Technical Specification Consistency**
   - Compare consistency of technical requirements in FRD and SRD
   - Check correspondence between API specifications and SRD design
   - Verify consistency of database design across different documents
   - Confirm uniformity of system architecture descriptions

3. **Test Content Consistency**
   - Check correspondence between AT and ACs in FRD
   - Verify consistency between test cases and requirements
   - Confirm matching of test data with business scenarios
   - Check consistency of test results with expected behaviors

4. **Version Information Consistency**
   - Check version number synchronization of related documents
   - Verify consistency of revision history
   - Confirm completeness of change records
   - Check logical consistency of document dates

**Checkpoints**:
- [ ] Business concept consistency checked
- [ ] Technical specification consistency verified
- [ ] Test content consistency confirmed
- [ ] Version information consistency checked

**Quality Standards**:
- Core concept descriptions 90% or more consistent
- No major contradictions in technical specifications
- Version information fully synchronized

---

## Step 5: Format Standards Deep Verification
**Description**: Deep check format standard compliance of all documents

**Executor**: SA Agent (Lead)

**Specific Tasks**:
1. **Template Compliance Check**
   - Compare each document's structure with corresponding template
   - Check completeness of required fields
   - Verify correctness of section titles and numbering
   - Confirm uniformity of table formats

2. **Markdown Syntax Verification**
   - Check logical consistency of heading levels
   - Verify consistency of list formats
   - Confirm correctness of code blocks
   - Check standardization of table syntax

3. **Document Metadata Verification**
   - Check completeness of document information table
   - Verify format uniformity of revision history
   - Confirm accuracy of author information
   - Check consistency of date formats

4. **Content Structure Consistency**
   - Check uniformity of same document type structures
   - Verify consistency of section numbering system
   - Confirm standardization of reference formats
   - Check consistency of proper nouns

**Checkpoints**:
- [ ] Template compliance fully checked
- [ ] Markdown syntax verified
- [ ] Document metadata confirmed
- [ ] Content structure consistency checked

**Quality Standards**:
- Template compliance 95% or higher
- Markdown syntax completely correct
- Document metadata complete and accurate

---

## Step 6: Comprehensive Report Generation and Repair Recommendations
**Description**: Generate complete consistency check report and repair recommendations

**Executor**: SA Agent (Lead)

**Specific Tasks**:
1. **Issue Classification and Priority Sorting**
   - Classify all discovered issues (Critical, Severe, Normal, Minor)
   - Sort by business impact and repair difficulty
   - Establish issue repair timeline
   - Identify issues requiring collaborative repair

2. **Repair Recommendation Development**
   - Provide specific repair solutions for each issue
   - Estimate time and resources required for repair
   - Identify risks and dependencies in repair process
   - Provide best practice recommendations

3. **Quality Scoring and Trend Analysis**
   - Quantitatively score overall document quality
   - Compare trends with historical check results
   - Identify continuous improvement opportunities
   - Establish quality monitoring mechanism

4. **Follow-up Action Plan**
   - Develop detailed repair execution plan
   - Assign repair responsibilities and timelines
   - Establish repair progress tracking mechanism
   - Plan scope and timing of next check

**【Human-AI Collaboration Checkpoint 2】Check Results and Repair Strategy Confirmation**:
- **Pause workflow**, present complete check report
- **Present Content**:
  - Consistency check summary report: Comprehensive analysis of all issues
  - Issue priority ranking: Classified by severity and impact scope
  - Repair recommendation list: Specific repair solutions for each issue
  - Quality scoring report: Quantitative assessment of overall document quality
  - Action plan: Recommended repair timeline and responsibility assignment
- **Human Needs to Confirm**:
  1. Agree with issue priority ranking?
  2. Are repair recommendations feasible and reasonable?
  3. Is timeline and resource allocation appropriate?
  4. Need to adjust repair strategy?
- **Confirmation Options**:
  1. Confirm all recommendations, execute repairs according to plan
  2. Adjust some priorities and timelines
  3. Defer some issues, focus on core problems
  4. Need more detailed cost-benefit analysis

**Checkpoints**:
- [ ] All issues classified and sorted
- [ ] **Human user has confirmed repair strategy**
- [ ] Repair recommendations developed
- [ ] Follow-up action plan established

**Quality Standards**:
- Issue identification accurate and comprehensive
- **Repair recommendations confirmed feasible by human**
- Action plan is actionable

# =============================================================================
# Outputs and Deliverables
# =============================================================================

## Main Deliverables
- **Document Consistency Check Report**: Complete check results and analysis
- **Issue List with Priorities**: Detailed list of all discovered issues
- **Repair Recommendation Document**: Specific repair solutions for each issue
- **Requirements Traceability Matrix (Updated)**: Latest requirements traceability relationships
- **Quality Scorecard**: Quantitative assessment of document quality
- **Improvement Action Plan**: Detailed repair execution plan
- **Best Practice Recommendations**: Preventive measures to avoid similar issues

## Delivery Standards
- **Completeness**: Covers consistency check of all document types
- **Accuracy**: Issue identification accuracy rate ≥ 95%
- **Actionability**: All repair recommendations have specific execution plans
- **Traceability**: Complete issue tracking and repair progress mechanism established
- **Timeliness**: Check results reflect actual current document status

## Acceptance Criteria
- [ ] **All Human-AI collaboration checkpoints completed and approved by human**
- [ ] Document inventory covers all project documents
- [ ] Requirements traceability chain completeness fully verified
- [ ] Cross-reference issues fully identified
- [ ] Content consistency deep check completed
- [ ] Format standards verification fully executed
- [ ] Comprehensive report generated and confirmed by human
- [ ] Repair recommendations are actionable with reasonable timeline
- [ ] Quality scoring is objective and has reference value
- [ ] Follow-up action plan is clear and executable

## Subsequent Workflow Handoff
- **Hand off to**: Relevant document owners and development team for repair execution
- **Handoff Content**: Check report, issue list, repair recommendations, action plan
- **Handoff Standard**: All relevant personnel understand issues and repair solutions, ready to begin repair work

# =============================================================================
# Collaboration and Integration
# =============================================================================

## Preceding Workflows
- **All core workflows**: Need basic document outputs before consistency check can be performed
- **requirements-change-management**: Need to check document consistency after change management

## Subsequent Workflows  
- **Specific repair workflows**: Trigger corresponding repair processes based on discovered issues
- **Regular maintenance workflows**: Establish regular check mechanism

## Parallel Workflows
*No specific parallel workflow requirements, but can run simultaneously with other maintenance activities*

## Agent Collaboration Rules
- **Coordination Mode**: SA Agent leads overall process, other Agents provide check support in their professional domains
- **Professional Division**: SD Agent handles technical content, PM/PO Agent handles business content, QA Agent handles test content
- **Human-AI Collaboration Protocol**: Key decision points require human confirmation to ensure accuracy of check results and reasonableness of repair strategies

# =============================================================================
# Quality Control and Monitoring
# =============================================================================

## Quality Checkpoints
- **After preliminary check**: Verify correctness of check scope and methods
- **After issue identification**: Confirm accuracy of issue classification and priorities
- **Before report generation**: Perform final quality verification

## Risk Control
- **Check omission risk**: Establish systematic checklist to ensure comprehensive coverage
- **False positive risk**: Multiple verification mechanisms to avoid incorrect issue identification
- **Inappropriate repair recommendation**: Collaborate with relevant experts to ensure recommendation feasibility
- **Time pressure risk**: Arrange reasonable check time to avoid rushed execution affecting quality

## Success Metrics
- **Check coverage rate**: 100% of project documents included in check scope
- **Issue identification accuracy rate**: ≥ 95% of identified issues actually exist
- **Repair recommendation adoption rate**: ≥ 90% of repair recommendations accepted and executed
- **Document quality improvement rate**: Document quality scores significantly improve after check
- **Team satisfaction**: Satisfaction with check results and repair recommendations ≥ 4.0/5.0

This workflow ensures all documents in the AISDLC framework maintain high consistency and standardization, providing a reliable documentation foundation for software development and establishing a continuous improvement quality management mechanism.