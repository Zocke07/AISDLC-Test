# ============================================================================
# ZT-AISDLC  –  Master's Thesis Experiment Makefile
# ============================================================================
#
# Usage:
#   make setup          # Create venv, install deps, generate JWT keys
#   make infra-up       # Start Docker Compose lab
#   make infra-down     # Tear down Docker Compose lab
#   make pull-models    # Pull all required Ollama models
#   make check          # Verify all services are healthy
#   make experiments    # Run all three experiments (A, B, C) n=500
#   make test           # Run unit tests (hash-chain, trust engine)
#   make clean          # Remove generated artefacts
#   make help           # Show this help
#
# Prerequisites:
#   - Python >= 3.11
#   - Docker Desktop with NVIDIA GPU support
#   - ~20 GB VRAM for full lab (RTX 4000 Ada target)
# ============================================================================

SHELL       := /bin/bash
PYTHON      ?= python3
VENV        := .venv
PIP         := $(VENV)/bin/pip
PY          := $(VENV)/bin/python
INFRA       := infrastructure
COMPOSE     := docker compose -f $(INFRA)/docker-compose.yml
RESULTS     := results

# Windows compatibility
ifeq ($(OS),Windows_NT)
  PIP  := $(VENV)\Scripts\pip
  PY   := $(VENV)\Scripts\python
endif

.PHONY: help setup venv deps keys infra-up infra-down pull-models check \
        experiments exp-a exp-b exp-c test lint clean

help:  ## Show available targets
	@grep -E '^[a-zA-Z_-]+:.*##' $(MAKEFILE_LIST) | \
	  awk 'BEGIN {FS = ":.*##"}; {printf "  \033[36m%-18s\033[0m %s\n", $$1, $$2}'

# ---- Setup -----------------------------------------------------------------

setup: venv deps keys  ## Full setup: venv + deps + JWT keys

venv:  ## Create Python virtual environment
	$(PYTHON) -m venv $(VENV)
	$(PIP) install --upgrade pip setuptools wheel

deps:  ## Install Python dependencies
	$(PIP) install -r requirements.txt

keys:  ## Generate RS256 JWT key pair for gateway
	@mkdir -p $(INFRA)/gateway/keys
	@if [ ! -f $(INFRA)/gateway/keys/private.pem ]; then \
	  openssl genpkey -algorithm RSA -out $(INFRA)/gateway/keys/private.pem -pkeyopt rsa_keygen_bits:2048 && \
	  openssl rsa -pubout -in $(INFRA)/gateway/keys/private.pem -out $(INFRA)/gateway/keys/public.pem && \
	  echo "✓ JWT key pair generated"; \
	else \
	  echo "✓ JWT key pair already exists"; \
	fi

# ---- Infrastructure --------------------------------------------------------

infra-up:  ## Start Docker Compose virtual lab
	$(COMPOSE) up -d --build
	@echo "Waiting for services …"
	@sleep 10
	$(COMPOSE) ps

infra-down:  ## Tear down Docker Compose virtual lab
	$(COMPOSE) down -v

pull-models:  ## Pull all required Ollama models
	@for m in phi3:mini codellama:7b-instruct-q4_K_M tinyllama:1.1b-chat-v1.0 \
	           deepseek-coder:6.7b-instruct-q4_K_M starcoder:1b; do \
	  echo "Pulling $$m …"; \
	  docker exec zt-edge-ollama-1 ollama pull $$m 2>/dev/null || true; \
	done

check:  ## Verify all services are healthy
	$(PY) scripts/run_experiments.py --check-services

# ---- Experiments -----------------------------------------------------------

experiments: exp-a exp-b exp-c  ## Run all experiments (A, B, C)
	@echo "All experiments complete.  Results in $(RESULTS)/"

exp-a:  ## Experiment A – Performance overhead (n=500)
	$(PY) scripts/run_experiments.py --experiment a --iterations 500

exp-b:  ## Experiment B – Federated integrity (n=500)
	$(PY) scripts/run_experiments.py --experiment b --iterations 500

exp-c:  ## Experiment C – Threat detection (n=500)
	$(PY) scripts/run_experiments.py --experiment c --iterations 500

# ---- Quality ---------------------------------------------------------------

test:  ## Run unit tests
	$(PY) -m pytest tests/ -v --tb=short

lint:  ## Lint Python sources
	$(PY) -m flake8 --max-line-length 120 --ignore=E501,W503 \
	  baselines/ clients/ experiments/ utils/ federated/ infrastructure/gateway/

# ---- Cleanup ---------------------------------------------------------------

clean:  ## Remove generated artefacts
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -name '*.pyc' -delete 2>/dev/null || true
	rm -rf .pytest_cache
