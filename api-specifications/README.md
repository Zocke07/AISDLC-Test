# API-Level Enforcement

## Overview

In the ZT-AISDLC framework, **APIs are the primary enforcement surface** for Zero Trust security. All interactions—subject actions, boundary transitions, artifact access—are mediated through policy-aware APIs. This ensures:

1. **No Bypass Possible** - All access goes through enforcement points
2. **Consistent Policy Application** - Same policies applied everywhere
3. **Complete Audit Trail** - All API calls logged
4. **Dynamic Policy Evaluation** - Real-time trust assessment

## API Enforcement Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                       API ENFORCEMENT ARCHITECTURE                          │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│                           SUBJECT REQUEST                                    │
│                                │                                            │
│                                ▼                                            │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                        API GATEWAY (PEP)                             │   │
│  │  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌─────────────────┐   │   │
│  │  │ TLS       │ │ Identity   │ │ Rate       │ │ Request         │   │   │
│  │  │ Termination│ │ Extraction │ │ Limiting   │ │ Validation      │   │   │
│  │  └────────────┘ └────────────┘ └────────────┘ └─────────────────┘   │   │
│  └──────────────────────────────────┬──────────────────────────────────┘   │
│                                     │                                       │
│                                     ▼                                       │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                    POLICY DECISION POINT (PDP)                       │   │
│  │  ┌────────────────┐ ┌────────────────┐ ┌────────────────────────┐   │   │
│  │  │ Identity       │ │ Policy         │ │ Trust Score            │   │   │
│  │  │ Verification   │ │ Evaluation     │ │ Calculation            │   │   │
│  │  └────────────────┘ └────────────────┘ └────────────────────────┘   │   │
│  │                                                                      │   │
│  │  ┌────────────────────────────────────────────────────────────────┐ │   │
│  │  │                    POLICY STORE                                │ │   │
│  │  │  - Access Control Policies                                     │ │   │
│  │  │  - Data Protection Policies                                    │ │   │
│  │  │  - Audit Policies                                              │ │   │
│  │  └────────────────────────────────────────────────────────────────┘ │   │
│  └──────────────────────────────────┬──────────────────────────────────┘   │
│                                     │                                       │
│                          ACCESS DECISION                                    │
│                     ┌───────────────┴───────────────┐                       │
│                     │                               │                       │
│                     ▼                               ▼                       │
│              ┌──────────┐                    ┌──────────┐                   │
│              │  PERMIT  │                    │  DENY    │                   │
│              └────┬─────┘                    └────┬─────┘                   │
│                   │                               │                         │
│                   ▼                               ▼                         │
│  ┌─────────────────────────┐        ┌─────────────────────────┐            │
│  │ Forward to Resource    │        │ Return Error Response   │            │
│  │ Apply Data Policies    │        │ Log Denied Attempt      │            │
│  │ Log Successful Access  │        │ Update Trust Score      │            │
│  └─────────────────────────┘        └─────────────────────────┘            │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

## API Security Model

Every API in ZT-AISDLC implements this security model:

```yaml
api_security_model:
  
  transport_security:
    protocol: "TLS 1.3"
    cipher_suites:
      - "TLS_AES_256_GCM_SHA384"
      - "TLS_CHACHA20_POLY1305_SHA256"
    certificate_validation: "strict"
    mutual_tls: "optional"  # Required for elevated trust
  
  authentication:
    methods:
      - method: "bearer_token"
        token_type: "JWT"
        validation:
          - signature_verification
          - expiration_check
          - issuer_validation
          - audience_validation
      - method: "mutual_tls"
        trust_level: "elevated"
  
  authorization:
    model: "ABAC"
    policy_language: "rego"  # OPA-compatible
    decision_caching: false  # Real-time evaluation
  
  rate_limiting:
    enabled: true
    algorithms:
      - "token_bucket"
      - "sliding_window"
    scope: "per_subject"
  
  input_validation:
    schema_validation: true
    content_type_enforcement: true
    size_limits: true
  
  audit_logging:
    log_all_requests: true
    log_all_responses: true
    include_body: "on_policy_decision"
    retention: "7 years"
```

## API Endpoint Categories

### Subject Management APIs

```yaml
subject_apis:
  
  - endpoint: "POST /api/v1/subjects/register"
    security_level: "critical"
    authentication: "policy_authority_only"
    description: "Register a new subject"
    
  - endpoint: "GET /api/v1/subjects/{subject_id}"
    security_level: "standard"
    authentication: "bearer_token"
    authorization: "self_or_policy_authority"
    description: "Get subject details"
    
  - endpoint: "POST /api/v1/subjects/{subject_id}/capabilities"
    security_level: "critical"
    authentication: "bearer_token"
    authorization: "policy_authority_only"
    description: "Grant capability to subject"
    
  - endpoint: "DELETE /api/v1/subjects/{subject_id}/capabilities/{cap_id}"
    security_level: "critical"
    authentication: "bearer_token"
    authorization: "policy_authority_only"
    description: "Revoke capability from subject"
```

### Artifact Management APIs

```yaml
artifact_apis:
  
  - endpoint: "POST /api/v1/artifacts"
    security_level: "elevated"
    authentication: "bearer_token"
    authorization: "artifact_create_capability"
    description: "Create new artifact"
    validation:
      - traceability_required
      - signature_required
    
  - endpoint: "GET /api/v1/artifacts/{artifact_id}"
    security_level: "standard"
    authentication: "bearer_token"
    authorization: "artifact_read_capability"
    description: "Read artifact"
    response_policy:
      - integrity_hash_included
      - access_logged
    
  - endpoint: "PUT /api/v1/artifacts/{artifact_id}"
    security_level: "elevated"
    authentication: "bearer_token"
    authorization: "artifact_write_capability"
    description: "Update artifact"
    validation:
      - version_increment_required
      - previous_hash_required
      - signature_required
    
  - endpoint: "POST /api/v1/artifacts/{artifact_id}/verify"
    security_level: "critical"
    authentication: "bearer_token"
    authorization: "verifier_only"
    description: "Verify artifact and issue attestation"
    constraints:
      - independence_check_required
```

