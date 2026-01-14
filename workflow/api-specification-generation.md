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

> ⚠️ **LLM Notice**: When executing this workflow, you must load sd-architect.yaml (primary) + qa-tester.yaml (supporting) configurations and enforce all rules strictly.

---

An API specification document generation and maintenance workflow designed based on the AISDLC framework, ensuring every API has complete and standardized specification documentation with full traceability to requirements documents.

# =============================================================================
# Workflow Basic Information
# =============================================================================

## Workflow Name
**API Specification Generation and Update Workflow**

## Description
This workflow is used to systematically check, generate, and update API specification documents. It scans existing SRD documents to identify API definitions, extracts requirements information from related User Stories, Acceptance Criteria, and Acceptance Tests, generates independent specification files for each API, and establishes bidirectional associations with source documents. This ensures the completeness, accuracy, and traceability of API documentation.

## Applicable Scenarios
- **After system design completion**: When SRD documents contain API definitions
- **Missing API specifications**: When APIs lack corresponding detailed specification documents
- **Requirements changes affecting APIs**: When User Story or system requirements changes lead to API interface modifications
- **Regular maintenance**: Ensuring API documentation stays synchronized with actual requirements

## Trigger Conditions
- New or modified API definitions in SRD documents
- User Stories containing API-related requirements but lacking detailed specifications
- API specification files don't exist or have incomplete content
- API interface changes identified in the requirements change management workflow

# =============================================================================
# Roles and Responsibilities
# =============================================================================

## Primary Owner
**Agent Role**: SD Agent (Marcus - System Designer)
**Responsibilities**: Responsible for API specification technical accuracy, document format standardization, and consistency maintenance with SRD

## Participants
- **SA Agent (Amanda)**: Provides business requirements interpretation, assists with User Story to API mapping
- **Backend Developer Agent**: Provides API technical implementation details, parameter validation rules
- **QA Agent (Quincy)**: Provides test cases, verifies API specification testability
- **Human User**: Confirms API specification alignment with business requirements at key decision points

## Reviewers
- **SA Agent (Amanda)**: Reviews API specification consistency with User Stories
- **Backend Developer Agent**: Reviews API technical specification reasonableness and implementability
- **Human User**: Final review of API specification business logic correctness

# =============================================================================
# Inputs and Prerequisites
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
- Project document directory structure is established

## Required Resources
- **Template Resources**: API specification template, API index template
- **Analysis Tools**: Document scanning and content extraction capabilities
- **Time Resources**: Approximately 30-60 minutes of specification writing time per API
- **Validation Environment**: For verifying API specification technical feasibility

# =============================================================================
# Execution Steps
# =============================================================================

## Step 1: API Inventory and Current State Analysis
**Description**: Scan existing documents, identify all API definitions, and assess the completeness of existing specification files

**Executor**: SD Agent (Lead)

**Specific Tasks**:
1. **Scan SRD Documents to Identify APIs**
   - Parse "API Design" sections in all SRD documents
   - Extract API endpoints, HTTP methods, basic descriptions
   - Build API list including module names and endpoint information

2. **Check Existing API Specification Files**
   - Scan existing API documents in srd/api/ directory
   - Assess completeness of each API file (based on template checklist)
   - Identify missing or incomplete API specification files

3. **Build API Status Report**
   - Categorize: Complete, Incomplete, Missing
   - Priority ranking: Based on User Story importance and development schedule
   - Workload estimation: Amount of work needed for generation or updates

**Checkpoints**:
- [ ] All SRD documents have been scanned and API list extracted
- [ ] Existing API specification file completeness has been assessed
- [ ] API status report has been generated with priority ranking

**Quality Standards**:
- API list covers all endpoints defined in SRDs
- Completeness assessment based on all required fields in standard template
- Priority ranking considers business value and technical dependencies

---

## Step 2: Requirements Information Collection and Analysis
**Description**: Collect API requirements information from related User Stories, ACs, and ATs

**Executor**: SA Agent (Lead), SD Agent (Supporting)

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
   - Organize collected information by API
   - Establish mapping relationships between requirements and API parameters
   - Identify potential information gaps and areas needing clarification

**[Human-AI Collaboration Checkpoint 1] Requirements Information Confirmation**:
- **Pause workflow**, present collected requirements information
- **Present Content**:
  - API Requirements Mapping Table: Each API's corresponding User Stories and ACs
  - Business Scenario Analysis: API usage scenarios and business logic
  - Parameter Requirements List: API parameter requirements extracted from requirements
  - Information Gap Report: Areas needing further clarification
