# Identity Module

Provides cryptographic identity management for all ZT-AI-SDLC entities.

## Components

- `certificate_authority.py` — Issues and revokes X.509 certificates for edge nodes
- `agent_auth.py` — JWT-based agent authentication and token management
- `artifact_signer.py` — Ed25519 signing and verification for all artifacts
- `key_manager.py` — Key generation, rotation, and secure storage
