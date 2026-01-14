# Backend Project Rules Template Documentation

## Overview

This document explains how to use the backend project Rules template system to establish consistent security specifications and development standards for different backend projects. This template system focuses on **security implementation specifications** and **configuration management principles**, ensuring that backend applications meet enterprise-level standards in authentication, data protection, and system security.

## Template Structure

```
ai-sdlc/docs_template/backend/rules/
├── design_account_guidline.md          # Authentication and Account Management Security Specifications
└── secure_code_guidline.md             # Application Security and Configuration Management Specifications
```

## Part One: Authentication and Account Management Specifications

### Core Authentication Strategy (`design_account_guidline.md`)

**Purpose**: Define the architecture design and security implementation standards for authentication systems

**Main Content**:

- **SSO Integration Priority Strategy**: Prioritize enterprise unified single sign-on systems
- **Local Account Implementation Specifications**: Password management standards when SSO cannot be used
- **Security Principle Implementation**: Password hashing, complexity requirements, login lockout mechanisms
- **Configuration Management**: Configurable design for security parameters
- **Compliance Requirements**: Implementation standards conforming to enterprise security policies

**Core Specification Highlights**:

- **CG-SEC-000**: Mandatory SSO integration priority, avoid self-managed passwords
- **CG-SEC-001**: Use bcrypt for password hashing with salt
- **CG-SEC-002**: Password complexity requirements (8+ characters, including three character types)
- **CG-SEC-005**: Login failure lockout mechanism (lockout after 5 failures)
- **CG-SEC-006**: Periodic password change mechanism (90-day mandatory change)
- **CG-SEC-004**: All security parameters must be configurable, hardcoding prohibited

**Applicable Scenarios**:

- Enterprise-level backend application development
- Web services requiring authentication
- API service security implementation
- Authentication services in microservice architectures

## Part Two: Application Security and Configuration Management

### Configuration and Environment Variable Management (`secure_code_guidline.md`)

**Purpose**: Standardize application configuration management and environment variable usage standards

**Main Content**:

- **Configuration Security Principles**: Prohibit hardcoding sensitive information
- **Environment Variable Management**: Configuration methods for external service connections
- **Deployment Flexibility**: Ensure application flexibility across different environments
- **Risk Control**: Avoid security risks caused by hardcoding

**Core Specification Highlights**:

- **CG-SEC-008**: Strictly prohibit hardcoding IP addresses or hostnames in code
- **External Service Connections**: All connection information must be read from configuration files
- **Environment Adaptability**: Ensure application flexibility in different deployment environments
- **Risk Management**: Avoid deployment errors and management chaos caused by hardcoding

**Technical Implementation Example**:

```properties
# Spring Boot application.properties Example
external.service.url=http://api.example.com/v1/data
database.host=localhost
database.port=5432
security.policy.password.expires-after-days=90
security.policy.login.max-failed-attempts=5
```

## How to Use Templates

### 1. Establish Security Specifications for New Projects

1. **Copy Specification Files**: Copy `ai-sdlc/docs_template/backend/rules/` to the new project's `.cursor/rules/` directory
2. **Customize Security Parameters**: Adjust security strategy values according to project requirements
3. **SSO Integration Assessment**: Evaluate whether enterprise SSO systems can be used
4. **Implement Configuration Management**: Establish appropriate configuration file structures

### 2. Security Specification Implementation Guidance

#### SSO Integration Priority Strategy

- **Assessment Phase**: Prioritize evaluating enterprise SSO system availability
- **Responsibility Transfer**: After adopting SSO, transfer password management responsibility to IdP
- **Protocol Implementation**: Securely implement OIDC or SAML protocols
- **Token Verification**: Strictly verify the validity of tokens returned by IdP

#### Local Account System Implementation

- **Password Hashing**: Use bcrypt algorithm for password processing
- **Complexity Check**: Implement password complexity validation logic
- **Lockout Mechanism**: Implement login failure counting and account lockout
- **Periodic Change**: Implement password expiration check and mandatory change

