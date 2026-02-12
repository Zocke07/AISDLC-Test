# Docs (Documents) - [Project Related]

Docs are the core deliverables and context of the project. All development processes revolve around a series of standardized documents, which serve as the foundation for communication and handover between Agents.

This directory provides recommended standard document templates for the AISDLC framework.

## Main Document Flow

According to the [AISDLC Framework](../README.md), the main document flow is as follows:

1.  **PRD (Product Requirements Document):** Produced by PM/PO, describes the product's business requirements and goals.
2.  **FRD (Functional Requirements Document):** Written by SA based on PRD, refined into specific User Stories and functional specifications. Only the latest version is kept to reflect current requirements.
3.  **SRD (System Requirements Document):** Written by SD based on FRD, contains technical implementation details such as Use Cases, API Schema, database structures, etc., serving as the basis for development and testing.

This document-centric approach ensures that every stage of the development process has clear records and basis, from `DESIGN` -> `IMPLEMENT` -> `TEST` -> `MAINTAIN`.

---

# Document Template Usage Guide

## 1. System Overview

These document templates aim to establish a complete, traceable software development documentation system covering requirements, design, development, testing, and operations. Its core traceability chain ensures requirements are implemented and verified:

```
User Story → Acceptance Criteria → Acceptance Test
```

This system covers not only core development processes but also standardized guidelines for development and operations to ensure team collaboration consistency and project quality.

## 2. Document Types, Purposes, and Timing

### Core Deliverables

| Document Type | Purpose | Timing | Owner Agent(s) | Relationship | Template |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **PRD** | Define Sprint goals, scope, and deliverables. | At the start of each Sprint. | `PM/PO` | Drives FRD creation and scope division. | [PRD Template](./prd/PRD_Sprint_Template.md) |
| **FRD** | Define detailed functional requirements, User Stories and acceptance criteria; core domain knowledge. | Requirements analysis phase, continuously updated as features evolve. | `SA`, `PM/PO` | Inherits from PRD, referenced by SRD and AT. | [FRD Template](./frd/FRD_Module_Template.md) |
| **SRD** | Define technical implementation specifications including architecture, API, data models, etc. | Technical design phase, when FRD requirements are clear. | `SD`, `Frontend/Backend Developer` | Designed based on FRD, guides development implementation. | [SRD Template](./srd/SRD_Module_Template.md) |
| **API Specification** | Detailed RESTful API interface specification document, **mandatory when system has APIs**. | System design phase, must be produced when SRD contains API design. | `SD`, `Backend Developer` | Provides complete API authentication, parameters, response format specifications. | [API Specification Template](./srd/API_Specification_Template.md) |
| **AT** | Convert FRD acceptance criteria into executable test cases. | Test design phase, synchronized with FRD/SRD. | `Tester/QA` | Directly corresponds to Acceptance Criteria in FRD. | [AT Template](./tests/AT_Module_Template.md) |
| **Test Report** | Record Sprint test results, defects, and risk assessment. | After each Sprint test cycle ends. | `Tester/QA` | Summarizes AT execution status, provides decision basis for PRD. | [Test Report Template](./tests/Test_Report_Template.md) |

### Supporting Guidelines

| Guide Type | Purpose | Timing | Owner Agent(s) | Relationship | Template |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Developer Guideline** | Provide development team coding standards, Git workflow, testing and documentation standards. | Established at project startup, as team's shared guidelines. | `SD`, `Frontend/Backend Developer` | Provides quality standards for SRD implementation. | [Developer Guideline](./Developer_Guideline.md) |
| **Operations Guide** | Provide system deployment, monitoring, backup, and troubleshooting operational guidance. | Prepared before system launch, continuously updated with operational experience. | `Frontend/Backend Developer`, `SD` | Describes how to deploy and maintain systems designed in SRD. | [Operations Guide](./Operations_Guide.md) |

## 3. Document Relationship Flow

```mermaid
graph TD
    subgraph "Planning & Requirements"
        PRD("PRD - Sprint Requirements") --> FRD("FRD - Functional Requirements")
    end

    subgraph "Design & Development"
        FRD --> SRD("SRD - System Requirements")
        SRD --> APISpec("API Specification")
        APISpec --> Code("Source Code Implementation")
        DevGuide("Developer Guideline") -.-> Code
    end

    subgraph "Testing & Validation"
        FRD --> AT("AT - Acceptance Test")
        Code --> AT
        AT --> TestReport("Test Report")
    end
    
    subgraph "Deployment & Operations"
        Code --> Deploy("Deployment")
        OpsGuide("Operations Guide") -.-> Deploy
        Deploy --> Monitoring("Monitoring & Maintenance")
    end

    TestReport --> PRD
```

## 4. Recommended Directory Structure

```
project_docs/
├── prd/                    # Sprint-level requirements
│   └── PRD_Sprint01_2024-01-01.md
├── frd/                    # Functional requirements (Domain Knowledge)
│   └── FRD_UserAuthentication.md
├── srd/                    # System design
│   ├── SRD_UserAuthentication.md
│   └── api/                # API specification document directory (mandatory when APIs exist)
│       ├── API_Index.md    # API index and navigation
│       ├── API_UserAuth_Login.md
│       ├── API_UserAuth_Logout.md
│       └── API_UserAuth_Register.md
├── tests/                  # Testing related
│   ├── AT_UserAuthentication.md
│   └── Test_Report_Sprint01.md
├── guidelines/             # Development and operations guidelines
│   ├── Developer_Guideline.md
│   └── Operations_Guide.md
└── architecture.md         # Overall architecture
```

## 5. Numbering and Reference Standards

### Numbering Format
- **User Story**: `US-[three digits]` (e.g., `US-001`)
- **Acceptance Criteria**: `AC-[US number]-[sequence]` (e.g., `AC-001-1`)
- **Acceptance Test**: `AT-[US number]-[sequence]` (e.g., `AT-001-01`)

### Cross-Document References
Maintain single source of truth, use Markdown internal links for references, do not copy content.
- **PRD references FRD**: `[US-001]: User Login Feature -> [Detailed Requirements](../frd/FRD_UserAuth.md#us-001)`
- **FRD references SRD/API Spec/AT**: `Technical Design: [SRD Specification](../srd/SRD_UserAuth.md#api-design)` / `API Spec: [Login API](../srd/api/API_UserAuth_Login.md)` / `Test Case: [Login Test](../tests/AT_UserAuth.md#at-001-01)`
- **AT references FRD**: `Corresponding User Story: [US-001](../frd/FRD_UserAuth.md#us-001)`
- **API Spec references SRD/FRD**: `System Design: [SRD Document](../SRD_UserAuth.md#api-design)` / `Requirement Source: [US-001](../../frd/FRD_UserAuth.md#us-001)`

## 6. Best Practices

- **Single Source of Truth**: User Story and AC are only defined in FRD, other documents reference via links.
- **Timely Updates**: When requirements or design changes, immediately update corresponding FRD, SRD, and API specifications.
- **Version Control**: Use Git to track all document changes, record important changes in revision history.
- **Document Review**: Establish review processes for PRD (PO), FRD (PO+Tech Lead), SRD (Technical Team), API Spec (SD+Backend Dev), AT (QA Team).
- **Mandatory API Specification**: When system contains APIs, must use [API Specification Generation Workflow](../workflow/api-specification-generation.md) to ensure complete documentation.
- **Progressive Approach**: Early project phases (MVP) can focus on core documents (PRD, FRD, SRD), but API specifications must be completed simultaneously; gradually complete all supporting documents as project matures.