# Frontend Project Rules Template Documentation

## Overview

This document explains how to use the frontend project Rules template system to establish consistent development specifications and workflows for different frontend projects. This template system is divided into two parts: **MCP Rules** and **Project Rules**, which can be customized according to project requirements.

## Template Structure

```
ai-sdlc/docs_template/frontend/rules/
├── mcp-rules/                              # MCP tool related rule templates
│   ├── figma-mcp-template.mdc             # Figma MCP reading rules template
│   └── playwright-ui-testing-template.mdc # Playwright UI testing workflow template
└── project-rules/                          # Project-specific rule templates
    ├── 01-project-overview-template.mdc    # Project overview template
    ├── 02-components-template.mdc          # Component system template
    ├── 03-authentication-template.mdc     # Authentication system template
    ├── 04-styling-template.mdc            # Styling system template
    └── 05-data-handling-template.mdc      # Data handling and API template
```

## Part One: MCP Rules

MCP Rules are rules related to Model Context Protocol tools. These rules are relatively fixed and apply to all projects using the corresponding MCP tools.

### 1. Figma MCP Reading Rules (`figma-mcp-template.mdc`)

**Purpose**: Define standard processes and formats for reading design drafts through Figma MCP

**Main Content**:

- Standard Prompt formats and query methods
- Frame information analysis requirements (Frame ID, Frame Name, complete links, interaction relationships)
- Standard response format specifications
- Scope control and data quality requirements
- Quality assurance checklists and verification methods
- Tool usage instructions (MCP invocation methods, parameter parsing)

**Filling Instructions Highlights**:

- Provide project-specific naming format examples
- Adjustable Frame naming conventions and storage paths
- Includes complete quality checking process

**When to Use**: When the project needs to read design data from Figma

### 2. Playwright UI Testing Workflow (`playwright-ui-testing-template.mdc`)

**Purpose**: Define standard processes for automated UI testing using Playwright MCP

**Main Content**:

- Process execution guidelines (10 core principles)
- BDD test step serialization (Given/When/Then/Teardown)
- Data structure standards (testId, meta, browser, steps)
- Pending execution list format
- Result recording and reporting format (record_step, summarize_results)
- Error handling mechanisms and interruption handling

**Filling Instructions Highlights**:

- Test case ID and title formats are customizable
- Browser configuration can be adjusted according to project requirements
- Step descriptions and expected result formats are adjustable

**When to Use**: When the project needs to implement automated UI testing

## Part Two: Project Rules

Project Rules are rules related to project structure, technology stack, and business logic, requiring customization based on specific projects.

### 1. Project Overview (`01-project-overview-template.mdc`)

**Purpose**: Define the overall architecture, directory structure, and routing design of the project

**Main Content**:

- Project basic information (name, description, technology stack)
- Project architecture description (frontend/backend separation, multi-system architecture, etc.)
- Directory structure design and feature characteristics
- Routing design and navigation mechanisms (multi-layer routing, domain rewriting, etc.)
- Development process specifications and document management
- Technology stack description and deployment environment
- Revision history records

**Filling Instructions Highlights**:

- Detailed filling guidance and examples provided
- Supports single-system and multi-system architecture adjustments
- Includes complete technology stack configuration instructions
- Provides revision history management format

**Major Directions Covered**:

- Project architecture design principles
- Directory organization standards
- Routing and navigation mechanisms
- Development process standardization

### 2. Component System (`02-components-template.mdc`)

**Purpose**: Standardize the organization, naming, and usage of components

**Main Content**:

- UI component placement and naming conventions
- Component folder structure and organization principles
- Navigation, form, authentication, functional component classification
- Media playback, icon, table component management
- Specific page component and Skeleton component rules
- Component folder rules and best practices

**Filling Instructions Highlights**:

- Applicable to different UI frameworks (React, Vue, Angular)
- Provides specific naming formats and path examples
- Includes detailed guidance on component classification and organization
- Supports component management for different project complexities

**Major Directions Covered**:

- Component classification and organization principles
- Naming conventions and best practices
- Reusability and maintainability considerations
- Specific page component management

### 3. Authentication System (`03-authentication-template.mdc`)

**Purpose**: Define the architecture and implementation of authentication

**Main Content**:

- Core authentication files and related components
- Route protection and authentication page organization
- Architecture features
- Usage in pages and components
- Custom Hook usage (for React)
- Environment configuration and security considerations

**Filling Instructions Highlights**:

- Supports multiple authentication frameworks (NextAuth.js, Auth0, Firebase Auth, etc.)
- Applicable to authentication patterns for different frontend frameworks
- Includes single-system and multi-system authentication architectures
- Provides complete security configuration guidance

**Major Directions Covered**:

- Authentication architecture design
- Session and state management
- Security considerations
- User experience optimization

### 4. Styling System (`04-styling-template.mdc`)

**Purpose**: Standardize the organization and management of styles

**Main Content**:

- Main style files and style patterns
- Component styles and theme systems
- Responsive design strategies
- Style file structure and naming conventions
- Styling best practices
- Custom styles and component-specific styles

**Filling Instructions Highlights**:

- Supports multiple CSS frameworks (Tailwind CSS, Bootstrap, etc.)
- Provides theme system and responsive design guidance
- Includes style organization and naming conventions
- Applicable to different styling architecture patterns

