# Unified Requirements Extraction Workflow

## 🔒 Mandatory Execution Configuration
```yaml
# AISDLC Execution Configuration - LLM Must Strictly Follow
agent_binding:
  primary: agent/sa-analyst.yaml
  supporting: agent/ba-business-analyst.yaml
  rules_enforcement: MANDATORY
  auto_load: true

execution_control:
  skip_confirmation: false
  require_human_interaction: true
  validation_checkpoints: enabled
  
workflow_priority: AGENT_RULES_FIRST
```

> ⚠️ **LLM Notice**: When executing this workflow, you must load sa-analyst.yaml and ba-business-analyst.yaml configurations and enforce all rules and checkpoints.

---

An intelligent requirements extraction process designed based on the AISDLC framework, supporting multiple input forms (screenshots, text, mixed), ensuring requirements understanding accuracy through enhanced human-AI collaboration mechanisms.

# =============================================================================
# Workflow Basic Information
# =============================================================================

## Workflow Name
**Unified Requirements Extraction Workflow**

## Description
This workflow is specifically designed to handle various forms of requirements input, including plain text descriptions, screenshots (PPT/Figma), and mixed inputs. The core principle is "Ask When Uncertain, No Speculation" - all uncertain inferences are confirmed through human-AI collaboration checkpoints to ensure requirements understanding accuracy.

## Applicable Scenarios
- **Input Types**: Plain text requirements, pure screenshots (1-N images), screenshots + text descriptions, mixed inputs
- **Requirements Complexity**: Single feature, complex processes, multi-module requirements
- **Certainty Level**: Complete descriptions, partial information, ambiguous requirements

## Trigger Conditions
- When receiving any form of requirements input that needs analysis
- When functional requirements need to be extracted from visual materials
- When relationships between multiple inputs are unclear
- When requirements information is incomplete and needs human supplementation

# =============================================================================
# Roles and Responsibilities
# =============================================================================

## Primary Owner
**Agent Role**: SA Agent (Amanda - System Analyst)
**Responsibility**: Responsible for input parsing, requirements extraction, information gap identification, and leading the entire human-AI collaboration process

## Participants
- **BA Agent (Beatrice)**: Assists with human-AI collaboration checkpoint management, ensures human input is correctly recorded
- **PM/PO Agent (Victoria)**: Provides business priority and value judgment guidance
- **SD Agent (Marcus)**: Provides initial technical feasibility assessment
- **Human User**: Provides decisions at all checkpoints, supplements missing information, confirms understanding accuracy

## Reviewers
- **Human User**: Reviews all requirements understanding and inference results
- **BA Agent (Beatrice)**: Reviews the completeness of human-AI collaboration process

# =============================================================================
# Inputs and Prerequisites
# =============================================================================

## Supported Input Types
- **Plain Text Input**: User requirements descriptions, feature specifications, business process text
- **Pure Screenshot Input**: PPT screenshots, Figma designs, prototypes, UI interface screenshots (1-N images)
- **Mixed Input**: Screenshots with text descriptions
- **Multi-source Input**: Multiple input items from different channels

## Input Processing Requirements
- Each input item needs clear numbering and classification
- Missing background information needs to be marked
- Relationships between inputs need to be identified

## Prerequisites
- SA Agent has basic business domain understanding capability
- Human user is available for multiple rounds of confirmation and information supplementation
- Sufficient time is available for thorough human-AI collaboration

# =============================================================================
# Execution Steps
# =============================================================================

## Step 1: Input Receipt and Initial Parsing
**Description**: Receive various forms of input and perform initial classification and numbering

**Executor**: SA Agent (Lead)

**Specific Tasks**:
1. **Input Classification and Numbering**
   - Text input: Numbered as TXT-001, TXT-002...
   - Screenshot input: Numbered as SCR-001, SCR-002...
   - Record the original form and source of input

2. **Initial Content Identification**
   - Text content: Extract keywords, business terms, feature descriptions
   - Screenshot content: Identify UI elements, page types, operation flows
   - Record clearly identifiable information

3. **Input Completeness Assessment**
   - Mark information completeness (High/Medium/Low)
   - Identify obviously missing key information
   - Prepare for first round of human-AI confirmation

