# Frontend Project Rules Template Guide

## Overview

This document explains how to use the Frontend Project Rules template system to establish consistent development standards and workflows for different frontend projects. The template system is divided into two main parts: **MCP Rules** and **Project Rules**, which can be customized according to project requirements.

## Template Structure

```
ai-sdlc/docs_template/frontend/rules/
├── mcp-rules/                              # MCP tool-related rule templates
│   ├── figma-mcp-template.mdc             # Figma MCP reading rules template
│   └── playwright-ui-testing-template.mdc # Playwright UI testing workflow template
└── project-rules/                          # Project-specific rule templates
    ├── 01-project-overview-template.mdc    # Project overview template
    ├── 02-components-template.mdc          # Component system template
    ├── 03-authentication-template.mdc     # Authentication system template
    ├── 04-styling-template.mdc            # Styling system template
    └── 05-data-handling-template.mdc      # Data handling and API template
```

## Part 1: MCP Rules

MCP Rules are related to Model Context Protocol tools. These rules are relatively fixed and applicable to all projects using the corresponding MCP tools.

### 1. Figma MCP Reading Rules (`figma-mcp-template.mdc`)

**Purpose**: Define standard processes and formats for reading design files through Figma MCP

**Main Content**:

- Standard Prompt format and query methods
- Frame information analysis requirements (Frame ID, Frame Name, complete link, interaction relationships)
- Standard response format specifications
- Scope control and data quality requirements
- Quality assurance checklists and validation methods
- Tool usage instructions (MCP calling methods, parameter parsing)

**Key Completion Notes**:

- Provide project-specific naming format examples
- Frame naming conventions and storage paths can be adjusted
- Include complete quality check workflow

**When to Use**: When the project needs to read design data from Figma

### 2. Playwright UI Testing Workflow (`playwright-ui-testing-template.mdc`)

**Purpose**: Define standard workflow for executing automated UI testing using Playwright MCP

**Main Content**:

- Workflow execution guidelines (10 core principles)
- BDD test step serialization (Given/When/Then/Teardown)
- Data structure standards (testId, meta, browser, steps)
- To-execute list format
- Result recording and reporting format (record_step, summarize_results)
- Error handling mechanism and interruption handling

**Key Completion Notes**:

- Test case ID and title format can be customized
- Browser configuration can be adjusted according to project requirements
- Step descriptions and expected results format can be adjusted

**When to Use**: When the project needs to implement automated UI testing

## Part 2: Project Rules

Project Rules are related to project structure, tech stack, and business logic, and need to be customized according to specific projects.

### 1. Project Overview (`01-project-overview-template.mdc`)

**Purpose**: Define the overall architecture, directory structure, and routing design of the project

**Main Content**:

- Project basic information (name, description, tech stack)
- Project architecture description (front-back separation, multi-system architecture, etc.)
- Directory structure design and functional features
- Routing design and navigation mechanism (multi-layer routing, domain rewriting, etc.)
- Development workflow standards and document management
- Tech stack description and deployment environment
- Revision history records

**Key Completion Notes**:

- Detailed completion guidance and examples provided
- Support for single-system and multi-system architecture adjustments
- Include complete tech stack configuration instructions
- Provide revision history management format

**Covered Major Areas**:

- Project architecture design principles
- Directory organization standards
- Routing and navigation mechanisms
- Development workflow standardization

### 2. Component System (`02-components-template.mdc`)

**Purpose**: Standardize component organization, naming, and usage

**Main Content**:

- UI component placement and naming conventions
- Component folder structure and organization principles
- Navigation, forms, authentication, functional component classification
- Media playback, icon, table component management
- Page-specific components and Skeleton component rules
- Component folder rules and best practices

**Key Completion Notes**:

- Applicable to different UI frameworks (React, Vue, Angular)
- Provide specific naming format and path examples
- Include detailed guidance on component classification and organization
- Support component management for different project complexities

**Covered Major Areas**:

- Component classification and organization principles
- Naming conventions and best practices
- Reusability and maintainability considerations
- Page-specific component management

### 3. Authentication System (`03-authentication-template.mdc`)

**Purpose**: Define authentication architecture and implementation approach

**Main Content**:

- Core authentication files and related components
- Route protection and authentication page organization
- Architectural features
- Usage in pages and components
- Custom Hook usage (for React)
- Environment configuration and security considerations

**Key Completion Notes**:

- Support for multiple authentication frameworks (NextAuth.js, Auth0, Firebase Auth, etc.)
- Applicable to authentication patterns for different frontend frameworks
- Include authentication architecture for single and multi-system
- Provide complete security configuration guidance

**Covered Major Areas**:

- Authentication architecture design
- Session and state management
- Security considerations
- User experience optimization

### 4. Styling System (`04-styling-template.mdc`)

**Purpose**: Standardize style organization and management

**Main Content**:

- Main style files and style patterns
- Component styles and theme system
- Responsive design strategy
- Style file structure and naming conventions
- Style best practices
- Custom styles and component-specific styles

**Key Completion Notes**:

- Support for multiple CSS frameworks (Tailwind CSS, Bootstrap, etc.)
- Provide theme system and responsive design guidance
- Include style organization and naming conventions
- Applicable to different style architecture patterns

