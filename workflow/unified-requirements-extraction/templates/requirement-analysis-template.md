# Requirement Analysis Template

A standardized template for the requirement analysis process in the AISDLC framework, used for documenting and organizing requirement analysis results.

# =============================================================================
# Template Purpose
# =============================================================================

## Usage Scenarios
- Recording requirement analysis results in the Unified Requirements Extraction workflow
- Validation records in the Requirements Validation and Documentation workflow
- Recording confirmation content during Human-AI Collaboration processes
- Foundation documents for requirement tracking and change management

## Template Structure
- **Input Analysis**: Records analysis results from various input sources
- **Requirement Extraction**: Records identified requirements and mapping relationships
- **Human-AI Collaboration**: Records all confirmation processes and decisions
- **Tracking Information**: Establishes complete traceability chains

# =============================================================================
# Requirement Analysis Record Template
# =============================================================================

```markdown
# Requirement Analysis Record

## Basic Information
- **Project Name**: [Project Name]
- **Analysis Date**: [YYYY-MM-DD]
- **Lead Agent**: [Agent Name]
- **Participating Agents**: [Agent List]
- **Human Reviewer**: [Human User Identifier]
- **Analysis Version**: [Version Number]

## Input Source Analysis

### Input Material List
| ID | Type | Description | Source | Completeness |
|------|------|------|------|--------|
| SCR-001 | Screenshot | [Screenshot Description] | [Source] | High/Medium/Low |
| TXT-001 | Text | [Text Content Summary] | [Source] | High/Medium/Low |

### Input Parsing Results
#### SCR-001: [Screenshot ID]
- **Content Recognition**: [UI elements and features identified from the screenshot]
- **Feature Inference**: [Feature requirements inferred from the screenshot]
- **Business Logic**: [Inferred business rules and processes]
- **Certainty Level**: High/Medium/Low
- **Pending Confirmation Issues**: [Issues requiring human clarification]

#### TXT-001: [Text ID]
- **Key Information**: [Extracted key business information]
- **Feature Requirements**: [Explicit feature requirements]
- **Constraints**: [Business rules and limitations]
- **Ambiguities**: [Content requiring further clarification]

## Requirement Identification and Mapping

### Functional Requirement Extraction
| Requirement ID | Requirement Description | Input Source | Priority | Certainty |
|--------|----------|----------|--------|--------|
| REQ-001 | [Detailed functional requirement description] | SCR-001, TXT-002 | P0/P1/P2 | High/Medium/Low |

### Non-Functional Requirements
| Requirement Type | Specific Requirements | Source Basis | Importance |
|----------|----------|----------|--------|
| Performance Requirements | [Specific performance requirements] | [Basis description] | High/Medium/Low |
| Security Requirements | [Specific security requirements] | [Basis description] | High/Medium/Low |

### User Roles and Permissions
| User Role | Permission Description | Related Requirements | Confirmation Status |
|----------|----------|----------|----------|
| [Role Name] | [Detailed permission description] | REQ-001, REQ-003 | Confirmed/Pending |

### Business Process Analysis
#### Main Business Processes
1. **[Process Name]**
   - Step Description: [Detailed steps]
   - Related Requirements: [Associated requirement IDs]
   - Exception Handling: [Exception handling methods]
   - Confirmation Status: Confirmed/Pending

#### Process Relationship Diagram
```
[Describe the relationships between main processes using text or diagrams]
```

## Human-AI Collaboration Record

### Checkpoint 1: [Checkpoint Name]
- **Confirmation Time**: [YYYY-MM-DD HH:MM]
- **Agent Analysis Result**: [Agent's analysis and understanding]
- **Provided Options**: 
  1. [Option 1] - Impact: [Impact description]
  2. [Option 2] - Impact: [Impact description]
- **Human Confirmation Result**: [Human's selected option and supplementary information]
- **Final Conclusion**: [Final understanding based on confirmation]
- **Impact on Requirements**: [Impact of confirmation result on requirement understanding]

### Checkpoint 2: [Checkpoint Name]
[Record other checkpoints in the same format]

## Information Supplement Record

### Missing Original Information
| Missing Type | Specific Content | Importance | Supplement Method | Supplement Result |
|----------|----------|--------|----------|----------|
| User Roles | [Specific missing information] | High/Medium/Low | Human-AI Collaboration | [Supplemented information] |

### Assumption Records
| Assumption Content | Assumption Basis | Risk Assessment | Confirmation Status |
|----------|----------|----------|----------|
| [Specific assumption] | [Reason for assumption] | High/Medium/Low | Confirmed/Pending/Revised |

## Requirement Priority and Classification

### Priority Analysis
#### P0 (Must Have)
- REQ-001: [Requirement description] - Reason: [Priority justification]
- REQ-002: [Requirement description] - Reason: [Priority justification]

#### P1 (Should Have)  
- REQ-003: [Requirement description] - Reason: [Priority justification]

#### P2 (Could Have)
- REQ-004: [Requirement description] - Reason: [Priority justification]

### Classification Statistics
- **Total Functional Requirements**: [Count]
- **Total Non-Functional Requirements**: [Count]  
- **High Priority Requirements**: [Count]
- **Pending Confirmation Requirements**: [Count]

## Tracking Information

### Requirement Traceability Matrix
| Requirement ID | Input Source | Confirmation Record | Subsequent Documents | Implementation Status |
|--------|--------|----------|----------|----------|
| REQ-001 | SCR-001 | Checkpoint 1 | PRD-001 | In Planning |

### Change Log
| Change Time | Change Type | Change Content | Change Reason | Impact Assessment |
|----------|----------|----------|----------|----------|
| [Date] | Add/Modify/Delete | [Specific changes] | [Reason for change] | [Impact analysis] |

## Quality Check

### Completeness Check
- [ ] All input sources have been analyzed
- [ ] Missing key information has been supplemented through Human-AI Collaboration
- [ ] All requirements have clear input sources
- [ ] Priority ranking has been completed and confirmed

### Accuracy Check  
- [ ] Requirement understanding has been confirmed through Human-AI Collaboration
- [ ] Business process analysis has been verified
- [ ] Assumption content has been minimized
- [ ] Key decisions have human confirmation

### Traceability Check
- [ ] Requirement traceability matrix is complete
- [ ] All confirmation processes have detailed records
- [ ] Change log is complete and timely
- [ ] Subsequent work has clear guidance

## Follow-up Actions

### Pending Items
1. [Specific pending item 1]
2. [Specific pending item 2]

### Next Steps
- **Handover To**: [Next workflow or team]
- **Handover Content**: [Specific documents and information to be handed over]
- **Handover Time**: [Expected handover time]
- **Handover Criteria**: [Conditions to be met for handover]

### Risk Reminders
1. **[Risk Type]**: [Specific risk description] - Mitigation: [Specific mitigation plan]
2. **[Risk Type]**: [Specific risk description] - Mitigation: [Specific mitigation plan]

---

## Record Confirmation
- **Analysis Owner**: [SA Agent] - Signature: [Agent Confirmation]
- **Human Reviewer**: [Human User] - Signature: [Human Confirmation] - Time: [Confirmation Time]
- **Record Completeness**: Verified
- **Downstream Acceptance Confirmation**: [Receiving team confirmation]

---
*This record uses the AISDLC standard Requirement Analysis Template to ensure standardization and traceability of the analysis process.*
```