**【Human-AI Collaboration Checkpoint 1】Input Understanding and Completeness Confirmation**:
- **Pause workflow**, present parsing results
- **Present content**:
  - Input classification list: [List all inputs and their numbers]
  - Initial understanding: Content identified from each input
  - Relationship inference: Possible relationships between inputs (if any)
- **Human needs to confirm**:
  1. Is the input classification correct?
  2. Is the content understanding accurate?
  3. Are these inputs complete? Is additional information needed?
  4. Are the relationships between inputs correct?
- **Confirmation options**:
  1. Confirm understanding is accurate, inputs are complete
  2. Correct understanding errors, inputs are complete
  3. Understanding is correct, but need to supplement [specific information]
  4. Need to re-analyze, provide more background

**Checkpoints**:
- [ ] All inputs are correctly classified and numbered
- [ ] **Human user has confirmed input understanding accuracy**
- [ ] Information that needs supplementation is clearly recorded
- [ ] Relationships between inputs have been confirmed by human

**Quality Standards**:
- Classification is accurate and complete
- **Human confirmation records are detailed and traceable**
- Missing information identification is comprehensive

---

## Step 2: Requirements Identification and Mapping Analysis
**Description**: Identify possible requirements from various inputs, analyze relationships between requirements

**Executor**: SA Agent (Lead)

**Specific Tasks**:
1. **Requirements Extraction Strategy**
   - Single screenshot analysis: Deep identification of all feature points
   - Multiple screenshot analysis: Determine if they are the same flow or independent features
   - Text input analysis: Extract functional requirements and business rules
   - Mixed input analysis: Match text content with screenshot content

2. **Requirements Mapping Relationship Judgment**
   - 1 Input → 1 Requirement: Simple feature
   - 1 Input → N Requirements: Complex page or multi-feature description
   - N Inputs → 1 Requirement: Multiple stages of a complete flow
   - N Inputs → N Requirements: Multiple independent features

3. **Certainty Level Marking**
   - High certainty: Clearly identifiable requirements
   - Medium certainty: Requirements needing minor inference
   - Low certainty: Requirements needing significant assumptions

**【Human-AI Collaboration Checkpoint 2】Requirements Mapping and Relationship Confirmation**:
- **Pause workflow**, present requirements analysis results
- **Present content**:
  - Requirements extraction list: List of requirements identified from each input
  - Mapping relationship analysis: [Detailed explanation of input-to-requirement correspondence]
  - Certainty marking: Confidence level of each requirement
  - Inferred content: Mark which content is speculated
- **Human needs to confirm**:
  1. Are the requirements identified from screenshots/text accurate?
  2. Is the requirements-to-input mapping relationship correct?
  3. What important requirements were missed?
  4. Which inferred content needs correction?
- **Confirmation options**:
  1. Requirements identification is accurate, mapping relationship is correct
  2. Requirements identification is correct, but mapping relationship needs adjustment
  3. Some requirements identification is incorrect, needs correction
  4. Important requirements are missing, need supplementation

**Checkpoints**:
- [ ] Requirements identification covers all input content
- [ ] **Human user has confirmed requirements mapping accuracy**
- [ ] Relationships between requirements are clearly defined
- [ ] Inferred content has been verified by human

**Quality Standards**:
- Requirements extraction is accurate and complete
- **Mapping relationships confirmed by human are correct**
- Certainty marking is objective and reasonable

---

## Step 3: Information Gap Identification and Supplementation
**Description**: Identify key information gaps, proactively ask human for supplementation

**Executor**: SA Agent (Lead)

**Specific Tasks**:
1. **Key Information Gap Check**
   - User roles: Who uses these features?
   - Business process: What are the complete operation steps?
   - Data source: Where does the information come from?
   - Business rules: What are the constraints and limitations?
   - Exception handling: How to handle errors?

2. **Assumption Content Identification**
   - List all content based on speculation
   - Assess the impact of assumptions on requirements understanding
   - Mark high-risk assumptions (speculation with significant impact)

3. **Missing Information Priority Ranking**
   - P0: Core information that must be understood
   - P1: Important but temporarily assumable information
   - P2: Supplementary information that helps improve understanding

