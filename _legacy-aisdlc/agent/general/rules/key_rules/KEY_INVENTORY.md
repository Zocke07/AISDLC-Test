# System Key and Certificate Inventory List (AI Verification Assistant)

## 🎯 Document Purpose

This document is designed to assist the AI automated verification mechanism in comprehensively inventorying all modules and functions related to "encryption/decryption", "identity authentication", and "external certificates" in this system.

**Background:** To prevent system outages caused by improper key/certificate expiration management, AI will automatically scan the code to discover potential keys. **This inventory will serve as the "Ground Truth" for AI verification.**

Please have the system Owner fill out the following tables in detail. AI will use this inventory for cross-validation and proactively alert for potential risks of "unmanaged" or "discrepancy between records and reality".

---

## 📝 System Basic Information

* **System Name:** `[Please enter system name]`
* **System Owner:** `[Please enter primary responsible person]`
* **Last Updated:** `[YYYY-MM-DD]`

---

## 🔒 Inventory Items

### (1) Identity Authentication (Identity Authentication)

*Includes: System login, API access, JWT verification, OAuth, LDAP accounts, etc.*

| Item Name | Function Description | Module/Technology Used | Key/Certificate Type | Management Method/Location | Known Expiration? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Example: Admin Login` | `Backend administrator login verification` | `JWT (HS256)` | `JWT Secret` | `[Config file] /secrets/jwt-secret` | No |
| `Example: SSO Integration` | `Integrate company AD for single sign-on` | `LDAP` | `Service Account Pwd` | `[Key Vault] Vault-AD-Prod` | Yes (90 days) |
| | | | | | |
| | | | | | |

---

### (2) Transmission Encryption (Transmission Encryption)

*Includes: HTTPS (SSL/TLS), FTPS, SFTP, mTLS certificates for API calls, etc.*

| Item Name | Function Description | Module/Technology Used | Key/Certificate Type | Management Method/Location | Known Expiration? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Example: System Portal` | `Provide HTTPS service to users` | `Nginx + SSL` | `SSL Certificate (.pfx)` | `[On-premise] IIS Certificate Store` | Yes (1 year) |
| `Example: Report Upload` | `Daily scheduled upload of reports to finance host` | `SFTP` | `SSH Private Key (.ppk)` | `[Config file] /app/keys/sftp.ppk` | No |
| | | | | | |
| | | | | | |

---

### (3) Data-at-Rest Encryption (Data-at-Rest Encryption)

*Includes: Encryption/decryption of database columns, files, or backup data*

| Item Name | Function Description | Module/Technology Used | Key/Certificate Type | Management Method/Location | Known Expiration? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Example: PII Fields` | `Encrypt ID number column in DB` | `AES-256 (GCM)` | `AES Key (Symmetric Key)` | `[Key Vault] Azure Key Vault` | No |
| `Example: Config File Encryption` | `Encrypt connection string in Web.config` | `aspnet_regiis` | `Machine Key` | `[OS] System Key` | No |
| | | | | | |
| | | | | | |

---

### (4) Subscription Accounts / External API Keys (Subscriptions / External APIs)

*Includes: Cloud services (AWS/GCP/Azure), third-party APIs (Google Maps), Apple developer account, software licenses (License Key), etc.*

| Item Name | Function Description | Module/Technology Used | Key/Certificate Type | Management Method/Location | Known Expiration? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Example: Apple Push` | `APNs push for iOS APP` | `APNs` | `.p8 Auth Key` | `[Manual] Apple Developer Website` | Yes (Varies) |
| `Example: Address Conversion` | `Call Google Maps API to convert coordinates` | `REST API` | `API Key` | `[Config file] app.settings` | No |
| `Example: Object Storage` | `Access AWS S3 to store images` | `AWS SDK` | `Access Key / Secret` | `[K8s] Secret` | No (But rotatable) |
| | | | | | |

---

### (5) Others (Others)

*Other items not classified above but still possess key, password, or certificate characteristics*

| Item Name | Function Description | Module/Technology Used | Key/Certificate Type | Management Method/Location | Known Expiration? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Example: DB Connection` | `System connects to MS SQL database` | `ADO.NET` | `DB User / Password` | `[Config file] ConnectionStrings` | Yes (180 days) |
| | | | | | |
| | | | | | |
