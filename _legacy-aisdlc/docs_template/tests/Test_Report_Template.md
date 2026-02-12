# Test Report - Sprint [Number]

*Instructions: Record test execution results for each Sprint*
*Filename format: Test_Report_Sprint[Number]_YYYY-MM-DD.md*

---

## Report Information
- **Sprint**: *Sprint number*
- **Test Period**: *Start date to End date*
- **Test Owner**: *QA owner name*

---

## 1. Test Summary
*Instructions: Overall summary of test results*

### Test Statistics

#### Requirements Level Statistics
| Metric | Value | Percentage | Target | Achievement Rate |
|------|------|--------|------|--------|
| **Total User Stories** | *Count* | *100%* | *Count* | *Percentage* |
| US Started Testing | *Count* | *Percentage* | *100%* | *Percentage* |
| US Fully Passed | *Count* | *Percentage* | *95%* | *Percentage* |
| **Total ACs** | *Count* | *100%* | *Count* | *Percentage* |
| Tested ACs | *Count* | *Percentage* | *100%* | *Percentage* |
| Passed ACs | *Count* | *Percentage* | *95%* | *Percentage* |

#### Test Case Level Statistics  
| Metric | Value | Percentage | Target | Achievement Rate |
|------|------|--------|------|--------|
| **Total Test Cases** | *Count* | *100%* | *Count* | *Percentage* |
| Executed Cases | *Count* | *Percentage* | *100%* | *Percentage* |
| Passed Cases | *Count* | *Percentage* | *95%* | *Percentage* |
| Failed Cases | *Count* | *Percentage* | *<5%* | *Percentage* |
| Blocked Cases | *Count* | *Percentage* | *0%* | *Percentage* |

#### Priority Level Statistics
| Priority | US Count | Test Cases | Pass Rate | Coverage | Status |
|--------|---------|------------|--------|--------|------|
| P0 (Critical) | *Count* | *Count* | *Percentage* | *Percentage* | *✅/⚠️/❌* |
| P1 (High) | *Count* | *Count* | *Percentage* | *Percentage* | *✅/⚠️/❌* |
| P2 (Medium) | *Count* | *Count* | *Percentage* | *Percentage* | *✅/⚠️/❌* |

### Test Scope
*Functional modules covered in this test*

---

## 2. Test Coverage Tracking
*Instructions: Ensure all User Stories and Acceptance Criteria have corresponding tests*

