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

> ⚠️ **LLM Note**: When executing this workflow, you must load sa-analyst.yaml and ba-business-analyst.yaml configurations and enforce all rules and confirmation points.

---

Intelligent requirements extraction workflow designed based on the AISDLC framework, supporting multiple input formats (screenshots, text, mixed), ensuring requirements understanding accuracy through enhanced human-AI collaboration mechanisms.

# =============================================================================
# Workflow Basic Information
# =============================================================================

## Workflow Name
**Unified Requirements Extraction Workflow**

## Description
This workflow is specifically designed to handle various forms of requirements input, including pure text descriptions, screenshots (PPT/Figma), and mixed input. The core feature is the "ask when uncertain, no speculation" principle - all uncertain inferences are confirmed by humans through human-AI collaboration checkpoints, ensuring requirements understanding accuracy.

## Applicable Scenarios
- **Input Types**: Pure text requirements, pure screenshots (1-N images), screenshots + text descriptions, mixed input
- **Requirements Complexity**: Single function, complex processes, multi-module requirements
- **Certainty Level**: Complete descriptions, partial information, vague requirements

## Trigger Conditions
- When any form of requirements input needs to be analyzed
- When functional requirements need to be extracted from visual materials
- When relationships between multiple inputs are unclear
- When requirements information is incomplete and needs human supplementation

# =============================================================================
# Roles and Responsibilities
# =============================================================================

## Primary Owner
**Agent Role**: SA Agent (Amanda - System Analyst)
**Responsibility**: Responsible for input parsing, requirements extraction, information gap identification, leading the entire human-AI collaboration process

## Participants
- **BA Agent (Beatrice)**: Assist with human-AI collaboration checkpoint management, ensure human inputs are correctly recorded
- **PM/PO Agent (Victoria)**: Provide business priority and value judgment guidance
- **SD Agent (Marcus)**: Provide preliminary technical feasibility assessment
- **Human User**: Provide decisions at all confirmation points, supplement missing information, confirm understanding accuracy

## Reviewers
- **Human User**: Review all requirement understanding and inference results
- **BA Agent (Beatrice)**: Review completeness of human-AI collaboration process

# =============================================================================
# Input and Prerequisites
# =============================================================================

## Supported Input Types
- **Pure Text Input**: User requirement descriptions, feature explanations, business process text
- **Pure Screenshot Input**: PPT screenshots, Figma design drafts, prototypes, UI interface screenshots (1-N images)
- **Mixed Input**: Screenshots with text explanations
- **Multi-source Input**: Multiple input items from different channels

## Input Processing Requirements
- Each input item needs clear numbering and classification
- Missing background information needs to be marked
- Relationships between inputs need to be identified

## Prerequisites
- SA Agent has basic business domain understanding capability
- Human user can cooperate for multiple rounds of confirmation and information supplementation
- Sufficient time available for thorough human-AI collaboration

# =============================================================================
# Execution Steps
# =============================================================================

## Step 1: Input Reception and Initial Parsing
**Description**: Receive various forms of inputs and perform initial classification and numbering

**Executor**: SA Agent (Lead)

**Specific Tasks**:
1. **Input Classification and Numbering**
   - Text input: Number as TXT-001, TXT-002...
   - Screenshot input: Number as SCR-001, SCR-002...
   - Record the original form and source of input

2. **Initial Content Identification**
   - Text content: Extract keywords, business terms, feature descriptions
   - Screenshot content: Identify UI elements, page types, operation flows
   - Record clearly identifiable information

3. **Input Completeness Assessment**
   - Mark information completeness level (high/medium/low)
   - Identify obviously missing key information
   - Prepare first round of human-AI confirmation

**【Human-AI Collaboration Checkpoint 1】Input Understanding and Completeness Confirmation**:
- **Pause workflow**, present parsing results
- **Present Content**:
  - Input classification list: [List all inputs with numbers]
  - Initial understanding: Content identified from each input
  - Relationship inference: Possible relationships between inputs (if any)
- **Human needs to confirm**:
  1. Is input classification correct?
  2. Is content understanding accurate?
  3. Are these inputs complete? Need to supplement other information?
  4. Are relationships between inputs correct?
- **Confirmation Options**:
  1. Confirm understanding is accurate, inputs are complete
  2. Correct understanding errors, inputs are complete
  3. Understanding is correct, but need to supplement [specific information]
  4. Need to reanalyze, provide more background

**Checkpoints**:
- [ ] All inputs have been correctly classified and numbered
- [ ] **Human user has confirmed input understanding accuracy**
- [ ] Information to be supplemented has been clearly recorded
- [ ] Relationships between inputs have been confirmed by human

**Quality Standards**:
- Classification accurate and without omissions
- **Human confirmation records detailed and traceable**
- Missing information identification complete

---

## Step 2: Requirements Identification and Mapping Analysis
**Description**: Identify possible requirements from various inputs, analyze relationships between requirements

