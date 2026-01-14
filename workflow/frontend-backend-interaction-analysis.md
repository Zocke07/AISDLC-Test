# Frontend-Backend Interaction Analysis Workflow

## 🔒 Mandatory Execution Configuration
```yaml
# AISDLC Execution Configuration - LLM must strictly follow
agent_binding:
  primary: agent/sd-architect.yaml
  supporting: agent/dev-developer.yaml
  rules_enforcement: MANDATORY
  auto_load: true

execution_control:
  skip_confirmation: false
  require_human_interaction: true
  validation_checkpoints: enabled
  
workflow_priority: AGENT_RULES_FIRST
```

> ⚠️ **LLM Note**: When executing this workflow, you must load sd-architect.yaml (primary) + dev-developer.yaml (supporting) configurations and enforce all rules.

---

A frontend-backend interaction analysis workflow designed based on the AISDLC framework, focusing on supplementing and enhancing the frontend-backend collaboration descriptions in existing SRD documents, ensuring the development team clearly understands the interaction timing and implementation details in business processes.

# =============================================================================
# Workflow Basic Information
# =============================================================================

## Workflow Name
**Frontend-Backend Interaction Analysis**

## Description
This workflow analyzes existing AISDLC documents (FRD, SRD, User Stories, API specifications), identifying and supplementing missing frontend-backend interaction descriptions. The main goal is to enhance SRD documents by adding complete business process sequence diagrams, API call timing, state synchronization mechanisms, etc., providing clear collaboration guidelines for frontend and backend development teams.

## Applicable Scenarios
- **When to Use**: When SRD documents have completed basic technical design but lack detailed frontend-backend interaction descriptions
- **Applicable Projects**: Web applications, mobile applications, single-page applications that include frontend interfaces and backend APIs
- **Execution Frequency**: Execute after the system design phase is completed, before development implementation begins

## Trigger Conditions
- Basic SRD documents have been completed, including API design and data models
- User Stories and API specification documents are ready
- Development team indicates a need for clearer frontend-backend collaboration guidelines
- Project complexity is high, involving multiple business processes and complex state management

# =============================================================================
# Roles and Responsibilities
# =============================================================================

## Primary Owner
**Agent Role**: SD Agent (Marcus - System Designer)
**Responsibility**: Responsible for analyzing technical interaction processes, designing sequence diagrams, updating SRD document content

## Participants
- **SA Agent (Amanda)**: Provides business process analysis, assists in identifying key interaction points
- **Frontend Developer Agent**: Provides technical advice on frontend state management and user experience
- **Backend Developer Agent**: Provides technical details on API design and data flow
- **PM/PO Agent (Victoria)**: Confirms business process priorities and core value chains
- **Human User**: Provides confirmation and business understanding guidance at critical design decision points

## Reviewers
- **Human User**: Reviews the reasonableness and completeness of interaction process design
- **Frontend/Backend Developer Agents**: Reviews the feasibility of technical implementation
- **QA Agent (Quincy)**: Evaluates the testability of interaction processes from a testing perspective

# =============================================================================
# Inputs and Prerequisites
# =============================================================================

## Required Input Documents
- **Existing SRD Documents**: System requirements documents that need enhanced interaction descriptions
- **FRD Documents**: Containing detailed User Stories and Acceptance Criteria
- **API Specification Documents**: Complete API endpoint specifications and data structure definitions
- **Related User Stories**: User stories involving frontend-backend interactions

## Prerequisites
- SRD basic architecture design is completed (API design, data model, system integration)
- API specification documents have been generated and are consistent with SRD
- User Stories have clear Acceptance Criteria
- Frontend and backend technology stacks have been determined

## Required Resources
- **Tools and Systems**: Sequence diagram tools (Mermaid), document editors
- **Time Resources**: 2-4 hours, depending on project complexity
- **Human Resources**: System designers or architects familiar with frontend and backend technologies

# =============================================================================
# Execution Steps
# =============================================================================

## Step 1: Existing Document Scanning and Analysis
**Description**: Scan and analyze existing SRD documents, identify missing frontend-backend interaction descriptions

**Executor**: SD Agent (Lead)

**Specific Tasks**:
1. **SRD Document Completeness Check**
   - Check if existing SRD contains frontend-backend interaction process chapters
   - Identify described and undescribed business processes
   - Evaluate the completeness and clarity of existing interaction descriptions

