# 🛡️ Software Threat Modeling Checklist

> **Applicable Phase:** System Design / Architecture Review
> **Target Audience:** General Web/Mobile Apps, API Services, Backend Systems
> **Reference Standards:** OWASP Top 10 & STRIDE Framework

---

## 🏗️ Part 1: Architecture & Boundaries
*Before discussing STRIDE, verify the following foundational architecture against the Data Flow Diagram (DFD).*



- [ ] **A1. External Entities:** Have all actors that interact with the system been identified? (regular users, administrators, third-party payment APIs, external scheduling systems).
- [ ] **A2. Data Flows:** Have the paths for HTTP Request/Response, database queries, and file uploads/downloads been mapped out?
- [ ] **A3. Trust Boundaries:** Are the boundaries between "untrusted zones (Internet/browsers)" and "trusted zones (backend servers/internal networks)" clearly marked?
- [ ] **A4. Data Stores:** Have all data persistence points been listed? (SQL DB, Redis Cache, S3 Bucket, Log Files).

---

## 🕵️ Part 2: STRIDE Threat Analysis
*For each component and data flow on the diagram, systematically assess the possibility of the following attacks.*

### 1. S (Spoofing) - Identity Spoofing (Authentication)
*Attacker: "Can I pretend to be someone else?"*

- [ ] **S1. Identity Impersonation:** Can an attacker brute-force passwords? (Are there password complexity requirements and account lockout mechanisms?)
- [ ] **S2. Session Hijacking:** Are JWT or Session IDs transmitted securely (HTTPS Only, Secure Cookie)? Are they vulnerable to XSS theft?
- [ ] **S3. Source Spoofing:** Does our API trust calls from any source? (Are Referer, CORS, or API Key checks in place?)

### 2. T (Tampering) - Data Tampering (Integrity)
*Attacker: "Can I secretly modify data?"*

- [ ] **T1. Parameter Tampering:** If an attacker modifies URL parameters (e.g., changing `price=100` to `price=0`), does the backend re-validate?
- [ ] **T2. Injection Attacks:** Are input fields protected against SQL Injection (using parameterized queries) or XSS (output encoding)?
- [ ] **T3. Replay Attacks:** If an attacker intercepts and resends a "transfer request", will the system execute it twice? (Are Nonce or Idempotency Key mechanisms in place?)
- [ ] **T4. Dependency Tampering:** Do our third-party libraries have known vulnerabilities? (Is SCA scanning performed?)

### 3. R (Repudiation) - Non-Repudiation
*Attacker: "Can you prove I did this?"*

- [ ] **R1. Audit Logs:** Are critical operations (data deletion, permission changes, failed logins) being logged?
- [ ] **R2. Log Protection:** Can attackers (or insiders) delete or modify log files?
- [ ] **R3. Transaction Signatures:** For high-risk transactions, are digital signatures or non-repudiation evidence mechanisms in place?

### 4. I (Information Disclosure) - Information Leakage (Confidentiality)
*Attacker: "Can I see things I shouldn't?"*

- [ ] **I1. Transmission Encryption:** Is all sensitive data (passwords, personal information, tokens) transmitted using TLS/HTTPS throughout?
- [ ] **I2. At-Rest Encryption:** Are sensitive database fields (ID numbers, credit card numbers) encrypted in storage?
- [ ] **I3. Error Messages:** When the system encounters errors (500 Error), does it leak stack traces, database structures, or code paths?
- [ ] **I4. Over-fetching:** Does the API return sensitive fields not needed by the frontend (such as password hashes, internal IDs)?

### 5. D (Denial of Service) - Service Disruption (Availability)
*Attacker: "Can I crash the system?"*

- [ ] **D1. Rate Limiting:** Does the API have request limits per IP or user? (to prevent brute-force flooding).
- [ ] **D2. Resource Exhaustion:** If an attacker uploads a 10GB oversized file or extremely long string, will it exhaust memory or disk space?
- [ ] **D3. Slowloris Attacks:** Does the system have reasonable timeout settings to prevent connections from being held open indefinitely (Slowloris attack)?

### 6. E (Elevation of Privilege) - Privilege Escalation (Authorization)
*Attacker: "Can I become an administrator?"*

- [ ] **E1. IDOR (Insecure Direct Object References):** If a regular user changes URL `id=123` to `id=1`, can they view someone else's data? (horizontal privilege escalation)
- [ ] **E2. Role-Based Access Control (RBAC):** Is there verification of "who" is executing this API? (to prevent regular users from calling admin APIs - vertical privilege escalation).
- [ ] **E3. Default Accounts:** After system deployment, have default Admin accounts or test accounts been removed?

---

## 📝 Part 3: Action Plan
*For items identified as "unprotected" above, develop mitigation strategies.*

| Identified Threat (ID) | Risk Level (H/M/L) | Planned Mitigation | Owner | Jira Ticket |
| :--- | :--- | :--- | :--- | :--- |
| *Example: I3* | *Medium* | *Implement Global Exception Handler to return standardized error messages* | *Backend Lead* | *TICKET-001* |
| *Example: E1* | *High* | *Add CurrentUser validation logic to GetOrderById API* | *DevTeam* | *TICKET-002* |