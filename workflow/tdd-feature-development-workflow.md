# TDD Feature Development Workflow

## Workflow Name
**TDD Feature Development Workflow (Test-Driven Development Workflow)**

## Description
This workflow implements a complete test-driven development cycle, ensuring **single feature** development strictly follows the TDD red-green-refactor cycle and fully complies with requirement specification documents.

**⚠️ Important Limitation: This workflow currently focuses on single feature development and is not suitable for multi-feature parallel development or large-scale module development.**

## Applicable Scenarios
- **When to Use**: When a single User Story and its Acceptance Criteria are clearly defined
- **Applicable Projects**: Single new feature development, single feature enhancement, single defect fix
- **Execution Frequency**: Execute for each single development task
- **Not Applicable**: Multi-feature parallel development, entire module refactoring, large-scale system development

## Trigger Conditions
- User Story is complete and includes clear Acceptance Criteria
- Related PRD/FRD/SRD documents exist and have been reviewed
- Development environment is set up and available
- Related technical specifications and architecture guidance are clear

# =============================================================================
# Roles and Responsibilities
# =============================================================================

## Primary Owner
**Agent Role**: Dev Agent  
**Responsibility**: Execute complete TDD development cycle, ensure code quality, coordinate entire development process

## Participants
- **QA Agent**: Check test case completeness, generate test reports
- **SA Agent**: Requirement clarification, confirm feature implementation meets original requirements
- **SD Agent**: Architecture guidance, code quality review, ensure compliance with technical specifications

## Reviewers
- **QA Agent**: Test execution results, quality reports
- **SD Agent**: Code architecture compliance, technical implementation quality

# =============================================================================
# Input and Prerequisites
# =============================================================================

## Required Input Documents
- **User Story**: Including clear Acceptance Criteria
- **PRD/FRD/SRD**: Product requirements, functional requirements, system technical requirements documents
- **Developer Guideline**: Project coding standards and best practices

## Prerequisites
- Development environment fully set up (IDE, test framework, Linter, etc.)
- Project dependencies installed with correct versions
- Test environment and related services are available

## Required Resources
- **Tools and Systems**: Test framework, Linter tools, code coverage tools, CI/CD pipeline
- **Time Resources**: Usually 1-5 working days depending on feature complexity
- **Human Resources**: Cross-functional team collaboration (Dev, QA, SA, SD)

# =============================================================================
# Execution Steps
# =============================================================================

## Step 1: Requirement Tracing and Document Verification
**Description**: Execute requirement traceability matrix analysis to ensure user requirements precisely map to project functions

**Executor**: SA Agent (Lead) + Dev Agent (Collaborate)

**Specific Tasks**:
1. Execute requirement-traceability-analysis workflow
2. Establish complete PRD→FRD→SRD→AT requirement traceability chain
3. Check existence of necessary documents (User Story, PRD/FRD/SRD, Developer Guideline)
4. Confirm availability of test documents and templates

**Checkpoints**:
- [ ] Requirement traceability chain has been established and is complete
- [ ] User has confirmed correctness of function mapping
- [ ] All necessary documents confirmed to exist
- [ ] Development standards and quality criteria are clear

**Quality Standards**:
- User requirement parsing accuracy 100%
- Requirement traceability chain is complete without omissions
- All development standards have clear basis

---

## Step 2: Specification Verification and Requirement Understanding Confirmation
**Description**: Establish specification verification gate to ensure requirement understanding is completely accurate, prevent incorrect speculation

**Executor**: Dev Agent (Lead) + SA Agent (Collaborate) + QA Agent (Verify)

**Specific Tasks**:
1. Identify and eliminate specification ambiguity points, prohibit speculation based on assumptions
2. Establish specification point decomposition and numbering (SPEC-001, SPEC-002...)
3. Analyze existing test coverage and specification alignment
4. Conduct multi-Agent cross-validation (SA+QA+Dev) to ensure consistent understanding

**Checkpoints**:
- [ ] All ambiguity points have been marked and clarified
- [ ] Specification point to implementation mapping matrix has been established
- [ ] Test to specification correspondence has been confirmed
- [ ] Three-Agent cross-validation completed with consensus reached

**Quality Standards**:
- Ambiguity elimination rate 100%
- Specification mapping completeness: Each AC has corresponding specification points
- Multi-Agent consistency requirement achieved

---

## Step 3: AT Test Document Preparation
**Description**: Prepare or create necessary AT test documents based on specification verification results

**Executor**: QA Agent (Lead) + Dev Agent (Collaborate)