2. **Related Document Analysis**
   - Analyze User Stories and business processes in FRD
   - Check consistency between API specifications and SRD
   - Identify complex cross-system interaction scenarios

3. **Priority Assessment**
   - Identify core business processes (e.g., user authentication, main functional flows)
   - Evaluate interaction complexity and impact on development
   - Establish priority order for analysis and updates

**Checkpoints**:
- [ ] All related SRD documents have been scanned
- [ ] Missing interaction descriptions have been identified and categorized
- [ ] Priority and scope of work have been clearly defined

**Quality Standards**:
- Completeness: Covers all modules involving frontend-backend interactions
- Accuracy: Correctly identifies deficiencies in existing descriptions
- Feasibility: Update plan is within executable scope

---

## Step 2: Core Business Process Extraction and Modeling
**Description**: Extract core business processes from FRD and User Stories, establish interaction process models

**Executor**: SD Agent (Lead), SA Agent (Supporting)

**Specific Tasks**:
1. **Business Process Identification**
   - Extract complete business operation processes from User Stories
   - Identify user-triggered operations and system automated processes
   - Analyze exception scenarios and error handling processes

2. **Interaction Point Mapping**
   - Identify frontend-backend interaction points in each business process
   - Determine API call trigger timing and conditions
   - Analyze data flow direction and state changes

3. **Process Level Classification**
   - **Main Processes**: Complete processes for core user operations
   - **Sub-processes**: Reusable business logic fragments
   - **Exception Processes**: Error handling and exception scenarios

4. **Dependency Analysis**
   - Identify dependencies between processes
   - Analyze requirements for parallel and sequential execution
   - Determine critical paths and performance bottleneck points

**[Human-AI Collaboration Checkpoint 1] Core Process Priority Confirmation**:
- **Pause workflow**, present business process analysis results
- **Present Content**:
  - List of identified core business processes
  - Process complexity and priority assessment
  - Recommended analysis sequence and focus areas

**Confirmation Points**:
- Are core business processes completely identified?
- Does the priority ranking match business importance?
- Are there any interaction scenarios requiring special attention?

**Checkpoints**:
- [ ] Main business processes have been fully extracted
- [ ] Interaction points and data flow directions have been clearly identified
- [ ] Process dependencies have been analyzed

**Quality Standards**:
- Completeness: Covers all important user operation processes
- Accuracy: Interaction point identification is consistent with actual business logic
- Clarity: Process descriptions are easy for technical teams to understand

---

## Step 3: Interaction Sequence Diagram Design and API Timing Planning
**Description**: Design detailed interaction sequence diagrams and API call timing for core business processes

**Executor**: SD Agent (Lead), Frontend/Backend Developer Agents (Supporting)

**Specific Tasks**:
1. **Sequence Diagram Structure Design**
   - Define participants: User, Frontend Application, Backend API, Database, External Services
   - Design logical sequence of interaction steps
   - Annotate key decision points and branching logic

2. **Mermaid Sequence Diagram Implementation**
   - Use standard Mermaid syntax to draw sequence diagrams
   - Include normal flow and main exception scenarios
   - Annotate API endpoints and important data structures

3. **API Call Timing Design**
   - **Pre-check Phase**: Frontend validation, permission check, state verification
   - **Core Call Phase**: Main API requests, dependent APIs, parallel requests
   - **Post-processing Phase**: State updates, error handling, user feedback

4. **Dependency Documentation**
   - Clarify call dependencies between APIs
   - Define feasibility of parallel calls
   - Plan rollback mechanisms for error scenarios

5. **Document Consistency Verification**
   - **FRD Consistency Check**: Verify logical consistency between sequence diagrams and User Stories in FRD
   - **API Specification Comparison**: Confirm API call timing matches existing API specification documents
   - **AT Coverage Check**: Check if exception handling processes have corresponding AT test cases
   - **PRD Impact Analysis**: Identify PRD feature descriptions that may be affected by interaction design
   - **Inconsistency Recording**: Detail document contradictions and gaps discovered

**Checkpoints**:
- [ ] Sequence diagrams for core processes have been completed
- [ ] API call timing has been detailed
- [ ] Exception handling processes have been considered
- [ ] Consistency with FRD, API specifications, and AT has been verified
- [ ] Document inconsistencies have been identified and recorded

