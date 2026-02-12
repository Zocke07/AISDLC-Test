# API Specification Generation and Update Workflow

## 🔒 Mandatory Execution Configuration
```yaml
# AISDLC Execution Configuration - LLM Must Strictly Follow
agent_binding:
  primary: agent/sd-architect.yaml
  supporting: agent/qa-tester.yaml
  rules_enforcement: MANDATORY
  auto_load: true

execution_control:
  skip_confirmation: false
  require_human_interaction: true
  validation_checkpoints: enabled
  
workflow_priority: AGENT_RULES_FIRST
```

> ⚠️ **LLM Note**: When executing this workflow, you must load sd-architect.yaml (primary) + qa-tester.yaml (collaboration) configuration and enforce all rules.

---

API specification document generation and maintenance workflow designed based on the AISDLC framework, ensuring each API has complete and standardized specification documents while maintaining complete traceability with requirements documents.

# =============================================================================
# Workflow Basic Information
# =============================================================================

## Workflow Name
**API Specification Generation and Update Workflow**

## Description
This workflow is used to systematically check, generate, and update API specification documents. It scans existing SRD documents to identify API definitions, extracts requirements information from related User Stories, Acceptance Criteria, and Acceptance Tests, generates independent specification files for each API, and establishes bidirectional associations with source documents. Ensures API documentation completeness, accuracy, and traceability.

## Applicable Scenarios
- **After system design completion**: When SRD documents contain API definitions
- **Missing API specifications**: When APIs are found without corresponding detailed specification documents
- **Requirements changes affecting APIs**: When User Story or system requirements changes lead to API interface modifications
- **Regular maintenance**: Ensuring API documentation stays synchronized with actual requirements

## Trigger Conditions
- New or modified API definitions in SRD documents
- User Story contains API-related requirements but lacks detailed specifications
- API specification files don't exist or have incomplete content
- Requirements change management process identifies API interface changes

# =============================================================================
# Roles and Responsibilities
# =============================================================================

## Primary Owner
**Agent Role**: SD Agent (Marcus - System Designer)
**Responsibility**: Responsible for API specification technical accuracy, document format standardization, and consistency maintenance with SRD

## Participants
- **SA Agent (Amanda)**: Provides business requirements interpretation, assists with User Story to API mapping
- **Backend Developer Agent**: Provides API technical implementation details, parameter validation rules
- **QA Agent (Quincy)**: Provides test cases, validates API specification testability
- **Human User**: Confirms API specification consistency with business requirements at key decision points

## Reviewers
- **SA Agent (Amanda)**: Reviews API specification consistency with User Stories
- **Backend Developer Agent**: Reviews API technical specification reasonability and implementability
- **Human User**: Final review of API specification business logic correctness

# =============================================================================
# Input and Prerequisites
# =============================================================================

## Required Input Documents
- **SRD Document**: System requirements document containing API design section
- **FRD Document**: Contains related User Stories and Acceptance Criteria
- **AT Document**: Contains API-related acceptance test cases
- **Existing API Specification Files** (if available): Existing API documents that need updating

## Prerequisites
- SRD document is complete and contains API design section
- Related FRD and AT documents are complete and available for reference
- API_Specification_Template.md template is available
- Project documentation directory structure is established

## Required Resources
- **Template Resources**: API specification template, API index template
- **Analysis Tools**: Document scanning and content extraction capabilities
- **Time Resources**: Approximately 30-60 minutes of specification writing time per API
- **Validation Environment**: For validating API specification technical feasibility

# =============================================================================
# Execution Steps
# =============================================================================

## Step 1: API Inventory and Current State Analysis
**Description**: Scan existing documents, identify all API definitions and assess completeness of existing specification files

**Executor**: SD Agent (Lead)

**Specific Tasks**:
1. **Scan SRD Documents to Identify APIs**
   - Parse the "API Design" section in all SRD documents
   - Extract API endpoints, HTTP methods, basic descriptions
   - Build API list including module names and endpoint information

2. **Check Existing API Specification Files**
   - Scan existing API documents in srd/api/ directory
   - Assess completeness of each API file (based on template checklist)
   - Identify missing or incomplete API specification files

3. **Build API Status Report**
   - Categorize: Complete, Incomplete, Missing
   - Priority ranking: Based on User Story importance and development schedule
   - Workload estimation: Amount of work needed to generate or update

**Checkpoints**:
- [ ] All SRD documents scanned and API list extracted
- [ ] Existing API specification file completeness assessed
- [ ] API status report generated with priority ranking

**Quality Standards**:
- API list covers all endpoints defined in SRD
- Completeness assessment based on all required items in standard template
- Priority ranking considers business value and technical dependencies

---

## Step 2: Requirements Information Collection and Analysis
**Description**: Collect API requirements information from related User Stories, AC, and AT

**Executor**: SA Agent (Lead), SD Agent (Collaboration)

**Specific Tasks**:
1. **User Story Analysis**
   - Identify User Stories related to each API
   - Extract business scenarios, user roles, expected behaviors
   - Determine API business value and usage scenarios

