# 4. Requirements Change Management

## When to Use

Use this workflow when the project is in progress but new requirements, modifications, or scope changes arise. It helps you systematically analyze the impact of changes, evaluate costs, and generate a standardized Change Request report for all stakeholders to make decisions.

## Quick Template

```
As an experienced Project Manager (PM), please analyze my proposed requirement change and generate an impact analysis report.

**Original Requirement:**
---
[Briefly describe the original functionality before the change]
---

**Change Request:**
---
[Describe the new or modified requirements in detail]
---

**Tasks:**
1.  **Impact Analysis:**
    -   **Technical Impact:** Analyze the impact of this change on existing architecture, database, API, and frontend/backend code.
    -   **Effort Estimation:** Provide initial estimate of additional development, testing, and deployment time needed (in person-days or story points).
    -   **Risk Assessment:** Identify potential technical risks, schedule risks, or quality risks.
2.  **Propose Solutions:**
    -   Provide at least two suggested approaches for implementing this change (e.g., full implementation vs. MVP approach).
3.  **Format Output:** Organize analysis results into a structured Change Request report.
```

## Complete Example

```
As an experienced Project Manager (PM), please analyze my proposed requirement change and generate an impact analysis report.

**Original Requirement:**
---
- System allows users to register and log in using "email + password" method.
---

**Change Request:**
---
- **Title:** Add "Sign in with Google" feature.
- **Description:** Users should be able to click a "Sign in with Google" button on the login page and complete registration and login quickly through OAuth 2.0 flow, without manually entering a password.
---

**Tasks:**
1.  **Impact Analysis:** Analyze the impact of this change on technology, effort, and risk.
2.  **Propose Solutions:** Provide suggested approaches.
3.  **Format Output:** Organize analysis results into a structured Change Request report.
```

## Output Description

You will receive a clear Change Request Impact Analysis Report with the following content:

-   **Change Request ID:** CR-20231027-001
-   **Title:** Add "Sign in with Google" feature
-   **Submitted By:** [Username]
-   **Date:** 2023-10-27

-   **1. Impact Analysis:**
    -   **Technical Impact:**
        -   **Backend:**
            -   Need to integrate Google OAuth 2.0 client library.
            -   Need to modify user database schema, add `google_id` field.
            -   Need to add API endpoint to handle Google callback requests.
            -   Existing authentication logic needs modification to support both login methods.
        -   **Frontend:**
            -   Login page UI needs modification, add "Google Login" button.
            -   Need to write frontend logic to handle OAuth flow.
    -   **Effort Estimation (Initial):**
        -   Backend Development: 3 person-days
        -   Frontend Development: 2 person-days
        -   Testing and Integration: 2 person-days
        -   **Total: 7 person-days**
    -   **Risk Assessment:**
        -   **Medium Risk:** OAuth integration may involve complex security configurations, improper configuration could lead to security vulnerabilities.
        -   **Low Risk:** May slightly delay current Sprint delivery schedule.

-   **2. Suggested Solutions:**
    -   **Option A (Full Implementation):**
        -   **Description:** Fully implement Google login feature as requested.
        -   **Pros:** One-time completion, improves user experience.
        -   **Cons:** Requires 7 additional person-days of effort.
    -   **Option B (Phased Implementation - Not Recommended):**
        -   **Description:** Only complete backend API this time, keep frontend button hidden.
        -   **Pros:** Can spread workload across phases.
        -   **Cons:** Cannot immediately deliver value to users, limited significance.

-   **3. Conclusion:**
    -   Recommend approving this change, adopt **Option A**. This feature can significantly improve user conversion rate. Suggest including it in the next Sprint planning.

This report provides decision-makers with sufficient information to determine whether to accept this change.

### 📋 Use Standardized Templates

To ensure completeness and consistency of change requests, recommend using standardized change request templates:
- **Template Location**: `docs_template/Change_Request_Template.md`
- **Template Content**: Includes all necessary fields for change requests (request information, impact analysis, review process, etc.)
- **Usage**: Copy the template and fill in the actual change content

---

**Return to** [START.md](../START.md) to view the complete usage guide
