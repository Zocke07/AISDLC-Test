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

> ⚠️ **LLM Note**: When executing this workflow, you must load sa-analyst.yaml (primary) + sd-architect.yaml + qa-tester.yaml (collaboration) configuration and enforce all rules.

---

Document consistency check workflow designed based on the AISDLC framework, ensuring all project documents maintain high consistency, complete requirements traceability chains, and standardized formats.

# =============================================================================
# Workflow Basic Information
# =============================================================================

## Workflow Name
**Document Consistency Check Workflow**

## Description
This workflow is used to systematically check and verify the consistency, completeness, and correctness of all documents in AISDLC projects. It scans PRD, FRD, SRD, API specifications, AT and all other documents, checks requirements traceability chain completeness, cross-reference validity, content description consistency, and generates detailed quality reports and improvement suggestions.

## Applicable Scenarios
- **Regular quality check**: Comprehensive check after each Sprint ends or at milestone nodes
- **After document updates**: Ensure consistency maintenance when multiple documents are updated simultaneously
- **Pre-delivery validation**: Document quality confirmation before important delivery nodes
- **New team member joining**: Help new members understand document status and quality requirements
- **Compliance review preparation**: Prepare documents for external review or compliance checks

## Trigger Conditions
- Important document updates completed (such as PRD, FRD revisions)
- Sprint cycle ends, preparing for next phase of development
- Inconsistent content discovered between documents
- Requirements traceability relationships added or modified
- Preparing for important delivery or milestone checkpoints

# =============================================================================
# Roles and Responsibilities
# =============================================================================

## Primary Owner
**Agent Role**: SA Agent (Amanda - System Analyst)
**Responsibility**: Responsible for coordinating overall document consistency check, execution, and quality report generation

## Participants
- **PM/PO Agent (Victoria)**: Provides business requirements priority guidance, confirms repair sequence for important inconsistency issues
- **SD Agent (Marcus)**: Assists with consistency check and repair suggestions for technical documents (SRD, API specifications)
- **QA Agent (Quincy)**: Validates consistency and testability of test-related documents (AT, Test Report)
- **Backend/Frontend Developer Agent**: Provides consistency validation from technical implementation perspective
- **Human User**: Confirms check results and repair priorities at key decision points

## Reviewers
- **Human User**: Reviews consistency check reports, confirms issue severity and repair strategy
- **PM/PO Agent (Victoria)**: Reviews business logic-related inconsistency issues
- **SD Agent (Marcus)**: Reviews technical specification-related inconsistency issues

# =============================================================================
# Input and Prerequisites
# =============================================================================

## Required Input Documents
- **Project Document Directory**: Complete project document structure
- **PRD Document Collection**: All product requirements documents
- **FRD Document Collection**: All functional requirements documents
- **SRD Document Collection**: All system requirements documents
- **API Specification Document Collection**: All API specification documents (if available)
- **AT Document Collection**: All acceptance test documents
- **Change Records**: Recent document change history

## Prerequisites
- Project document basic structure established
- Main documents (PRD, FRD, SRD) have completed initial versions
- Document directory structure complies with AISDLC standards
- Have permission to read all related documents

## Required Resources
- **Check Tools**: Document scanning and content analysis capabilities
- **Template Standards**: AISDLC document template specifications
- **Tracking Mechanism**: Requirements traceability chain verification mechanism
- **Report Tools**: Ability to generate detailed check reports

# =============================================================================
# Execution Steps
# =============================================================================

## Step 1: Document Inventory and Structure Check
**Description**: Scan and inventory all project documents, check directory structure and naming conventions

**Executor**: SA Agent (Lead)

**Specific Tasks**:
1. **Directory Structure Scan**
   - Scan entire project document directory structure
   - Check if it complies with AISDLC standard structure
   - Identify missing necessary directories or documents
   - Check if document naming follows conventions

