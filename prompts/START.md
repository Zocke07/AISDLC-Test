# AISDLC Quick Start Guide

**Let AI help you complete professional requirements analysis - from idea to development documentation, start using in 2 minutes.**

---

## 🚀 Start in 30 Seconds - Copy and Paste Ready

```
I need to analyze requirements, here are the materials:

[Paste your screenshot description or text requirements here]

Please execute the complete AISDLC requirements analysis process and generate all development documents.
Please ask me for confirmation if you have any questions during the process.
```

**It's that simple!** The system will automatically execute complete requirements analysis and generate PRD, FRD, SRD, User Stories, and API specifications.

---

## 💡 Understand in 2 Minutes - What AISDLC Can Do

### Three Usage Methods

#### Method 1: Complete Process (Recommended for Beginners)
Complete the entire flow from requirements extraction to API specification at once
- **Suitable for**: New projects, complete requirements analysis
- **Time**: 2-4 hours (including human-AI interaction)
- **Output**: PRD, FRD, SRD, User Stories, API Specifications

#### Method 2: Single Workflow (Targeted Tasks)
Execute only specific phase analysis
- **Suitable for**: Already have partial documents, need to supplement specific content
- **Time**: 30-120 minutes
- **Output**: Depends on selected workflow

#### Method 3: Document Check (Quality Assurance)
Check consistency and completeness of existing documents
- **Suitable for**: Already have documents, need to verify quality
- **Time**: 30-90 minutes
- **Output**: Consistency check report + repair suggestions

---

## 🎯 Choose in 5 Minutes - Quick Decision Table

| Your Situation | Recommended Method | Usage Instructions |
|----------------|-------------------|-------------------|
| 🆕 **Complete beginner, have ideas or screenshots** | Complete Process | Directly use the "30-second start" prompt above |
| 💡 **New project, need complete analysis** | Complete Process | Provide screenshots or text requirements, system guides full process |
| 🔄 **Modify existing feature requirements** | Workflow 4 | [Requirements Change Management](workflow-prompts/4-requirements-change/) |
| ✅ **Check document quality and consistency** | Workflow 6 | [Document Consistency Check](workflow-prompts/6-consistency-check/) |
| 🔌 **Need to generate API specifications** | Workflow 5 | [API Specification Generation](workflow-prompts/5-api-specification/) |
| 🎨 **Need frontend-backend interaction design** | Workflow 7 | [Frontend-Backend Interaction Analysis](workflow-prompts/7-interaction-analysis/) |
| 🧪 **Test-driven development** | Workflow 8 | [TDD Development Workflow](workflow-prompts/8-tdd-development/) |
| 📸 **Only have screenshots to analyze** | Workflow 1 | [Requirements Extraction](workflow-prompts/1-requirements-extraction/) |
| 📝 **Verify requirements completeness** | Workflow 2 | [Validation Documentation](workflow-prompts/2-validation-documentation/) |
| 🚀 **Generate User Stories** | Workflow 3 | [User Story Design](workflow-prompts/3-user-story-design/) |

---

## 📖 Complete Process Description

When you use the "Complete Process", the system will execute the following steps in order:

```mermaid
graph LR
    A[Requirements Extraction] --> B[Validation Documentation]
    B --> C[User Story Design]
    C --> D[API Specification Generation]

    A --> E[Requirements Extraction Report]
    B --> F[PRD + FRD]
    C --> G[User Stories + SRD]
    D --> H[API Specification Documents]
```

### What You Will Get

1. **Requirements Extraction Report**
   - Functional requirements identified from screenshots/text
   - Feature priority classification
   - Requirements traceability numbers

2. **PRD (Product Requirements Document)**
   - Sprint goals and scope
   - Key deliverables
   - Risks and dependencies

3. **FRD (Functional Requirements Document)**
   - Detailed functional specifications
   - User Stories (US-XXX format)
   - Acceptance Criteria (AC-XXX-X format)

