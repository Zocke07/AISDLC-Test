# Development Security Guidelines: Application Security and Configuration Management Implementation

**Version**: 3.0
**Date**: 2025-09-03
**Scope**: Code implementation of principles described in `application_secure_infa_design.md v3.0`.

## 1. Configuration & Environment

### CG-SEC-008: [Mandatory] Hard-Coding IP Addresses or Hostnames in Code is Strictly Prohibited
- **Guidelines**:
  1.  The code **should not** contain any hard-coded IP address or hostname strings (e.g., `"10.20.30.40"`, `"api.example.com"`).
  2.  All connection information for external services **must** be read from configuration files or environment variables.

- **Risk**: Hard-coding leads to application inflexibility. When changing environments or IP addresses, code modification, recompilation, and redeployment are required, which can easily lead to deployment errors and management confusion.

- **Example (Spring Boot `application.properties`)**:
  ```properties
  # Non-compliant approach (Java Code)
  # String url = "[http://10.20.30.40:8080/api/v1/data](http://10.20.30.40:8080/api/v1/data)";

  # Compliant approach (Properties File)
  external.service.url=[http://10.20.30.40:8080/api/v1/data](http://10.20.30.40:8080/api/v1/data)