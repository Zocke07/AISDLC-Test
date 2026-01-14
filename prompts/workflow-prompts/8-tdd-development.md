# 8. TDD Feature Development (Test-Driven Development)

## When to Use

Use when there is a single, clear functional requirement (such as a User Story or SRD section) and TDD (Test-Driven Development) mode is needed for implementation. This workflow emphasizes precise understanding of specifications and 100% compliance, with built-in AI hallucination protection mechanisms to ensure delivery of high-quality, thoroughly tested code.

**Applicable Scenarios:**
- ✅ Implementing single features with clear boundaries
- ✅ Stable requirements with complete SRD or User Story
- ✅ Projects requiring high test coverage and specification compliance
- ❌ Not suitable for parallel multi-feature development or large module refactoring

## Quick Template

```
I need to execute TDD development workflow to implement the following feature:

**Feature Description**:
[Paste your User Story, SRD description, or functional requirement here]

**Technical Specifications**:
- **Language/Framework**: [e.g., Python/Django]
- **Testing Tools**: [e.g., pytest]

**Requirements**:
Please execute the standard TDD development workflow (Red-Green-Refactor), ensure all implementation 100% complies with provided specifications, and deliver complete test suite and feature code.
```

## Complete Example

```
Please execute enhanced TDD development workflow with AI hallucination protection enabled to implement the following feature:

**Feature Specification**
- **User Story**: As a website administrator, I want an API endpoint that can mark a user as "VIP" based on their user ID.
- **Acceptance Criteria**:
  1. API endpoint is `PUT /api/v1/users/{user_id}/vip`.
  2. On successful request, user's `is_vip` status should be updated to `true`.
  3. If user doesn't exist, should return 404 error.
  4. Requester must have administrator role, otherwise return 403 error.
  5. On success, return 200 OK with updated user data.

**Technical Requirements**
- **Framework**: Python FastAPI
- **Testing Framework**: pytest
- **Data Model**: User(id: int, username: str, is_vip: bool, role: str)

**Quality Requirements**
- **Test Coverage**: Minimum 95%.
- **AI Protection**: Enable zero-speculation principle, any unclear specification must be confirmed with me.
- **Specification Compliance**: Enable real-time specification compliance verification, ensure development doesn't deviate from requirements.

**Requirements**:
Please execute complete workflow including specification verification, TDD cycle, deep compliance verification, and manage test file lifecycle properly.
```

## Output Description

This workflow produces rigorously verified and high-quality feature modules.

### You Will Receive:

-   **Test Suite**
    -   A complete set of test case files
    -   Covering all success paths (Happy Path)
    -   Covering all boundary conditions (Boundary Cases)
    -   Covering all exception scenarios (Error Cases)
    -   Test cases clearly named, easy to understand and maintain

-   **Implementation Code**
    -   Feature code that passes all above tests
    -   Following SOLID principles and best practices
    -   Includes appropriate comments and docstrings
    -   Code style conforms to team standards

-   **Specification Compliance Report**
    -   A verification report confirming 100% code implementation compliance with initial specifications
    -   Line-by-line check of each Acceptance Criteria
    -   Mark test coverage and pass status
    -   Record confirmation points during specification understanding process

-   **Test File Management Records**
    -   Test file creation, usage, and cleanup logs
    -   Keep project directory tidy
    -   Provide test execution commands and environment requirements

### TDD Process Explanation

This workflow follows the classic **Red-Green-Refactor** cycle:

1.  **Red**: First write a failing test
    -   Write test cases based on Acceptance Criteria
    -   Run test, confirm test fails (because feature not yet implemented)

2.  **Green**: Write minimum code to make test pass
    -   Implement feature to make test pass
    -   Don't pursue perfection, first aim for working

3.  **Refactor**: Optimize code
    -   Under test protection, improve code structure
    -   Remove duplication, improve readability
    -   Ensure tests still pass

### AI Hallucination Protection Mechanism

-   **Zero-Speculation Principle**: Must confirm with user when specifications are unclear
-   **30-Minute Hard Timeout**: Single task auto-pauses after 30 minutes and reports
-   **Multi-Agent Cross-Validation**: Different role Agents mutually verify
-   **Real-time Specification Compliance Verification**: Continuously check for deviation from specifications during development

### Interaction Guidance

#### Expected AI Confirmation Questions

AI system will ask for confirmation at these times:
1. **Specification Understanding Confirmation**: Ensure understanding of requirements is correct
2. **Test Case Design Confirmation**: Confirm test cases cover all requirements
3. **Implementation Direction Confirmation**: Confirm technical implementation approach
4. **Specification Deviation Detection**: When implementation doesn't match specifications

#### Human Participation Points

-   **Timely Response**: Ensure smooth development flow
-   **Provide Clear Answers**: Avoid vague or unclear responses
-   **Confirm Quality**: Carefully check final deliverables
-   **Learning Process**: Observe AI's TDD process to improve your own skills

---

**Return to** [START.md](../START.md) for the complete usage guide