### User Story Coverage Matrix
| User Story ID | Title | Total ACs | Tested ACs | Test Cases | Coverage | Status | Notes |
|---------------|------|---------|-----------|------------|--------|------|------|
| *[US-XXX](../prd/PRD_Sprint[Number].md#us-xxx)* | *Feature description* | *3* | *3* | *5* | *100%* | *✅ Complete* | *Notes* |
| *[US-YYY](../prd/PRD_Sprint[Number].md#us-yyy)* | *Feature description* | *4* | *2* | *3* | *50%* | *⚠️ Partial* | *Missing reason* |

### Acceptance Criteria Coverage Statistics
| Metric | Value | Percentage |
|------|------|--------|
| Total AC Count | *Count* | *100%* |
| Tested ACs | *Count* | *Percentage* |
| Passed ACs | *Count* | *Percentage* |
| Failed ACs | *Count* | *Percentage* |
| Untested ACs | *Count* | *Percentage* |

### Automation Test Coverage
| Test Type | Total Cases | Automated Cases | Automation Rate |
|----------|----------|--------------|----------|
| Unit Tests | *Count* | *Count* | *Percentage* |
| Integration Tests | *Count* | *Count* | *Percentage* |
| End-to-End Tests | *Count* | *Count* | *Percentage* |
| Total | *Count* | *Count* | *Percentage* |

---

## 3. Test Result Details
*Instructions: List test results grouped by User Story, ensuring each AC has corresponding test cases*

### [US-XXX] - [User Story Title]
*Corresponding PRD: [Link to PRD](../prd/PRD_Sprint[Number].md#us-xxx)*

#### Acceptance Criteria Test Status
| AC ID | AC Description | Test Case | Result | Notes |
|-------|---------|----------|------|------|
| *[AC-XXX-1](../frd/FRD_Module.md#ac-xxx-1)* | *Acceptance criteria description* | *[AT-XXX-01](../tests/AT_Module.md#at-xxx-01)* | *✅ Pass* | *Notes* |
| *[AC-XXX-2](../frd/FRD_Module.md#ac-xxx-2)* | *Acceptance criteria description* | *[AT-XXX-02](../tests/AT_Module.md#at-xxx-02)* | *❌ Fail* | *Failure reason* |
| *[AC-XXX-3](../frd/FRD_Module.md#ac-xxx-3)* | *Acceptance criteria description* | *N/A* | *⚠️ Not tested* | *Reason* |

#### Comprehensive Test Cases
| Test Case | Test Type | Covers ACs | Result | Execution Time | Notes |
|----------|----------|---------|------|----------|------|
| *[AT-XXX-04](../tests/AT_Module.md#at-xxx-04)* | *Integration test* | *AC-XXX-1, AC-XXX-2* | *✅ Pass* | *Execution time* | *Notes* |

#### User Story Test Summary
- **Total ACs**: *3*
- **Tested ACs**: *2*
- **Passed ACs**: *1*
- **Failed ACs**: *1*
- **Coverage**: *67%*
- **Recommendation**: *Need to add test cases for AC-XXX-3*

---

### [US-YYY] - [Next User Story Title]
*Repeat the above format*

---

## 4. Uncovered Requirements Analysis
*Instructions: List untested or incompletely tested requirements to ensure no omissions*

### Untested User Stories
| User Story ID | Title | Priority | Reason Not Tested | Planned Test Date | Owner |
|---------------|------|--------|------------|--------------|--------|
| *[US-ZZZ](../prd/PRD_Sprint[Number].md#us-zzz)* | *Feature description* | *P1* | *Technical limitation/Resource shortage* | *YYYY-MM-DD* | *Name* |

### Untested Acceptance Criteria
| AC ID | Parent User Story | AC Description | Reason Not Tested | Impact Assessment | Plan |
|-------|----------------|---------|------------|----------|------|
| *[AC-XXX-4](../frd/FRD_Module.md#ac-xxx-4)* | *[US-XXX](../prd/PRD_Sprint[Number].md#us-xxx)* | *Acceptance criteria description* | *Environment issue* | *Medium* | *Retest next week* |

### Test Coverage Gaps
| Functional Module | Target Coverage | Actual Coverage | Gap | Improvement Plan |
|----------|------------|------------|------|----------|
| *Login Module* | *100%* | *85%* | *15%* | *Add boundary value tests* |
| *Payment Module* | *100%* | *70%* | *30%* | *Add error scenario tests* |

### Risk Assessment for Uncovered Requirements
*Evaluate impact on product quality based on untested requirements*

#### High Risk Untested Items
- *List untested features that may seriously affect system stability*

#### Acceptable Untested Items
- *List features that are temporarily acceptable to not test, with reasons*

---

## 5. Defect Report
*Instructions: List of discovered issues*

### Defect Statistics
| Severity | Count | Fixed | Pending |
|----------|------|--------|--------|
| Critical | *0* | *0* | *0* |
| Major | *0* | *0* | *0* |
| Minor | *0* | *0* | *0* |

### Defect List
| ID | Title | Severity | Status | Owner |
|----|------|----------|------|--------|
| *BUG-001* | *Description* | *Critical* | *Open* | *Name* |

---

## 6. Risk Assessment
*Instructions: Comprehensive risk analysis based on test results and coverage*

### Coverage Risk Assessment
| Risk Level | Condition | Current Status | Risk Description | Recommended Actions |
|----------|------|----------|----------|----------|
| **🔴 High Risk** | P0 feature coverage < 95% | *Actual value* | *Specific risk description* | *Required action* |
| **🟡 Medium Risk** | P1 feature coverage < 90% | *Actual value* | *Specific risk description* | *Suggested action* |
| **🟢 Low Risk** | P2 feature coverage < 80% | *Actual value* | *Specific risk description* | *Optional action* |

### Requirements Traceability Risk
*Evaluate completeness of requirements to test traceability*

#### Missing Traceability Risk Points
| User Story | Missing Content | Risk Level | Impact Scope | Mitigation Measures |
|------------|----------|----------|----------|----------|
| *US-XXX* | *Test cases* | *High/Medium/Low* | *Impact description* | *Response plan* |

#### AC Coverage Gap Risk
- **Untested AC Ratio**: *Percentage*
- **High Priority Untested ACs**: *Count*
- **Main Risk**: *Describe potential business impact*

### Release Risk Assessment

#### Release Recommendation Based on Coverage
| Metric | Target Value | Actual Value | Assessment | Impact |
|------|--------|--------|------|------|
| P0 Feature Coverage | ≥95% | *Actual value* | *✅/⚠️/❌* | *Notes* |
| Overall AC Coverage | ≥90% | *Actual value* | *✅/⚠️/❌* | *Notes* |
| Regression Test Pass Rate | ≥98% | *Actual value* | *✅/⚠️/❌* | *Notes* |

#### Release Decision Matrix
- **🟢 Recommend Release**: All critical metrics meet targets
- **🟡 Conditional Release**: Some metrics not met but risk is manageable
- **🔴 Do Not Recommend Release**: Unresolved high-risk issues exist

#### Current Release Recommendation
*Specific recommendation based on above analysis: Recommend Release/Conditional Release/Do Not Recommend Release*

### Pending Issues
*Issues that must be resolved before release*

#### Blocking Issues
*Must be resolved before release*
- *Issue description and resolution plan*

#### Non-Blocking Issues  
*Can be resolved in subsequent versions*
- *Issue description and planned timeline*

---

## 7. Recommendations
*Instructions: Improvement suggestions*

### Testing Improvements
*Suggestions for improving test process or coverage*

### Quality Improvements
*Suggestions for improving code or process*

---

## 8. Related Links
- **Sprint Requirements**: [PRD](../prd/PRD_Sprint[Number].md)
- **Test Cases**: [AT](../tests/)
- **Defect Tracking System**: *Jira/GitHub Issues link*