# =============================================================================
# Special Scenario Templates
# =============================================================================

## Screenshot-Only Input Analysis Template

```markdown
# Screenshot-Only Requirement Analysis Record

## Screenshot Analysis Section

### Screenshot Correlation Analysis
| Screenshot Combination | Correlation Type | Business Logic | Confidence |
|----------|----------|----------|---------|
| SCR-001 + SCR-002 | Process Related | Login → Homepage Flow | High |
| SCR-003 | Standalone Feature | Standalone Report Feature | Medium |

### Visual Element Recognition
#### SCR-001 Analysis
- **Page Type**: [Page type identification]
- **UI Components**: 
  - Input Fields: [Count and purpose]
  - Buttons: [Count and inferred functions]
  - Navigation: [Navigation structure analysis]
- **Interaction Inference**: [Interaction logic inferred from UI]
- **Data Requirements**: [Inferred required data fields]
- **Business Rule Inference**: [Business rules inferred from UI]

### Missing Information Inference
| Inferred Content | Inference Basis | Confidence | Verification Method |
|----------|----------|--------|----------|
| [Inferred feature] | [UI element basis] | High/Medium/Low | Human-AI Collaboration Confirmation |

### Supplementary Requirement Inference
Based on screenshot analysis, the following features may also be needed:
1. **[Inferred Feature 1]** - Basis: [Inference basis] - Priority: [P0/P1/P2]
2. **[Inferred Feature 2]** - Basis: [Inference basis] - Priority: [P0/P1/P2]

*Note: All inferred content requires confirmation through Human-AI Collaboration*
```

## Mixed Input Analysis Template

```markdown
# Mixed Input Requirement Analysis Record

## Input Correlation Analysis

### Text and Screenshot Matching
| Text Description | Related Screenshot | Match Level | Complementary Relationship |
|----------|----------|----------|----------|
| TXT-001: "User Management Feature" | SCR-002: User List Page | High Match | Text provides feature background, screenshot shows specific implementation |

### Information Complementary Analysis
- **Screenshot Provides**: [Specific information supplemented by screenshot]
- **Text Provides**: [Specific information supplemented by text]  
- **Integrated Understanding**: [Complete understanding combining both inputs]
- **Still Needs Clarification**: [Content that remains unclear]
```

# =============================================================================
# Template Usage Guide
# =============================================================================

## Filling Instructions

### Required Items
- Basic Information: Project, time, participant information
- Input Source Analysis: Analysis results of all input materials
- Requirement Identification: Extracted functional and non-functional requirements
- Human-AI Collaboration Record: Detailed records of all confirmation processes
- Tracking Information: Establish complete traceability chains

### Optional Items
- Analysis content to be selectively filled based on specific circumstances
- Supplementary analysis templates for special scenarios
- Detailed technical analysis (e.g., technical implementation complexity)

## Quality Standards

### Content Completeness
- All key information is documented
- Analysis process logic is clear
- Confirmation process is detailed and complete
- Tracking information is accurate

### Format Standardization
- Use standard numbering and naming conventions
- Table formats are unified and clear
- Confirmation record formats are standardized
- Document structure conforms to template requirements

### Operability
- Provide clear guidance for subsequent work
- Risks and considerations are explicit
- Handover information is detailed and specific
- Verifiable quality checkpoints

## Common Issue Handling

### When Information is Insufficient
- Clearly mark the type and importance of missing information
- Document inferred content and basis
- Supplement key information through Human-AI Collaboration
- Mark content that still needs further clarification

### When Requirements Conflict
- Document the specific content of the conflict in detail
- Analyze the cause of the conflict
- Record the conflict resolution process
- Ensure the final conclusion is confirmed by humans

### Complex Scenario Handling
- Use appropriate special scenario templates
- Add necessary supplementary analysis sections
- Ensure key decisions have sufficient analytical basis
- Establish clear guidance for subsequent work

---

*This template is the AISDLC framework standard template, ensuring standardization and quality standardization of the requirement analysis process.*