# Quick Start Guide: Virtual Laboratory Setup on RTX 4000 Ada

**For Thesis**: Integrating Zero-Trust Principles into the AI Software Development Life Cycle for Federated Edge AI Systems

**Hardware**: Nvidia RTX 4000 Ada Generation (20GB VRAM)

---

## Prerequisites

### Software Requirements

```yaml
operating_system: "Windows 11 with WSL2 Ubuntu 22.04" OR "Ubuntu 22.04 native"

required_software:
  - Docker Desktop (with GPU support) OR Docker CE + NVIDIA Container Toolkit
  - Python 3.10+
  - Git
  - NVIDIA Driver 535+
  - CUDA Toolkit 12.1+
  
disk_space: "~150GB"
  - AI models: ~50GB
  - Containers & data: ~40GB
  - Code repositories: ~10GB
  - Logs & results: ~50GB
```

### Installation Steps (Windows 11 + WSL2)

```powershell
# 1. Install WSL2 with Ubuntu 22.04
wsl --install -d Ubuntu-22.04

# 2. Install Docker Desktop with WSL2 backend
# Download from: https://www.docker.com/products/docker-desktop

# 3. Enable GPU support in Docker Desktop
# Settings → Resources → WSL Integration → Enable Ubuntu-22.04
# Settings → Resources → Advanced → Enable GPU

# 4. Verify GPU in Docker
wsl
docker run --rm --gpus all nvidia/cuda:12.1.0-base-ubuntu22.04 nvidia-smi
```

---

## Step 1: Clone Repository and Setup

```bash
# Inside WSL2 Ubuntu
cd ~
mkdir thesis-workspace
cd thesis-workspace

# Clone your framework code
git clone https://github.com/yourusername/ZT-AISDLC.git
cd ZT-AISDLC

# Create Python virtual environment
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt
```

**requirements.txt**:
```
fastapi==0.109.0
uvicorn[standard]==0.27.0
pydantic==2.5.0
sqlalchemy==2.0.25
psycopg2-binary==2.9.9
elasticsearch==8.11.0
prometheus-client==0.19.0
PyNaCl==1.5.0
cryptography==41.0.7
pandas==2.1.4
numpy==1.26.3
scikit-learn==1.3.2
scipy==1.11.4
matplotlib==3.8.2
seaborn==0.13.1
jupyter==1.0.0
pytest==7.4.3
```

---

## Step 2: Download AI Models

**Using Ollama** (Easier for beginners):

```bash
# Install Ollama in WSL2
curl -fsSL https://ollama.com/install.sh | sh

# Download models (total ~30GB)
ollama pull llama3:8b-instruct-q4_K_M     # 4.7GB - Node 1
ollama pull codellama:7b-instruct-q4_K_M  # 4.2GB - Node 2
ollama pull deepseek-coder:6.7b-instruct-q4_K_M  # 4.0GB - Node 4
ollama pull starcoder:1b                  # 720MB - Node 5
ollama pull tinyllama:1.1b-chat-v1.0      # 638MB - Node 3

# Verify models
ollama list
```

**Using vLLM** (Better performance, more complex):

```bash
# Install vLLM
pip install vllm==0.3.0

# Download models from HuggingFace
huggingface-cli login  # Enter your HF token

# Download quantized models
huggingface-cli download TheBloke/Llama-3-8B-Instruct-GPTQ --local-dir ./models/llama3-8b-gptq
huggingface-cli download TheBloke/CodeLlama-7B-Instruct-GPTQ --local-dir ./models/codellama-7b-gptq
```

**Recommendation for Thesis**: Start with **Ollama** (easier), switch to vLLM if you need more performance.

---

## Step 3: Set Up Docker Compose Environment

**docker-compose.yml** (Virtual Federated Lab):

