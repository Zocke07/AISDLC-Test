# Acceptance Tests - [Module Name]

*Instructions: Convert Acceptance Criteria from FRD into executable test cases*
*Filename format: AT_ModuleName.md (corresponds with FRD filename)*

---

## Test Environment Requirements
*Instructions: Environment and prerequisites required to execute these tests*

### Test Data
*Test data that needs to be prepared*

### Environment Setup
*Specific environment configuration requirements*

---

## Test Case List

*Instructions: Each test case corresponds to one or more Acceptance Criteria*

---

### AT-[US Number]-[Sequence]: [Test Case Title]

**Test Information**:
- **Corresponding User Story**: [US-XXX](../frd/FRD_ModuleName.md#us-xxx)
- **Corresponding AC**: [AC-XXX-1](../frd/FRD_ModuleName.md#ac-xxx-1)
- **Test Type**: *Functional Test/Integration Test/End-to-End Test*
- **Priority**: *P0/P1/P2*
- **Automated**: *Yes/No*

#### Test Steps (Given-When-Then)

**Given** (Preconditions):
*Instructions: Describe system state and data preparation before test begins*
- *Condition 1*
- *Condition 2*

**When** (Execution Actions):
*Instructions: Describe actions performed by user or system*
- *Action step 1*
- *Action step 2*

**Then** (Expected Results):
*Instructions: Describe expected system response and state changes*
- *Expected result 1*
- *Expected result 2*

**And** (Additional Verification):
*Instructions: Optional, additional verification points*
- *Additional check item*

#### Test Data
*Specific test data needed for this test case*

#### Exception Cases
*Possible exception situations and handling methods*

---

### AT-[US Number]-[Sequence]: [Next Test Case]

*Continue adding test cases following the same format*

---

## Test Case Matrix

*Instructions: Provide test coverage overview*

| User Story | AC Count | Test Case Count | Coverage | Automation Rate |
|------------|---------|------------|--------|----------|
| *US-XXX* | *3* | *5* | *100%* | *80%* |
| *US-YYY* | *4* | *6* | *100%* | *60%* |

---

## Regression Test Suite

*Instructions: Mark which test cases should be included in regression testing*

### Core Regression Tests
*Tests that must be executed for each release*
- AT-XXX-01
- AT-XXX-02

### Full Regression Tests
*Full test suite executed for major changes*
- All P0 test cases
- All automated tests

---

## Test Execution Records

*Instructions: Record test execution history (optional)*

| Execution Date | Sprint | Pass Rate | Failed Cases | Notes |
|----------|--------|--------|----------|------|
| *YYYY-MM-DD* | *Sprint X* | *95%* | *AT-XXX-03* | *Reason explanation* |
