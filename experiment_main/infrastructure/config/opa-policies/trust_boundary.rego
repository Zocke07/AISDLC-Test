# ZT-AISDLC Trust Boundary Policies
# Rego policy for Open Policy Agent
# Master's Thesis: Zero Trust AI SDLC

package zt_aisdlc.trust_boundary

import future.keywords.if
import future.keywords.in

# Default deny
default allow := {"allowed": false, "reason": "No matching policy", "confidence": 0.0}

# Allow health checks without authentication
allow := {"allowed": true, "reason": "Health check endpoint", "confidence": 1.0} if {
    input.resource == "/health"
}

allow := {"allowed": true, "reason": "Status endpoint", "confidence": 1.0} if {
    input.resource == "/status"
}

# Allow metrics endpoints
allow := {"allowed": true, "reason": "Metrics endpoint", "confidence": 1.0} if {
    startswith(input.resource, "/api/v1/metrics")
}

# Code generation - requires minimum trust score
allow := {"allowed": true, "reason": "Trust score sufficient for code generation", "confidence": 0.9} if {
    input.resource == "/api/v1/generate/code"
    input.subject.trust_score >= 0.5
    "CAP-CODE-GEN" in input.subject.capabilities
}

allow := {"allowed": false, "reason": "Insufficient trust score for code generation", "confidence": 0.95} if {
    input.resource == "/api/v1/generate/code"
    input.subject.trust_score < 0.5
}

allow := {"allowed": false, "reason": "Missing CAP-CODE-GEN capability", "confidence": 0.95} if {
    input.resource == "/api/v1/generate/code"
    not "CAP-CODE-GEN" in input.subject.capabilities
}

# Simplified generation endpoint (for experiments)
allow := {"allowed": true, "reason": "Experiment generation endpoint", "confidence": 0.9} if {
    input.resource == "/api/v1/generate"
    input.subject.trust_score >= 0.3
}

# Artifact registration (for experiments)
allow := {"allowed": true, "reason": "Artifact registration permitted", "confidence": 0.9} if {
    input.resource == "/api/v1/register-artifact"
    input.subject.trust_score >= 0.3
}

# Artifact verification (for experiments)
allow := {"allowed": true, "reason": "Artifact verification permitted", "confidence": 0.9} if {
    input.resource == "/api/v1/verify-artifact"
    input.subject.trust_score >= 0.3
}

# Input validation (for experiments)
allow := {"allowed": true, "reason": "Input validation permitted", "confidence": 0.9} if {
    input.resource == "/api/v1/validate-input"
    input.subject.trust_score >= 0.3
}

# Artifact operations
allow := {"allowed": true, "reason": "Artifact read permitted", "confidence": 0.9} if {
    startswith(input.resource, "/api/v1/artifacts")
    input.action in ["GET"]
    "CAP-ART-READ" in input.subject.capabilities
}

allow := {"allowed": true, "reason": "Artifact write permitted", "confidence": 0.85} if {
    startswith(input.resource, "/api/v1/artifacts")
    input.action in ["POST", "PUT"]
    "CAP-ART-WRITE" in input.subject.capabilities
    input.subject.trust_score >= 0.6
}

# Trust boundary evaluation
allow := {"allowed": true, "reason": "Boundary evaluation permitted", "confidence": 0.9} if {
    input.resource == "/api/v1/boundary/evaluate"
    input.subject.trust_score >= 0.3
}

# Federation sync - requires high trust
allow := {"allowed": true, "reason": "Federation sync permitted", "confidence": 0.8} if {
    input.resource == "/api/v1/federation/sync"
    input.subject.trust_score >= 0.7
}

# Audit chain access
allow := {"allowed": true, "reason": "Audit chain read permitted", "confidence": 0.9} if {
    input.resource == "/api/v1/audit/chain"
    input.action == "GET"
}

# Edge-specific policies for different resource tiers
allow := {"allowed": true, "reason": "Edge node sync permitted", "confidence": 0.85} if {
    startswith(input.resource, "/api/v1/edge/")
    input.subject.trust_score >= 0.5
}

# Deny all unmatched requests explicitly
allow := {"allowed": false, "reason": "Request does not match any policy", "confidence": 0.99} if {
    not startswith(input.resource, "/health")
    not startswith(input.resource, "/status")
    not startswith(input.resource, "/api/v1/")
}