**Specific Tasks**:
1. Assess existing AT document coverage (complete/partial/no coverage)
2. Create or update test cases according to AT_Module_Template.md format
3. Create corresponding test cases for each Acceptance Criteria
4. Write test steps using Given-When-Then format
5. Establish test case matrix to ensure 100% coverage

**Checkpoints**:
- [ ] AT test documents have been prepared
- [ ] All ACs have corresponding test cases
- [ ] Test case matrix coverage reaches 100%
- [ ] Test environment and test data requirements are clear

**Quality Standards**:
- AC to test case correspondence rate 100%
- Test cases traceable to corresponding User Story
- Test case descriptions are clear, executable, and repeatable

---

## Step 4: TDD Red Phase - Write Failing Tests
**Description**: Write failing test cases based on specification points, ensuring each test precisely corresponds to specification requirements

**Executor**: Dev Agent (Lead) + QA Agent (Verify)

**Specific Tasks**:
1. Write failing unit tests, each test must be marked with corresponding specification point number
2. Write failing integration tests, covering all interfaces defined in specification
3. Verify consistency between AT test cases and specification points
4. Establish test infrastructure and file management strategy

**Checkpoints**:
- [ ] All unit tests and integration tests have been written and are in failing state
- [ ] Test execution environment is ready
- [ ] All test failure reasons meet expectations (functionality not yet implemented)
- [ ] Test file management strategy has been established

**Quality Standards**:
- Test cases must target specific functional requirements
- Test coverage must completely correspond to ACs
- Each test file must have complete metadata comments

---

## Step 5: TDD Green Phase - Implement Feature Code
**Description**: Implement feature code to make tests pass while ensuring implementation completely matches specification

**Executor**: Dev Agent (Lead) + SA Agent (Specification Verification)

**Specific Tasks**:
1. Write simplest implementation to make tests pass, ensuring implementation precisely matches specification point requirements
2. Perform real-time specification compliance verification, ensuring implementation completely matches specification description
3. Execute unit tests and integration tests, confirm functionality works correctly at each level
4. Execute acceptance tests according to AT documents, verify all specification points pass

**Checkpoints**:
- [ ] All unit tests pass (green light state)
- [ ] All integration tests pass
- [ ] All AT test cases execute successfully
- [ ] All Acceptance Criteria are satisfied

**Quality Standards**:
- Test pass rate must reach 100%
- Feature implementation must completely match AC description
- Not allowed to skip any failing tests

---

## Step 6: TDD Refactor Phase - Code Optimization
**Description**: Optimize code structure and quality while maintaining all tests passing

**Executor**: Dev Agent (Lead) + SD Agent (Collaborate)

**Specific Tasks**:
1. Improve code readability and maintainability, eliminate duplicate code
2. Apply appropriate design patterns, ensure code follows SOLID principles
3. Optimize performance bottlenecks and algorithm complexity
4. Execute complete test suite immediately after each refactor, ensure all tests pass

**Checkpoints**:
- [ ] Code structure has been optimized and is more maintainable
- [ ] All tests still pass after refactoring
- [ ] Code style conforms to project standards
- [ ] No new technical debt introduced

**Quality Standards**:
- Test pass rate must remain 100% during refactoring
- Code coverage should not decrease
- Refactored code better conforms to design principles and best practices

---

## Step 7: Quality Control and Compliance Check
**Description**: Execute comprehensive quality checks to ensure code meets all standards

**Executor**: Dev Agent (Lead) + SD Agent (Collaborate)

**Specific Tasks**:
1. Execute Linter tool checks, fix all errors and warnings
2. Perform compliance check against Developer Guideline
3. Verify test coverage meets project requirements (≥ 80%)
4. Check security and best practices, confirm architecture compliance

**Checkpoints**:
- [ ] All linter checks pass with no errors and warnings
- [ ] Code fully conforms to Developer Guideline
- [ ] Test coverage meets project requirements
- [ ] Security and architecture compliance verification passed

**Quality Standards**:
- Linter error count must be 0
- Coding guideline conformance must be 100%
- Test coverage must meet project-defined standards

---

## Step 8: Test Report Generation and Environment Cleanup
**Description**: Execute AT acceptance tests, generate test report, and clean up test environment

**Executor**: QA Agent (Lead) + Dev Agent (Collaborate)

**Specific Tasks**:
1. Execute all acceptance test cases according to AT documents, record test results
2. Generate complete test report using Test_Report_Template.md format
3. Analyze failed test cases and make corrections until all tests pass
4. Clean up test environment, remove temporary files, retain important test assets