```yaml
version: '3.8'

services:
  # CLOUD NODE - Policy Authority
  cloud-policy-server:
    image: postgres:15
    container_name: zt-cloud-postgres
    environment:
      POSTGRES_DB: zt_metadata
      POSTGRES_USER: zt_admin
      POSTGRES_PASSWORD: zt_secure_password
    volumes:
      - postgres-data:/var/lib/postgresql/data
    networks:
      - zt-network
    deploy:
      resources:
        limits:
          cpus: '4'
          memory: 8G

  cloud-opa:
    image: openpolicyagent/opa:latest
    container_name: zt-cloud-opa
    command: run --server --addr :8181
    ports:
      - "8181:8181"
    volumes:
      - ./opa-policies:/policies
    networks:
      - zt-network
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 2G

  cloud-elasticsearch:
    image: docker.elastic.co/elasticsearch/elasticsearch:8.11.0
    container_name: zt-cloud-elasticsearch
    environment:
      - discovery.type=single-node
      - xpack.security.enabled=false
    ports:
      - "9200:9200"
    volumes:
      - es-data:/usr/share/elasticsearch/data
    networks:
      - zt-network
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 4G

  # EDGE NODE 1 - High Resource (Llama 3 8B with GPU)
  edge-node-1:
    image: ollama/ollama:latest
    container_name: zt-edge-node-1
    runtime: nvidia
    environment:
      - NVIDIA_VISIBLE_DEVICES=0
      - OLLAMA_MODELS=/models
    volumes:
      - ollama-models:/models
    ports:
      - "11434:11434"
    networks:
      - zt-network
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 4G
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]

  edge-gateway-1:
    build: ./src/zt_gateway
    container_name: zt-edge-gateway-1
    environment:
      - EDGE_NODE_ID=1
      - OLLAMA_ENDPOINT=http://edge-node-1:11434
      - OPA_ENDPOINT=http://cloud-opa:8181
      - POSTGRES_HOST=cloud-policy-server
    ports:
      - "8001:8000"
    networks:
      - zt-network
    depends_on:
      - edge-node-1
      - cloud-opa
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 2G

  # EDGE NODE 2 - Medium Resource (CodeLlama 7B)
  edge-node-2:
    image: ollama/ollama:latest
    container_name: zt-edge-node-2
    runtime: nvidia
    environment:
      - NVIDIA_VISIBLE_DEVICES=0
      - OLLAMA_MODELS=/models
    volumes:
      - ollama-models:/models
    ports:
      - "11435:11434"
    networks:
      - zt-network
    deploy:
      resources:
        limits:
          cpus: '1'
          memory: 2G
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]

  edge-gateway-2:
    build: ./src/zt_gateway
    container_name: zt-edge-gateway-2
    environment:
      - EDGE_NODE_ID=2
      - OLLAMA_ENDPOINT=http://edge-node-2:11434
      - OPA_ENDPOINT=http://cloud-opa:8181
      - POSTGRES_HOST=cloud-policy-server
    ports:
      - "8002:8000"
    networks:
      - zt-network
    depends_on:
      - edge-node-2
      - cloud-opa

  # EDGE NODE 3 - Low Resource (TinyLlama CPU-only)
  edge-node-3:
    image: ollama/ollama:latest
    container_name: zt-edge-node-3
    environment:
      - OLLAMA_MODELS=/models
      - OLLAMA_NUM_GPU=0  # Force CPU
    volumes:
      - ollama-models:/models
    ports:
      - "11436:11434"
    networks:
      - zt-network
    deploy:
      resources:
        limits:
          cpus: '1'
          memory: 1G

  edge-gateway-3:
    build: ./src/zt_gateway
    container_name: zt-edge-gateway-3
    environment:
      - EDGE_NODE_ID=3
      - OLLAMA_ENDPOINT=http://edge-node-3:11434
      - OPA_ENDPOINT=http://cloud-opa:8181
      - POSTGRES_HOST=cloud-policy-server
    ports:
      - "8003:8000"
    networks:
      - zt-network
    depends_on:
      - edge-node-3
      - cloud-opa

  # EDGE NODE 4 - Code Specialist (DeepSeek Coder)
  edge-node-4:
    image: ollama/ollama:latest
    container_name: zt-edge-node-4
    runtime: nvidia
    environment:
      - NVIDIA_VISIBLE_DEVICES=0
      - OLLAMA_MODELS=/models
    volumes:
      - ollama-models:/models
    ports:
      - "11437:11434"
    networks:
      - zt-network
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 4G
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]

  edge-gateway-4:
    build: ./src/zt_gateway
    container_name: zt-edge-gateway-4
    environment:
      - EDGE_NODE_ID=4
      - OLLAMA_ENDPOINT=http://edge-node-4:11434
      - OPA_ENDPOINT=http://cloud-opa:8181
      - POSTGRES_HOST=cloud-policy-server
    ports:
      - "8004:8000"
    networks:
      - zt-network
    depends_on:
      - edge-node-4
      - cloud-opa

  # EDGE NODE 5 - Verification (StarCoder)
  edge-node-5:
    image: ollama/ollama:latest
    container_name: zt-edge-node-5
    runtime: nvidia
    environment:
      - NVIDIA_VISIBLE_DEVICES=0
      - OLLAMA_MODELS=/models
    volumes:
      - ollama-models:/models
    ports:
      - "11438:11434"
    networks:
      - zt-network
    deploy:
      resources:
        limits:
          cpus: '1'
          memory: 2G
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]

  edge-gateway-5:
    build: ./src/zt_gateway
    container_name: zt-edge-gateway-5
    environment:
      - EDGE_NODE_ID=5
      - OLLAMA_ENDPOINT=http://edge-node-5:11434
      - OPA_ENDPOINT=http://cloud-opa:8181
      - POSTGRES_HOST=cloud-policy-server
    ports:
      - "8005:8000"
    networks:
      - zt-network
    depends_on:
      - edge-node-5
      - cloud-opa

  # MONITORING
  prometheus:
    image: prom/prometheus:latest
    container_name: zt-prometheus
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
      - prometheus-data:/prometheus
    ports:
      - "9090:9090"
    networks:
      - zt-network

  grafana:
    image: grafana/grafana:latest
    container_name: zt-grafana
    ports:
      - "3000:3000"
    volumes:
      - grafana-data:/var/lib/grafana
    networks:
      - zt-network

networks:
  zt-network:
    driver: bridge

volumes:
  postgres-data:
  es-data:
  ollama-models:
  prometheus-data:
  grafana-data:
```