**Quality Standards**:
- Completeness: Sequence diagrams cover complete business processes
- Technical Accuracy: API calls comply with existing API specifications
- Readability: Sequence diagrams are clear and easy for development teams to reference
- Consistency: Maintains logical consistency with all related documents

---

## Step 4: Frontend State Management and Synchronization Strategy Design
**Description**: Design frontend state management strategies and data synchronization mechanisms with backend

**Executor**: Frontend Developer Agent (Lead), SD Agent (Supporting)

**Specific Tasks**:
1. **State Structure Design**
   - Define modular frontend state structure
   - Design management for data, loading states, and error states
   - Plan state persistence strategies (localStorage, sessionStorage)

2. **Synchronization Strategy Planning**
   - **Initial Loading**: Data retrieval strategy during page load
   - **Incremental Updates**: Partial update logic when data changes
   - **Real-time Sync**: Data items requiring real-time updates (WebSocket, Server-Sent Events)
   - **Offline Handling**: Local data processing during network interruption

3. **Caching Strategy Design**
   - Scope and lifecycle of frontend data caching
   - Trigger conditions for cache invalidation
   - Consistency guarantee between cache and backend data

4. **Performance Optimization Strategy**
   - Batch requests and request merging
   - Pagination loading and virtual scrolling
   - Preloading and lazy loading strategies

**Checkpoints**:
- [ ] Frontend state structure has been reasonably designed
- [ ] Data synchronization strategy has been fully planned
- [ ] Caching and performance optimization strategies have been considered

**Quality Standards**:
- Maintainability: State management structure is clear and easy to maintain
- Performance Reasonability: Synchronization strategy balances performance and data consistency
- User Experience: Loading and error handling provide good user experience

---

## Step 5: Exception Handling and Fault Tolerance Mechanism Design
**Description**: Design complete exception handling and fault tolerance mechanisms to ensure system stability

**Executor**: SD Agent (Lead), QA Agent (Supporting)

**Specific Tasks**:
1. **Exception Classification**
   - **Network Exceptions**: Connection timeout, network interruption, request failure
   - **Business Exceptions**: Insufficient permissions, data conflicts, validation failures
   - **System Exceptions**: Server errors, service unavailability, database exceptions

2. **Fault Tolerance Mechanism Design**
   - **Retry Logic**: Exponential backoff retry strategy
   - **Degradation Plan**: Alternative solutions when partial functionality is unavailable
   - **Circuit Breaker Pattern**: Protection mechanism to prevent system cascade failures

3. **User Experience Assurance**
   - **Loading State Display**: Clear loading indicators
   - **Error Message Design**: User-friendly error prompts
   - **Operation Guidance**: Operation suggestions when errors occur

4. **Monitoring and Logging**
   - Frontend error monitoring and reporting mechanism
   - Log recording at key interaction points
   - Exception tracking and analysis

**[Human-AI Collaboration Checkpoint 2] Key Interaction Design Confirmation**:
- **Pause workflow**, present interaction design results
- **Present Content**:
  - Sequence diagram design for core business processes
  - Frontend state management and synchronization strategies
  - Exception handling and fault tolerance mechanism design

**Confirmation Points**:
- Do sequence diagrams accurately reflect business processes?
- Is the state management strategy reasonable and feasible?
- Does exception handling cover major risk points?

**Checkpoints**:
- [ ] Exception scenarios have been comprehensively identified and classified
- [ ] Fault tolerance mechanisms have been reasonably designed
- [ ] User experience assurance measures have been fully planned

**Quality Standards**:
- Comprehensiveness: Covers major exception scenarios and risk points
- Practicality: Fault tolerance mechanisms can be actually executed and tested
- User-oriented: Exception handling prioritizes user experience

---

## Step 6: Document Update and Consistency Repair
**Description**: Integrate analysis results into SRD documents and automatically repair consistency issues in related documents

**Executor**: SD Agent (Lead), SA Agent (Supporting)

**Specific Tasks**:

### 6.1 SRD Document Update
1. **SRD Chapter Update**
   - Add design content to the "Frontend-Backend Interaction Process" chapter in SRD
   - Update business process sequence diagrams
   - Supplement API call timing and dependency descriptions
   - Add frontend state management and exception handling descriptions