**Checkpoints**:
- [ ] All AT test cases have been executed and results recorded
- [ ] Test report has been generated using standard format
- [ ] All failed tests have been fixed, test pass rate 100%
- [ ] Test environment has been cleaned and returned to stable state

**Quality Standards**:
- P0 test case pass rate must be 100%
- Test report must use Test_Report_Template.md format
- Cleanup operations must not accidentally delete important test files

# =============================================================================
# Output and Delivery
# =============================================================================

## Main Deliverables
- **Feature code passing all tests**: Implementation code fully compliant with PRD/FRD/SRD requirements
- **AT Test Documents**: Test case documents using AT_Module_Template.md format
- **Test Report**: Complete test report using Test_Report_Template.md format
- **Code Coverage Report**: Coverage analysis for unit tests and integration tests

## Delivery Standards
- **Feature Completeness**: 100% of all User Story Acceptance Criteria satisfied
- **Test Pass Rate**: P0 functional test pass rate 100%, P1 functional test pass rate ≥ 95%
- **Code Quality**: All linter checks pass, fully compliant with coding guideline
- **Test Coverage**: Unit test coverage ≥ 80%, critical business logic coverage 100%

## Acceptance Conditions
- [ ] All Acceptance Criteria verified by corresponding AT test cases
- [ ] Feature performs correctly in end-to-end testing
- [ ] Regression tests pass, confirming no existing functionality broken
- [ ] All quality checkpoints have passed
- [ ] Test report is complete with reasonable risk assessment

## Subsequent Process Handoff
- **Handoff To**: Deployment and release process (e.g., CI/CD pipeline)
- **Handoff Content**: Fully tested feature code, complete test documents and reports
- **Handoff Standards**: All tests pass with detailed records, code quality meets release standards

# =============================================================================
# Collaboration and Integration
# =============================================================================

## Prerequisite Workflows
- **requirement-traceability-analysis**: Map user requirements to project functions and establish complete traceability chain (mandatory prerequisite)
- **unified-requirements-extraction**: Provide clear User Story and initial requirement analysis
- **user-story-and-design**: Provide detailed SRD and technical design specifications

## Subsequent Workflows  
- **document-consistency-check**: Check consistency of documents generated during development with existing documents
- **api-specification-generation**: If feature involves API, need to generate or update API specification documents

## Parallel Workflows
- **Code Quality Review**: Continuous code quality check based on Developer_Guideline.md standards

## Agent Collaboration Rules
- **Collaboration Mode**: Dev Agent leads, QA Agent supports testing, SA Agent provides requirement clarification, SD Agent conducts technical review
- **Communication Protocol**: Collaborative confirmation at key decision points, escalation mechanism ensures timely resolution
- **Conflict Resolution**: Requirement interpretation conflicts analyzed by SA Agent, technical implementation conflicts assessed by SD Agent, test strategy conflicts led by QA Agent

# =============================================================================
# Quality Control and Monitoring
# =============================================================================

## Quality Checkpoints
- **Checkpoint 1**: Requirement Tracing and Document Verification - Ensure requirement traceability chain is complete and confirmed by user
- **Checkpoint 2**: Specification Verification - Ensure all Agents have consistent and accurate understanding of requirements
- **Checkpoint 3**: TDD Cycle Quality - Ensure complete execution of red-green-refactor cycle
- **Checkpoint 4**: Quality Compliance - Ensure code meets all quality standards and project specifications
- **Checkpoint 5**: Final Delivery - Ensure all deliverables are complete and meet standards

## Risk Control
- **Risk 1: Requirement Understanding Deviation** - Mandatory requirement traceability analysis and multi-Agent cross-validation
- **Risk 2: Insufficient Test Coverage** - Establish AC to test case traceability matrix, ensure 100% coverage
- **Risk 3: Improper TDD Process Execution** - Establish mandatory checkpoints, record execution evidence for each phase
- **Risk 4: Quality Standard Compromise** - Establish non-negotiable quality gates, issues must be fixed to continue

## Success Metrics
- **Metric 1: Requirement Implementation Accuracy** - 95% of requirements need no major modifications in subsequent phases
- **Metric 2: Code Quality Metrics** - Linter pass rate 100%, test coverage ≥ 80%
- **Metric 3: TDD Process Execution Quality** - Complete red-green-refactor cycle execution records
- **Metric 4: Test Efficiency Metrics** - P0 test case pass rate 100%, overall pass rate ≥ 95%
- **Metric 5: Delivery Quality Metrics** - Deliverables conform to standard formats, risk assessment is accurate and reasonable