#### Configuration Management Best Practices

- **Environment Separation**: Create independent configuration files for different environments
- **Sensitive Information**: Use environment variables to manage sensitive information
- **Version Control**: Include configuration templates in version control, exclude actual sensitive values
- **Deployment Automation**: Automatically inject environment-specific configurations during deployment

### 3. Specification Implementation Examples

Using a Spring Boot project as an example:

**Security Configuration Example**:

```java
@Configuration
@EnableWebSecurity
public class SecurityConfig {
    
    @Value("${security.policy.login.max-failed-attempts:5}")
    private int maxFailedAttempts;
    
    @Value("${security.policy.password.expires-after-days:90}")
    private int passwordExpiresAfterDays;
    
    // Implement security configuration
}
```

**Configuration File Example**:

```properties
# application.properties
security.policy.password.expires-after-days=90
security.policy.login.max-failed-attempts=5
external.service.url=${EXTERNAL_SERVICE_URL:http://localhost:8080}
database.url=${DATABASE_URL:jdbc:postgresql://localhost:5432/mydb}
```

### 4. Maintenance and Updates

- **Regular Security Audits**: Periodically check the implementation status of security specifications
- **Version Control**: Include security specifications in version control to ensure team synchronization
- **Compliance Checks**: Establish automated checking mechanisms to ensure code conforms to security specifications
- **Team Training**: Ensure the development team understands and follows security specifications

## Template Features

### Enterprise-Level Security Standards

Each specification is designed based on enterprise-level security requirements:

- **Mandatory Specifications**: Specifications marked as [Mandatory] must be strictly followed
- **Recommended Specifications**: Specifications marked as [Recommended] can be adjusted according to project needs
- **Compliance-Oriented**: Ensure implementation conforms to enterprise security policy requirements
- **Risk Control**: Clearly identify and prevent security risks

### Technology Stack Adaptability

- **Multi-Framework Support**: Applicable to Spring Boot, Node.js, Python Django, etc.
- **Database Flexibility**: Supports various relational and NoSQL databases
- **Authentication Solutions**: Supports multiple authentication frameworks and protocols
- **Deployment Environments**: Adapts to different cloud and local deployment needs

### Implementation Guidance Completeness

- **Concrete Examples**: Provides actual code examples and configuration templates
- **Risk Explanations**: Detailed explanations of risks and consequences of non-compliance
- **Best Practices**: Provides industry-recognized security implementation best practices
- **Checklists**: Includes verification checklist items after implementation completion

## Best Practices

1. **Security First**: Establish security specifications early in the project to avoid later refactoring
2. **Team Consensus**: Ensure the entire development team understands and follows security specifications
3. **Automated Checks**: Integrate static code analysis tools to automatically check security specification compliance
4. **Regular Audits**: Conduct regular security audits and specification updates
5. **Document Synchronization**: Keep security specification documents synchronized with actual implementation
6. **Continuous Improvement**: Continuously improve specifications based on evolving security threats and industry best practices

## Important Notes

1. **Specification Mandatory Nature**: Specifications marked [Mandatory] must be strictly followed without compromise
2. **Security Priority**: Security considerations should take precedence over development convenience
3. **Compliance Requirements**: Ensure implementation conforms to relevant regulations and enterprise policy requirements
4. **Risk Assessment**: A thorough security risk assessment must be conducted before adjusting specifications
5. **Team Collaboration**: The establishment and execution of security specifications requires participation from the entire development team

## Related Resources

- **Enterprise Security Policies**: Reference company-wide security policy documents
- **Technical Documentation**: Security implementation documentation for related technical frameworks
- **Compliance Standards**: Related industry compliance standards and regulatory requirements
- **Best Practices**: Industry security implementation best practice guides

---

By using this security specification template system, you can ensure that backend projects meet enterprise-level standards in authentication, data protection, and system security, while providing clear implementation guidance and best practice recommendations. Each specification includes detailed implementation requirements and examples, enabling development teams to quickly build backend applications that conform to security standards.
