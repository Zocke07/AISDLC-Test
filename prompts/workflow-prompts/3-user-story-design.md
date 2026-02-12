# 3. User Story and Design

## When to Use

Use this workflow when you have a clear requirements document (such as FRD) and need to transform it into user stories and tasks that development teams can execute, along with initial UI/UX design suggestions. It aims to bridge the gap between product and development, ensuring feature design aligns with user needs.

## Quick Template

```
As a cross-functional team (including PM, Developer, QA), please complete the following tasks based on the FRD document I provide.

**FRD Document Excerpt:**
---
[Paste your FRD document here, or a detailed description of one functional module]
---

**Tasks:**
1.  **Break Down Epic Stories:** Break down large functional modules into smaller, manageable User Stories.
2.  **Define Technical Tasks:** List the backend and frontend development tasks needed to implement each User Story.
3.  **Design UI/UX Suggestions:** Provide wireframe text descriptions or Markdown/Mermaid structures for each User Story, describing page layout, key components, and user interaction flows.
4.  **Write Test Cases:** Provide main User Acceptance Testing (UAT) cases for each User Story.
```

## Complete Example

```
As a cross-functional team (including PM, Developer, QA), please complete the following tasks based on the FRD document I provide.

**FRD Document Excerpt:**
---
**Module: Dashboard**

- **User Story:** As an HR Manager, I want to see real-time interview statistics on the dashboard, so that I can quickly understand recruitment progress.
- **Requirements:**
  - Display three key indicators: "Ongoing Interviews", "Completed Today", "This Week Overview".
  - Show interview trends for the past 7 days in chart format.
  - Display today's pending interviews in a list.
- **Non-Functional Requirements:** Dashboard data should auto-refresh every 5 minutes.
---

**Tasks:**
1.  **Break Down Epic Stories:** Break down dashboard functionality into smaller User Stories.
2.  **Define Technical Tasks:** List development tasks for each story.
3.  **Design UI/UX Suggestions:** Provide dashboard layout description.
4.  **Write Test Cases:** Provide main UAT cases.
```

## Output Description

You will receive a detailed development execution plan containing the following parts:

-   **1. User Story Breakdown:**
    -   **Story 1:** As an HR Manager, I can see three core KPIs (Ongoing, Completed Today, This Week Overview) at the top of the dashboard, so that I can grasp key data at a glance.
    -   **Story 2:** As an HR Manager, I can see a line chart showing interview trends for the past 7 days, so that I can analyze recruitment efficiency.
    -   **Story 3:** As an HR Manager, I can see a "Today's Pending" list on the dashboard, so that I can arrange my work.

-   **2. Technical Tasks:**
    -   **Backend:**
        -   [Task-BE-1] Create an API endpoint (`/api/dashboard/kpi`) to provide core KPI data.
        -   [Task-BE-2] Create an API endpoint (`/api/dashboard/trends`) to provide trend chart data.
        -   [Task-BE-3] Optimize database queries to ensure API responds within 500ms.
    -   **Frontend:**
        -   [Task-FE-1] Develop KPI card components.
        -   [Task-FE-2] Integrate trend chart using Chart.js or similar library.
        -   [Task-FE-3] Implement data auto-refresh logic.

-   **3. UI/UX Design Suggestions (Wireframe Description):**
    -   **Layout:** Three-column layout.
    -   **Top:** Three side-by-side cards (Card Component), each displaying KPI data.
    -   **Left:** Line chart area, occupying about 2/3 width.
    -   **Right:** "Today's Pending" list, occupying about 1/3 width.

-   **4. User Acceptance Test Cases (UAT Cases):**
    -   **TC-1:** Verify KPI data matches real-time statistics from the backend database.
    -   **TC-2:** Verify trend chart correctly displays data for the past 7 days.
    -   **TC-3:** Verify page updates approximately every 5 minutes without manual refresh.

This output provides excellent input for Sprint Planning, enabling teams to quickly begin development.

---

**Return to** [START.md](../START.md) for the complete usage guide