---

## Step 4: Start Virtual Laboratory

```bash
# Navigate to project root
cd ~/thesis-workspace/ZT-AISDLC

# Build custom images
docker-compose build

# Start all services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f

# Load models into Ollama containers
docker exec zt-edge-node-1 ollama pull llama3:8b-instruct-q4_K_M
docker exec zt-edge-node-2 ollama pull codellama:7b-instruct-q4_K_M
docker exec zt-edge-node-3 ollama pull tinyllama:1.1b-chat-v1.0
docker exec zt-edge-node-4 ollama pull deepseek-coder:6.7b-instruct-q4_K_M
docker exec zt-edge-node-5 ollama pull starcoder:1b

# Verify AI models are working
curl http://localhost:8001/generate -X POST -d '{"prompt": "Write a Python hello world function"}'
```

---

## Step 5: Run Experiments

```bash
# Activate Python environment
source venv/bin/activate

# Run individual experiments
python experiments/exp1_performance.py  # ~2 hours
python experiments/exp2_integrity.py     # ~4 hours
python experiments/exp3_audit.py         # ~24 hours (continuous)
python experiments/exp4_boundaries.py    # ~2 hours
python experiments/exp5_edge_threats.py  # ~6 hours
python experiments/exp6_comparison.py    # ~8 hours

# OR run all experiments sequentially
./experiments/run_all.sh  # ~48 hours total
```

---

## Step 6: Analyze Results

```bash
# Start Jupyter Notebook
cd analysis/notebooks
jupyter notebook

# Open analysis notebooks:
# - exp1_performance_analysis.ipynb
# - exp2_integrity_analysis.ipynb
# - ... (one per experiment)
# - comparative_analysis.ipynb (for EXP-6)

# Generate all figures
python analysis/generate_figures.py

# Run statistical tests
python analysis/statistical_tests.py > results/statistics.txt
```

