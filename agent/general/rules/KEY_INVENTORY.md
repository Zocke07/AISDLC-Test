# System Key and Certificate Inventory Checklist (AI Inspection Assistance)

## 🎯 Document Purpose

This document is designed to assist AI automated inspection mechanisms in comprehensively inventorying all modules and functions in this system related to "encryption/decryption", "identity authentication", and "external certificates".

**Background:** To prevent system outages caused by improper key/certificate expiration management, AI will automatically scan the code to discover potential keys. **This inventory will serve as the "Ground Truth" for AI inspection**.

Please have the system owner (Owner) accurately fill out the following tables. AI will use this inventory for cross-referencing and proactively alert "unmanaged" or "inconsistent" potential risks.

---

## 📝 System Basic Information

* **System Name:** `[Please fill in system name]`
* **System Owner:** `[Please fill in primary owner]`
* **Last Update Date:** `[YYYY-MM-DD]`

---

## 🔒 Inventory Items

### (1) Identity Authentication

*Includes: System login, API access, JWT verification, OAuth, LDAP accounts, etc.*

| Item Name | Function Description | Module/Technology Used | Key/Certificate Type | Management Method/Location | Has Known Expiry? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Example: Backend Login` | `Backend administrator login verification` | `JWT (HS256)` | `JWT Secret` | `[Config File] /secrets/jwt-secret` | No |
| `Example: SSO Integration` | `Connect to company AD for single sign-on` | `LDAP` | `Service Account Pwd` | `[Key Vault] Vault-AD-Prod` | Yes (90 days) |
| | | | | | |
| | | | | | |

---

### (2) Transport Encryption

*Includes: HTTPS (SSL/TLS), FTPS, SFTP, mTLS certificates for API calls, etc.*

| Item Name | Function Description | Module/Technology Used | Key/Certificate Type | Management Method/Location | Has Known Expiry? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Example: System Portal` | `Provide HTTPS service to users` | `Nginx + SSL` | `SSL Certificate (.pfx)` | `[On-premises] IIS Certificate Store` | Yes (1 year) |
| `Example: Report Upload` | `Daily scheduled report upload to finance server` | `SFTP` | `SSH Private Key (.ppk)` | `[Config File] /app/keys/sftp.ppk` | No |
| | | | | | |
| | | | | | |

---

### (3) Data-at-Rest Encryption

*Includes: Encryption/decryption of database fields, files, or backup data*

| Item Name | Function Description | Module/Technology Used | Key/Certificate Type | Management Method/Location | Has Known Expiry? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Example: PII Fields` | `Encrypt ID number field in DB` | `AES-256 (GCM)` | `AES Key (Symmetric Key)` | `[Key Vault] Azure Key Vault` | No |
| `Example: Config Encryption` | `Encrypt connection string in Web.config` | `aspnet_regiis` | `Machine Key` | `[OS] System Key` | No |
| | | | | | |
| | | | | | |

---

### (4) Subscriptions / External API Keys

*Includes: Cloud services (AWS/GCP/Azure), third-party APIs (Google Maps), Apple developer accounts, software licenses (License Key), etc.*

| Item Name | Function Description | Module/Technology Used | Key/Certificate Type | Management Method/Location | Has Known Expiry? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Example: Apple Push` | `iOS APP APNs push notifications` | `APNs` | `.p8 Auth Key` | `[Manual] Apple Developer website` | Yes (varies) |
| `Example: Address Conversion` | `Call Google Maps API for coordinate conversion` | `REST API` | `API Key` | `[Config File] app.settings` | No |
| `Example: Object Storage` | `Access AWS S3 to store images` | `AWS SDK` | `Access Key / Secret` | `[K8s] Secret` | No (but rotatable) |
| | | | | | |

---

### (5) Others

*Other items not categorized above but still have key, password, or certificate properties*

| Item Name | Function Description | Module/Technology Used | Key/Certificate Type | Management Method/Location | Has Known Expiry? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `Example: DB Connection` | `System connects to MS SQL database` | `ADO.NET` | `DB User / Password` | `[Config File] ConnectionStrings` | Yes (180 days) |
| | | | | | |
| | | | | | |
