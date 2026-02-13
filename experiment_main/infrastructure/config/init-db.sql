-- ZT-AISDLC Database Initialization Script
-- ===========================================
-- Continuous Zero-Trust Federated Edge AI Framework
-- for Secure SDLC Governance
--
-- Tables:
--   artifacts          – SDLC artifact metadata + signatures
--   subjects           – subject identity records (JWT-backed)
--   audit_log          – append-only audit log (ES backup)
--   hash_chain         – cryptographic hash chain for tamper evidence
--   trust_metrics      – Bayesian trust engine state (per subject)
--   verification_log   – separate DB for integrity verification results
--   fl_model_updates   – federated learning model update records

-- ================================================================
-- Artifacts
-- ================================================================
CREATE TABLE IF NOT EXISTS artifacts (
    artifact_id VARCHAR(50) PRIMARY KEY,
    artifact_type VARCHAR(50) NOT NULL,
    content_hash VARCHAR(64) NOT NULL,
    creator_subject_id VARCHAR(256) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE NOT NULL,
    edge_node_origin VARCHAR(100) NOT NULL,
    trust_score_at_creation FLOAT NOT NULL,
    signature TEXT,
    parent_artifact_id VARCHAR(50),
    metadata_json TEXT,
    created_db_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- ================================================================
-- Subjects (JWT-backed identity records)
-- ================================================================
CREATE TABLE IF NOT EXISTS subjects (
    subject_id VARCHAR(256) PRIMARY KEY,
    subject_type VARCHAR(50) NOT NULL,
    public_key_pem TEXT,
    roles TEXT[] DEFAULT '{}',
    capabilities TEXT[] DEFAULT '{}',
    last_seen TIMESTAMP WITH TIME ZONE,
    total_requests INTEGER DEFAULT 0,
    denied_requests INTEGER DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- ================================================================
-- Audit log (append-only, Elasticsearch backup)
-- ================================================================
CREATE TABLE IF NOT EXISTS audit_log (
    entry_id VARCHAR(50) PRIMARY KEY,
    timestamp TIMESTAMP WITH TIME ZONE NOT NULL,
    subject_id VARCHAR(256) NOT NULL,
    action VARCHAR(100) NOT NULL,
    resource VARCHAR(500) NOT NULL,
    decision BOOLEAN NOT NULL,
    latency_ms FLOAT,
    edge_node_id VARCHAR(100),
    hash_chain_ref VARCHAR(64),
    trust_score_at_decision FLOAT,
    metadata_json TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- ================================================================
-- Hash chain (cryptographic tamper evidence)
-- ================================================================
CREATE TABLE IF NOT EXISTS hash_chain (
    index SERIAL PRIMARY KEY,
    timestamp TIMESTAMP WITH TIME ZONE NOT NULL,
    data_hash VARCHAR(64) NOT NULL,
    previous_hash VARCHAR(64) NOT NULL,
    hash VARCHAR(64) NOT NULL UNIQUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- ================================================================
-- Trust metrics (Bayesian trust engine state)
-- ================================================================
CREATE TABLE IF NOT EXISTS trust_metrics (
    subject_id VARCHAR(256) PRIMARY KEY,
    data JSONB NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- ================================================================
-- Verification log (separated from storage – Phase 5)
-- ================================================================
CREATE TABLE IF NOT EXISTS verification_log (
    id SERIAL PRIMARY KEY,
    artifact_id VARCHAR(50) NOT NULL,
    verifier_subject_id VARCHAR(256) NOT NULL,
    verified_at TIMESTAMP WITH TIME ZONE NOT NULL,
    hash_valid BOOLEAN NOT NULL,
    signature_valid BOOLEAN NOT NULL,
    chain_valid BOOLEAN NOT NULL,
    overall_valid BOOLEAN NOT NULL,
    computed_hash VARCHAR(64),
    expected_hash VARCHAR(64),
    edge_node_id VARCHAR(100),
    verification_time_ms FLOAT,
    metadata_json TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- ================================================================
-- Federated learning model updates
-- ================================================================
CREATE TABLE IF NOT EXISTS fl_model_updates (
    update_id VARCHAR(50) PRIMARY KEY,
    round_number INTEGER NOT NULL,
    node_id VARCHAR(100) NOT NULL,
    model_hash VARCHAR(64) NOT NULL,
    signature TEXT NOT NULL,
    num_samples INTEGER NOT NULL,
    metrics_json JSONB,
    accepted BOOLEAN DEFAULT FALSE,
    received_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS fl_global_models (
    round_number INTEGER PRIMARY KEY,
    model_hash VARCHAR(64) NOT NULL,
    aggregation_method VARCHAR(50) DEFAULT 'fedavg',
    num_contributors INTEGER NOT NULL,
    metrics_json JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- ================================================================
-- Indexes
-- ================================================================
CREATE INDEX IF NOT EXISTS idx_artifacts_type ON artifacts(artifact_type);
CREATE INDEX IF NOT EXISTS idx_artifacts_creator ON artifacts(creator_subject_id);
CREATE INDEX IF NOT EXISTS idx_artifacts_created ON artifacts(created_at);
CREATE INDEX IF NOT EXISTS idx_audit_timestamp ON audit_log(timestamp);
CREATE INDEX IF NOT EXISTS idx_audit_subject ON audit_log(subject_id);
CREATE INDEX IF NOT EXISTS idx_audit_decision ON audit_log(decision);
CREATE INDEX IF NOT EXISTS idx_subjects_type ON subjects(subject_type);
CREATE INDEX IF NOT EXISTS idx_trust_metrics_updated ON trust_metrics(updated_at);
CREATE INDEX IF NOT EXISTS idx_verification_artifact ON verification_log(artifact_id);
CREATE INDEX IF NOT EXISTS idx_verification_time ON verification_log(verified_at);
CREATE INDEX IF NOT EXISTS idx_fl_updates_round ON fl_model_updates(round_number);
CREATE INDEX IF NOT EXISTS idx_fl_updates_node ON fl_model_updates(node_id);

-- ================================================================
-- Genesis block for hash chain
-- ================================================================
INSERT INTO hash_chain (timestamp, data_hash, previous_hash, hash)
VALUES (
    CURRENT_TIMESTAMP,
    'genesis',
    '0000000000000000000000000000000000000000000000000000000000000000',
    'a7ffc6f8bf1ed76651c14756a061d662f580ff4de43b49fa82d80a4b80f8434a'
) ON CONFLICT DO NOTHING;
