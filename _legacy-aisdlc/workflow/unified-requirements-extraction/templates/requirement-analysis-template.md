# Requirements Analysis Template

Standard template for the requirements analysis process in the AISDLC framework, used to record and organize requirements analysis results.

# =============================================================================
# Template Purpose
# =============================================================================

## Usage Scenarios
- Requirements analysis result recording in the unified requirements extraction workflow
- Validation records in the requirements validation and documentation workflow
- Confirmation content recording during Human-AI collaboration process
- Foundation documents for requirements tracing and change management

## Template Structure
- **Input Analysis**: Record analysis results from various input sources
- **Requirements Extraction**: Record identified requirements and mapping relationships
- **Human-AI Collaboration**: Record all confirmation processes and decisions
- **Traceability Information**: Establish complete traceable chains

# =============================================================================
# Requirements Analysis Record Template
# =============================================================================

```markdown
# Requirements Analysis Record

## Basic Information
- **Project Name**: [Project Name]
- **Analysis Date**: [YYYY-MM-DD]
- **Lead Agent**: [Agent Name]
- **Participating Agents**: [Agent List]
- **Human Confirmer**: [Human User Identifier]
- **Analysis Version**: [Version Number]

## Input Source Analysis

### Input Material List
| ID | Type | Description | Source | Completeness |
|----|------|-------------|--------|--------------|
| SCR-001 | Screenshot | [Screenshot description] | [Source] | High/Medium/Low |
| TXT-001 | Text | [Text content summary] | [Source] | High/Medium/Low |

### Input Parsing Results
#### SCR-001: [Screenshot ID]
- **Content Recognition**: [UI elements and functions identified from screenshot]
- **Function Inference**: [Functional requirements inferred from screenshot]
- **Business Logic**: [Inferred business rules and processes]
- **Certainty Level**: High/Medium/Low
- **Questions Pending Confirmation**: [Questions requiring human clarification]

#### TXT-001: [Text ID]
- **Key Information**: [Extracted key business information]
- **Functional Requirements**: [Explicit functional requirements]
- **Constraints**: [Business rules and limitations]
- **Ambiguous Points**: [Content requiring further clarification]

## Requirements Identification and Mapping

### Functional Requirements Extraction
| Requirement ID | Requirement Description | Input Source | Priority | Certainty |
|----------------|------------------------|--------------|----------|-----------|
| REQ-001 | [Detailed functional requirement description] | SCR-001, TXT-002 | P0/P1/P2 | High/Medium/Low |

### Non-Functional Requirements
| Requirement Type | Specific Requirements | Source Basis | Importance |
|------------------|----------------------|--------------|------------|
| Performance | [Specific performance requirements] | [Basis description] | High/Medium/Low |
| Security | [Specific security requirements] | [Basis description] | High/Medium/Low |

### User Roles and Permissions
| User Role | Permission Description | Related Requirements | Confirmation Status |
|-----------|------------------------|---------------------|---------------------|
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
[Describe main process relationships using text or simple diagrams]
```

## Human-AI Collaboration Record

