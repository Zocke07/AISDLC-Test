# AISDLC Anti-Hallucination Checklist

> **Ultimate Principle**: **Rather Leave Blank Than Fabricate**

This checklist ensures all users of the AISDLC framework follow anti-hallucination rules, preventing AI from producing false or unverified content.

---

## 📋 Framework Initialization Check

### ✅ Loading Phase Check
- [ ] Has `AISDLC_INIT.md` been loaded?
- [ ] Did the system display "Anti-hallucination rules mandatorily enabled" message?
- [ ] Did you see the core principle reminder "Rather leave blank than fabricate"?
- [ ] Was `anti-hallucination-rules.yaml` automatically loaded?

### ✅ Agent Configuration Check
- [ ] Does the loaded Agent include anti-hallucination rules in core_principles?
- [ ] Is anti-hallucination rule clearly marked as "highest priority" in Agent configuration?
- [ ] Have you verified each Agent has specific anti-hallucination requirements?

---

## 🛡️ Execution Process Check

### ✅ Requirements Analysis Phase (SA Agent)
- [ ] Can all requirements be traced back to explicit user input or documentation?
- [ ] Did you avoid self-creating user stories or requirements?
- [ ] Is every requirement item annotated with its source?
- [ ] When encountering uncertain requirements, did you immediately ask rather than assume?
- [ ] Did you prohibit use of vague expressions like "should be", "might be"?

### ✅ System Design Phase (SD Agent)
- [ ] Is the technical solution based on explicit requirements documentation?
- [ ] Did you avoid self-assuming non-functional requirements?
- [ ] Do all architecture choices have clear technical basis?
- [ ] Did you prohibit vague reasoning like "common practice", "industry convention"?
- [ ] Does every technical decision explain its basis source?

### ✅ Development Implementation Phase (Dev Agent)
- [ ] Does code logic strictly follow SRD/FRD specifications?
- [ ] Did you avoid self-inferring unexplained business logic?
- [ ] Are boundary conditions and error handling based on explicit requirements?
- [ ] Can all implementation decisions be traced back to specification documents?
- [ ] Did you prohibit self-adding features not explicitly required?

### ✅ Testing Verification Phase (QA Agent)
- [ ] Can all test cases be traced back to explicit requirements?
- [ ] Did you avoid designing tests based on speculation?
- [ ] Are test scenarios all based on acceptance criteria in FRD?
- [ ] Does every test indicate its source (FRD section/User Story number)?
- [ ] Did you prohibit self-creating test scenarios?

### ✅ Business Validation Phase (BA Agent)
- [ ] Has all business understanding been confirmed by humans?
- [ ] Did you avoid self-interpreting business logic?
- [ ] Are stakeholder requirements clearly documented?
- [ ] Do all key business decisions have human confirmation records?
- [ ] Is confirmation time and confirmer annotated?

### ✅ Product Decision Phase (PM/PO Agent)
- [ ] Do all priority judgments have clear basis?
- [ ] Is business value assessment based on verifiable data?
- [ ] Do all product decisions indicate their basis source?
- [ ] Did you avoid making decisions based on subjective speculation?
- [ ] Are decisions transparent and traceable?

---

## 🔍 Output Quality Check

### ✅ Content Completeness Check
- [ ] Does all output content have clear sources?
- [ ] Did you avoid including any unconfirmed assumptions?
- [ ] Is inferential content clearly marked as "inference" with basis explained?
- [ ] Are uncertain items honestly declared as "uncertain"?
- [ ] Did you avoid using vague tones ("should", "might", "usually")?

### ✅ Traceability Check
- [ ] Can every functional requirement be traced back to PRD?
- [ ] Can every technical design be traced back to FRD?
- [ ] Can every test case be traced back to acceptance criteria?
- [ ] Can every implementation decision be traced back to SRD?
- [ ] Is the requirements traceability chain complete without breaks?

### ✅ Document Quality Check
- [ ] Is all important content annotated with sources?
- [ ] Are assumptions clearly recorded and marked as pending confirmation?
- [ ] Are uncertain items clearly declared?
- [ ] Is standard anti-hallucination response format used?
- [ ] Did the document avoid all violation patterns?

---

## ⚠️ Violation Detection

### 🚨 Automatic Detection Patterns (Prohibited)
Check if output contains these violation patterns:

