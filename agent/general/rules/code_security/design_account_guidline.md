# Development Security Guidelines: User Account and Password Policy Implementation

**Version**: 3.0
**Date**: 2025-09-04
**Scope**: Code implementation for authentication and account management modules.

## 1. Core Authentication Strategy

### CG-SEC-000: [Mandatory] Prioritize SSO Integration

- **Guidelines**:
  1.  **Priority**: The system **must** prioritize evaluating and integrating the company's unified Single Sign-On (SSO) system.
  2.  **Responsibility Transfer**: Once SSO implementation is confirmed, the application **should not** store or manage user passwords independently. All password-related security policies (including password complexity, change cycles, and login failure lockout) will be uniformly managed by the SSO Identity Provider (IdP).
  3.  **Compliance Recognition**: After successful integration with the company SSO system, it is **considered compliant** with the requirements of `CG-SEC-001`, `CG-SEC-002`, `CG-SEC-005`, and `CG-SEC-006`.

- **SSO Integration Security Requirements**:
  - The application's responsibility shifts to **securely implementing SSO protocols** (such as OIDC or SAML).
  - Must strictly validate the signature and validity of Tokens or Assertions returned from the IdP.
  - Must properly handle the logout process, ensuring both local Session and IdP Session can be effectively logged out.

## 2. Local Account Implementation Guideline

**Note: The guidelines in this section only apply to scenarios where security audit approval has been obtained, and a local account system must be implemented instead of using SSO.**

### CG-SEC-001: [Mandatory] Passwords Must Be Hashed and Salted (bcrypt)
- **Guideline**: Must use the **bcrypt** algorithm to store passwords. Storing plaintext or using MD5/SHA-1 is strictly prohibited.

### CG-SEC-002: [Mandatory] New Passwords Must Meet Complexity Requirements
- **Guidelines**:
  1.  Minimum length: 8 characters.
  2.  Must contain at least three types of characters: uppercase letters, lowercase letters, numbers, special symbols.

### CG-SEC-005: [Mandatory] Implement Login Failure Lockout Mechanism
- **Guidelines**:
  1.  When a user login fails, the `failedLoginAttempts` counter **must** be incremented.
  2.  When the counter reaches **5** attempts, the `isLocked` flag **must** be set to `true`.
  3.  When a user login succeeds, the `failedLoginAttempts` counter **must** be reset to 0.

### CG-SEC-006: [Recommended] Implement Periodic Password Change Mechanism
- **Guidelines**:
  1.  After a user successfully authenticates their password, the time difference between the current time and `passwordLastChanged` **must** be checked.
  2.  If the difference is **greater than 90 days**, the login request should be rejected, and the user must be forced to change their password.

### CG-SEC-004: [Mandatory] All Policy Thresholds Must Be Configurable
- **Guideline**: All policy values **must not** be hard-coded in the code.
- The following values **must** be defined in configuration files (`application.properties` or `config.yml`):
  - `security.policy.password.expires-after-days=90`
  - `security.policy.login.max-failed-attempts=5`