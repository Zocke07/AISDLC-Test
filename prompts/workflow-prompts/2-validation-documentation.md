# 2. Validation and Documentation

## When to Use

Use this workflow when you have completed preliminary requirements extraction and need to transform these requirements into formal, structured documents (such as Functional Requirements Document FRD or Product Requirements Document PRD). It helps you validate requirements for clarity, completeness, and feasibility, and generates standardized documents.

## Quick Template

```
As a professional System Analyst (SA), please convert the requirements list I provide into a structured Functional Requirements Document (FRD).

**Requirements List:**
---
[Paste your functional and non-functional requirements here, typically the output from Workflow 1]
---

**Tasks:**
1.  **Analyze and Group:** Group requirements by module or function.
2.  **Write User Stories:** Write user stories in standard format for each functional requirement (As a [role], I want [feature], so that [value]).
3.  **Define Acceptance Criteria:** Provide clear, testable Acceptance Criteria for each user story.
4.  **Integrate Non-Functional Requirements:** Integrate relevant non-functional requirements (such as performance, security) into corresponding functional modules.
5.  **Generate FRD Document:** Generate document according to standard FRD structure (including cover page, introduction, feature details, non-functional requirements, etc.).
```

## Complete Example

```
As a professional System Analyst (SA), please convert the requirements list I provide into a structured Functional Requirements Document (FRD).

**Requirements List:**
---
- **Functional Requirements:**
  - FR-1: HR can create, edit, and delete job positions.
  - FR-2: HR can view all candidate lists and filter by job position.
  - FR-3: System dashboard needs to display real-time statistics, such as ongoing interviews, completed count.
  - FR-4: HR can export candidate reports for specified job positions in CSV format.
- **Non-Functional Requirements:**
  - NFR-1: System page load time must be within 3 seconds.
  - NFR-2: All modification operations on candidate data must be logged.
---

**Tasks:**
1.  **Analyze and Group:** Group requirements by module or function.
2.  **Write User Stories:** Write user stories in standard format for each functional requirement.
3.  **Define Acceptance Criteria:** Provide clear, testable Acceptance Criteria for each user story.
4.  **Integrate Non-Functional Requirements:** Integrate relevant non-functional requirements into corresponding functional modules.
5.  **Generate FRD Document:** Generate document according to standard FRD structure.
```

## Output Description

You will receive a professional Functional Requirements Document (FRD) with the following structure:

-   **1. Document Information:**
    -   Version, date, author, etc.

-   **2. Introduction:**
    -   Project goals and scope.

-   **3. Functional Requirements Details:**
    -   **Module 1: Job Position Management**
        -   **User Story 1.1:** As HR, I want to create, edit, and delete job positions, so that I can manage the company's recruitment positions.
        -   **Acceptance Criteria:**
            -   [ ] Clicking "Add Job Position" button should display a form.
            -   [ ] After filling in position name and description, the job position should appear in the list.
            -   [ ] Edited information should be correctly saved.
            -   [ ] When deleting a job position, the system should show a confirmation prompt.
    -   **Module 2: Candidate Management**
        -   **User Story 2.1:** As HR, I want to view and filter the candidate list, so that I can quickly find suitable candidates.
        -   **Acceptance Criteria:**
            -   [ ] Candidate list should display all candidates by default.
            -   [ ] Can filter by job position.
            -   [ ] Export function should generate CSV file with correct data.

-   **4. Non-Functional Requirements:**
    -   **4.1 Performance:**
        -   Average page load time should be less than 3 seconds.
    -   **4.2 Security:**
        -   System needs to log all CRUD operations on candidate data.

This document provides clear, unambiguous action guidelines for development and testing teams.

---

**Return to** [START.md](../START.md) for the complete usage guide
