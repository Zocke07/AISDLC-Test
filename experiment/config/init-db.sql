-- ZT-AISDLC Database Initialization Script
-- Creates tables for artifact metadata and audit logging

-- Artifacts table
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

-- Subjects table for trust tracking
CREATE TABLE IF NOT EXISTS subjects (
    subject_id VARCHAR(256) PRIMARY KEY,
    subject_type VARCHAR(50) NOT NULL,
    trust_score FLOAT DEFAULT 0.5,
    last_seen TIMESTAMP WITH TIME ZONE,
    total_requests INTEGER DEFAULT 0,
    denied_requests INTEGER DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Audit log table (backup for Elasticsearch)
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
    metadata_json TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Hash chain table for integrity verification
CREATE TABLE IF NOT EXISTS hash_chain (
    index SERIAL PRIMARY KEY,
    timestamp TIMESTAMP WITH TIME ZONE NOT NULL,
    data_hash VARCHAR(64) NOT NULL,
    previous_hash VARCHAR(64) NOT NULL,
    hash VARCHAR(64) NOT NULL UNIQUE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_artifacts_type ON artifacts(artifact_type);
CREATE INDEX IF NOT EXISTS idx_artifacts_creator ON artifacts(creator_subject_id);
CREATE INDEX IF NOT EXISTS idx_artifacts_created ON artifacts(created_at);
CREATE INDEX IF NOT EXISTS idx_audit_timestamp ON audit_log(timestamp);
CREATE INDEX IF NOT EXISTS idx_audit_subject ON audit_log(subject_id);
CREATE INDEX IF NOT EXISTS idx_subjects_type ON subjects(subject_type);

-- Insert genesis block for hash chain
INSERT INTO hash_chain (timestamp, data_hash, previous_hash, hash)
VALUES (
    CURRENT_TIMESTAMP,
    'genesis',
    '0000000000000000000000000000000000000000000000000000000000000000',
    'a7ffc6f8bf1ed76651c14756a061d662f580ff4de43b49fa82d80a4b80f8434a'
) ON CONFLICT DO NOTHING;
