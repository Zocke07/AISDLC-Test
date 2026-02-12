# 5. API Specification Generation

## When to Use

Use when System Requirements Document (SRD) has defined APIs but lacks detailed specification documents. Suitable for initial creation, updating outdated specifications, or generating documentation for new APIs. Ensures API design aligns with requirements and provides clear implementation guidance for development teams.

**Applicable Scenarios:**
- ✅ SRD completed, contains API design section
- ✅ API specifications missing or outdated
- ✅ Adding new API endpoints
- ❌ SRD incomplete or requirements unstable

## Quick Template

```
As a professional System Designer (SD), please execute the API Specification Generation workflow. My project information is as follows:

- **SRD Document Location**: [SRD document path or content]
- **FRD Document Location**: [FRD document path or content]
- **Requirements**: Please check the SRD, generate detailed specification documents for all APIs defined therein, and create an API index file.
```

## Complete Example

```
As a professional System Designer (SD), please execute the API Specification Generation workflow to generate API specifications for the e-commerce system's user authentication module.

**Project Information**
- **Project Name**: E-Commerce Platform
- **System Module**: User Authentication (UserAuthentication)

**SRD Core Content**
The system defines the following APIs:
1.  **User Registration**: `POST /api/v1/auth/register`
2.  **User Login**: `POST /api/v1/auth/login`
3.  **User Logout**: `POST /api/v1/auth/logout`

**FRD Core User Stories**
- **US-001 (User Registration)**: As a new customer, I want to register an account using email and password.
  - **AC-001-1**: Successfully create account when providing valid data.
  - **AC-001-2**: Password must meet security rules.
  - **AC-001-3**: Email cannot be duplicated.
- **US-002 (User Login)**: As a registered user, I want to log into the system.
  - **AC-002-1**: Can successfully log in with correct credentials.
  - **AC-002-2**: Return access token upon successful login.

**Requirements**
1.  Generate independent detailed specification documents for each API.
2.  Create `API_Index.md` index file.
3.  Establish traceability chain with SRD and FRD.
4.  Follow RESTful design standards.
```

## Output Description

This workflow produces structured API documentation ensuring standardization and consistency in development.

### You Will Receive:

-   **API Specification Files**: Independent `.md` files for each API, containing:
    -   Endpoint path and HTTP method
    -   Request parameters (path, query, request body)
    -   Response formats (success and error cases)
    -   Status codes and error code descriptions
    -   Request/response examples
    -   Business rules and constraints

-   **API Index File**: `API_Index.md`, providing:
    -   Categorized directory of all APIs
    -   Quick navigation links
    -   Traceability chain correlation table (API → User Story → SRD Section)

-   **Updated SRD**: Embedded API specification links in SRD document, establishing bidirectional traceability

-   **Status Report**: A report on API documentation completeness, marking completed and pending APIs

### Quality Assurance

-   All API specifications maintain consistency with SRD definitions
-   Complete traceability chain, traceable to corresponding User Stories
-   Follows unified documentation format and naming conventions
-   Includes rich examples to reduce implementation ambiguity

---

**Return to** [START.md](../START.md) for the complete usage guide