- **Human Needs to Confirm**:
  1. Is the mapping relationship between APIs and User Stories correct?
  2. Is the business scenario understanding accurate?
  3. Are API parameter requirements complete?
  4. Are there any important requirements missing?
- **Confirmation Options**:
  1. Confirm requirements information collection is complete and accurate
  2. Need to supplement specific API business logic explanation
  3. Need to clarify certain User Story and API associations
  4. Found important requirements missing, need to re-analyze

**Checkpoints**:
- [ ] All API-related User Stories have been identified
- [ ] **Human user has confirmed requirements information collection accuracy**
- [ ] API requirements from Acceptance Criteria have been extracted
- [ ] Acceptance Test cases have been collected and analyzed

**Quality Standards**:
- Each API has corresponding business requirements basis
- **Requirements information confirmed by human matches actual expectations**
- Parameter requirements have clear business logic support

---

## Step 3: API Specification File Generation
**Description**: Generate independent specification files for each API based on API_Specification_Template.md

**Executor**: SD Agent (Lead)

**Specific Tasks**:
1. **File Structure Preparation**
   - Prepare file structure in srd/api/ directory
   - Create API files following naming convention: API_[Module]_[EndpointName].md
   - Ensure file naming clearly corresponds to API functionality and modules

2. **Basic Information Entry**
   - Create new API specification files using template
   - Fill in document information, revision history, API summary
   - Set environment information and base paths

3. **Detailed API Specification Writing**
   - Fill in endpoint information: HTTP method, path, description
   - Define request parameters: Based on requirements analysis results
   - Design response formats: Including success and error cases
   - Add request/response examples

4. **Authentication and Permission Settings**
   - Define permission requirements based on roles from User Stories
   - Set authentication mechanisms and authorization scopes
   - Define security-related parameters and headers

5. **Associated Document Links**
   - Add "Associated Documents" section
   - Link to related SRD, FRD, AT documents
   - Establish requirements traceability chain

**Checkpoints**:
- [ ] All API files have been created following naming conventions
- [ ] API specification content is complete and follows template format
- [ ] Request parameters and response formats are defined based on requirements analysis
- [ ] Associated document links have been established

**Quality Standards**:
- API files strictly follow API_Specification_Template.md format
- All required fields are completely filled
- Parameter definitions have clear business logic basis

---

## Step 4: Association Establishment and Index Update
**Description**: Establish bidirectional associations between API files and SRD, update API index

**Executor**: SD Agent (Lead)

**Specific Tasks**:
1. **Update SRD Documents**
   - Add detailed specification links in SRD "API Design" section
   - Replace original brief API descriptions with specification file links
   - Ensure consistency between SRD and API specification files

2. **Create API Index File**
   - Create srd/api/API_Index.md file
   - List overview information for all APIs
   - Provide navigation organized by module and functionality

3. **Establish Cross-References**
   - Add cross-references to related APIs in each API file
   - Identify dependency relationships between APIs
   - Establish documentation for combined API usage

4. **Verify Link Integrity**
   - Check validity of all internal links
   - Confirm inter-document reference relationships are correct
   - Verify traceability chain completeness

**Checkpoints**:
- [ ] SRD documents have been updated with API specification links
- [ ] API_Index.md has been created with all API overviews
- [ ] Cross-references between documents have been established
- [ ] All links have been verified as valid

**Quality Standards**:
- SRD and API specification file content remains consistent
- API index provides clear navigation structure
- Traceability chain is complete and verifiable

---

## Step 5: Quality Verification and Final Confirmation
**Description**: Conduct comprehensive quality checks on generated API specifications

**Executor**: SD Agent (Lead), QA Agent (Quality Check)

**Specific Tasks**:
1. **Format Standard Verification**
   - Check if all API files conform to template format
   - Verify completeness of required fields
   - Confirm Markdown syntax and structure correctness

2. **Content Consistency Check**
   - Verify API specification consistency with SRD
   - Check parameter definition correspondence with User Story requirements
   - Confirm test case consistency with AT documents

3. **Technical Feasibility Verification**
   - Assess technical reasonableness of API design
   - Check correctness of parameter types and constraints
   - Verify completeness of error handling mechanisms

4. **Testability Assessment**
   - Collaborate with QA Agent to assess API specification testability
   - Confirm test cases cover all scenarios
   - Verify API specification provides sufficient testing basis

**[Human-AI Collaboration Checkpoint 2] API Specification Final Confirmation**:
- **Pause workflow**, present complete API specification documents
- **Present Content**:
  - API Specification File List: All generated API documents
  - Quality Check Report: Format, content, technical verification results
  - Association Diagram: Link relationships between API documents and requirements documents
  - Coverage Analysis: API specification coverage of requirements
