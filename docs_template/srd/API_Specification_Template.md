# RESTful API Specification Document

## Document Information

| Item | Content |
| --- | --- |
| Document Name | [API Name] Specification Document |
| Version | v1.0 |
| Last Updated | [Date] |
| Author | [System Architect] |

## Revision History

| Version | Date | Author | Changes |
| --- | --- | --- | --- |
| v1.0 | [Date] | [System Architect] | Initial version created |

## Summary

This document defines the specification for [API Name]. The API specification follows RESTful standards. This API is used for [API main function description].

## 1. Basic Information

### 1.1 Environment Information

| Environment | API Base URL |
| --- | --- |
| Development (Staging) Environment | https://staging.sample.com/ |
| Production Environment | https://sample.com |

### 1.2 Common Specifications

- Protocol: HTTPS
- API Format: RESTful
- Content Type: JSON (application/json)
- Character Encoding: UTF-8
- API URL Format: [protocol]://[host]/[version]/[resource-path]
  > Example: https://api.ai-coach.ai-liaise.com/[API path]

### 1.3 Naming Conventions

- URI paths use lowercase letters
- Resource names use noun form
- Query parameters use camelCase
- JSON property names use camelCase

### 1.4 Date and Time Format

- Date and time format follows ISO 8601 standard
- Date and time: YYYY-MM-DDThh:mm:ss.sssZ (e.g., 2024-07-23T22:26:54.474772)
- Date only: YYYY-MM-DD (e.g., 2024-11-22)

## 2. Authentication and Authorization

### 2.1 Authentication Method

The API uses Bearer Token authentication mechanism. Clients must include authorization information in the HTTP Header for each request:

```
Authorization: Bearer {access_token}
```

### 2.2 User Roles

| Role | Description | Permission Scope |
| --- | --- | --- |
| [Role] | [Role description] | [Permission description] |

## 3. API Detailed Description

**Endpoint**: [HTTP Method] [API Path]

**Description**: [API detailed description]

**Request Headers**:

| Header Name | Required | Value |
| --- | --- | --- |
| Content-Type | Yes | application/json |
| Authorization | Yes/No | Bearer {access_token} |

**Request Parameters**:

| Parameter Name | Type | Size | Required | Description | Example Value |
| --- | --- | --- | --- | --- | --- |
| [Parameter name] | [Type] | [Size] | [Yes/No] | [Description] | [Example value] |

**Request Example**:

```json
{
  [Request example JSON]
}
```

**Response Format**:

| Field | Description |
| --- | --- |
| code | API execution status code |
| message | Description |
| data | Response data |

**Response Data Structure**:

- **[Data structure name]**: [Data structure description]
  - [Field name] ([Type]): [Field description]

**Response Example**:

```json
{
  [Response example JSON]
}
```

## 4. Status Codes and Error Handling

### 4.1 Success Status Codes

| Status Code | Description |
| --- | --- |
| 200 | Success |

### 4.2 Error Status Codes

| Status Code | Description |
| --- | --- |
| 400 | Invalid request parameters |
| 401 | Authorization failed |
| 403 | No access permission |
| 404 | Resource not found |
| 500 | System error |

## 5. Notes

- [Special note 1]
- [Special note 2] 