**Executor**: SA Agent (Lead)

**Specific Tasks**:
1. **Requirements Extraction Strategy**
   - Single screenshot analysis: Deep identification of all function points
   - Multiple screenshots analysis: Determine if same process or independent functions
   - Text input analysis: Extract functional requirements and business rules
   - Mixed input analysis: Match text content with screenshot content

2. **Requirements Mapping Relationship Judgment**
   - 1 Input → 1 Requirement: Simple function
   - 1 Input → N Requirements: Complex page or multi-function description
   - N Inputs → 1 Requirement: Multiple stages of complete process
   - N Inputs → N Requirements: Multiple independent functions

3. **Certainty Level Marking**
   - High Certainty: Clearly identifiable requirements
   - Medium Certainty: Requirements needing slight inference
   - Low Certainty: Requirements needing many assumptions

**【Human-AI Collaboration Checkpoint 2】Requirements Mapping and Relationship Confirmation**:
- **Pause workflow**, present requirements analysis results
- **Present Content**:
  - Requirements extraction list: List of requirements identified from each input
  - Mapping relationship analysis: [Detailed explanation of input-requirement correspondence]
  - Certainty marking: Confidence level of each requirement
  - Inferred content: Mark which content is speculated
- **Human needs to confirm**:
  1. Are requirements identified from screenshots/text accurate?
  2. Are requirement-to-input mapping relationships correct?
  3. What important requirements were missed?
  4. Which inferred content needs correction?
- **Confirmation Options**:
  1. Requirements identification accurate, mapping relationships correct
  2. Requirements identification correct, but mapping relationships need adjustment
  3. Some requirements identified incorrectly, need correction
  4. Important requirements missed, need supplementation

**Checkpoints**:
- [ ] Requirements identification covers all input content
- [ ] **Human user has confirmed requirements mapping accuracy**
- [ ] Relationships between requirements clearly defined
- [ ] Inferred content has been verified by human

**Quality Standards**:
- Requirements extraction accurate and complete
- **Mapping relationships confirmed correct by human**
- Certainty marking objective and reasonable

---

## Step 3: Information Gap Identification and Supplementation
**Description**: Identify key information gaps, proactively ask humans to supplement

**Executor**: SA Agent (Lead)

**Specific Tasks**:
1. **Key Information Gap Check**
   - User roles: Who uses these functions?
   - Business process: What are the complete operation steps?
   - Data source: Where does the information come from?
   - Business rules: What restrictions and constraints exist?
   - Exception handling: How to handle errors?

2. **Assumption Content Identification**
   - List all content based on speculation
   - Assess impact level of assumptions on requirements understanding
   - Mark high-risk assumptions (speculation with major impact)

3. **Missing Information Priority Ranking**
   - P0: Core information that must be understood
   - P1: Important but can be temporarily assumed
   - P2: Supplementary information helpful for complete understanding

**【Human-AI Collaboration Checkpoint 3】Key Information Supplementation**:
- **Pause workflow**, ask for missing key information
- **Present Content**:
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
- Information gap identification comprehensive and accurate
- **Information provided by human completely recorded**
- Assumption content minimized

---

## Step 4: Requirements Organization and Initial Document Generation
**Description**: Organize requirements based on confirmed information, generate initial requirements document

**Executor**: SA Agent (Lead), PM/PO Agent (Business value)

**Specific Tasks**:
1. **Requirements Classification and Organization**
   - Functional requirements: Specific function points and operations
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
   - Mark content still needing further confirmation

**【Human-AI Collaboration Checkpoint 4】Requirements Organization and Priority Confirmation**:
- **Pause workflow**, present organized requirements
- **Present Content**:
  - Requirements classification results: Requirements list organized by category
  - Priority recommendations: P0/P1/P2 classification and reasoning
  - Initial document framework: PRD structure and main content
  - Items pending confirmation: Content still needing further clarification
- **Human needs to confirm**:
  1. Is requirements classification reasonable?
  2. Does priority ranking match business reality?
  3. Is document framework complete?
  4. What content still needs supplementation?
- **Confirmation Options**:
  1. Confirm organization results, priority is reasonable
  2. Requirements classification reasonable, but priority needs adjustment
  3. Classification needs adjustment, priority needs re-evaluation
  4. Organization basically correct, but need to supplement [specific content]

**Checkpoints**:
- [ ] Requirements have been classified and organized according to standards
- [ ] **Human user has confirmed requirements classification and priority**
- [ ] Initial document framework has been established
- [ ] Items pending further confirmation clearly listed

**Quality Standards**:
- Requirements classification logic clear
- **Priority ranking confirmed reasonable by human**
- Document structure conforms to AISDLC standards

# =============================================================================
# Output and Delivery
# =============================================================================