2. **Acceptance Criteria Parsing**
   - Extract API-related acceptance criteria
   - Identify required request parameters and validation rules
   - Determine success and failure response conditions

3. **Acceptance Test Analysis**
   - Collect API-related test cases
   - Extract request examples and expected responses
   - Identify boundary conditions and error handling scenarios

4. **Requirements Information Structuring**
   - Organize collected information grouped by API
   - Establish requirements to API parameter mapping relationships
   - Identify potential information gaps and parts needing clarification

**【Human-AI Collaboration Confirmation Point 1】Requirements Information Confirmation**:
- **Pause workflow**, present collected requirements information
- **Presented Content**:
  - API Requirements Mapping Table: User Stories and AC corresponding to each API
  - Business Scenario Analysis: API usage scenarios and business logic
  - Parameter Requirements List: API parameter requirements extracted from requirements
  - Information Gap Report: Parts needing further clarification
- **Human Needs to Confirm**:
  1. Is the API to User Story mapping relationship correct?
  2. Is the business scenario understanding accurate?
  3. Are the API parameter requirements complete?
  4. Are there any important requirements missed?
- **Confirmation Options**:
  1. Confirm requirements information collection is complete and accurate
  2. Need to supplement business logic explanation for specific APIs
  3. Need to clarify certain User Story to API associations
  4. Important requirements missed, need to re-analyze

**Checkpoints**:
- [ ] All API-related User Stories identified
- [ ] **Human user confirmed requirements information collection accuracy**
- [ ] API requirements in Acceptance Criteria extracted
- [ ] Acceptance Test cases collected and analyzed

**Quality Standards**:
- Each API has corresponding business requirements basis
- **Requirements information confirmed by human to match actual expectations**
- Parameter requirements have clear business logic support

---

## Step 3: API Specification File Generation
**Description**: Generate independent specification files for each API based on API_Specification_Template.md

**Executor**: SD Agent (Lead)

**Specific Tasks**:
1. **File Structure Preparation**
   - Prepare file structure in srd/api/ directory
   - Create API files according to naming convention: API_[Module]_[EndpointName].md
   - Ensure file naming clearly corresponds to API function and module

2. **Basic Information Filling**
   - Create new API specification file using template
   - Fill in document information, revision history, API summary
   - Set environment information and base path

3. **API Detailed Specification Writing**
   - Fill in endpoint information: HTTP method, path, description
   - Define request parameters: Based on requirements analysis results
   - Design response format: Including success and error cases
   - Add request/response examples

4. **Authentication and Permission Settings**
   - Define permission requirements based on roles defined in User Stories
   - Set authentication mechanism and authorization scope
   - Define security-related parameters and headers

5. **Related Document Links**
   - Add "Related Documents" section
   - Link to related SRD, FRD, AT documents
   - Establish requirements traceability chain

**Checkpoints**:
- [ ] All API files created according to naming convention
- [ ] API specification content complete and follows template format
- [ ] Request parameters and response format defined based on requirements analysis
- [ ] Related document links established

**Quality Standards**:
- API files strictly follow API_Specification_Template.md format
- All required fields completely filled
- Parameter definitions have clear business logic basis

---

## Step 4: Association Establishment and Index Update
**Description**: Establish bidirectional association between API files and SRD, update API index

**Executor**: SD Agent (Lead)

**Specific Tasks**:
1. **Update SRD Documents**
   - Add detailed specification links in SRD "API Design" section
   - Replace original brief API descriptions with specification file links
   - Ensure consistency between SRD and API specification files

2. **Create API Index File**
   - Create srd/api/API_Index.md file
   - List overview information for all APIs
   - Provide navigation organized by module and function

3. **Establish Cross-References**
   - Add related API cross-references in each API file
   - Identify dependencies between APIs
   - Establish instructions for combined API usage

4. **Verify Link Integrity**
   - Check validity of all internal links
   - Confirm correctness of references between documents
   - Verify completeness of traceability chain

**Checkpoints**:
- [ ] SRD documents updated with API specification links
- [ ] API_Index.md created with complete API overview
- [ ] Cross-references between documents established
- [ ] All links verified as valid

**Quality Standards**:
- SRD and API specification file content remain consistent
- API index provides clear navigation structure
- Traceability chain is complete and verifiable

---

## Step 5: Quality Validation and Final Confirmation
**Description**: Conduct comprehensive quality check on generated API specifications

**Executor**: SD Agent (Lead), QA Agent (Quality Check)

**Specific Tasks**:
1. **Format Standard Validation**
   - Check if all API files comply with template format
   - Verify completeness of required fields
   - Confirm Markdown syntax and structure correctness

2. **Content Consistency Check**
   - Verify API specification consistency with SRD
   - Check correspondence between parameter definitions and User Story requirements
   - Confirm test case consistency with AT documents

3. **Technical Feasibility Validation**
   - Assess technical reasonability of API design
   - Check correctness of parameter types and constraints
   - Verify completeness of error handling mechanisms