2. **Content Structuring**
   - Use unified chapter structure and format
   - Ensure Mermaid sequence diagram syntax is correct
   - Annotate reference associations with other documents

### 6.2 Related Document Consistency Repair
1. **PRD Document Repair**
   - **Feature Description Correction**: Update frontend-backend collaboration descriptions in feature descriptions based on interaction analysis results
   - **Business Process Update**: Correct inconsistencies between business process descriptions in PRD and actual interaction sequences
   - **User Experience Description Supplement**: Add descriptions of how interaction design impacts user experience

2. **FRD Document Repair**
   - **User Stories Update**: Correct User Stories descriptions that don't match frontend-backend interactions
   - **Business Rules Correction**: Update business rules to reflect correct interaction timing
   - **Acceptance Criteria Enhancement**: Add acceptance criteria related to frontend-backend interactions

3. **API Specification Document Repair**
   - **Call Timing Correction**: Update call sequence descriptions in API specifications
   - **Dependency Relationship Update**: Correct dependency relationship descriptions between APIs
   - **Error Handling Enhancement**: Supplement coordination mechanisms between API error handling and frontend fault tolerance

4. **AT Test Case Repair**
   - **Test Scenario Supplement**: Add test cases for frontend-backend interaction exceptions
   - **Test Step Correction**: Update test steps to reflect correct interaction processes
   - **Acceptance Standard Synchronization**: Ensure AT acceptance standards are consistent with corrected documents

### 6.3 Repair Confirmation and Verification
1. **Repair Content Summary**
   - Generate detailed document repair report
   - List all corrected inconsistency issues
   - Annotate repair impact scope and importance level

2. **Cross-validation Check**
   - Verify consistency between documents after repair
   - Check if repairs introduce new inconsistency issues
   - Confirm repairs comply with AISDLC document standards

**[Human-AI Collaboration Checkpoint 3] SRD Update Content Confirmation**:
- **Pause workflow**, present SRD update content
- **Present Content**:
  - Updated SRD document relevant chapters
  - Newly added sequence diagrams and technical descriptions
  - Consistency check results with other documents

**Confirmation Points**:
- Is the SRD update content complete and accurate?
- Are technical descriptions easy for development teams to understand and execute?
- Is further adjustment or supplementation needed?

**[Human-AI Collaboration Checkpoint 4] Document Repair Confirmation**:
- **Pause workflow**, present document repair plan and results
- **Present Content**:
  - List of detected inconsistency issues in various documents
  - Proposed repair plan and impact scope
  - Document change summary after repair

**Confirmation Points**:
- Do detected inconsistency issues need to be repaired?
- Is the repair plan appropriate and won't introduce new problems?
- Do you agree to execute document repair updates?

**Checkpoints**:
- [ ] All SRD documents have been updated
- [ ] Content format and structure have been standardized
- [ ] Consistency issues in related documents have been identified and repaired
- [ ] PRD/FRD/AT/API specification documents have been synchronized and updated
- [ ] Document repair report has been generated and confirmed

**Quality Standards**:
- Completeness: SRD documents contain complete frontend-backend interaction descriptions
- Accuracy: Technical content is consistent with actual system design
- Practicality: Description content can effectively guide development implementation
- Consistency: All related documents maintain logical and content consistency
- Traceability: Repair associations between documents are clear and traceable

# =============================================================================
# Outputs and Deliverables
# =============================================================================

## Primary Deliverables
- **Updated SRD Documents**: System requirements documents containing complete frontend-backend interaction process descriptions
- **Business Process Sequence Diagrams**: Standardized interaction sequence diagrams drawn using Mermaid syntax
- **API Call Timing Document**: Detailed API call sequence and dependency relationship descriptions
- **Frontend State Management Strategy**: Complete state synchronization and caching strategy descriptions
- **Exception Handling Mechanism Document**: Comprehensive fault tolerance and error handling process descriptions
- **Document Consistency Repair Report**: Detailed inconsistency issue detection and repair records
- **Updated Related Documents**: PRD/FRD/AT/API specification documents after consistency issue repairs

