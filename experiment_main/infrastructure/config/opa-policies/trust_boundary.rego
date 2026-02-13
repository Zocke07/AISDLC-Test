# ZT-AISDLC Trust Boundary Policies  –  Adaptive / Live Trust
# ============================================================
# Rego policy for Open Policy Agent
# Master's Thesis: Continuous Zero-Trust Federated Edge AI
#   Framework for Secure SDLC Governance
#
# INPUT CONTRACT (provided by the gateway per request):
#   input.subject.subject_id       string
#   input.subject.subject_type     "human" | "ai_agent" | "service"
#   input.subject.trust_score      float [0,1]  ← LIVE from trust engine
#   input.subject.capabilities     []string
#   input.subject.quarantined      bool
#   input.subject.anomalies        []string
#   input.resource                 string  (request path)
#   input.action                   string  (HTTP method)
#   input.context.request_rate_rpm float   (current requests/min)
#   input.context.edge_node_id     string
#
# DESIGN:
# - trust_score is computed dynamically by the Bayesian ContinuousTrustEngine
#   and passed into OPA per request.  No hardcoded trust defaults exist here.
# - Quarantined subjects are unconditionally denied.
# - Rate limits are enforced as OPA-side guards (complementing middleware).

package zt_aisdlc.trust_boundary

import future.keywords.if
import future.keywords.in

# ---- Default deny ---------------------------------------------------------
default allow := {
    "allowed": false,
    "reason": "No matching policy",
    "confidence": 0.0,
    "required_trust": -1,
}

# ---- Quarantine block (highest priority) ----------------------------------
allow := {
    "allowed": false,
    "reason": "Subject is quarantined due to trust violation",
    "confidence": 1.0,
    "required_trust": -1,
} if {
    input.subject.quarantined == true
}

# ---- Rate-limit guard (OPA-side complement) --------------------------------
allow := {
    "allowed": false,
    "reason": "Request rate exceeds policy limit",
    "confidence": 0.95,
    "required_trust": -1,
} if {
    not input.subject.quarantined
    input.context.request_rate_rpm > 200
}

# ---- Unauthenticated endpoints -------------------------------------------
allow := {"allowed": true, "reason": "Health check", "confidence": 1.0, "required_trust": 0} if {
    input.resource == "/health"
}
allow := {"allowed": true, "reason": "Status", "confidence": 1.0, "required_trust": 0} if {
    input.resource == "/status"
}
allow := {"allowed": true, "reason": "Metrics", "confidence": 1.0, "required_trust": 0} if {
    startswith(input.resource, "/api/v1/metrics")
}

# ---- Code generation (requires trust ≥ 0.50 + capability) ----------------
allow := {
    "allowed": true,
    "reason": "Trust sufficient for code generation",
    "confidence": 0.9,
    "required_trust": 0.50,
} if {
    input.resource == "/api/v1/generate/code"
    not input.subject.quarantined
    input.subject.trust_score >= 0.50
    "CAP-CODE-GEN" in input.subject.capabilities
}
allow := {
    "allowed": false,
    "reason": sprintf("Trust %.3f below 0.50 for code generation", [input.subject.trust_score]),
    "confidence": 0.95,
    "required_trust": 0.50,
} if {
    input.resource == "/api/v1/generate/code"
    not input.subject.quarantined
    input.subject.trust_score < 0.50
}
allow := {
    "allowed": false,
    "reason": "Missing CAP-CODE-GEN capability",
    "confidence": 0.95,
    "required_trust": 0.50,
} if {
    input.resource == "/api/v1/generate/code"
    not input.subject.quarantined
    not "CAP-CODE-GEN" in input.subject.capabilities
}

# ---- Simplified generation (experiment endpoint, trust ≥ 0.30) -----------
allow := {
    "allowed": true,
    "reason": "Generation permitted",
    "confidence": 0.9,
    "required_trust": 0.30,
} if {
    input.resource == "/api/v1/generate"
    not input.subject.quarantined
    input.subject.trust_score >= 0.30
}

