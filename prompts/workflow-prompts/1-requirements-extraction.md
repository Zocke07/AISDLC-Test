# 1. Requirements Extraction

## When to Use

Use this workflow when you need to systematically identify, organize, and structure functional and non-functional requirements from various sources (such as meeting notes, interviews, client documents, or even screenshots). It's especially suitable for the early stages of a project, helping you quickly establish a requirements baseline.

## Quick Template

```
As a professional Business Analyst (BA), please extract and organize functional and non-functional requirements based on all the context I provide.

**Context:**
---
[Paste your raw materials here, such as meeting notes, interview transcripts, feature lists, or images]
---

**Tasks:**
1.  **Extract Functional Requirements:** Identify all specific operations users can perform or features the system must provide.
2.  **Extract Non-Functional Requirements:** Identify all quality requirements regarding system performance, security, reliability, user experience, etc.
3.  **Format Output:** Present results in a Markdown table containing ID, Requirement Type, User Role, Requirement Description, and Source.
```

## Complete Example

```
As a professional Business Analyst (BA), please extract and organize functional and non-functional requirements based on all the context I provide.

**Context:**
---
**Meeting Notes: AI Interview System v2.0**

- **Attendees:** PM (Ming), RD (Hua), UX (Mei)
- **Date:** 2023-10-26
- **Topic:** Planning the Next-Generation AI Interview System

**Discussion Points:**

1.  **Ming (PM):** We need a more powerful backend to let HR easily manage job positions and candidates. The current system becomes slow when there are many candidates, so we need to improve performance.
2.  **Hua (RD):** No problem, we can redesign the database architecture. Also, I suggest adding a dashboard to display real-time interview statistics, such as ongoing interviews, completed numbers, etc.
3.  **Mei (UX):** User feedback indicates they want to customize the difficulty of interview questions. Also, the system should load within 3 seconds to improve experience.
4.  **Ming (PM):** Agreed. Security is also important - all user operations need to be logged for future auditing. HR should be able to filter and export candidate reports.

**(Attached dashboard sketch)**
[Image: dashboard_sketch.png]
---

**Tasks:**
1.  **Extract Functional Requirements:** Identify all specific operations users can perform or features the system must provide.
2.  **Extract Non-Functional Requirements:** Identify all quality requirements regarding system performance, security, reliability, user experience, etc.
3.  **Format Output:** Present results in a Markdown table containing ID, Requirement Type, User Role, Requirement Description, and Source.
```

## Output Description

You will receive a structured requirements analysis report presented in Markdown table format.

-   **Functional Requirements:**
    -   **FR-1:** HR manages job positions
    -   **FR-2:** HR manages candidates
    -   **FR-3:** System provides dashboard displaying real-time interview statistics
    -   **FR-4:** Users can customize interview question difficulty
    -   **FR-5:** HR can filter candidate reports
    -   **FR-6:** HR can export candidate reports

-   **Non-Functional Requirements:**
    -   **NFR-1:** Improve system performance, avoid slowdown under high load
    -   **NFR-2:** System load time should be less than 3 seconds
    -   **NFR-3:** Log all user operations for auditing
    -   **NFR-4:** Ensure system security

This output can directly serve as the foundation for subsequent development, testing, and validation, ensuring everyone has a common understanding of the requirements.

---

**Return to** [START.md](../START.md) for the complete usage guide