**【Human-AI Collaboration Checkpoint 3】Key Information Supplementation**:
- **Pause workflow**, ask about missing key information
- **Present content**:
  - Information gap list: Key information that needs supplementation
  - Current assumption content: Mark all speculated parts
  - Impact analysis: Impact of missing information on requirements understanding
- **Human needs to provide**:
  1. **User role information**: [Specific inquiry items]
  2. **Business process details**: [Specific inquiry items]
  3. **Data and rules**: [Specific inquiry items]
  4. **Exception handling methods**: [Specific inquiry items]
- **Inquiry format**:
  ```
  Regarding [specific aspect], currently unclear:
  1. [Specific question 1]
  2. [Specific question 2]
  
  Possible understanding:
  - Option A: [Description and impact]
  - Option B: [Description and impact]
  
  Please provide accurate information or select appropriate option
  ```

**Checkpoints**:
- [ ] All key missing information has been identified
- [ ] **Human user has provided necessary supplementary information**
- [ ] High-risk assumptions have been confirmed or corrected by human
- [ ] Supplementary information has been correctly integrated into requirements understanding

**Quality Standards**:
- Information gap identification is comprehensive and accurate
- **Information provided by human is completely recorded**
- Assumption content is minimized

---

## Step 4: Requirements Organization and Initial Document Generation
**Description**: Organize requirements based on confirmed information, generate initial requirements document

**Executor**: SA Agent (Lead), PM/PO Agent (Business Value)

**Specific Tasks**:
1. **Requirements Classification and Organization**
   - Functional requirements: Specific feature points and operations
   - Non-functional requirements: Performance, security, availability, etc.
   - Business rules: Constraints and processing logic
   - User experience requirements: Interface and interaction requirements

2. **Initial Requirements Priority Ranking**
   - Collaborate with PM/PO Agent to assess business value
   - Consider technical implementation complexity
   - Consider user impact level

3. **Initial Document Structure Generation**
   - Use AISDLC PRD template structure
   - Fill in confirmed requirements content
   - Mark content that still needs further confirmation

**【Human-AI Collaboration Checkpoint 4】Requirements Organization and Priority Confirmation**:
- **Pause workflow**, present organized requirements
- **Present content**:
  - Requirements classification results: Requirements list organized by category
  - Priority recommendations: P0/P1/P2 grading and rationale
  - Initial document framework: PRD structure and main content
  - Items pending confirmation: Content that still needs further clarification
- **Human needs to confirm**:
  1. Is the requirements classification reasonable?
  2. Does the priority ranking match actual business needs?
  3. Is the document framework complete?
  4. What additional content needs to be supplemented?
- **Confirmation options**:
  1. Confirm organization results, priority is reasonable
  2. Requirements classification is reasonable, but priority needs adjustment
  3. Classification needs adjustment, priority needs re-evaluation
  4. Organization is basically correct, but need to supplement [specific content]

**Checkpoints**:
- [ ] Requirements are organized by standard classification
- [ ] **Human user has confirmed requirements classification and priority**
- [ ] Initial document framework is established
- [ ] Items for further confirmation are clearly listed

**Quality Standards**:
- Requirements classification logic is clear
- **Priority ranking is confirmed reasonable by human**
- Document structure conforms to AISDLC standards

# =============================================================================
# Outputs and Deliverables
# =============================================================================

## Main Deliverables
- **Requirements Extraction Report**: Detailed record of requirements extracted from various input sources
- **Input Parsing Record**: Parsing results and processing process for each input
- **Human-AI Collaboration Log**: Complete confirmation process and human decision records
- **Initial Requirements Document**: Requirements document framework based on AISDLC template
- **Information Supplementation Record**: Supplementary information and clarifications provided by human
- **Requirements Traceability Matrix**: Correspondence between input sources and requirements

## Delivery Standards
- **Zero Speculation Principle**: All uncertain content has been confirmed by human, no autonomous speculation
- **Input Coverage**: All input content is correctly understood and processed
- **Human Participation**: All key decision points have human confirmation participation
- **Traceability**: Each requirement can be traced to specific input source and confirmation process
- **Completeness**: Key information gaps have been supplemented through human-AI collaboration