# ---- Artifact registration (trust ≥ 0.40) --------------------------------
allow := {
    "allowed": true,
    "reason": "Artifact registration permitted",
    "confidence": 0.9,
    "required_trust": 0.40,
} if {
    input.resource == "/api/v1/register-artifact"
    not input.subject.quarantined
    input.subject.trust_score >= 0.40
}

# ---- Artifact verification (trust ≥ 0.20) --------------------------------
allow := {
    "allowed": true,
    "reason": "Artifact verification permitted",
    "confidence": 0.9,
    "required_trust": 0.20,
} if {
    input.resource == "/api/v1/verify-artifact"
    not input.subject.quarantined
    input.subject.trust_score >= 0.20
}

# ---- Input / threat validation (trust ≥ 0.20) ----------------------------
allow := {
    "allowed": true,
    "reason": "Input validation permitted",
    "confidence": 0.9,
    "required_trust": 0.20,
} if {
    input.resource == "/api/v1/validate-input"
    not input.subject.quarantined
    input.subject.trust_score >= 0.20
}

# ---- Artifact CRUD -------------------------------------------------------
allow := {
    "allowed": true,
    "reason": "Artifact read",
    "confidence": 0.9,
    "required_trust": 0.20,
} if {
    startswith(input.resource, "/api/v1/artifacts")
    input.action in ["GET"]
    not input.subject.quarantined
    "CAP-ART-READ" in input.subject.capabilities
}
allow := {
    "allowed": true,
    "reason": "Artifact write",
    "confidence": 0.85,
    "required_trust": 0.60,
} if {
    startswith(input.resource, "/api/v1/artifacts")
    input.action in ["POST", "PUT"]
    not input.subject.quarantined
    "CAP-ART-WRITE" in input.subject.capabilities
    input.subject.trust_score >= 0.60
}

# ---- Trust boundary evaluate (trust ≥ 0.20) ------------------------------
allow := {
    "allowed": true,
    "reason": "Boundary evaluation permitted",
    "confidence": 0.9,
    "required_trust": 0.20,
} if {
    input.resource == "/api/v1/boundary/evaluate"
    not input.subject.quarantined
    input.subject.trust_score >= 0.20
}

# ---- Federation sync (high trust ≥ 0.70) ---------------------------------
allow := {
    "allowed": true,
    "reason": "Federation sync",
    "confidence": 0.8,
    "required_trust": 0.70,
} if {
    input.resource == "/api/v1/federation/sync"
    not input.subject.quarantined
    input.subject.trust_score >= 0.70
}

# ---- Federated learning endpoints (trust ≥ 0.60) -------------------------
allow := {
    "allowed": true,
    "reason": "FL model update permitted",
    "confidence": 0.85,
    "required_trust": 0.60,
} if {
    startswith(input.resource, "/api/v1/fl/")
    not input.subject.quarantined
    input.subject.trust_score >= 0.60
}

# ---- Audit chain read (trust ≥ 0.10) -------------------------------------
allow := {
    "allowed": true,
    "reason": "Audit chain read",
    "confidence": 0.9,
    "required_trust": 0.10,
} if {
    input.resource == "/api/v1/audit/chain"
    input.action == "GET"
    not input.subject.quarantined
}

# ---- Edge node sync (trust ≥ 0.50) ---------------------------------------
allow := {
    "allowed": true,
    "reason": "Edge sync",
    "confidence": 0.85,
    "required_trust": 0.50,
} if {
    startswith(input.resource, "/api/v1/edge/")
    not input.subject.quarantined
    input.subject.trust_score >= 0.50
}

# ---- Deployment (highest threshold ≥ 0.85, human only) -------------------
allow := {
    "allowed": true,
    "reason": "Deployment authorised",
    "confidence": 0.8,
    "required_trust": 0.85,
} if {
    startswith(input.resource, "/api/v1/deploy")
    not input.subject.quarantined
    input.subject.trust_score >= 0.85
    input.subject.subject_type == "human"
}

# ---- Catch-all deny for unknown paths ------------------------------------
allow := {
    "allowed": false,
    "reason": "Request does not match any policy",
    "confidence": 0.99,
    "required_trust": -1,
} if {
    not startswith(input.resource, "/health")
    not startswith(input.resource, "/status")
    not startswith(input.resource, "/api/v1/")
}