## Main Deliverables
- **Requirements Extraction Report**: Detailed record of requirements extracted from all input sources
- **Input Parsing Records**: Parsing results and processing for each input
- **Human-AI Collaboration Log**: Complete confirmation process and human decision records
- **Initial Requirements Document**: Requirements document framework based on AISDLC template
- **Information Supplementation Records**: Supplementary information and clarifications provided by human
- **Requirements Traceability Matrix**: Correspondence between input sources and requirements

## Delivery Standards
- **Zero Speculation Principle**: All uncertain content confirmed by human, no autonomous speculation
- **Input Coverage**: All input content correctly understood and processed
- **Human Participation**: All key decision points have human confirmation participation
- **Traceability**: Each requirement can be traced to specific input source and confirmation process
- **Completeness**: Critical information gaps have been supplemented through human-AI collaboration

## Acceptance Conditions
- [ ] **All human-AI collaboration checkpoints completed and approved by humans**
- [ ] Input understanding accuracy verified by humans without errors
- [ ] Requirements mapping relationships confirmed correct by humans
- [ ] Critical missing information supplemented by humans
- [ ] Requirements organization and priority agreed upon by humans
- [ ] All confirmation processes have complete and traceable records
- [ ] Initial requirements document framework is complete and compliant with AISDLC standards

## Subsequent Workflow Handoff
- **Handoff To**: requirements-validation-and-documentation workflow
- **Handoff Content**: Human-confirmed requirements extraction report, initial requirements document, human-AI collaboration records
- **Handoff Standards**: All key understanding points have human confirmation, requirements extraction process completely recorded

# =============================================================================
# Collaboration and Integration
# =============================================================================
# Collaboration and Integration
# =============================================================================

## Prerequisite Workflows
*This workflow is the starting point of AISDLC requirements processing, no prerequisite workflow dependencies*

## Subsequent Workflows  
- **requirements-validation-and-documentation**: Based on extracted requirements for deep validation and formal documentation
- **user-story-and-design**: Transform confirmed requirements into user stories and technical design

## Parallel Workflows
*No parallel workflows, this workflow must complete before subsequent processes can start*

## Agent Collaboration Rules
- **Collaboration Model**: SA Agent leads analysis, BA Agent supports Human-AI collaboration, PM/PO provides business value guidance
- **Human-AI Collaboration Protocol**: Strictly follow "ask when uncertain" principle, all speculation requires human confirmation
- **Communication Protocol**: Each checkpoint requires clear problem statement and options provided
- **Conflict Resolution**: Business understanding disputes are ultimately decided by human users, technical feasibility assessed by SD Agent

# =============================================================================
# Quality Control and Monitoring
# =============================================================================

## Quality Checkpoints
- **After Step 1 Completion**: Check accuracy of input parsing and completeness of human confirmation
- **After Step 3 Completion**: Verify that critical information gaps have been effectively supplemented
- **Before Final Delivery**: Ensure all requirements have clear input source tracing and human confirmation

## Risk Control
- **Human Uncertainty**: Provide more detailed background information and analysis, step-by-step confirmation if necessary
- **Severe Information Gap**: Proactively pause process, require necessary information before continuing
- **Input Content Conflict**: Clearly identify conflict points, require human clarification and decision
- **Understanding Divergence**: Detail different understanding possibilities, let human choose correct interpretation

## Success Metrics
- **Human Participation Rate**: 100% of critical checkpoints have human participation
- **Understanding Accuracy**: 95% of requirements understanding requires no major revision in subsequent phases  
- **Information Completeness**: 90% of critical information supplemented through Human-AI collaboration
- **Traceability Completeness**: 100% of requirements can be traced to input sources and confirmation process

# =============================================================================
# Human-AI Collaboration Enhancement Protocol
# =============================================================================

## Core Principles
- **Ask When Uncertain**: Any uncertain content must be asked, autonomous speculation prohibited
- **Clear Options**: Each inquiry provides specific options and impact analysis
- **Process Transparency**: All analysis processes and confirmation results are detailed recorded
- **Iterative Optimization**: Continuously improve understanding and analysis quality based on human feedback

## Proactive Inquiry Trigger Conditions
- Incomplete Information: Missing critical business information
- Unclear Logic: Multiple understanding possibilities exist
- Content Conflict: Contradictions between inputs
- Excessive Assumptions: Content requiring speculation exceeds 30%
- Significant Impact: Understanding errors would significantly affect subsequent development

## Human Interaction Standard Format
```
## Situation Description
[Detailed description of uncertain content and current analysis status]

## Current Understanding
[List current understanding and information it's based on]

## Uncertainty Points
1. [Specific uncertain question 1]
2. [Specific uncertain question 2]

## Possible Options
1. [Option A] - Impact: [Specific impact description]
2. [Option B] - Impact: [Specific impact description]
3. [Other possibilities]

## Recommendation
[If there's a clear preference, explain recommendation and reasoning]

## Please Confirm
Please select the correct option or provide accurate information: [Awaiting human input]
```

This workflow ensures the requirements extraction process in the AISDLC framework has the highest accuracy and human supervision participation, laying a reliable foundation for subsequent processes.