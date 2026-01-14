# Development Security Specification: Application Security and Configuration Management Implementation

**Version**: 3.0
**Date**: 2025-09-03
**Scope**: Code implementation of principles described in `application_secure_infa_design.md v3.0`.

## 1. Configuration & Environment

### CG-SEC-008: [Mandatory] Strictly Prohibit Hardcoding IP Addresses or Hostnames in Code
- **Specification**:
  1.  Code **should not** contain any hardcoded IP address or hostname strings (e.g., "10.20.30.40", "api.example.com").
  2.  Connection information for all external services **must** be read from configuration files or environment variables.

- **Risk**: Hardcoding causes applications to lose flexibility. When changing environments or IP addresses, it requires modifying, compiling, and redeploying code, which easily causes deployment errors and management chaos.

- **Example (Spring Boot `application.properties`)**:
  ```properties
  # Non-compliant approach (Java Code)
  # String url = "[http://10.20.30.40:8080/api/v1/data](http://10.20.30.40:8080/api/v1/data)";

  # Compliant approach (Properties File)
  external.service.url=[http://10.20.30.40:8080/api/v1/data](http://10.20.30.40:8080/api/v1/data)