**Covered Major Areas**:

- Style architecture and organization
- Theme and design system
- Responsive design principles
- Performance and maintainability considerations

### 5. Data Handling and API (`05-data-handling-template.mdc`)

**Purpose**: Define standards for data fetching, processing, and API integration

**Main Content**:

- Server operations and API route organization
- Data validation and type definitions
- Environment variables and API version configuration
- API interface design (unified calling pattern, Mock Data pattern)
- Coding Style specifications (TypeScript, API functions, Server Actions)
- Form submission logic standards and state management
- API security considerations

**Key Completion Notes**:

- Applicable to multiple frontend frameworks (Next.js, Vue.js, React, etc.)
- Support for different state management and validation tools
- Provide complete Mock Data development pattern
- Include detailed coding standards and best practices
- Emphasize flexibility and adaptability of specifications

**Covered Major Areas**:

- API design and integration patterns
- Data validation and error handling
- Mock Data development pattern
- Form submission and state management

## How to Use Templates

### 1. Create Rules for New Project

1. **Copy template directory**: Copy `ai-sdlc/docs_template/frontend/rules/` to the new project's `.cursor/rules/` directory
2. **Rename files**: Remove the `-template` suffix, e.g., `figma-mcp-template.mdc` → `figma-mcp.mdc`
3. **Customize MCP Rules**: Adjust corresponding rules according to MCP tools actually used in the project
4. **Customize Project Rules**: Fill in specific content according to the project's tech stack, architecture, and business requirements

### 2. Customization Guidelines

#### MCP Rules Customization

- **Keep core logic unchanged**: The basic workflow of MCP tools should remain consistent
- **Adjust project-specific content**: Such as Frame naming format, screenshot storage paths, test case formats, etc.
- **Remove unneeded tools**: If the project doesn't use a certain MCP tool, you can remove the corresponding rule file

#### Project Rules Customization

- **Tech stack replacement**: Replace placeholders like `[Tech Framework]`, `[UI Framework]` in the template with actual technologies used
- **Structure adjustment**: Adjust template content according to the project's actual directory structure and organization
- **Business logic**: Add project-specific business logic and architectural design
- **Naming conventions**: Unify the project's naming conventions and coding style

### 3. Template Filling Example

Using `02-components-template.mdc` as an example:

**Template Content**:

```
This application uses the following main component types:

- Basic UI components are located in the `[Basic Component Directory]` directory, based on [UI Framework].
- [Authentication Component Directory] - [Authentication Component Collection]
  - `[Login Component]` - [Login Component Function]
```

**Filled with Actual Content**:

```
This application uses the following main component types:

- Basic UI components are located in the `@/components/ui` directory, based on shadcn/ui.
- `src/components/auth` - Authentication-related component collection
  - `login-form.tsx` - Login form component
```

### 4. Maintenance and Updates

- **Regular review**: Regularly check whether Rules need updates as the project evolves
- **Version control**: Include Rules files in version control to ensure team synchronization
- **Document synchronization**: Update corresponding Rules files when code architecture changes
- **Team collaboration**: Ensure all team members understand and follow Rules specifications

## Template Features

### Detailed Completion Guidance

Each template includes rich `_Completion Notes:..._` guidance, providing:

- Specific technical options and examples
- Detailed explanations of placeholders `[Variable Name]`
- Adaptation suggestions for different project architectures
- Optional section and removal condition explanations

### Tech Stack Adaptability

- **Multi-framework support**: Applicable to React, Vue, Angular, Next.js, etc.
- **Tool selection flexibility**: Support for various UI libraries, state management, authentication solutions
- **Architecture patterns**: Cover single-system, multi-system, micro-frontend architectures
- **Deployment environments**: Adapt to different development and deployment requirements

### Specification Flexibility

- **Recommendations not mandates**: Provide best practice suggestions but emphasize adaptability to team needs
- **Modular design**: Can selectively adopt partial rules
- **Extensibility**: Easy to extend and modify as the project evolves

## Best Practices

1. **Progressive adoption**: Don't need to implement all Rules at once, can introduce gradually based on project needs
2. **Team consensus**: Ensure team members reach consensus before adopting Rules
3. **Continuous improvement**: Continuously optimize and improve Rules content based on actual usage experience
4. **Tool integration**: Integrate Rules with linting tools, CI/CD processes to ensure automated execution
5. **Documentation**: Keep Rules documentation clear and complete for easy understanding and compliance by new members
6. **Regular review**: Regularly review and update Rules to ensure synchronization with project evolution

## Notes

1. **Specification flexibility**: These templates provide a framework for development standards; specific coding styles and implementation details should be adjusted according to actual project requirements
2. **Technical adaptation**: When filling in, select tech stack suitable for the project, no need to forcibly use all options in the template
3. **Team collaboration**: The formulation and execution of specifications require participation and consensus of the entire development team
4. **Continuous evolution**: Rules should continuously evolve with project development and technology updates

---

By using this template system, you can ensure consistency in development standards, workflows, and code quality across different frontend projects, while maintaining sufficient flexibility to adapt to various tech stacks and business requirements. Each template includes detailed completion guidance, enabling teams to quickly establish development standards that match project characteristics.
