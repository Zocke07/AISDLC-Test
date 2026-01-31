# ZT-AISDLC Subject Policies
# Policies for subject authentication and authorization

package zt_aisdlc.subjects

import future.keywords.if
import future.keywords.in

# Subject type validation
valid_subject_types := {"human", "ai_agent", "service", "system"}

is_valid_subject if {
    input.subject.subject_type in valid_subject_types
    input.subject.subject_id != ""
}

# Capability definitions
all_capabilities := {
    "CAP-CODE-GEN",
    "CAP-CODE-REVIEW",
    "CAP-ART-READ",
    "CAP-ART-WRITE",
    "CAP-ART-DELETE",
    "CAP-DEPLOY",
    "CAP-VERIFY",
    "CAP-ADMIN"
}

# Validate capabilities
valid_capabilities if {
    every cap in input.subject.capabilities {
        cap in all_capabilities
    }
}

# Trust score thresholds by action
trust_thresholds := {
    "code_generation": 0.5,
    "deployment": 0.8,
    "verification": 0.3,
    "artifact_write": 0.6,
    "artifact_read": 0.2,
    "admin": 0.95
}

# Check trust threshold for action
meets_trust_threshold(action) if {
    threshold := trust_thresholds[action]
    input.subject.trust_score >= threshold
}

# Default trust threshold
meets_trust_threshold(action) if {
    not trust_thresholds[action]
    input.subject.trust_score >= 0.5
}

# AI agent specific policies
ai_agent_allowed if {
    input.subject.subject_type == "ai_agent"
    input.subject.trust_score >= 0.6
    # AI agents have limited capabilities by default
    not "CAP-ADMIN" in input.subject.capabilities
}

# Human elevated privileges
human_elevated if {
    input.subject.subject_type == "human"
    input.subject.trust_score >= 0.8
}