- **Human Needs to Confirm**:
  1. Does API specification content accurately reflect business requirements?
  2. Are technical specifications reasonable and implementable?
  3. Does document quality meet standards?
  4. Are there any adjustments or additions needed?
- **Confirmation Options**:
  1. Confirm all API specifications are complete and correct
  2. Need to adjust specific API technical details
  3. Need to supplement certain API business logic explanations
  4. Found major issues, need to regenerate some specifications

**Checkpoints**:
- [ ] All API file formats comply with standard template
- [ ] **Human user has confirmed API specification accuracy**
- [ ] Content consistency check passed
- [ ] Technical feasibility and testability verified

**Quality Standards**:
- All API specification documents have standard format and complete content
- **API specifications confirmed by human meet business requirements**
- Technical specifications are reasonable and implementable

# =============================================================================
# Outputs and Deliverables
# =============================================================================

## Main Deliverables
- **API Specification File Set**: Independent detailed specification documents for each API
- **API_Index.md**: API index and navigation file
- **Updated SRD Documents**: SRD with API specification file links
- **API Status Report**: API document completeness and quality report
- **Association Diagram**: Traceability relationships between API documents and requirements documents
- **Quality Checklist**: Checklist for verifying API specification completeness

## Delivery Standards
- **Completeness**: Every API has a corresponding detailed specification document
- **Standardization**: All documents strictly follow API_Specification_Template.md format
- **Traceability**: API specifications establish complete traceability chains with User Stories, ACs, ATs
- **Implementability**: API specifications are technically reasonable and implementable
- **Testability**: Sufficient information provided to support API testing

## Acceptance Criteria
- [ ] **All human-AI collaboration checkpoints have been completed and approved by humans**
- [ ] Every API defined in SRD has a corresponding specification file
- [ ] All API file formats comply with standard template
- [ ] API specification content is consistent with User Story requirements
- [ ] SRD documents have been updated with API specification links
- [ ] API_Index.md provides complete API navigation
- [ ] Associated document links are complete and valid
- [ ] QA Agent confirms API specification testability
- [ ] Backend Developer Agent confirms technical feasibility

## Subsequent Workflow Handoff
- **Hand off to**: Development team for API implementation, QA team for test design
- **Handoff Content**: API specification documents, technical implementation guide, testing reference materials
- **Handoff Standards**: Development and testing teams confirm understanding of all API specification requirements

# =============================================================================
# Collaboration and Integration
# =============================================================================

## Preceding Workflows
- **user-story-and-design**: Provides complete SRD documents containing API design
- **requirements-validation-and-documentation**: Provides related FRD and User Stories

## Subsequent Workflows  
- **development-implementation**: Backend development based on API specifications
- **api-testing**: Interface testing based on API specifications
- **api-documentation-maintenance**: Ongoing API document maintenance and updates

## Parallel Workflows
- **database-schema-design**: API specifications need to stay consistent with database design

## Agent Collaboration Rules
- **Lead Mode**: SD Agent leads technical specification writing, SA Agent assists with requirements understanding
- **Quality Collaboration**: QA Agent responsible for testability verification, Backend Developer responsible for technical verification
- **Human-AI Collaboration Protocol**: Key decision points require human confirmation to ensure specifications meet actual requirements

# =============================================================================
# Quality Control and Monitoring
# =============================================================================

## Quality Checkpoints
- **After requirements collection**: Verify completeness and accuracy of requirements information
- **After specification generation**: Check document format and content completeness
- **Before final delivery**: Conduct comprehensive quality verification and consistency checks

## Risk Control
- **Requirements understanding deviation**: Ensure accuracy through human-AI collaboration checkpoints
- **Unreasonable technical specifications**: Backend Developer participates in technical verification
- **Inconsistent document formats**: Use standard templates and automated checks
- **Broken traceability chain**: Establish complete cross-references and link verification

## Success Metrics
- **API Coverage Rate**: 100% of APIs in SRD have detailed specifications
- **Format Compliance Rate**: 100% of API documents comply with standard template
- **Requirements Consistency**: 95% of API specifications consistent with User Story requirements
- **Development Team Satisfaction**: Satisfaction with API specification documents ≥ 4.5/5.0
- **Test Coverage Rate**: API specifications support design of 90%+ test cases

This workflow ensures that every API in the AISDLC framework has complete, standardized specification documentation with full traceability to requirements documents, providing reliable technical basis for subsequent development and testing.