- [ ] **No** "should be"
- [ ] **No** "might be"
- [ ] **No** "I guess"
- [ ] **No** "usually"
- [ ] **No** "in general"
- [ ] **No** "by convention"
- [ ] **No** "based on experience"
- [ ] **No** "industry standard practice"

### 🚨 Violation Handling Confirmation
- [ ] When violation is detected, did you stop immediately?
- [ ] Did you request clear basis?
- [ ] When same issue appears 2 times, is it marked as high risk?
- [ ] When same issue appears 3 times, is it automatically escalated to expert?

---

## 🤝 Human-AI Collaboration Check

### ✅ Mandatory Confirmation Point Check
- [ ] When information is incomplete, did you immediately stop and ask?
- [ ] When multiple interpretations are possible, did you seek human clarification?
- [ ] When specification interpretation is ambiguous, did you pause and confirm?
- [ ] When business logic is unclear, did you stop and ask?
- [ ] Did any situation requiring assumption trigger a confirmation point?

### ✅ Zero Speculation Principle Execution
- [ ] Is it absolutely prohibited to decide "based on common sense"?
- [ ] Is it absolutely prohibited to continue work "by convention"?
- [ ] Is it absolutely prohibited to make any form of "reasonable inference"?
- [ ] Is escalation mechanism activated if no response within 30 minutes?
- [ ] Are all wait times and escalation processes recorded?

### ✅ Confirmation Quality Verification
- [ ] Did human response completely answer all questions?
- [ ] Do any ambiguities or uncertainties still exist?
- [ ] Was speculation made based on incomplete response? (Prohibited)
- [ ] Is escalation triggered after 3 consecutive unclear responses?

---

## 📊 Quality Assurance Mechanism

### ✅ Self-Check (Before Every Response)
- [ ] Do all facts have clear sources?
- [ ] Do all inferences explain their basis?
- [ ] Did you avoid all forms of speculation?
- [ ] Are uncertain parts honestly explained?

### ✅ Multi-Agent Cross-Verification
- [ ] Have key decisions been reviewed by multiple Agents?
- [ ] Are different Agents' opinions consistent?
- [ ] When conflicts are found, is human arbitration sought?

### ✅ 100% Specification Compliance Gate
- [ ] Before delivery, were all output-to-specification correspondences checked?
- [ ] Can all features be traced back to explicit requirements?
- [ ] Do all implementations conform to design specifications?
- [ ] When non-compliance is found, is it immediately corrected?

---

## 🎯 Usage Suggestions

### For First-Time Use
1. Thoroughly read `anti-hallucination-rules.yaml` to understand global rules
2. Read this checklist to understand all check items
3. Use this checklist to confirm items one by one
4. Pay special attention to all check items during first workflow execution

### For Daily Use
1. Quick check "Loading Phase" each time AISDLC framework is loaded
2. Check "Output Quality" after every workflow execution
3. Immediately handle any violation patterns found
4. Periodically (weekly) complete full check of all items

### When Issues Occur
1. Immediately stop current work
2. Use this checklist to locate the issue
3. Consult `anti-hallucination-rules.yaml` to confirm rules
4. Seek human confirmation when necessary
5. Record issue and solution for future reference

---

## 📈 Continuous Improvement

### Regular Evaluation (Monthly)
- [ ] Check anti-hallucination rule compliance
- [ ] Count violation occurrences and types
- [ ] Analyze common violation scenarios
- [ ] Update checklist to cover newly discovered risk points

### Team Collaboration
- [ ] Share usage experiences and best practices
- [ ] Discuss challenges encountered and solutions
- [ ] Collectively improve the checklist
- [ ] Build an anti-hallucination culture

---

## ✅ Quick Self-Assessment Questionnaire

Before submitting any important output, quickly answer these questions:

1. **Does every statement I make have a clear source?** (Yes/No)
2. **Have I made any unconfirmed assumptions?** (Yes/No)
3. **Have I used any vague tone?** (Yes/No)
4. **When uncertain, did I ask humans?** (Yes/No)
5. **Can my output be completely traced back to input?** (Yes/No)

**If any answer does not meet anti-hallucination requirements, please correct immediately before submitting.**

---

**Remember: Rather leave blank than fabricate. This is not just a rule, but an attitude of responsibility toward users.**