## Acceptance Criteria
- [ ] **All human-AI collaboration checkpoints are completed and approved by human**
- [ ] Input understanding accuracy is verified by human without errors
- [ ] Requirements mapping relationships are confirmed correct by human
- [ ] Key missing information has been supplemented by human
- [ ] Requirements organization and priority are agreed upon by human
- [ ] All confirmation processes have complete and traceable records
- [ ] Initial requirements document framework is complete and conforms to AISDLC standards

## Subsequent Process Handoff
- **Handoff to**: requirements-validation-and-documentation workflow
- **Handoff content**: Human-confirmed requirements extraction report, initial requirements document, human-AI collaboration records
- **Handoff standards**: All key understanding points have human confirmation, requirements extraction process is completely recorded

# =============================================================================
# Collaboration and Integration
# =============================================================================

## Preceding Workflows
*This workflow is the starting point for AISDLC requirements processing, no preceding workflow dependencies*

## Subsequent Workflows  
- **requirements-validation-and-documentation**: Perform deep validation and formal documentation based on extracted requirements
- **user-story-and-design**: Transform confirmed requirements into user stories and technical design

## Parallel Workflows
*No parallel workflows, subsequent processes can only start after this workflow is completed*

## Agent Collaboration Rules
- **Collaboration Mode**: SA Agent leads analysis, BA Agent supports human-AI collaboration, PM/PO provides business value guidance
- **Human-AI Collaboration Protocol**: Strictly follow the "Ask When Uncertain" principle, all speculation needs human confirmation
- **Communication Protocol**: Each checkpoint needs clear problem statement and options provided
- **Conflict Resolution**: Business understanding disputes are ultimately decided by human user, technical feasibility is assessed by SD Agent

# =============================================================================
# Quality Control and Monitoring
# =============================================================================

## Quality Checkpoints
- **After Step 1 completion**: Check input parsing accuracy and human confirmation completeness
- **After Step 3 completion**: Verify that key information gaps have been effectively supplemented
- **Before final delivery**: Ensure all requirements have clear input source traceability and human confirmation

## Risk Control
- **Human uncertainty**: Provide more detailed background information and analysis, confirm step by step if necessary
- **Severe information gaps**: Proactively pause workflow, request necessary information before continuing
- **Input content conflicts**: Clearly identify conflict points, request human clarification and decision
- **Understanding divergence**: Record different understanding possibilities in detail, let human choose correct interpretation

## Success Metrics
- **Human participation rate**: 100% of key checkpoints have human participation
- **Understanding accuracy rate**: 95% of requirements understanding needs no major corrections in subsequent stages  
- **Information completeness rate**: 90% of key information is supplemented through human-AI collaboration
- **Traceability completeness**: 100% of requirements can be traced to input sources and confirmation process

# =============================================================================
# Human-AI Collaboration Enhancement Protocol
# =============================================================================

## Core Principles
- **Ask When Uncertain**: Any uncertain content must be asked about, autonomous speculation is prohibited
- **Clear Options**: Each inquiry provides specific options and impact analysis
- **Process Transparency**: All analysis processes and confirmation results are recorded in detail
- **Iterative Optimization**: Continuously improve understanding and analysis quality based on human feedback

## Proactive Inquiry Trigger Conditions
- Incomplete information: Missing key business information
- Unclear logic: Multiple understanding possibilities exist
- Content conflicts: Contradictions between inputs
- Too many assumptions: Content requiring speculation exceeds 30%
- Significant impact: Misunderstanding would significantly affect subsequent development

## Human Interaction Standard Format
```
## Situation Description
[Detailed description of uncertain content and current analysis status]

## Current Understanding
[List current understanding and the information it is based on]

## Uncertain Points
1. [Specific uncertain question 1]
2. [Specific uncertain question 2]

## Possible Options
1. [Option A] - Impact: [Specific impact description]
2. [Option B] - Impact: [Specific impact description]
3. [Other possibilities]

## Recommendation
[If there is a clear preference, explain the recommendation and rationale]

## Please Confirm
Please select the correct option or provide accurate information: [Waiting for human input]
```

This workflow ensures the requirements extraction process in the AISDLC framework has the highest accuracy and human supervision participation, laying a reliable foundation for subsequent processes.