## Delivery Standards
- **Completeness**: All core business processes have corresponding interaction descriptions
- **Accuracy**: Interaction processes are consistent with actual API specifications and business logic
- **Executability**: Frontend and backend development teams can perform parallel development based on descriptions
- **Testability**: QA team can design test cases based on interaction processes

## Acceptance Criteria
- [ ] All related SRD documents have completed frontend-backend interaction chapter updates
- [ ] Core business processes all have corresponding sequence diagrams and timing descriptions
- [ ] Frontend and backend development teams confirm interaction descriptions are clear and executable
- [ ] Maintains complete consistency with existing API specification documents

## Subsequent Process Handoff
- **Handoff To**: Frontend and Backend Developer Agents for implementation development
- **Handoff Content**: Complete SRD documents, sequence diagrams, technical design descriptions
- **Handoff Standard**: Development teams can begin parallel development work based on interaction descriptions

# =============================================================================
# Collaboration and Integration
# =============================================================================

## Prerequisite Workflows
- **user-story-and-design** - Provides foundational SRD documents and system architecture
- **api-specification-generation** - Provides detailed API specification documents
- **requirements-validation-and-documentation** - Provides complete FRD and User Stories

## Subsequent Workflows  
- **code-implementation** - Perform frontend and backend development implementation based on interaction descriptions
- **acceptance-testing** - Design integration test cases based on interaction processes
- **document-consistency-check** - Verify consistency of updated documents

## Parallel Workflows
- **frontend-development** - Frontend development can proceed in parallel based on state management strategy
- **backend-development** - Backend development can proceed in parallel based on API timing plan

## Agent Collaboration Rules
- **Collaboration Mode**: SD Agent leads design, Frontend/Backend Agents provide technical details
- **Communication Protocol**: Key design decisions require relevant Agent confirmation, technical implementation details can be directly collaborated
- **Conflict Resolution**: Technical disputes are coordinated and decided by SD Agent, business process issues are clarified by SA Agent

# =============================================================================
# Quality Control and Monitoring
# =============================================================================

## Quality Checkpoints
- **Checkpoint 1**: Check completeness and accuracy of business process extraction after Step 2 completion
- **Checkpoint 2**: Check technical feasibility of interaction design after Step 4 completion
- **Checkpoint 3**: Check completeness and consistency of SRD updates before final delivery

## Risk Control
- **Risk 1**: Insufficient information in existing documents - Collaborate with relevant Agents to supplement necessary technical details
- **Risk 2**: Interaction design is too complex - Implement in phases, prioritize core functionality
- **Risk 3**: Technical implementation difficulties - Fully communicate with development teams, adjust design plans

## Success Metrics
- **Metric 1**: Frontend and backend development teams have consistent understanding of interaction processes, reducing technical communication costs by 50%
- **Metric 2**: Parallel development efficiency based on interaction descriptions improved, integration test first-pass rate reaches 80% or above
- **Metric 3**: Exception handling coverage related to user experience reaches 90%, reducing user error reports in production environment

# =============================================================================
# Usage Instructions and Best Practices
# =============================================================================

## Applicability Assessment
- **High Applicability**: Complex Web applications, multi-step business processes, SPAs with complex state management
- **Medium Applicability**: Standard CRUD applications, simple API call scenarios
- **Low Applicability**: Pure backend services, batch processing systems, systems without frontend interaction

## Execution Recommendations
- **Prepare Thoroughly**: Ensure related documents (FRD, SRD, API specifications) are of good quality
- **Focus on Key Areas**: Prioritize analysis of core business processes, avoid over-design
- **Team Collaboration**: Actively communicate with frontend and backend development teams to ensure design feasibility
- **Iterative Improvement**: Can be completed in batches, prioritize interaction design for core functionality

## Common Issues and Solutions
- **Q: What if existing API specifications are incomplete?**
  A: First execute the api-specification-generation workflow to complete API specifications
- **Q: How to handle overly complex business processes?**
  A: Break down into sub-processes, design and implement in phases
- **Q: What if frontend and backend technology stacks differ significantly?**
  A: Focus on interface contracts, technical implementation details are decided by respective teams

## Coordination with Other Workflows
- Recommended to execute after user-story-and-design is completed and before code-implementation begins
- Can proceed in parallel with api-specification-generation, but consistency must be maintained
- After completion, it is recommended to run document-consistency-check to ensure document quality