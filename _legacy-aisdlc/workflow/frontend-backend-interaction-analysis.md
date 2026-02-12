# Frontend-Backend Interaction Analysis Workflow

## 🔒 Mandatory Execution Configuration
```yaml
# AISDLC Execution Configuration - LLM Must Strictly Follow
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

> ⚠️ **LLM Note**: When executing this workflow, you must load sd-architect.yaml (primary) + dev-developer.yaml (collaboration) configuration and enforce all rules.

---

Frontend-backend interaction analysis workflow designed based on the AISDLC framework, focusing on supplementing and enhancing frontend-backend collaboration descriptions in existing SRD documents, ensuring development teams clearly understand interaction timing and implementation details in business processes.

# =============================================================================
# Workflow Basic Information
# =============================================================================

## Workflow Name
**Frontend-Backend Interaction Analysis**

## Description
This workflow analyzes existing AISDLC documents (FRD, SRD, User Stories, API specifications), identifies and supplements missing frontend-backend interaction process descriptions. The main goal is to enhance SRD documents by adding complete business process sequence diagrams, API call timing, state synchronization mechanisms, etc., providing clear collaboration guidance for frontend and backend development teams.

## Applicable Scenarios
- **When to use**: When SRD documents have completed basic technical design but lack detailed frontend-backend interaction descriptions
- **Applicable projects**: Web applications, mobile applications, single-page applications that include frontend interfaces and backend APIs
- **Execution frequency**: Execute after system design phase completion, before development implementation begins

## Trigger Conditions
- Basic SRD document completed, including API design and data models
- User Stories and API specification documents are ready
- Development team requests clearer frontend-backend collaboration guidance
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
- **PM/PO Agent (Victoria)**: Confirms business process priorities and core value chain
- **Human User**: Provides confirmation and business understanding guidance at key design decision points

## Reviewers
- **Human User**: Reviews reasonability and completeness of interaction process design
- **Frontend/Backend Developer Agents**: Reviews technical implementation feasibility
- **QA Agent (Quincy)**: Evaluates interaction process testability from testing perspective

# =============================================================================
# Input and Prerequisites
# =============================================================================

## Required Input Documents
- **Existing SRD Documents**: System requirements documents that need enhanced interaction descriptions
- **FRD Documents**: Contains detailed User Stories and Acceptance Criteria
- **API Specification Documents**: Complete API endpoint specifications and data structure definitions
- **Related User Stories**: User stories involving frontend-backend interaction

## Prerequisites
- SRD basic architecture design completed (API design, data models, system integration)
- API specification documents generated and consistent with SRD
- User Stories have clear Acceptance Criteria
- Frontend and backend technology stacks determined

## Required Resources
- **Tools and Systems**: Sequence diagram tools (Mermaid), document editors
- **Time Resources**: 2-4 hours, depending on project complexity
- **Human Resources**: System designer or architect familiar with frontend-backend technologies

# =============================================================================
# Execution Steps
# =============================================================================

## Step 1: Existing Document Scanning and Analysis
**Description**: Scan and analyze existing SRD documents, identify missing frontend-backend interaction descriptions

**Executor**: SD Agent (Lead)

**Specific Tasks**:
1. **SRD Document Completeness Check**
   - Check if existing SRD contains frontend-backend interaction process sections
   - Identify described and undescribed business processes
   - Assess completeness and clarity of existing interaction descriptions

2. **Related Document Analysis**
   - Analyze User Stories and business processes in FRD
   - Check consistency between API specifications and SRD
   - Identify complex cross-system interaction scenarios

3. **Priority Assessment**
   - Identify core business processes (e.g., user authentication, main functional processes)
   - Assess interaction complexity and impact on development
   - Establish priority order for analysis and updates

**Checkpoints**:
- [ ] All relevant SRD documents scanned
- [ ] Missing interaction descriptions identified and categorized
- [ ] Priorities and work scope clearly defined

**Quality Standards**:
- Completeness: Cover all modules involving frontend-backend interaction
- Accuracy: Correctly identify deficiencies in existing descriptions
- Feasibility: Update plan within executable scope

---

## Step 2: Core Business Process Extraction and Modeling
**Description**: Extract core business processes from FRD and User Stories, establish interaction process models

**Executor**: SD Agent (Lead), SA Agent (Collaboration)

**Specific Tasks**:
1. **Business Process Identification**
   - Extract complete business operation processes from User Stories
   - Identify user-triggered operations and system automated processes
   - Analyze exception situations and error handling processes

2. **Interaction Point Mapping**
   - Identify frontend-backend interaction points in each business process
   - Determine API call trigger timing and conditions
   - Analyze data flow direction and state changes

3. **Process Level Classification**
   - **Main Processes**: Complete processes of user core operations
   - **Sub-processes**: Reusable business logic fragments
   - **Exception Processes**: Error handling and exception situations

4. **Dependency Analysis**
   - Identify dependencies between processes
   - Analyze requirements for parallel and sequential execution
   - Determine critical paths and performance bottleneck points

**【Human-AI Collaboration Confirmation Point 1】Core Process Priority Confirmation**:
- **Pause workflow**, present business process analysis results
- **Presented Content**:
  - Identified core business process list
  - Process complexity and priority assessment
  - Recommended analysis sequence and focus areas

**Confirmation Points**:
- Are core business processes identified completely?
- Does priority ranking align with business importance?
- Are there interaction scenarios needing special attention?

**Checkpoints**:
- [ ] Main business processes completely extracted
- [ ] Interaction points and data flow directions clearly identified
- [ ] Process dependencies analyzed completely

**Quality Standards**:
- Completeness: Cover all important user operation processes
- Accuracy: Interaction point identification consistent with actual business logic
- Clarity: Process descriptions easy for technical teams to understand

---

## Step 3: Interaction Sequence Diagram Design and API Timing Planning
**Description**: Design detailed interaction sequence diagrams and API call timing for core business processes

**Executor**: SD Agent (Lead), Frontend/Backend Developer Agents (Collaboration)

**Specific Tasks**:
1. **Sequence Diagram Structure Design**
   - Define participants: User, Frontend Application, Backend API, Database, External Services
   - Design logical order of interaction steps
   - Annotate key decision points and branch logic

2. **Mermaid Sequence Diagram Implementation**
   - Use standard Mermaid syntax to draw sequence diagrams
   - Include normal flow and main exception situations
   - Annotate API endpoints and important data structures

3. **API Call Timing Design**
   - **Pre-check Phase**: Frontend validation, permission check, state validation
   - **Core Call Phase**: Main API requests, dependent APIs, parallel requests
   - **Post-processing Phase**: State updates, error handling, user feedback

4. **Dependency Relationship Documentation**
   - Clarify call dependencies between APIs
   - Define feasibility of parallel calls
   - Plan rollback mechanisms for error situations

5. **Document Consistency Verification**
   - **FRD Consistency Check**: Verify sequence diagram logical consistency with User Stories in FRD
   - **API Specification Comparison**: Confirm API call timing matches existing API specification documents
   - **AT Coverage Check**: Check if exception handling processes have corresponding AT test cases
   - **PRD Impact Analysis**: Identify PRD function descriptions that may be affected by interaction design
   - **Inconsistency Issue Recording**: Record contradictions and gaps discovered between documents in detail

**Checkpoints**:
- [ ] Sequence diagrams for core processes completed
- [ ] API call timing detailed and planned
- [ ] Exception situation handling processes considered
- [ ] Consistency with FRD, API specs, AT verified
- [ ] Document inconsistency issues identified and recorded

**Quality Standards**:
- Completeness: Sequence diagrams cover complete business processes
- Technical Accuracy: API calls comply with existing API specifications
- Readability: Sequence diagrams clear and easy to understand for development teams
- Consistency: Maintain logical consistency with all related documents

---

## Step 4: Frontend State Management and Synchronization Strategy Design
**Description**: Design frontend state management strategy and data synchronization mechanism with backend

**Executor**: Frontend Developer Agent (Lead), SD Agent (Collaboration)

**Specific Tasks**:
1. **State Structure Design**
   - Define modular frontend state structure
   - Design data, loading state, error state management
   - Plan state persistence strategy (localStorage, sessionStorage)

2. **Synchronization Strategy Planning**
   - **Initial Loading**: Data retrieval strategy during page load
   - **Incremental Updates**: Partial update logic when data changes
   - **Real-time Synchronization**: Data items requiring real-time updates (WebSocket, Server-Sent Events)
   - **Offline Handling**: Local data processing when network is disconnected

3. **Caching Strategy Design**
   - Frontend data cache scope and lifecycle
   - Cache invalidation trigger conditions
   - Cache and backend data consistency guarantee

4. **Performance Optimization Strategy**
   - Batch requests and request merging
   - Pagination loading and virtual scrolling
   - Preloading and lazy loading strategies

**Checkpoints**:
- [ ] Frontend state structure reasonably designed
- [ ] Data synchronization strategy completely planned
- [ ] Caching and performance optimization strategies considered

**Quality Standards**:
- Maintainability: State management structure clear and easy to maintain
- Performance Reasonability: Synchronization strategy balances performance and data consistency
- User Experience: Loading and error handling provide good user experience

---

## Step 5: Exception Handling and Fault Tolerance Mechanism Design
**Description**: Design complete exception handling and fault tolerance mechanisms to ensure system stability

**Executor**: SD Agent (Lead), QA Agent (Collaboration)

**Specific Tasks**:
1. **Exception Situation Classification**
   - **Network Exceptions**: Connection timeout, network disconnection, request failure
   - **Business Exceptions**: Insufficient permissions, data conflicts, validation failure
   - **System Exceptions**: Server errors, service unavailable, database exceptions

2. **Fault Tolerance Mechanism Design**
   - **Retry Logic**: Exponential backoff retry strategy
   - **Degradation Plan**: Alternative solutions when partial functions are unavailable
   - **Circuit Breaker Pattern**: Protection mechanism to prevent system avalanche

3. **User Experience Assurance**
   - **Loading State Display**: Clear loading indicators
   - **Error Message Design**: User-friendly error prompts
   - **Operation Guidance**: Suggested actions when errors occur

4. **Monitoring and Logging**
   - Frontend error monitoring and reporting mechanism
   - Logging at key interaction points
   - Tracking and analysis of exception situations

**【Human-AI Collaboration Confirmation Point 2】Key Interaction Design Confirmation**:
- **Pause workflow**, present interaction design results
- **Presented Content**:
  - Core business process sequence diagram design
  - Frontend state management and synchronization strategy
  - Exception handling and fault tolerance mechanism design

**Confirmation Points**:
- Do sequence diagrams accurately reflect business processes?
- Is state management strategy reasonable and feasible?
- Does exception handling cover main risk points?

**Checkpoints**:
- [ ] Exception situations comprehensively identified and classified
- [ ] Fault tolerance mechanisms reasonably designed
- [ ] User experience assurance measures completely planned

**Quality Standards**:
- Comprehensiveness: Cover main exception situations and risk points
- Practicality: Fault tolerance mechanisms can be actually executed and tested
- User-oriented: Exception handling prioritizes user experience

---

## Step 6: Document Update and Consistency Repair
**Description**: Integrate analysis results into SRD documents and automatically repair consistency issues in related documents

**Executor**: SD Agent (Lead), SA Agent (Collaboration)

**Specific Tasks**:

### 6.1 SRD Document Update
1. **SRD Section Update**
   - Add design content to SRD "Frontend-Backend Interaction Process" section
   - Update business process sequence diagrams
   - Supplement API call timing and dependency explanations
   - Add frontend state management and exception handling descriptions

2. **Content Structuring**
   - Use unified section structure and format
   - Ensure Mermaid sequence diagram syntax is correct
   - Annotate reference associations with other documents

### 6.2 Related Document Consistency Repair
1. **PRD Document Repair**
   - **Function Description Correction**: Update frontend-backend collaboration explanations in function descriptions based on interaction analysis results
   - **Business Process Update**: Correct inconsistencies between PRD business process descriptions and actual interaction sequences
   - **User Experience Description Supplement**: Add explanations of interaction design impact on user experience

2. **FRD Document Repair**
   - **User Stories Update**: Correct User Stories descriptions that don't match frontend-backend interaction
   - **Business Rules Correction**: Update business rules to reflect correct interaction timing
   - **Acceptance Criteria Enhancement**: Add acceptance criteria related to frontend-backend interaction

3. **API Specification Document Repair**
   - **Call Timing Correction**: Update call sequence explanations in API specifications
   - **Dependency Relationship Update**: Correct dependency relationship descriptions between APIs
   - **Error Handling Enhancement**: Supplement coordination mechanism between API error handling and frontend fault tolerance

4. **AT Test Case Repair**
   - **Test Scenario Supplement**: Add test cases for frontend-backend interaction exceptions
   - **Test Step Correction**: Update test steps to reflect correct interaction processes
   - **Acceptance Standard Synchronization**: Ensure AT acceptance standards are consistent with corrected documents

### 6.3 Repair Confirmation and Verification
1. **Repair Content Summary**
   - Generate detailed document repair report
   - List all corrected inconsistency issues
   - Annotate repair impact scope and importance level

2. **Cross-Validation Check**
   - Verify consistency between documents after repair
   - Check if repairs introduce new inconsistency issues
   - Confirm repairs comply with AISDLC document standards

**【Human-AI Collaboration Confirmation Point 3】SRD Update Content Confirmation**:
- **Pause workflow**, present SRD update content
- **Presented Content**:
  - Updated SRD document related sections
  - Newly added sequence diagrams and technical descriptions
  - Consistency check results with other documents

**Confirmation Points**:
- Is SRD update content complete and accurate?
- Are technical descriptions easy for development teams to understand and execute?
- Are further adjustments or supplements needed?

**【Human-AI Collaboration Confirmation Point 4】Document Repair Confirmation**:
- **Pause workflow**, present document repair plan and results
- **Presented Content**:
  - List of detected inconsistency issues in each document
  - Proposed repair solutions and impact scope
  - Document change summary after repair

**Confirmation Points**:
- Do detected inconsistency issues need to be repaired?
- Is repair solution appropriate and won't introduce new issues?
- Agree to execute document repair updates?

**Checkpoints**:
- [ ] All SRD documents updated
- [ ] Content format and structure standardized
- [ ] Related document consistency issues identified and repaired
- [ ] PRD/FRD/AT/API specification documents synchronized
- [ ] Document repair report generated and confirmed

**Quality Standards**:
- Completeness: SRD documents contain complete frontend-backend interaction descriptions
- Accuracy: Technical content consistent with actual system design
- Practicality: Description content can effectively guide development implementation
- Consistency: All related documents maintain logical and content consistency
- Traceability: Repair associations between documents are clear and traceable

# =============================================================================
# Outputs and Deliverables
# =============================================================================

## Main Deliverables
- **Updated SRD Documents**: System requirements documents containing complete frontend-backend interaction process descriptions
- **Business Process Sequence Diagrams**: Standardized interaction sequence diagrams drawn using Mermaid syntax
- **API Call Timing Documentation**: Detailed API call sequence and dependency relationship explanations
- **Frontend State Management Strategy**: Complete state synchronization and caching strategy descriptions
- **Exception Handling Mechanism Documentation**: Comprehensive fault tolerance and error handling process explanations
- **Document Consistency Repair Report**: Detailed inconsistency issue detection and repair records
- **Updated Related Documents**: PRD/FRD/AT/API specification documents after consistency issues repaired

## Delivery Standards
- **Completeness**: All core business processes have corresponding interaction descriptions
- **Accuracy**: Interaction processes consistent with actual API specifications and business logic
- **Executability**: Frontend and backend development teams can perform parallel development based on descriptions
- **Testability**: QA team can design test cases based on interaction processes

## Acceptance Conditions
- [ ] All related SRD documents have completed frontend-backend interaction section updates
- [ ] Core business processes all have corresponding sequence diagrams and timing explanations
- [ ] Frontend and backend development teams confirm interaction descriptions are clear and executable
- [ ] Maintains complete consistency with existing API specification documents

## Subsequent Workflow Handoff
- **Handoff To**: Frontend and Backend Developer Agents for implementation development
- **Handoff Content**: Complete SRD documents, sequence diagrams, technical design specifications
- **Handoff Standards**: Development teams can begin parallel development work based on interaction descriptions

# =============================================================================
# Collaboration and Integration
# =============================================================================

## Prerequisite Workflows
- **user-story-and-design** - Provides basic SRD documents and system architecture
- **api-specification-generation** - Provides detailed API specification documents
- **requirements-validation-and-documentation** - Provides complete FRD and User Stories

## Subsequent Workflows  
- **code-implementation** - Frontend and backend development implementation based on interaction descriptions
- **acceptance-testing** - Design integration test cases based on interaction processes
- **document-consistency-check** - Verify consistency of updated documents

## Parallel Workflows
- **frontend-development** - Frontend development can proceed in parallel based on state management strategy
- **backend-development** - Backend development can proceed in parallel based on API timing planning

## Agent Collaboration Rules
- **Collaboration Mode**: SD Agent leads design, Frontend/Backend Agents provide technical details
- **Communication Protocol**: Key design decisions require confirmation from related Agents, technical implementation details can be directly collaborated
- **Conflict Resolution**: Technical disputes coordinated and decided by SD Agent, business process issues clarified by SA Agent

# =============================================================================
# Quality Control and Monitoring
# =============================================================================

## Quality Checkpoints
- **Checkpoint 1**: After Step 2 completion, check completeness and accuracy of business process extraction
- **Checkpoint 2**: After Step 4 completion, check technical feasibility of interaction design
- **Checkpoint 3**: Before final delivery, check completeness and consistency of SRD updates

## Risk Control
- **Risk 1**: Insufficient existing document information - Collaborate with related Agents to supplement necessary technical details
- **Risk 2**: Overly complex interaction design - Implement in phases, prioritize core functions
- **Risk 3**: Technical implementation difficulties - Communicate fully with development team, adjust design solutions

## Success Metrics
- **Metric 1**: Frontend and backend development teams have consistent understanding of interaction processes, reducing 50% of technical communication costs
- **Metric 2**: Parallel development efficiency based on interaction descriptions improves, integration test first-pass rate reaches 80% or above
- **Metric 3**: User experience-related exception handling coverage reaches 90%, reducing user error reports in production environment

# =============================================================================
# Usage Instructions and Best Practices
# =============================================================================

## Applicability Assessment
- **High Applicability**: Complex Web applications, multi-step business processes, SPAs with complex state management
- **Medium Applicability**: Standard CRUD applications, simple API call scenarios
- **Low Applicability**: Pure backend services, batch processing systems, systems without frontend interaction

## Execution Recommendations
- **Prepare Thoroughly**: Ensure related documents (FRD, SRD, API specifications) are of good quality
- **Focus on Key Points**: Prioritize analysis of core business processes, avoid over-design
- **Team Collaboration**: Actively communicate with frontend and backend development teams to ensure design feasibility
- **Iterative Improvement**: Can be completed in batches, prioritize interaction design for core functions

## Common Problem Handling
- **Q: What if existing API specifications are incomplete?**
  A: First execute api-specification-generation workflow to complete API specifications
- **Q: How to handle overly complex business processes?**
  A: Decompose into sub-processes, design and implement in phases
- **Q: What if frontend and backend technology stacks differ greatly?**
  A: Focus on interface contracts, let each team decide their technical implementation details

## Coordination with Other Workflows
- Recommended to execute after user-story-and-design completion, before code-implementation begins
- Can proceed in parallel with api-specification-generation, but need to maintain consistency
- After completion, recommend running document-consistency-check to ensure document quality