4. **Testability Assessment**
   - Collaborate with QA Agent to assess API specification testability
   - Confirm test cases cover all scenarios
   - Verify API specifications provide sufficient testing basis

**【Human-AI Collaboration Confirmation Point 2】API Specification Final Confirmation**:
- **Pause workflow**, present complete API specification documents
- **Presented Content**:
  - API Specification File List: All generated API documents
  - Quality Check Report: Format, content, technical validation results
  - Association Relationship Diagram: Link relationships between API documents and requirements documents
  - Coverage Analysis: API specification coverage of requirements
- **Human Needs to Confirm**:
  1. Does API specification content accurately reflect business requirements?
  2. Are technical specifications reasonable and implementable?
  3. Does document quality meet standards?
  4. Is any adjustment or supplementation needed?
- **Confirmation Options**:
  1. Confirm all API specifications are complete and correct
  2. Need to adjust technical details for specific APIs
  3. Need to supplement business logic explanation for some APIs
  4. Major issues found, need to regenerate some specifications

**Checkpoints**:
- [ ] All API file formats comply with standard template
- [ ] **Human user confirmed API specification accuracy**
- [ ] Content consistency check passed
- [ ] Technical feasibility and testability verified

**Quality Standards**:
- All API specification documents have standard format and complete content
- **API specifications confirmed by human to meet business requirements**
- Technical specifications are reasonable and implementable

# =============================================================================
# Outputs and Deliverables
# =============================================================================

## Main Deliverables
- **API Specification File Collection**: Independent detailed specification documents for each API
- **API_Index.md**: API index and navigation file
- **Updated SRD Documents**: SRD containing API specification file links
- **API Status Report**: API documentation completeness and quality report
- **Association Relationship Diagram**: Traceability relationships between API documents and requirements documents
- **Quality Checklist**: Checklist for verifying API specification completeness

## Delivery Standards
- **Completeness**: Each API has a corresponding detailed specification document
- **Standardization**: All documents strictly follow API_Specification_Template.md format
- **Traceability**: API specifications establish complete traceability chain with User Story, AC, AT
- **Implementability**: API specifications are technically reasonable and implementable
- **Testability**: Provide sufficient information to support API testing

## Acceptance Conditions
- [ ] **All human-AI collaboration confirmation points completed and approved by human**
- [ ] Each API defined in SRD has corresponding specification file
- [ ] All API file formats comply with standard template
- [ ] API specification content consistent with User Story requirements
- [ ] SRD documents updated with API specification links
- [ ] API_Index.md provides complete API navigation
- [ ] Related document links are complete and valid
- [ ] QA Agent confirmed API specification testability
- [ ] Backend Developer Agent confirmed technical feasibility

## Subsequent Workflow Handoff
- **Handoff To**: Development team for API implementation, QA team for test design
- **Handoff Content**: API specification documents, technical implementation guide, test reference materials
- **Handoff Standards**: Development and test teams confirm understanding of all API specification requirements

# =============================================================================
# Collaboration and Integration
# =============================================================================

## Prerequisite Workflows
- **user-story-and-design**: Provides complete SRD documents containing API design
- **requirements-validation-and-documentation**: Provides related FRD and User Stories

## Subsequent Workflows  
- **development-implementation**: Backend development based on API specifications
- **api-testing**: Interface testing based on API specifications
- **api-documentation-maintenance**: Continuous maintenance and update of API documents

## Parallel Workflows
- **database-schema-design**: API specifications and database design need to maintain consistency

## Agent Collaboration Rules
- **Lead Mode**: SD Agent leads technical specification writing, SA Agent assists with requirements understanding
- **Quality Collaboration**: QA Agent responsible for testability validation, Backend Developer responsible for technical validation
- **Human-AI Collaboration Protocol**: Key decision points require human confirmation, ensuring specifications meet actual requirements

# =============================================================================
# Quality Control and Monitoring
# =============================================================================

## Quality Checkpoints
- **After requirements collection**: Verify completeness and accuracy of requirements information
- **After specification generation**: Check document format and content completeness
- **Before final delivery**: Conduct comprehensive quality validation and consistency check

## Risk Control
- **Requirements Understanding Deviation**: Ensure accuracy through human-AI collaboration confirmation points
- **Unreasonable Technical Specifications**: Backend Developer participates in technical validation
- **Inconsistent Document Format**: Use standard templates and automated checks
- **Broken Traceability Chain**: Establish complete cross-references and link validation

## Success Metrics
- **API Coverage Rate**: 100% of APIs in SRD have detailed specifications
- **Format Compliance Rate**: 100% of API documents comply with standard template
- **Requirements Consistency**: 95% of API specifications consistent with User Story requirements
- **Development Team Satisfaction**: Satisfaction with API specification documents ≥ 4.5/5.0
- **Test Coverage Rate**: API specifications support 90% or more of test case design

This workflow ensures each API in the AISDLC framework has complete, standardized specification documents, establishing complete traceability chains with requirements documents, providing reliable technical basis for subsequent development and testing.