---

## Resource Usage Estimates

| Component | CPU | RAM | VRAM | Disk |
|-----------|-----|-----|------|------|
| Cloud Node (Postgres + OPA + ES) | 8 cores | 14GB | - | 20GB |
| Edge Node 1 (Llama 3 8B) | 2 cores | 4GB | 8GB | - |
| Edge Node 2 (CodeLlama 7B) | 1 core | 2GB | 4GB | - |
| Edge Node 3 (TinyLlama CPU) | 1 core | 1GB | - | - |
| Edge Node 4 (DeepSeek 6.7B) | 2 cores | 4GB | 6GB | - |
| Edge Node 5 (StarCoder 1B) | 1 core | 2GB | 1GB | - |
| **TOTAL** | **15 cores** | **27GB RAM** | **19GB VRAM** | **~100GB disk** |

**Your RTX 4000 Ada**: 20GB VRAM → **Perfect fit!**  
**Recommended Workstation**: 16 cores, 32GB RAM minimum

---

## Troubleshooting

### Issue 1: Docker Can't See GPU

```bash
# Check NVIDIA Docker runtime
docker run --rm --gpus all nvidia/cuda:12.1.0-base-ubuntu22.04 nvidia-smi

# If fails, install NVIDIA Container Toolkit
distribution=$(. /etc/os-release;echo $ID$VERSION_ID)
curl -s -L https://nvidia.github.io/nvidia-docker/gpgkey | sudo apt-key add -
curl -s -L https://nvidia.github.io/nvidia-docker/$distribution/nvidia-docker.list | \
  sudo tee /etc/apt/sources.list.d/nvidia-docker.list

sudo apt-get update && sudo apt-get install -y nvidia-container-toolkit
sudo systemctl restart docker
```

### Issue 2: Out of VRAM

**Solution**: Use smaller quantized models or fewer concurrent nodes

```yaml
# Alternative: Run nodes sequentially instead of all at once
# Start only nodes 1-3 for EXP-1, then stop them and start 4-5 for EXP-2
```

### Issue 3: Ollama Model Download Fails

```bash
# Manual download
cd ~/thesis-workspace
mkdir -p ollama-models
cd ollama-models

# Download from HuggingFace directly
wget https://huggingface.co/meta-llama/Llama-3-8B-Instruct/resolve/main/model.safetensors
```

---

## Timeline for Setup

| Task | Time Required |
|------|--------------|
| Install prerequisites (Docker, CUDA) | 2-4 hours |
| Download AI models (~50GB) | 4-8 hours (depending on internet) |
| Build Docker images | 30 minutes |
| Test setup | 1 hour |
| **TOTAL** | **~1 day** |

---

## Next Steps

Once virtual lab is running:

1. ✅ Validate all 5 edge nodes respond to prompts
2. ✅ Test ZT policy enforcement (send unauthorized request → should block)
3. ✅ Verify audit logging (check Elasticsearch)
4. ✅ Run pilot experiment (small scale)
5. ✅ Execute full experimental protocol (Weeks 9-13)

---

## Cost Breakdown (If Buying Hardware)

| Item | Estimated Cost (USD) |
|------|---------------------|
| Nvidia RTX 4000 Ada Generation (20GB) | $1,100 |
| Workstation PC (16 cores, 64GB RAM, 1TB SSD) | $1,500 |
| **TOTAL** | **~$2,600** |

**Alternative**: Rent cloud GPU (AWS g5.2xlarge) = ~$1.20/hour × 48 hours experiments = **$58**

---

**You're ready to start! 🚀**

For detailed experimental procedures, see:
- [VIRTUAL_LAB_RESEARCH_PLAN.md](VIRTUAL_LAB_RESEARCH_PLAN.md) (Full research plan)
- [experiments/](experiments/) folder (Python scripts for each experiment)