### Checkpoint 1: [Checkpoint Name]
- **Confirmation Time**: [YYYY-MM-DD HH:MM]
- **Agent Analysis Results**: [Agent's analysis and understanding]
- **Options Provided**: 
  1. [Option 1] - Impact: [Impact description]
  2. [Option 2] - Impact: [Impact description]
- **Human Confirmation Results**: [Human's selected option and supplementary information]
- **Final Conclusion**: [Final understanding based on confirmation]
- **Impact on Requirements**: [Impact of confirmation results on requirements understanding]

### Checkpoint 2: [Checkpoint Name]
[Record other checkpoints in the same format]

## Information Supplementation Record

### Original Information Gaps
| Gap Type | Specific Content | Importance | Supplementation Method | Supplementation Results |
|----------|------------------|------------|------------------------|------------------------|
| User Role | [Specific missing information] | High/Medium/Low | Human-AI Collaboration | [Supplemented information] |

### Assumption Content Record
| Assumption Content | Assumption Basis | Risk Assessment | Confirmation Status |
|--------------------|------------------|-----------------|---------------------|
| [Specific assumption] | [Reason for assumption] | High/Medium/Low | Confirmed/Pending/Corrected |

## Requirements Priority and Classification

### Priority Analysis
#### P0 (Must Have) - Must Have
- REQ-001: [Requirement description] - Reason: [Priority reason]
- REQ-002: [Requirement description] - Reason: [Priority reason]

#### P1 (Should Have) - Should Have  
- REQ-003: [Requirement description] - Reason: [Priority reason]

#### P2 (Could Have) - Could Have
- REQ-004: [Requirement description] - Reason: [Priority reason]

### Classification Statistics
- **Total Functional Requirements**: [Quantity]
- **Total Non-Functional Requirements**: [Quantity]  
- **High Priority Requirements**: [Quantity]
- **Requirements Pending Confirmation**: [Quantity]

## Traceability Information

### Requirements Traceability Matrix
| Requirement ID | Input Source | Confirmation Record | Subsequent Document | Implementation Status |
|----------------|--------------|---------------------|---------------------|----------------------|
| REQ-001 | SCR-001 | Checkpoint 1 | PRD-001 | Planning |

### Change Record
| Change Time | Change Type | Change Content | Change Reason | Impact Assessment |
|-------------|-------------|----------------|---------------|-------------------|
| [Date] | Add/Modify/Delete | [Specific change] | [Change reason] | [Impact analysis] |

## Quality Check

### Completeness Check
- [ ] All input sources have been analyzed
- [ ] Critical information gaps supplemented through Human-AI collaboration
- [ ] All requirements have clear input sources
- [ ] Priority ranking completed and confirmed

### Accuracy Check  
- [ ] Requirements understanding confirmed through Human-AI collaboration
- [ ] Business process analysis validated
- [ ] Assumption content minimized
- [ ] Critical decisions have human confirmation

### Traceability Check
- [ ] Requirements traceability matrix complete
- [ ] All confirmation processes have detailed records
- [ ] Change records complete and timely
- [ ] Clear guidance for subsequent work

## Subsequent Actions

### Pending Items
1. [Specific pending item 1]
2. [Specific pending item 2]

### Next Steps
- **Handoff to**: [Next workflow or team]
- **Handoff Content**: [Specific documents and information to hand off]
- **Handoff Time**: [Expected handoff time]
- **Handoff Standards**: [Conditions to meet for handoff]

### Risk Reminders
1. **[Risk Type]**: [Specific risk description] - Mitigation: [Specific mitigation plan]
2. **[Risk Type]**: [Specific risk description] - Mitigation: [Specific mitigation plan]

---

## Record Confirmation
- **Analysis Lead**: [SA Agent] - Signature: [Agent Confirmation]
- **Human Confirmer**: [Human User] - Signature: [Human Confirmation] - Time: [Confirmation Time]
- **Record Completeness**: Verified
- **Downstream Receipt Confirmation**: [Receiving Team Confirmation]

---
*This record uses AISDLC standard requirements analysis template, ensuring standardization and traceability of analysis process.*
```

# =============================================================================
# Special Scenario Templates
# =============================================================================

## Pure Screenshot Input Analysis Template

```markdown
# Pure Screenshot Requirements Analysis Record

## Screenshot Analysis Section

### Screenshot Correlation Analysis
| Screenshot Combination | Correlation Type | Business Logic | Confidence |
|----------------------|-----------------|----------------|------------|
| SCR-001 + SCR-002 | Process Related | Login→Home page flow | High |
| SCR-003 | Independent Function | Standalone report function | Medium |

### Visual Element Recognition
#### SCR-001 Analysis
- **Page Type**: [Page type identification]
- **UI Components**: 
  - Input Fields: [Quantity and purpose]
  - Buttons: [Quantity and inferred functions]
  - Navigation: [Navigation structure analysis]
- **Interaction Inference**: [Interaction logic inferred from UI]
- **Data Requirements**: [Inferred required data fields]
- **Business Rule Inference**: [Business rules inferred from UI]

### Missing Information Inference
| Inferred Content | Inference Basis | Confidence | Verification Method |
|-----------------|-----------------|------------|---------------------|
| [Inferred function] | [UI element basis] | High/Medium/Low | Human-AI Collaboration Confirmation |

### Supplementary Requirements Inference
Based on screenshot analysis, the following functions may also be needed:
1. **[Inferred function 1]** - Basis: [Inference basis] - Priority: [P0/P1/P2]
2. **[Inferred function 2]** - Basis: [Inference basis] - Priority: [P0/P1/P2]

*Note: All inferred content requires confirmation through Human-AI collaboration*
```

## Mixed Input Analysis Template

```markdown
# Mixed Input Requirements Analysis Record

## Input Correlation Analysis

### Text and Screenshot Matching
| Text Description | Related Screenshot | Match Degree | Supplementary Relationship |
|-----------------|-------------------|--------------|---------------------------|
| TXT-001: "User management function" | SCR-002: User list page | Highly matched | Text provides function context, screenshot shows specific implementation |

### Information Complementary Analysis
- **Screenshot Provides**: [Specific information supplemented by screenshots]
- **Text Provides**: [Specific information supplemented by text]  
- **Integrated Understanding**: [Complete understanding combining both inputs]
- **Still Needs Clarification**: [Content still unclear]
```

# =============================================================================
# Template Usage Guide
# =============================================================================

## Filling Instructions

### Required Items
- Basic Information: Project, time, participant information
- Input Source Analysis: Analysis results of all input materials
- Requirements Identification: Extracted functional and non-functional requirements
- Human-AI Collaboration Records: Detailed records of all confirmation processes
- Traceability Information: Establish complete traceability chains

### Optional Items
- Analysis content to be filled selectively based on specific circumstances
- Supplementary analysis templates for special scenarios
- Detailed technical analysis (e.g., technical implementation complexity)

## Quality Standards

### Content Completeness
- All critical information recorded
- Analysis process logic clear
- Confirmation process detailed and complete
- Traceability information accurate

### Format Standardization
- Use standard numbering and naming conventions
- Table formats unified and clear
- Confirmation record formats standardized
- Document structure conforms to template requirements

### Actionability
- Provide clear guidance for subsequent work
- Risks and precautions clearly stated
- Handoff information detailed and specific
- Verifiable quality checkpoints

## Common Issue Handling

### When Information is Insufficient
- Clearly mark the type and importance of missing information
- Record inferred content and basis
- Supplement critical information through Human-AI collaboration
- Mark content still needing further clarification

### When Requirements Conflict
- Record conflict details thoroughly
- Analyze causes of conflict
- Record conflict resolution process
- Ensure final conclusions confirmed by human

### Complex Scenario Handling
- Use appropriate special scenario templates
- Add necessary supplementary analysis sections
- Ensure critical decisions have sufficient analysis basis
- Establish clear subsequent work guidance

---

*This template is an AISDLC framework standard template, ensuring standardization and quality standardization of the requirements analysis process.*