2. **Document List Creation**
   - Create complete document list
   - Record basic information for each document (filename, path, size, modification time)
   - Categorize document types (PRD, FRD, SRD, API, AT, etc.)
   - Identify duplicate, orphaned, or abnormal documents

3. **Required Document Check**
   - Confirm required documents exist based on project requirements
   - Check completeness of core documents (PRD, FRD, SRD)
   - Verify existence of API-related documents (if system includes APIs)
   - Check completeness of supporting documents

4. **Format Standard Preliminary Check**
   - Check if documents use correct template format
   - Verify Markdown syntax correctness
   - Check document metadata (title, version, date, author)

**Checkpoints**:
- [ ] Project directory structure scanned and complies with standards
- [ ] Document list created and fully categorized
- [ ] Required document existence confirmed
- [ ] Format standard preliminary check completed

**Quality Standards**:
- Directory structure fully complies with AISDLC standards
- All core document types have corresponding files
- Document naming conventions are uniform and clear

---

## Step 2: Requirements Traceability Chain Integrity Verification
**Description**: Check complete requirements traceability chain from PRD to AT

**Executor**: SA Agent (Lead), QA Agent (Collaboration)

**Specific Tasks**:
1. **Numbering System Check**
   - Check User Story numbering continuity and uniqueness (US-XXX)
   - Verify Acceptance Criteria numbering format (AC-XXX-X)
   - Confirm Acceptance Test numbering correspondence (AT-XXX-XX)
   - Check API naming convention consistency

2. **Vertical Traceability Chain Verification**
   - PRD → FRD: Confirm requirements in PRD have corresponding FRD descriptions
   - FRD → SRD: Verify User Stories in FRD have corresponding technical designs
   - SRD → API Specifications: Check APIs in SRD have detailed specification documents
   - FRD → AT: Confirm ACs in FRD have corresponding test cases

3. **Horizontal Association Check**
   - Check consistency of same requirement across different documents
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
- **Human needs to confirm**:
  1. Severity assessment of traceability chain breaks?
  2. Which issues need priority repair?
  3. Accept the recommended repair solutions?
  4. Any other traceability relationships requiring special attention?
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
- Requirements traceability chain 95%+ complete
- **Traceability issues confirmed by human with repair plan**
- Numbering system unified and duplicate-free

---

## Step 3: Cross-Reference Integrity Check
**Description**: Check all internal links and cross-references between documents

**Executor**: SA Agent (Lead)