4. **SRD (System Requirements Document)**
   - System architecture design
   - Database design
   - API design overview

5. **API Specification Document Set**
   - Independent specification file for each API
   - API index and traceability links
   - OpenAPI/Swagger format

---

## 🎨 Three Typical Usage Scenarios

### Scenario A: I Have UI Screenshots

```
I have the following screenshots to analyze:

Screenshot 1: Login page with username/password fields and social login buttons
Screenshot 2: Main page showing product list and shopping cart icon
Screenshot 3: Product details page where you can select specifications and quantity

Please execute complete requirements analysis.
```

### Scenario B: I Have Text Requirements

```
I want to develop an online course management system:
- Teachers can upload courses and manage students
- Students can purchase courses, watch videos, and complete assignments
- Administrators can review courses and manage users

Please execute complete requirements analysis and generate development documents.
```

### Scenario C: I Need to Modify Existing Features

```
I need to modify the existing order management feature:

Existing feature: Users can view order list
New requirement: Add order search and filter functionality (by date, status, amount)

Please analyze the change impact and update related documents.
```
> Use Workflow 4: Requirements Change Management

---

## 🤝 Human-AI Collaboration Tips

AISDLC emphasizes human-AI collaboration and will ask you at key decision points:

### Common Confirmation Points

1. **Input Understanding Confirmation**
   - System will summarize its understanding of requirements
   - You need to confirm if the understanding is correct

2. **Feature Priority Confirmation**
   - P0 (Must Have): Core features
   - P1 (Should Have): Important features
   - P2 (Nice to Have): Bonus features

3. **Technical Decision Confirmation**
   - Architecture choices, database design, etc.
   - System will provide suggestions, you make final decision

4. **Document Content Confirmation**
   - Will ask for confirmation before producing key documents
   - Ensure content matches actual requirements

### Interaction Tips

✅ **Recommended Practices**
- Be honest: If uncertain, say so
- Provide context: Explain who the users are and what the goals are
- Respond promptly: Reply in time when system asks

❌ **Practices to Avoid**
- Too brief: Only answering "yes" or "no"
- Skip confirmations: Wanting to finish quickly and ignoring confirmation points
- Technical anxiety: Don't worry about descriptions not being professional enough

---

## 📚 Advanced Resources

### Learn More

- **[Complete Examples Collection](EXAMPLES.md)** - 10 selected industry scenario examples
- **[Workflow Detailed Descriptions](workflow-prompts/)** - In-depth introduction to 8 individual workflows

### Single Workflow Quick Reference

1. **[Requirements Extraction](workflow-prompts/1-requirements-extraction.md)** - Extract requirements from screenshots/text
2. **[Validation Documentation](workflow-prompts/2-validation-documentation.md)** - Generate PRD/FRD
3. **[User Story Design](workflow-prompts/3-user-story-design.md)** - Generate User Stories and SRD
4. **[Requirements Change Management](workflow-prompts/4-requirements-change.md)** - Handle requirements changes
5. **[API Specification Generation](workflow-prompts/5-api-specification.md)** - Generate API specification documents
6. **[Document Consistency Check](workflow-prompts/6-consistency-check.md)** - Check document quality
7. **[Frontend-Backend Interaction Analysis](workflow-prompts/7-interaction-analysis.md)** - Supplement interaction design
8. **[TDD Development](workflow-prompts/8-tdd-development.md)** - Test-driven development

---

## 💡 Start Now

Choose your situation:

### 🎯 I'm a Beginner
→ Copy the "30-second start" prompt, paste your requirements description, and you can begin!

### 🎯 I Want to See Examples
→ Check the 10 selected scenarios in [EXAMPLES.md](EXAMPLES.md)

### 🎯 I Want to Learn About a Specific Workflow
→ Find the appropriate workflow link from the "Quick Decision Table" above

---

**Remember**: AISDLC is here to help you, no pressure needed. Even with just a vague idea or a simple screenshot, it can help you generate professional requirements analysis documents.
