# 6. Document Consistency Check

## When to Use

Use at critical project milestones (such as end of Sprint, after major updates) to ensure information across multiple documents (PRD, FRD, SRD, API, AT) stays synchronized and accurate. This workflow is designed to automatically inventory, verify traceability chains, check reference links, and validate content logic.

**Applicable Scenarios:**
- ✅ After Sprint or development phase ends
- ✅ After major requirement changes or document updates
- ✅ Before quality audits
- ❌ Early project stages when documentation is not yet complete

## Quick Template

```
Please perform a quick document consistency check on my AISDLC project.

- **Project Path**: [Project root directory path]
- **Check Focus**:
  - Traceability chain completeness (FRD-SRD-AT)
  - Cross-document reference correctness
  - Content logic consistency
- **Requirements**: Execute check and generate a report containing issue list and remediation suggestions.
```

## Complete Example

```
I need to execute a complete AISDLC document consistency check. Project information is as follows:

**Project Path**: `/project/ecommerce-system`

**Check Scope**:
- [x] PRD Documents
- [x] FRD Documents
- [x] SRD Documents
- [x] API Specification Documents
- [x] AT Test Documents

**Focus Areas**:
- Whether the user authentication module's traceability chain is complete.
- Whether the order processing flow descriptions in FRD and SRD are consistent.
- Whether links in API specifications are all valid.

**Known Issues**:
- Some User Story numbers in FRD may not match AT.
- Some API specification updates may not be synchronized to SRD.

**Requirements**:
Please execute a complete document consistency check workflow, identify all inconsistencies, broken links, and traceability chain breaks, and generate a detailed check report including severity assessment and remediation priority recommendations.
```

## Output Description

This workflow aims to improve document quality and credibility, reducing development risks caused by information inconsistency.

### You Will Receive:

-   **Consistency Check Report**: A detailed report containing:

    -   **Document Completeness Analysis**
        -   Check if required documents are missing (PRD, FRD, SRD, API Specs, AT)
        -   Evaluate document structural completeness

    -   **Traceability Chain Verification**
        -   Identify broken or mismatched traceability relationships
        -   Example: US-001 → AC-001-X → AT-001
        -   Mark orphaned User Stories or test cases

    -   **Reference Link Check**
        -   List all broken cross-document links
        -   Verify relative path correctness
        -   Check anchor link validity

    -   **Content Logic Conflicts**
        -   Point out contradictory descriptions in different documents
        -   Example: FRD says supports 3 payment methods, SRD only designed 2
        -   Check data model definition consistency

    -   **Remediation Suggestions**
        -   Provide specific, actionable remediation steps
        -   Graded by severity (Critical, High, Medium, Low)
        -   Suggest remediation priority order

### Report Grading Standards

-   **Critical**: Complete traceability chain break, affects development and testing
-   **High**: Content description contradictions, may lead to implementation errors
-   **Medium**: Broken links or incomplete references, affects document readability
-   **Low**: Inconsistent formatting or minor inconsistencies, recommended improvements

### Usage Tips

-   **Provide Complete Path**: Ensure project path is accurate
-   **Clarify Check Scope**: Check the document types that need checking
-   **Highlight Focus**: Explain the most concerning issues in "Focus Areas"
-   **Utilize Known Issues**: Providing known issues helps locate problems faster
-   **Actively Participate in Confirmation**: Provide clear feedback at human-AI collaboration checkpoints

---

**Return to** [START.md](../START.md) to view the complete usage guide
