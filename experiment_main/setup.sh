#!/usr/bin/env bash
# ============================================================================
# ZT-AISDLC – One-Shot Environment Setup
# ============================================================================
# Usage:
#   chmod +x setup.sh && ./setup.sh
#
# Actions performed:
#   1. Create Python 3.11+ virtual environment
#   2. Install all pip requirements (including PyTorch, garak, pynacl, etc.)
#   3. Generate RS256 JWT key pair for gateway authentication
#   4. Build Docker Compose images
#   5. Start the virtual federated edge lab (15 containers)
#   6. Pull Ollama models into shared volume
#   7. Run health check on all services
# ============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  ZT-AISDLC Setup"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# ---- 1. Virtual environment ------------------------------------------------
VENV_DIR=".venv"
if [ ! -d "$VENV_DIR" ]; then
    echo "→ Creating virtual environment …"
    python3 -m venv "$VENV_DIR"
fi
# shellcheck disable=SC1091
source "$VENV_DIR/bin/activate"
pip install --quiet --upgrade pip setuptools wheel

# ---- 2. Install Python requirements ----------------------------------------
echo "→ Installing Python requirements …"
pip install --quiet -r requirements.txt

# ---- 3. Generate JWT keys --------------------------------------------------
KEY_DIR="infrastructure/gateway/keys"
mkdir -p "$KEY_DIR"
if [ ! -f "$KEY_DIR/private.pem" ]; then
    echo "→ Generating RS256 JWT key pair …"
    openssl genpkey -algorithm RSA -out "$KEY_DIR/private.pem" \
        -pkeyopt rsa_keygen_bits:2048 2>/dev/null
    openssl rsa -pubout -in "$KEY_DIR/private.pem" \
        -out "$KEY_DIR/public.pem" 2>/dev/null
    echo "  ✓ Keys written to $KEY_DIR/"
else
    echo "  ✓ JWT keys already exist"
fi

# ---- 4. Build Docker images ------------------------------------------------
echo "→ Building Docker images …"
(cd infrastructure && docker compose build --quiet)

# ---- 5. Start lab ----------------------------------------------------------
echo "→ Starting virtual federated edge lab (15 containers) …"
(cd infrastructure && docker compose up -d)
echo "  Waiting 30 s for services to initialise …"
sleep 30

# ---- 6. Pull Ollama models -------------------------------------------------
MODELS=(
    "phi3:mini"
    "codellama:7b-instruct-q4_K_M"
    "tinyllama:1.1b-chat-v1.0"
    "deepseek-coder:6.7b-instruct-q4_K_M"
    "starcoder:1b"
)
echo "→ Pulling Ollama models (first run may take a while) …"
for model in "${MODELS[@]}"; do
    echo "  Pulling $model …"
    docker exec zt-edge-ollama-1 ollama pull "$model" 2>/dev/null || true
done

# ---- 7. Health check -------------------------------------------------------
echo "→ Running service health check …"
python scripts/run_experiments.py --check-services || true

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  Setup complete.  Run experiments:"
echo ""
echo "    source .venv/bin/activate"
echo "    python scripts/run_experiments.py --all"
echo ""
echo "  Or use Make:"
echo "    make experiments"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