**Specific Tasks**:
1. **Internal Link Scan**
   - Scan all Markdown link syntax
   - Check correctness of relative paths and absolute paths
   - Verify validity of anchor links (#section)
   - Identify all external links

2. **Cross-Reference Verification**
   - Check accuracy of references between documents
   - Verify if referenced sections or paragraphs exist
   - Confirm consistency between referenced content and source content
   - Check links to images, tables, and other resources

3. **Broken Link Detection**
   - Identify all invalid internal links
   - Detect links pointing to non-existent files or sections
   - Find breaks caused by path errors or filename changes
   - Record list of links needing repair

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
- Internal link validity rate 98% or above
- All important documents have appropriate cross-references
- No orphaned core documents

---

## Step 4: Content Consistency Deep Check
**Description**: Check description consistency of same concepts across different documents

**Executor**: SA Agent (Lead), SD Agent (Technical Content), PM/PO Agent (Business Content)

**Specific Tasks**:
1. **Business Concept Consistency**
   - Check description consistency of same business requirements in PRD and FRD
   - Verify uniformity of business terminology usage
   - Confirm business process description consistency
   - Check consistency of user role definitions

2. **Technical Specification Consistency**
   - Compare technical requirements consistency in FRD and SRD
   - Check correspondence between API specifications and SRD design
   - Verify database design consistency across different documents
   - Confirm uniformity of system architecture descriptions

3. **Test Content Consistency**
   - Check correspondence between AT and AC in FRD
   - Verify test case consistency with requirements
   - Confirm test data matching with business scenarios
   - Check test result consistency with expected behaviors

4. **Version Information Consistency**
   - Check version number synchronization of related documents
   - Verify revision history consistency
   - Confirm change record completeness
   - Check logical consistency of document dates

**Checkpoints**:
- [ ] Business concept consistency checked
- [ ] Technical specification consistency verified
- [ ] Test content consistency confirmed
- [ ] Version information consistency checked

**Quality Standards**:
- Core concept descriptions 90% or more consistent
- No major contradictions in technical specifications
- Version information completely synchronized

---

## Step 5: Format Standard Deep Verification
**Description**: Deep check format standard compliance for all documents

**Executor**: SA Agent (Lead)

**Specific Tasks**:
1. **Template Compliance Check**
   - Compare each document with corresponding template structure
   - Check completeness of required fields
   - Verify correctness of section titles and numbering
   - Confirm table format uniformity

2. **Markdown Syntax Verification**
   - Check heading level logic
   - Verify list format consistency
   - Confirm code block correctness
   - Check table syntax standardization

3. **Document Metadata Verification**
   - Check completeness of document information tables
   - Verify revision history format uniformity
   - Confirm author information accuracy
   - Check date format consistency

4. **Content Structure Consistency**
   - Check uniformity of same type document structures
   - Verify section numbering system consistency
   - Confirm citation format standardization
   - Check consistency of proper nouns

**Checkpoints**:
- [ ] Template compliance fully checked
- [ ] Markdown syntax verified
- [ ] Document metadata confirmed
- [ ] Content structure consistency checked

**Quality Standards**:
- Template compliance 95% or above
- Markdown syntax completely correct
- Document metadata complete and accurate

---

## Step 6: Comprehensive Report Generation and Repair Suggestions
**Description**: Generate complete consistency check report and repair suggestions

**Executor**: SA Agent (Lead)

**Specific Tasks**:
1. **Issue Classification and Priority Ranking**
   - Classify all discovered issues (Critical, Severe, Normal, Minor)
   - Rank by business impact and repair difficulty
   - Establish timeline for issue repair
   - Identify issues requiring collaborative repair

2. **Repair Suggestion Development**
   - Provide specific repair solutions for each issue
   - Estimate time and resources needed for repair
   - Identify risks and dependencies in repair process
   - Provide best practice suggestions

3. **Quality Scoring and Trend Analysis**
   - Quantitatively score overall document quality
   - Compare trends with historical check results
   - Identify continuous improvement opportunities
   - Establish quality monitoring mechanism

4. **Follow-up Action Plan**
   - Develop detailed repair execution plan
   - Assign repair responsibilities and time nodes
   - Establish repair progress tracking mechanism
   - Plan scope and timing for next check

**【Human-AI Collaboration Confirmation Point 2】Check Results and Repair Strategy Confirmation**:
- **Pause workflow**, present complete check report
- **Presented Content**:
  - Consistency Check Summary Report: Comprehensive analysis of all issues
  - Issue Priority Ranking: Classified by severity and impact scope
  - Repair Suggestion List: Specific repair solutions for each issue
  - Quality Score Report: Quantitative evaluation of overall document quality
  - Action Plan: Suggested repair timeline and responsibility assignment
- **Human Needs to Confirm**:
  1. Agree with issue priority ranking?
  2. Are repair suggestions feasible and reasonable?
  3. Are timeline and resource allocation appropriate?
  4. Need to adjust repair strategy?
- **Confirmation Options**:
  1. Confirm all suggestions, execute repair as planned
  2. Adjust some priorities and timeline
  3. Defer some issues, focus on core problems
  4. Need more detailed cost-benefit analysis

**Checkpoints**:
- [ ] All issues classified and ranked
- [ ] **Human user confirmed repair strategy**
- [ ] Repair suggestions developed
- [ ] Follow-up action plan established

**Quality Standards**:
- Issue identification accurate and comprehensive
- **Repair suggestions confirmed by human as feasible**
- Action plan has operability

# =============================================================================
# Outputs and Deliverables
# =============================================================================

## Main Deliverables
- **Document Consistency Check Report**: Complete check results and analysis
- **Issue List with Priorities**: Detailed list of all discovered issues
- **Repair Suggestions Document**: Specific repair solutions for each issue
- **Requirements Traceability Matrix (Updated)**: Latest requirements traceability relationships
- **Quality Scorecard**: Quantitative evaluation of document quality
- **Improvement Action Plan**: Detailed repair execution plan
- **Best Practice Suggestions**: Preventive measures to avoid similar issues

## Delivery Standards
- **Completeness**: Cover consistency check for all document types
- **Accuracy**: Issue identification accuracy rate ≥ 95%
- **Operability**: All repair suggestions have specific execution plans
- **Traceability**: Establish complete issue tracking and repair progress mechanism
- **Timeliness**: Check results reflect current actual document status

## Acceptance Conditions
- [ ] **All human-AI collaboration confirmation points completed and approved by human**
- [ ] Document inventory covers all project documents
- [ ] Requirements traceability chain integrity fully verified
- [ ] Cross-reference issues all identified
- [ ] Content consistency deep check completed
- [ ] Format standard verification fully executed
- [ ] Comprehensive report generated and confirmed by human
- [ ] Repair suggestions are operable with reasonable timeline
- [ ] Quality score is objective and has reference value
- [ ] Follow-up action plan is clear and executable

## Subsequent Workflow Handoff
- **Handoff To**: Related document owners and development team for repair execution
- **Handoff Content**: Check reports, issue lists, repair suggestions, action plans
- **Handoff Standards**: All related personnel understand issues and repair solutions, can begin repair work

# =============================================================================
# Collaboration and Integration
# =============================================================================

## Prerequisite Workflows
- **All core workflows**: Need basic document outputs before consistency check
- **requirements-change-management**: Need to check document consistency after change management

## Subsequent Workflows  
- **Specific repair workflows**: Trigger corresponding repair workflows based on discovered issues
- **Regular maintenance workflows**: Establish regular check mechanism

## Parallel Workflows
*No specific parallel workflow requirements, but can be conducted simultaneously with other maintenance activities*

## Agent Collaboration Rules
- **Coordination Mode**: SA Agent leads overall process, other Agents provide check support in their professional domains
- **Professional Division**: SD Agent responsible for technical content, PM/PO Agent responsible for business content, QA Agent responsible for test content
- **Human-AI Collaboration Protocol**: Key decision points require human confirmation, ensuring check result accuracy and repair strategy reasonability

# =============================================================================
# Quality Control and Monitoring
# =============================================================================

## Quality Checkpoints
- **After preliminary check**: Verify correctness of check scope and methods
- **After issue identification**: Confirm accuracy of issue classification and priorities
- **Before report generation**: Conduct final quality validation

## Risk Control
- **Check Omission Risk**: Establish systematic checklist to ensure comprehensive coverage
- **False Positive Risk**: Multiple validation mechanisms to avoid incorrect issue identification
- **Inappropriate Repair Suggestions**: Collaborate with relevant experts to ensure suggestion feasibility
- **Time Pressure Risk**: Reasonably arrange check time to avoid rushed execution affecting quality

## Success Metrics
- **Check Coverage Rate**: 100% of project documents included in check scope
- **Issue Identification Accuracy Rate**: ≥ 95% of identified issues actually exist
- **Repair Suggestion Adoption Rate**: ≥ 90% of repair suggestions accepted and executed
- **Document Quality Improvement Rate**: Significant improvement in document quality score after check
- **Team Satisfaction**: Satisfaction with check results and repair suggestions ≥ 4.0/5.0

This workflow ensures all documents in the AISDLC framework maintain high consistency and standardization, providing reliable documentation foundation for software development and establishing continuous improvement quality management mechanisms.