### Trust Boundary APIs

```yaml
boundary_apis:
  
  - endpoint: "POST /api/v1/boundaries/{boundary_id}/enter"
    security_level: "elevated"
    authentication: "bearer_token"
    authorization: "boundary_entry_capability"
    description: "Request entry to trust boundary"
    validation:
      - attestation_check
      - artifact_requirements_check
    
  - endpoint: "POST /api/v1/boundaries/{boundary_id}/exit"
    security_level: "elevated"
    authentication: "bearer_token"
    authorization: "boundary_exit_capability"
    description: "Request exit from trust boundary"
    validation:
      - output_requirements_check
      - verification_requirements_check
    
  - endpoint: "GET /api/v1/boundaries/{boundary_id}/status"
    security_level: "standard"
    authentication: "bearer_token"
    description: "Get boundary status and requirements"
```

### Policy Management APIs

```yaml
policy_apis:
  
  - endpoint: "POST /api/v1/policies"
    security_level: "critical"
    authentication: "certificate"
    authorization: "policy_authority_only"
    description: "Create new policy"
    constraints:
      - dual_control_required
    
  - endpoint: "GET /api/v1/policies/{policy_id}"
    security_level: "standard"
    authentication: "bearer_token"
    description: "Get policy definition"
    
  - endpoint: "POST /api/v1/policies/evaluate"
    security_level: "standard"
    authentication: "bearer_token"
    description: "Evaluate access request against policy"
    response:
      - decision: "permit | deny"
      - reason: "policy evaluation details"
```

### Audit APIs

```yaml
audit_apis:
  
  - endpoint: "GET /api/v1/audit/logs"
    security_level: "elevated"
    authentication: "bearer_token"
    authorization: "audit_read_capability"
    description: "Query audit logs"
    constraints:
      - time_range_required
      - max_results_enforced
    
  - endpoint: "GET /api/v1/audit/logs/{log_id}/verify"
    security_level: "standard"
    authentication: "bearer_token"
    description: "Verify audit log integrity"
```

## API Security Specifications

### Request Security

```yaml
request_security:
  
  headers:
    required:
      - "Authorization: Bearer <token>"
      - "X-Request-ID: <uuid>"  # For correlation
      - "X-Subject-ID: <subject_id>"  # Explicit subject declaration
    optional:
      - "X-Attestation-Reference: <attestation_id>"  # For verified actions
  
  body:
    content_type: "application/json"
    max_size: "10MB"
    schema_validation: true
    
  signature:
    for_elevated_actions: true
    algorithm: "Ed25519"
    signed_content:
      - request_body
      - timestamp
      - request_id
```

### Response Security

```yaml
response_security:
  
  headers:
    always_included:
      - "X-Request-ID: <echoed>"
      - "X-Decision-ID: <decision_id>"
      - "X-Audit-Reference: <audit_log_id>"
    security_headers:
      - "X-Content-Type-Options: nosniff"
      - "X-Frame-Options: DENY"
      - "Content-Security-Policy: default-src 'none'"
  
  body:
    include_integrity_hash: true
    include_timestamp: true
```

### Error Responses

```yaml
error_responses:
  
  authentication_failure:
    status: 401
    body:
      error: "authentication_required"
      message: "Valid authentication token required"
    # Do NOT leak what was wrong
    
  authorization_failure:
    status: 403
    body:
      error: "access_denied"
      message: "Insufficient privileges for requested action"
      decision_id: "<decision_id>"
    # Do NOT leak what privilege was missing
    
  rate_limit_exceeded:
    status: 429
    body:
      error: "rate_limit_exceeded"
      retry_after: "<seconds>"
    
  policy_violation:
    status: 403
    body:
      error: "policy_violation"
      message: "Request violates security policy"
      violation_id: "<violation_id>"
```

## Policy Evaluation Model

```yaml
policy_evaluation:
  
  input:
    subject:
      subject_id: "<subject_id>"
      subject_type: "<type>"
      capabilities: ["<cap_id>", ...]
      trust_score: <score>
    resource:
      resource_type: "<type>"
      resource_id: "<id>"
      classification: "<classification>"
    action:
      action_type: "<action>"
      request_id: "<id>"
    context:
      timestamp: "<timestamp>"
      source_ip: "<ip>"  # For additional context
      attestations: ["<attestation_id>", ...]
  
  evaluation_steps:
    1. "Verify subject identity token"
    2. "Retrieve subject capabilities"
    3. "Retrieve resource access policy"
    4. "Evaluate capabilities against policy"
    5. "Check trust score threshold"
    6. "Apply any contextual constraints"
    7. "Compute final decision"
  
  output:
    decision: "permit | deny"
    reason: "<explanation>"
    conditions: ["<condition>", ...]  # If permit is conditional
    audit_reference: "<audit_id>"
```

## Federated API Considerations

```yaml
federated_api_model:
  
  cross_node_authentication:
    method: "mutual_tls"
    certificate_validation: "chain_to_trusted_root"
    
  policy_federation:
    synchronization: "eventual_consistency"
    conflict_resolution: "most_restrictive_wins"
    
  audit_federation:
    log_sharing: true
    log_verification: "cross_node"
    
  edge_api_mode:
    offline_capability: true
    local_policy_cache: true
    sync_on_reconnect: true
```

---

*APIs are the Zero Trust enforcement surface—all access is mediated and verified.*