**Major Directions Covered**:

- Style architecture and organization
- Theme and design systems
- Responsive design principles
- Performance and maintainability considerations

### 5. Data Handling and API (`05-data-handling-template.mdc`)

**Purpose**: Define specifications for data fetching, processing, and API integration

**Main Content**:

- Server operations and API route organization
- Data validation and type definitions
- Environment variables and API version configuration
- API interface design (unified calling patterns, Mock Data patterns)
- Coding Style specifications (TypeScript, API functions, Server Actions)
- Form submission logic specifications and state management
- API security considerations

**Filling Instructions Highlights**:

- Applicable to multiple frontend frameworks (Next.js, Vue.js, React, etc.)
- Supports different state management and validation tools
- Provides complete Mock Data development pattern
- Includes detailed coding specifications and best practices
- Emphasizes specification adjustability and flexibility

**Major Directions Covered**:

- API design and integration patterns
- Data validation and error handling
- Mock Data development pattern
- Form submission and state management

## How to Use Templates

### 1. Create Rules for New Projects

1. **Copy Template Directory**: Copy `ai-sdlc/docs_template/frontend/rules/` to the new project's `.cursor/rules/` directory
2. **Rename Files**: Remove the `-template` suffix, e.g., `figma-mcp-template.mdc` → `figma-mcp.mdc`
3. **Customize MCP Rules**: Adjust corresponding rules according to the MCP tools actually used by the project
4. **Customize Project Rules**: Fill in specific content according to the project's technology stack, architecture, and business requirements

### 2. Customization Guidelines

#### MCP Rules Customization

- **Keep Core Logic Unchanged**: Basic workflows for MCP tools should remain consistent
- **Adjust Project-Specific Content**: Such as Frame naming formats, screenshot storage paths, test case formats, etc.
- **Remove Unnecessary Tools**: If the project doesn't use a certain MCP tool, the corresponding rule file can be removed

#### Project Rules Customization

- **Technology Stack Replacement**: Replace placeholders like `[Technology Framework]`, `[UI Framework]` with actual technologies used
- **Structure Adjustment**: Adjust template content according to the project's actual directory structure and organization
- **Business Logic**: Add project-specific business logic and architecture design
- **Naming Conventions**: Unify project naming conventions and coding styles

### 3. Template Fill-in Examples

Using `02-components-template.mdc` as an example:

**Template Content**:

```
This application uses the following main component types:

- Basic UI components are located in the `[Base Components Directory]` directory, based on [UI Framework].
- [Authentication Component Directory] - [Authentication Related Component Collection]
  - `[Login Component]` - [Login Component Function]
```

**Filled with Actual Content**:

```
This application uses the following main component types:

- Basic UI components are located in the `@/components/ui` directory, based on shadcn/ui.
- `src/components/auth` - Authentication related component collection
  - `login-form.tsx` - Login form component
```

### 4. Maintenance and Updates

- **Regular Checks**: As the project develops, regularly check if Rules need updates
- **Version Control**: Include Rules files in version control to ensure team synchronization
- **Document Synchronization**: When code architecture changes, synchronize updates to corresponding Rules files
- **Team Collaboration**: Ensure all team members understand and follow Rules conventions

## Template Features

### Detailed Filling Guidance

Each template contains rich `_Filling Instructions:..._` guidance, providing:

- Specific technical options and examples
- Detailed explanations of placeholder `[Variable Names]`
- Adaptation suggestions for different project architectures
- Optional section and removal condition explanations

### Technology Stack Adaptability

- **Multi-Framework Support**: Applicable to React, Vue, Angular, Next.js, etc.
- **Tool Selection Flexibility**: Supports various UI libraries, state management, authentication solutions
- **Architecture Patterns**: Covers single-system, multi-system, micro-frontend architectures
- **Deployment Environments**: Adapts to different development and deployment needs

### Specification Flexibility

- **Suggestions Not Mandates**: Provides best practice suggestions, but emphasizes adjustability based on team needs
- **Modular Design**: Can selectively adopt partial rules
- **Extensibility**: Easy to extend and modify according to project development

## Best Practices

1. **Progressive Adoption**: No need to implement all Rules at once; gradually introduce based on project needs
2. **Team Consensus**: Before adopting Rules, ensure team members reach consensus
3. **Continuous Improvement**: Continuously optimize and improve Rules content based on actual usage experience
4. **Tool Integration**: Integrate Rules with linting tools and CI/CD processes to ensure automated execution
5. **Documentation**: Keep Rules files clear and complete for easy understanding by new members
6. **Regular Review**: Periodically review and update Rules to stay synchronized with project development

## Important Notes

1. **Specification Flexibility**: These templates provide a framework for development specifications; specific coding styles and implementation details should be adjusted according to actual project requirements
2. **Technology Adaptation**: When filling in, choose technology stacks suitable for the project; not all options in the template need to be used
3. **Team Collaboration**: The establishment and execution of specifications requires participation and consensus from the entire development team
4. **Continuous Evolution**: Rules should continuously evolve with project development and technology updates

---

By using this template system, you can ensure that different frontend projects maintain consistency in development specifications, workflows, and code quality, while having sufficient flexibility to adapt to various technology stacks and business requirements. Each template includes detailed filling guidance, enabling teams to quickly establish development specifications that match project characteristics.
