# Development Security Specification: User Account and Password Principle Implementation

**Version**: 3.0
**Date**: 2025-09-04
**Scope**: Code implementation for identity authentication and account management modules.

## 1. Core Authentication Strategy

### CG-SEC-000: [Mandatory] Prioritize SSO Integration

- **Specification**:
  1.  **Priority**: The system **must** prioritize evaluating and integrating the company's unified Single Sign-On (SSO) system.
  2.  **Responsibility Transfer**: Once SSO adoption is confirmed, this application **should not** store or manage user passwords itself. All password-related security principles (including password complexity, change cycle, login failure lockout) will be uniformly handled by the SSO Identity Provider (IdP).
  3.  **Compliance Recognition**: After successful integration with the company's SSO system, it is **considered compliant** with the requirements of `CG-SEC-001`, `CG-SEC-002`, `CG-SEC-005`, `CG-SEC-006`.

- **SSO Integration Security Requirements**:
  - The application's responsibility shifts to **securely implementing SSO protocols** (such as OIDC or SAML).
  - Must strictly validate the signature and validity of Tokens or Assertions returned from the IdP.
  - Must correctly handle the logout process to ensure both local Session and IdP Session can be effectively logged out.

## 2. Local Account Password Implementation Guidelines

**Note: The specifications in this section only apply to scenarios where security review approval has been obtained, and it has been determined that SSO will not be used and a local account system must be implemented.**

### CG-SEC-001: [Mandatory] Passwords Must Be Hashed with Salt (bcrypt)
- **Specification**: Must use the **bcrypt** algorithm to store passwords. Storing plaintext or using MD5/SHA-1 is strictly prohibited.

### CG-SEC-002: [Mandatory] New Passwords Must Meet Complexity Requirements
- **Specification**:
  1.  Minimum length: 8 characters.
  2.  Must contain at least three character types: uppercase letters, lowercase letters, numbers, special symbols.

### CG-SEC-005: [Mandatory] Implement Login Failure Lockout Mechanism
- **Specification**:
  1.  When a user fails to log in, the `failedLoginAttempts` counter **must** be incremented.
  2.  When the counter reaches **5**, the `isLocked` flag **must** be set to `true`.
  3.  When the user successfully logs in, the `failedLoginAttempts` counter **must** be reset to 0.

### CG-SEC-006: [Recommended] Implement Periodic Password Change Mechanism
- **Specification**:
  1.  After a user successfully authenticates their password, **must** check the difference between the current time and the `passwordLastChanged` time.
  2.  If the difference is **greater than 90 days**, reject that login request and force the user to change their password.

### CG-SEC-004: [Mandatory] All Principle Thresholds Must Be Configurable
- **Specification**: All policy values **must not** be hard-coded in the code.
- The following values **must** be defined in configuration files (`application.properties` or `config.yml`):
  - `security.policy.password.expires-after-days=90`
  - `security.policy.login.max-failed-attempts=5`
