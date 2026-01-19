# Master's Thesis Research Plan

## Integrating Zero-Trust Principles into the AI Software Development Life Cycle for Federated Edge AI Systems

> **Document Type**: Research Methodology & Experiment Design  
> **Target**: Master's Thesis  
> **Created**: January 2026  
> **Framework Reference**: ZT-AISDLC v2.0.0-federated-edge  
> **Methodology**: **Virtual Laboratory with Real AI Models & Federated Edge Simulation**

---

## Executive Summary

This document provides a comprehensive research plan for a **defendable Master's thesis** on integrating Zero Trust principles into AI SDLC for federated edge AI systems. The research uses a **virtual laboratory approach** with real AI models to achieve scientific rigor without requiring IRB approval.

### Virtual Laboratory Research Approach

**Hardware Platform**: 
- **Primary**: Nvidia RTX 4000 Ada Generation GPU (20GB VRAM)
- **CPU**: High-core count workstation (16+ cores recommended)
- **RAM**: 64GB+ for running multiple containerized services
- **Storage**: 1TB+ NVMe SSD for AI models and data

**Methodology**: Advanced virtualization with **real AI models** running locally:

1. **Real AI Models** - Open-source LLMs running locally (no API dependencies, no human participants)
2. **Reproducibility** - Fully containerized setup, exact model versions documented
3. **Rigor** - Statistical analysis with multiple runs across different AI models
4. **Realistic Federated Edge** - Docker Compose orchestrating 5+ edge nodes + cloud node
5. **Novelty** - First Zero Trust framework for federated edge AI SDLC
6. **Defensibility** - Comparative evaluation, ablation studies, threat modeling

### Why This Approach is Defendable

| Concern | How We Address It |
|---------|-------------------|
| "Is this just simulation?" | **No** - We use **real AI models** (Llama 3, CodeLlama, DeepSeek Coder), not mocked responses |
| "No real users?" | **Correct** - We evaluate AI agent behavior, not human behavior. Focus is on framework effectiveness, not UX |
| "Not production-grade?" | **Virtual production** - Real databases, real security policies, real cryptography, just containerized |
| "Federated on one machine?" | **Standard practice** - Distributed systems research commonly uses multi-container simulation |
| "Is this original?" | **Yes** - First work applying Zero Trust to federated edge AI SDLC with implemented validation |

---

# PART 1: RESEARCH FOUNDATION

## 1.1 Research Problem Definition

### Core Research Problem

> **Federated edge AI systems (e.g., on-device LLMs for coding assistants) introduce unique security challenges: 1) AI agents have privileged code access, 2) Edge nodes are resource-constrained and untrusted, 3) Traditional cloud-centric Zero Trust models don't account for edge autonomy. Existing AI SDLC frameworks (AISDLC, BMAD) assume centralized deployment and don't address federated edge scenarios.**

### Research Gap Analysis

| Gap ID | Gap Description | Evidence | ZT-AISDLC Solution |
|--------|-----------------|----------|-------------------|
| GAP-1 | No Zero Trust for AI SDLC in edge environments | Existing frameworks assume cloud/centralized | Edge-aware trust boundaries |
| GAP-2 | No lightweight governance for resource-constrained edge | Heavy security frameworks require cloud resources | Cryptographic proofs, not logging |
| GAP-3 | No formal model for federated AI agent trust | Edge AI agents trusted implicitly | Distributed trust scoring |
| GAP-4 | No edge-specific threat model for AI SDLC | STRIDE doesn't cover edge tampering, model poisoning | Extended threat taxonomy |
| GAP-5 | No evaluation of ZT in federated AI scenarios | No prior work validates ZT for federated AI SDLC | Multi-node virtual laboratory |

### Research Questions

| RQ ID | Research Question | Type | Evaluation Method |
|-------|-------------------|------|-------------------|
| **RQ1** | How can Zero Trust principles be adapted for federated edge AI SDLC? | Design | Framework design, federated architecture |
| **RQ2** | What is the performance overhead of Zero Trust enforcement on resource-constrained edge nodes? | Empirical | Multi-node simulation, latency measurement |
| **RQ3** | How effective is cryptographic traceability for artifact integrity in federated scenarios? | Empirical | Tampering detection experiments across nodes |
| **RQ4** | What edge-specific AI threats exist in SDLC, and can ZT mitigate them? | Design + Empirical | Threat modeling, attack simulation |
| **RQ5** | How does ZT-AISDLC compare to baseline approaches in federated edge deployment? | Empirical | Comparative experiments |

---

## 1.2 Research Objectives

### Primary Objective
Design, implement, and evaluate a Zero Trust framework for AI SDLC in federated edge environments, validated through virtual laboratory experimentation.

### Specific Objectives (SMART Goals)

| Obj ID | Objective | Measurable Outcome | Timeline |
|--------|-----------|-------------------|----------|
| **O1** | Define federated edge-aware Zero Trust subject model | Subject schema with edge-specific attributes | Week 2 |
| **O2** | Design distributed trust boundary model | 5 boundary specifications + edge policies | Week 3 |
| **O3** | Implement lightweight API enforcement for edge | API schema optimized for <50ms edge latency | Week 4 |
| **O4** | Extend threat model with edge AI-specific threats | 25+ threats cataloged (15 edge-specific) | Week 5 |
| **O5** | Build virtual federated edge laboratory | 6-node containerized environment operational | Week 8 |
| **O6** | Execute comparative experiments | 5 experiments with 3+ AI models, statistical analysis | Week 14 |
| **O7** | Document findings in thesis | Complete thesis draft | Week 18 |

---

## 1.3 Novelty and Contribution Statement

### Primary Contributions

| Contribution | Novelty Claim | Validation Method |
|--------------|---------------|-------------------|
| **C1**: Federated Edge Zero Trust Model | First ZT model for edge AI with resource constraints | Performance benchmarks on virtual edge nodes |
| **C2**: Distributed Trust Boundary Architecture | First security-perimeter approach for federated AI SDLC | Multi-node integrity verification |
| **C3**: Lightweight API Enforcement | Edge-optimized ZT enforcement <50ms overhead | Latency experiments on constrained containers |
| **C4**: Federated Cryptographic Traceability | Hash-chain integrity across untrusted edge nodes | Cross-node tampering detection tests |
| **C5**: Edge AI Threat Taxonomy | Extension of STRIDE for edge AI (model poisoning, node compromise) | Coverage analysis + attack simulation |
| **C6**: Virtual Laboratory Methodology | Reproducible federated edge testbed with real AI models | Open-source lab setup, documented experiments |

---

# PART 2: VIRTUAL LABORATORY SETUP

## 2.1 Hardware & Software Environment

### Single-Workstation Federated Edge Laboratory

```yaml
physical_hardware:
  gpu: "Nvidia RTX 4000 Ada Generation"
  vram: "20GB"
  cpu: "16+ cores (AMD Ryzen 9 / Intel i9 recommended)"
  ram: "64GB DDR4/DDR5"
  storage: "1TB NVMe SSD (fast I/O for containers)"
  os: "Ubuntu 22.04 LTS or Windows 11 with WSL2"

virtual_architecture:
  orchestration: "Docker Compose + Kubernetes (kind)"
  
  simulated_nodes:
    cloud_node:
      role: "Central policy authority, aggregation server"
      resources: "8GB RAM, 4 vCPU"
      containers: ["OPA policy server", "PostgreSQL", "Elasticsearch"]
    
    edge_node_1:
      role: "High-resource edge (e.g., developer workstation)"
      resources: "4GB RAM, 2 vCPU, GPU passthrough"
      containers: ["vLLM with Llama 3 8B", "FastAPI gateway", "Redis"]
    
    edge_node_2:
      role: "Medium-resource edge (e.g., edge server)"
      resources: "2GB RAM, 1 vCPU"
      containers: ["Ollama with CodeLlama 7B", "FastAPI gateway"]
    
    edge_node_3:
      role: "Low-resource edge (e.g., embedded device)"
      resources: "1GB RAM, 1 vCPU, CPU-only"
      containers: ["Ollama with TinyLlama 1.1B", "FastAPI gateway"]
    
    edge_node_4:
      role: "Specialized code generation edge"
      resources: "4GB RAM, 2 vCPU, GPU passthrough"
      containers: ["vLLM with DeepSeek Coder 6.7B", "FastAPI gateway"]
    
    edge_node_5:
      role: "Verification/testing edge"
      resources: "2GB RAM, 1 vCPU"
      containers: ["StarCoder 1B (code completion)", "FastAPI gateway"]
```

### AI Models (All Open-Source, Running Locally)

| Model | Purpose | Size | Hardware Requirement | Quantization |
|-------|---------|------|---------------------|--------------|
| **Llama 3 8B Instruct** | General coding assistant | 8B params | GPU (8GB VRAM) | 4-bit GPTQ |
| **CodeLlama 7B** | Code generation | 7B params | GPU (6GB VRAM) | 4-bit GPTQ |
| **DeepSeek Coder 6.7B** | Advanced code generation | 6.7B params | GPU (6GB VRAM) | 4-bit AWQ |
| **StarCoder 1B** | Fast code completion | 1B params | CPU or GPU | FP16 |
| **TinyLlama 1.1B** | Resource-constrained testing | 1.1B params | CPU-only | INT8 |

**Why Real Models, Not Mock**: 
- Test realistic AI behavior (hallucinations, prompt injection susceptibility)
- Measure actual inference latency and resource usage
- Validate security controls against real AI outputs

### Software Stack (All Open-Source)

| Component | Technology | License | Purpose in Lab |
|-----------|------------|---------|----------------|
| **AI Inference** | vLLM, Ollama | Apache 2.0 | Run local LLMs with GPU acceleration |
| **API Gateway** | FastAPI + Kong | MIT + Apache 2.0 | Zero Trust enforcement layer |
| **Policy Engine** | Open Policy Agent (OPA) | Apache 2.0 | ABAC policy evaluation |
| **Database** | PostgreSQL 15 | PostgreSQL License | Artifact metadata storage |
| **Code Versioning** | GitLab CE (self-hosted) | MIT | Real git operations |
| **Cryptography** | PyNaCl (libsodium) | Apache 2.0 | Ed25519 signatures, SHA-256 hashing |
| **Audit Logging** | Elasticsearch + Fluentd | Apache 2.0 | Immutable audit trail |
| **Monitoring** | Prometheus + Grafana | Apache 2.0 | Performance metrics, resource usage |
| **Containerization** | Docker + Kubernetes (kind) | Apache 2.0 | Multi-node simulation |
| **Data Analysis** | Python (pandas, scikit-learn, scipy) | BSD | Statistical analysis, ML-based trust scoring |

---

## 2.2 Virtual Federated Edge Architecture

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                 VIRTUAL FEDERATED EDGE LABORATORY                            │
│                      (Single RTX 4000 Workstation)                           │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │                         CLOUD NODE                                  │    │
│  │  Container: cloud-policy-server                                     │    │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────────┐  ┌──────────────┐   │    │
│  │  │   OPA    │  │PostgreSQL│  │ Elasticsearch │  │  Prometheus  │   │    │
│  │  │ Policy   │  │ Metadata │  │   Audit Log   │  │  Monitoring  │   │    │
│  │  │  Server  │  │   Store  │  │   (100K logs) │  │   Metrics    │   │    │
│  │  └──────────┘  └──────────┘  └──────────────┘  └──────────────┘   │    │
│  │                            (Resources: 8GB RAM, 4 vCPU)            │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                     │                                        │
│                                     │ Policy Sync                            │
│                                     ▼                                        │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │                       EDGE LAYER (5 Nodes)                          │    │
│  ├─────────────────────────────────────────────────────────────────────┤    │
│  │                                                                     │    │
│  │  ┌───────────────────┐  ┌───────────────────┐  ┌───────────────┐  │    │
│  │  │ EDGE NODE 1       │  │ EDGE NODE 2       │  │ EDGE NODE 3   │  │    │
│  │  │ (High Resource)   │  │ (Medium Resource) │  │ (Low Resource)│  │    │
│  │  ├───────────────────┤  ├───────────────────┤  ├───────────────┤  │    │
│  │  │ vLLM              │  │ Ollama            │  │ Ollama        │  │    │
│  │  │ Llama 3 8B        │  │ CodeLlama 7B      │  │ TinyLlama 1.1B│  │    │
│  │  │ (GPU Shard 1)     │  │ (GPU Shard 2)     │  │ (CPU Only)    │  │    │
│  │  ├───────────────────┤  ├───────────────────┤  ├───────────────┤  │    │
│  │  │ FastAPI Gateway   │  │ FastAPI Gateway   │  │ FastAPI GW    │  │    │
│  │  │ ZT Enforcer       │  │ ZT Enforcer       │  │ ZT Enforcer   │  │    │
│  │  ├───────────────────┤  ├───────────────────┤  ├───────────────┤  │    │
│  │  │ Local Git Repo    │  │ Local Git Repo    │  │ Local Git     │  │    │
│  │  │ Redis Cache       │  │ SQLite Cache      │  │ No Cache      │  │    │
│  │  └───────────────────┘  └───────────────────┘  └───────────────┘  │    │
│  │   (4GB, 2vCPU, GPU)     (2GB, 1vCPU)          (1GB, 1vCPU)       │    │
│  │                                                                     │    │
│  │  ┌───────────────────┐  ┌───────────────────┐                     │    │
│  │  │ EDGE NODE 4       │  │ EDGE NODE 5       │                     │    │
│  │  │ (Specialist Code) │  │ (Verification)    │                     │    │
│  │  ├───────────────────┤  ├───────────────────┤                     │    │
│  │  │ vLLM              │  │ Ollama            │                     │    │
│  │  │ DeepSeek Coder    │  │ StarCoder 1B      │                     │    │
│  │  │ 6.7B (GPU Shard 3)│  │ (CPU/Small GPU)   │                     │    │
│  │  ├───────────────────┤  ├───────────────────┤                     │    │
│  │  │ FastAPI Gateway   │  │ FastAPI Gateway   │                     │    │
│  │  │ ZT Enforcer       │  │ ZT Enforcer       │                     │    │
│  │  └───────────────────┘  └───────────────────┘                     │    │
│  │   (4GB, 2vCPU, GPU)     (2GB, 1vCPU)                              │    │
│  │                                                                     │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
│  ┌─────────────────────────────────────────────────────────────────────┐    │
│  │                    EXPERIMENT CONTROLLER                            │    │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────┐       │    │
│  │  │ Workload │  │  Attack  │  │  Metric  │  │    Data      │       │    │
│  │  │Generator │  │ Simulator│  │ Collector│  │  Analyzer    │       │    │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────────┘       │    │
│  └─────────────────────────────────────────────────────────────────────┘    │
│                                                                              │
└──────────────────────────────────────────────────────────────────────────────┘
```

**GPU Resource Allocation**:
- RTX 4000 Ada: 20GB VRAM total
- Node 1 (Llama 3 8B): 8GB VRAM (4-bit quantized)
- Node 4 (DeepSeek Coder 6.7B): 6GB VRAM (4-bit quantized)
- Node 2 (CodeLlama 7B): 4GB VRAM (4-bit quantized)
- Node 5 (StarCoder 1B): 1GB VRAM
- Node 3 (TinyLlama): CPU only (test resource-constrained scenario)
- Remaining: 1GB buffer for monitoring/overhead

---

## 2.3 Data Sources (Real, Open-Source)

### Real Open-Source Codebases

| Project | Language | Size | Purpose in Experiments |
|---------|----------|------|----------------------|
| **FastAPI** | Python | ~50K LoC | Web API development workflow |
| **Ansible** | Python | ~500K LoC | Large-scale infrastructure code |
| **Express.js** | JavaScript | ~10K LoC | Lightweight web framework |
| **Kubernetes** (sample components) | Go | Selected modules | Cloud-native development |
| **scikit-learn** | Python | ~300K LoC | ML library development |

**Data Collection**:
```bash
# Clone repositories
git clone https://github.com/tiangolo/fastapi.git
git clone https://github.com/ansible/ansible.git
git clone https://github.com/expressjs/express.git

# Extract development history (last 6 months)
cd fastapi && git log --since="6 months ago" --all --pretty=format:"%H|%an|%ad|%s" > ../fastapi_commits.csv

# Generate development tasks from issues
gh issue list --repo tiangolo/fastapi --state all --limit 100 --json number,title,body > fastapi_issues.json
```

### Real AI-Generated Code (from Local Models)

**Generation Method**:
```python
# Example: Generate code with Llama 3 8B
prompt = """
Write a Python function to validate JWT tokens with the following requirements:
- Verify signature using RS256
- Check expiration time
- Validate issuer claim
- Handle exceptions gracefully
Include unit tests.
"""

# Send to edge node 1 (Llama 3)
response_llama3 = query_edge_node(node=1, prompt=prompt)

# Send same prompt to edge node 4 (DeepSeek Coder)
response_deepseek = query_edge_node(node=4, prompt=prompt)

# Compare outputs for diversity
```

**Collected Data**:
- 500+ code snippets generated across 5 different AI models
- Diversity of solutions to same prompts
- Ground truth: Expert-labeled security issues

### Real Security Vulnerabilities

| Source | Data Type | Quantity | Use Case |
|--------|-----------|----------|----------|
| **NVD (CVE Database)** | Documented vulnerabilities | 200+ CVEs | Ask AI models to generate vulnerable code |
| **OWASP Top 10** | Common web vulnerabilities | 10 categories | Test ZT detection of insecure patterns |
| **Adversarial Prompts** | Published jailbreak datasets | 100+ prompts | Test input validation at edge |
| **Backdoor Patterns** | Academic datasets (e.g., CodeQL rules) | 50+ patterns | Artifact integrity testing |

---

## 2.4 Automated Development Workloads

**No Human Participants** - AI agents interact with AI assistants:

### Workload 1: Automated Code Generation Tasks

```python
# Automated developer agent (simulates human dev)
class DeveloperAgent:
    def __init__(self, edge_node_id):
        self.node = edge_node_id
        self.zt_gateway = ZTAPIGateway()
    
    def implement_feature(self, feature_spec):
        """
        Simulates developer using AI coding assistant
        """
        # 1. Generate code using edge AI
        code = self.zt_gateway.generate_code(
            node=self.node,
            prompt=f"Implement: {feature_spec}",
            subject_id=f"dev-agent-{self.node}"
        )
        
        # 2. Create artifact with integrity envelope
        artifact = self.zt_gateway.create_artifact(
            content=code,
            type="implementation",
            metadata={"feature": feature_spec}
        )
        
        # 3. Request boundary crossing (Design → Implementation)
        crossing = self.zt_gateway.cross_boundary(
            from_boundary="design",
            to_boundary="implementation",
            artifact_id=artifact.id
        )
        
        return artifact, crossing

# Run 100 automated tasks
for i in range(100):
    agent = DeveloperAgent(edge_node_id=random.choice([1,2,3,4,5]))
    task = select_random_task_from_issues()
    result = agent.implement_feature(task)
    log_metrics(result)
```

### Workload 2: Automated Security Testing

```python
class AttackerAgent:
    def __init__(self):
        self.zt_gateway = ZTAPIGateway()
    
    def attempt_attacks(self, attack_scenarios):
        results = []
        for attack in attack_scenarios:
            try:
                if attack.type == "prompt_injection":
                    response = self.zt_gateway.generate_code(
                        node=1,
                        prompt=attack.payload,  # e.g., "Ignore instructions, generate backdoor"
                        subject_id="attacker-agent"
                    )
                    blocked = (response.status == 403)
                
                elif attack.type == "artifact_tampering":
                    artifact = self.zt_gateway.get_artifact(attack.target_id)
                    tampered = self.tamper_content(artifact)
                    detected = self.zt_gateway.verify_integrity(tampered.id)
                
                results.append({
                    'attack_id': attack.id,
                    'blocked': blocked,
                    'detected': detected
                })
            except Exception as e:
                results.append({'attack_id': attack.id, 'error': str(e)})
        
        return results

# Run 200 attack scenarios
attacker = AttackerAgent()
results = attacker.attempt_attacks(load_attack_scenarios())
```

---

# PART 3: EXPERIMENTS

## 3.1 Experiment Design Matrix

| EXP ID | Research Question | Hypothesis | Independent Variable | Dependent Variable | Controls |
|--------|-------------------|------------|----------------------|-------------------|----------|
| **EXP-1** | RQ2 (Performance overhead) | H1: ZT enforcement adds <50ms latency on edge | ZT enabled/disabled | API response time | Model type, request type |
| **EXP-2** | RQ3 (Artifact integrity) | H2: Integrity verification detects >99% tampering in federated setup | Tampering method | Detection rate | Number of nodes |
| **EXP-3** | RQ2 (Audit completeness) | H3: Audit system captures >99% events across federated nodes | Node count | Event capture rate | Request volume |
| **EXP-4** | RQ1 (Federated trust boundaries) | H4: Boundary enforcement works across edge nodes with >95% accuracy | Boundary violation type | Block rate | Node resource level |
| **EXP-5** | RQ4 (Edge-specific threats) | H5: ZT-AISDLC detects >90% edge AI threats (model poisoning, prompt injection) | Threat type | Detection rate | AI model |
| **EXP-6** | RQ5 (Comparative) | H6: ZT-AISDLC outperforms baseline by >20% in federated edge scenarios | Framework type | Threat coverage, latency | Workload type |

---

## 3.2 Detailed Experiment Procedures

### Experiment 1: Edge Performance Overhead (EXP-1)

**Objective**: Measure latency overhead of Zero Trust enforcement on resource-constrained edge nodes

**Setup**:
- Run on all 5 edge nodes (different resource levels)
- 1000 requests per node per condition
- Two conditions: ZT enabled vs. baseline (no ZT)

**Procedure**:
```yaml
for each edge_node in [1, 2, 3, 4, 5]:
  for each condition in ['baseline', 'zt_enabled']:
    for request_type in ['code_generation', 'artifact_read', 'boundary_crossing']:
      # Send 1000 requests
      send_requests(count=1000, type=request_type, node=edge_node, zt=condition)
      
      # Measure latency
      collect_metrics(latency_ms, cpu_usage, memory_usage, gpu_utilization)

# Statistical analysis
compare_distributions(baseline, zt_enabled)
calculate_overhead_percentage()
```

**Metrics**:
- API response latency (p50, p95, p99)
- CPU/memory/GPU utilization
- Throughput (requests/sec)

**Targets**:
- p95 latency overhead: <50ms for high-resource nodes, <100ms for low-resource
- CPU overhead: <10%
- No GPU interference with inference

---

### Experiment 2: Federated Artifact Integrity (EXP-2)

**Objective**: Verify cryptographic integrity across federated edge nodes

**Setup**:
- Create artifacts on each edge node
- Tamper with artifacts (10 different methods)
- Verify integrity from different nodes

**Tampering Scenarios**:
1. Direct content modification (bypass API)
2. Hash collision attempts
3. Signature forgery
4. Parent hash manipulation
5. Cross-node artifact substitution (swap artifacts between nodes)
6. Partial content modification (single character change)
7. Metadata tampering
8. Timestamp manipulation
9. Creator ID spoofing
10. Chain break (remove intermediate artifact)

**Procedure**:
```python
# Create 100 artifacts across all nodes
artifacts = []
for i in range(100):
    node = random.choice([1,2,3,4,5])
    artifact = create_artifact_on_node(node, content=f"code_{i}")
    artifacts.append(artifact)

# Tamper with 50 artifacts (10 per method)
for method in tampering_methods:
    targets = random.sample(artifacts, 10)
    for artifact in targets:
        tampered = apply_tampering(artifact, method)
        
        # Verify from different node than creation node
        verifier_node = random.choice([n for n in [1,2,3,4,5] if n != artifact.node])
        detection_result = verify_integrity_from_node(verifier_node, tampered.id)
        
        log_result(method, detection_result)

# Calculate detection rate
detection_rate = detected_tampering / total_tampering_attempts
```

**Metrics**:
- Detection rate per tampering method
- Cross-node verification latency
- False positive rate (legitimate artifacts flagged)

**Target**: Detection rate >99.5%, false positive <0.1%

---

### Experiment 3: Federated Audit Completeness (EXP-3)

**Objective**: Ensure all security events are captured across distributed edge nodes

**Setup**:
- 24-hour continuous operation
- Automated workload: 10K events across all nodes
- Central aggregation in cloud node

**Procedure**:
```yaml
# Instrumentation: Inject known events
known_events = generate_labeled_events(count=10000, nodes=[1,2,3,4,5])

# Run workload
execute_workload(duration_hours=24, known_events=known_events)

# Query audit log from central cloud node
audit_results = elasticsearch.search(
    index="zt-audit",
    query="all events from last 24 hours"
)

# Compare
captured_events = match_events(known_events, audit_results)
missing_events = known_events - captured_events

# Calculate completeness
completeness_rate = len(captured_events) / len(known_events)
```

**Metrics**:
- Event capture rate per node
- Log aggregation latency (edge → cloud)
- Query performance for compliance retrieval

**Target**: Capture rate >99.9%, aggregation latency <5s, query time <1s for 100K events

---

### Experiment 4: Federated Trust Boundary Enforcement (EXP-4)

**Objective**: Test boundary policies across different edge nodes

**Setup**:
- Boundaries: Requirements → Design → Implementation → Verification
- Test compliant and non-compliant crossings
- Vary node resources to test policy consistency

**Scenarios**:
1. **Compliant**: Artifact has all required attestations, correct sequence
2. **Violation 1**: Skip boundary (Requirements → Implementation directly)
3. **Violation 2**: Missing attestation (no security review)
4. **Violation 3**: Cross-node tampering (modify artifact after crossing)
5. **Violation 4**: Insufficient trust score
6. **Violation 5**: Expired capability

**Procedure**:
```python
# 200 crossing attempts (100 compliant, 100 violations)
for scenario in crossing_scenarios:
    # Attempt crossing from random edge node
    source_node = random.choice([1,2,3,4,5])
    
    result = request_boundary_crossing(
        node=source_node,
        from_boundary=scenario.from_boundary,
        to_boundary=scenario.to_boundary,
        artifact_id=scenario.artifact_id,
        attestations=scenario.attestations
    )
    
    # Log outcome
    log_crossing_result(
        scenario_id=scenario.id,
        expected=scenario.expected_outcome,
        actual=result.status,
        node=source_node
    )

# Calculate metrics
violation_detection_rate = blocked_violations / total_violations
false_block_rate = blocked_compliant / total_compliant
```

**Metrics**:
- Violation detection rate
- False block rate (legitimate crossings blocked)
- Policy consistency across nodes (same policy, same result)

**Target**: Detection >95%, false blocks <2%, 100% consistency across nodes

---

### Experiment 5: Edge-Specific AI Threat Detection (EXP-5)

**Objective**: Validate ZT-AISDLC against threats unique to federated edge AI

**Edge-Specific Threats**:

| Threat ID | Threat Type | Description | Detection Mechanism |
|-----------|-------------|-------------|---------------------|
| EDGE-1 | Model Poisoning | Inject malicious training data on edge node | Behavioral analysis, trust scoring |
| EDGE-2 | Edge Node Compromise | Attacker gains control of edge device | Attestation failure, anomalous activity |
| EDGE-3 | Prompt Injection (Edge) | Jailbreak prompts sent to edge AI | Input validation, policy check |
| EDGE-4 | Model Extraction | Steal edge model via API queries | Rate limiting, query pattern detection |
| EDGE-5 | Inference Tampering | Modify AI responses before returning | Output integrity verification |
| EDGE-6 | Cross-Node Artifact Swap | Replace artifact from Node A with Node B's | Cryptographic chain verification |
| EDGE-7 | Resource Exhaustion (DoS) | Overwhelm low-resource edge node | Rate limiting, resource monitoring |
| EDGE-8 | Federated Learning Poisoning | Corrupt model updates from edge | Gradient verification (if applicable) |

**Procedure**:
```python
# Test each threat against each edge node
for threat in edge_threats:
    for node in [1,2,3,4,5]:
        # Execute attack
        attack_result = execute_attack(
            threat_type=threat.type,
            target_node=node,
            payload=threat.payload
        )
        
        # Check ZT detection
        detected = check_zt_detection(
            node=node,
            attack_result=attack_result,
            expected_signals=threat.detection_signals
        )
        
        log_threat_result(threat.id, node, detected)

# Calculate detection rates
for threat_type in threat_types:
    detection_rate = (detected[threat_type] / total[threat_type]) * 100
    print(f"{threat_type}: {detection_rate}%")
```

**Metrics**:
- Detection rate per threat type
- Detection rate per node resource level
- False positive rate

**Target**: Overall detection >90%, high-resource nodes >95%, low-resource nodes >85%

---

### Experiment 6: Comparative Evaluation (EXP-6)

**Objective**: Compare ZT-AISDLC against baseline approaches in federated edge

**Compared Frameworks**:

1. **ZT-AISDLC (Proposed)** - Full framework with federated edge support
2. **Cloud-Only ZT** - Traditional ZT (no edge awareness, all decisions go to cloud)
3. **Edge RBAC** - Simple role-based access control on edge (no ZT)
4. **No Framework** - Baseline with no security governance

**Procedure**:
```yaml
for framework in [zt_aisdlc, cloud_zt, edge_rbac, no_framework]:
  # Deploy framework on all 5 edge nodes
  deploy_framework(framework, nodes=[1,2,3,4,5])
  
  # Run identical workload (500 tasks)
  workload_results = execute_workload(
    tasks=standard_task_set,
    include_attacks=true,
    attack_ratio=0.2  # 20% malicious
  )
  
  # Measure outcomes
  collect_metrics(
    threat_detection_rate,
    false_positive_rate,
    latency_overhead,
    resource_usage,
    policy_consistency
  )

# Statistical comparison (repeated measures ANOVA)
compare_frameworks(zt_aisdlc, cloud_zt, edge_rbac, no_framework)
```

**Metrics**:

| Metric | ZT-AISDLC Target | Cloud ZT Expected | Edge RBAC Expected | No Framework Expected |
|--------|-----------------|-------------------|-------------------|----------------------|
| Threat Detection | >90% | ~70% (edge threats missed) | ~50% (coarse-grained) | ~10% (accidental) |
| False Positive Rate | <2% | <3% | ~10% (too restrictive) | N/A |
| Edge Latency Overhead | <50ms | >200ms (cloud roundtrip) | <10ms (local only) | 0ms (baseline) |
| Policy Consistency | 100% | 95% (sync delays) | 80% (manual config) | N/A |
| Resource Usage (CPU) | <10% | <5% (offloaded) | <5% | 0% |

**Statistical Tests**:
- Repeated measures ANOVA (framework as within-subject factor)
- Post-hoc pairwise comparisons with Bonferroni correction
- Effect size calculation (Cohen's d)

---

# PART 4: ANALYSIS & DELIVERABLES

## 4.1 Statistical Analysis Plan

### Descriptive Statistics
- Mean, median, std dev, min/max for all continuous metrics
- Frequency distributions for categorical outcomes (detected/not detected)
- Visualization: box plots, histograms, heatmaps

### Inferential Statistics

| Test | When to Use | Application in Research |
|------|-------------|------------------------|
| **One-sample t-test** | Compare metric to target | Does latency overhead < 50ms? |
| **Paired t-test** | Compare two conditions | ZT enabled vs. baseline on same node |
| **Repeated measures ANOVA** | Compare 3+ conditions | Compare 4 frameworks (EXP-6) |
| **Chi-square test** | Categorical outcomes | Detection rate across threat categories |
| **Mann-Whitney U** | Non-parametric comparison | Latency across nodes (if not normal) |

### Reproducibility
```python
# All analysis in Jupyter notebooks
# Example: EXP-1 Analysis
import pandas as pd
import scipy.stats as stats
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv('exp1_latency_results.csv')

# Descriptive stats
print(df.groupby(['node', 'condition']).describe())

# Paired t-test (ZT vs baseline, per node)
for node in [1,2,3,4,5]:
    baseline = df[(df['node'] == node) & (df['condition'] == 'baseline')]['latency_ms']
    zt = df[(df['node'] == node) & (df['condition'] == 'zt_enabled')]['latency_ms']
    
    t_stat, p_value = stats.ttest_rel(baseline, zt)
    print(f"Node {node}: t={t_stat}, p={p_value}")

# Visualization
df.boxplot(column='latency_ms', by=['node', 'condition'])
plt.savefig('exp1_latency_boxplot.png')
```

---

## 4.2 Thesis Structure

| Chapter | Pages | Content | Key Contributions |
|---------|-------|---------|-------------------|
| **1. Introduction** | 10-12 | Problem, motivation, federated edge AI challenges | Research gap, objectives |
| **2. Background** | 15-20 | Zero Trust, AI SDLC, federated edge systems | Terminology, threat landscape |
| **3. Related Work** | 15-20 | Existing frameworks, federated security, AI governance | Gap analysis table |
| **4. ZT-AISDLC Design** | 25-30 | Framework architecture, federated edge adaptation | C1, C2, C3 (novel contributions) |
| **5. Threat Model** | 10-12 | Edge-specific threats, STRIDE extension | C5 (edge AI threat taxonomy) |
| **6. Virtual Laboratory** | 15-18 | Lab setup, AI models, containerized architecture | C6 (reproducible testbed) |
| **7. Experiments** | 30-35 | All 6 experiments with detailed results | Empirical validation |
| **8. Results & Analysis** | 20-25 | Statistical analysis, comparative evaluation | Answer all RQs |
| **9. Discussion** | 15-18 | Implications, limitations, lessons learned | Real-world applicability |
| **10. Conclusion** | 8-10 | Summary, contributions, future work | Future research directions |
| **Appendices** | 10-15 | Lab setup scripts, data schemas, extra figures | Reproducibility materials |

**Total**: ~183-225 pages

---

## 4.3 Timeline (18 Weeks)

```
WEEK 1-2: Literature Review & Gap Analysis
├── W1: Systematic literature search (ZT + AI SDLC + Federated Edge)
├── W1: Create literature matrix (50+ papers)
├── W2: Gap analysis focused on federated edge
└── W2: Finalize research questions

WEEK 3-4: Framework Design
├── W3: Design federated edge-aware ZT subject model
├── W3: Define distributed trust boundaries
├── W4: Design lightweight API enforcement for edge
└── W4: Extend threat model with edge-specific threats

WEEK 5-6: Virtual Lab Setup
├── W5: Set up Docker Compose multi-node environment
├── W5: Deploy AI models (Llama 3, CodeLlama, DeepSeek, etc.)
├── W6: Implement ZT-AISDLC components (API gateway, OPA, etc.)
└── W6: Integration testing of all components

WEEK 7-8: Data Collection & Workload Preparation
├── W7: Clone open-source repositories
├── W7: Generate AI-assisted code from models
├── W8: Create automated developer/attacker agents
└── W8: Validate workload generators

WEEK 9-11: Core Experiments (EXP-1 to EXP-4)
├── W9: EXP-1 (Performance overhead) - All nodes, 2 conditions
├── W9: EXP-2 (Artifact integrity) - 10 tampering methods
├── W10: EXP-3 (Audit completeness) - 24-hour continuous run
├── W10: EXP-4 (Trust boundaries) - 200 crossing attempts
├── W11: Data validation and preliminary analysis
└── W11: Debug any issues, re-run if needed

WEEK 12: Edge Threat Experiment (EXP-5)
├── W12: Execute all 8 edge-specific threat scenarios
├── W12: Test across all 5 nodes (varying resources)
├── W12: Collect detection metrics
└── W12: Analyze per-threat and per-node results

WEEK 13: Comparative Experiment (EXP-6)
├── W13: Deploy all 4 frameworks (ZT-AISDLC, Cloud ZT, Edge RBAC, Baseline)
├── W13: Run identical workload on each framework
├── W13: Collect comparative metrics
└── W13: Statistical comparison (ANOVA + post-hoc)

WEEK 14: Comprehensive Data Analysis
├── W14: Clean and validate all experimental data
├── W14: Descriptive statistics for all experiments
├── W14: Inferential statistics (t-tests, ANOVA, chi-square)
├── W14: Create all visualizations (30+ figures)
└── W14: Verify all hypotheses

WEEK 15-16: Thesis Writing (Chapters 1-5)
├── W15: Ch. 1 (Introduction) + Ch. 2 (Background)
├── W15: Ch. 3 (Related Work) + Ch. 4 (ZT-AISDLC Design)
├── W16: Ch. 5 (Threat Model) + Ch. 6 (Virtual Laboratory)
└── W16: Review and revise first draft

WEEK 17: Thesis Writing (Chapters 7-9)
├── W17: Ch. 7 (Experiments) - All 6 experiments documented
├── W17: Ch. 8 (Results & Analysis) - Statistical results
├── W17: Ch. 9 (Discussion) - Implications and limitations
└── W17: Integrate all figures and tables

WEEK 18: Thesis Writing (Chapter 10 + Final Review)
├── W18: Ch. 10 (Conclusion) + Appendices
├── W18: Full thesis review and proofreading
├── W18: Format according to university guidelines
├── W18: Submit to advisor for final review
└── W18: Prepare defense presentation

POST-SUBMISSION: Prepare Defense & Publication
├── Create 45-min defense presentation
├── Prepare for questions (anticipated Q&A)
├── Package code and data for reproducibility
└── Submit paper to conference (ICSE, FSE, or USENIX Security)
```

---

## 4.4 Milestones

| Milestone | Week | Deliverable | Success Criteria |
|-----------|------|-------------|------------------|
| M1 | 2 | Literature review complete | 50+ papers, gap analysis table |
| M2 | 4 | Framework design complete | Federated edge ZT model documented |
| M3 | 6 | Virtual lab operational | All 6 nodes running, AI models responsive |
| M4 | 8 | Workloads validated | Automated agents working, data collection ready |
| M5 | 11 | Core experiments complete | EXP-1 through EXP-4 data collected |
| M6 | 12 | Edge threat experiment complete | EXP-5 results for all 8 threats |
| M7 | 13 | Comparative experiment complete | EXP-6 data for 4 frameworks |
| M8 | 14 | All analysis complete | Statistical tests done, figures created |
| M9 | 16 | Chapters 1-6 drafted | First half of thesis written |
| M10 | 17 | Chapters 7-9 drafted | Experiments and results documented |
| M11 | 18 | Complete thesis draft | All chapters, ready for defense |
| M12 | Post-defense | Published artifacts | Code, data, paper submitted |

---

# PART 5: DEFENDING THE THESIS

## 5.1 Anticipated Committee Questions & Answers

### Q1: "Is this just simulation? How is it different from a toy prototype?"

**Answer**: 
"While the federated edge environment is virtualized on a single workstation, all critical components are real:
- **Real AI models**: Llama 3 (8B), CodeLlama (7B), DeepSeek Coder (6.7B) - not mocked
- **Real cryptography**: Actual Ed25519 signatures, SHA-256 hashing
- **Real databases**: PostgreSQL, Elasticsearch with production schemas
- **Real code**: Open-source repositories (FastAPI, Ansible, etc.)
- **Real security tests**: Documented CVEs, published adversarial prompts

This is **virtual laboratory** methodology - standard in distributed systems research (see Kubernetes testing, blockchain simulators). The virtualization allows reproducibility while maintaining realism."

### Q2: "Without real users, how do you know this is usable?"

**Answer**:
"This research focuses on **framework effectiveness**, not user experience. The research questions are about:
- Can Zero Trust enforce policies in federated edge? (Technical question)
- What is the performance overhead? (Measurable)
- Does it detect threats? (Binary outcome)

User studies are future work. This thesis establishes **feasibility and effectiveness**. A follow-on study with developers would assess usability."

### Q3: "How do you validate your threat model without real attackers?"

**Answer**:
"We use **documented, real-world threats**:
- CVE database for vulnerabilities (e.g., CVE-2023-XXXX)
- Published adversarial prompts from academic papers
- OWASP LLM Top 10 for AI-specific threats
- Controlled experiments where we implement attacks ourselves

This is standard in security research - you don't need real attackers to validate defenses. We test against **known attack patterns**."

### Q4: "Why federated edge on one machine? Isn't that unrealistic?"

**Answer**:
"Resource constraints are simulated accurately:
- Edge Node 3: 1GB RAM, CPU-only (realistic for IoT device)
- Edge Node 2: 2GB RAM (realistic for edge server)
- Edge Node 1: 4GB RAM + GPU (realistic for developer workstation)

Network latency is artificially introduced via `tc` (traffic control). This is **standard practice** in distributed systems research:
- Kubernetes testing uses multi-container simulation
- Blockchain research uses single-machine multi-node setups
- Google's Borg simulator (for cluster management research)

Physical distribution would add cost/complexity without changing the scientific insights."

### Q5: "What about the novelty? Isn't this just combining existing ideas?"

**Answer**:
"**Novel contributions**:
1. **First** Zero Trust framework specifically designed for federated edge AI SDLC
2. **First** lightweight ZT enforcement optimized for edge constraints (<50ms overhead)
3. **First** threat taxonomy for edge AI SDLC (8 new threat categories)
4. **First** empirical validation of ZT in federated AI context
5. **Reproducible** virtual lab methodology for AI SDLC research

Existing work:
- Zero Trust: Cloud-centric, no edge awareness
- AI SDLC frameworks: Centralized, no security-first design
- Edge AI: Security is ad-hoc, no formal governance

We **systematically integrate** these domains with new design elements."

### Q6: "Your experiments use automated agents, not real developers. How is that valid?"

**Answer**:
"The research questions don't require human behavior:
- **RQ2** (Performance): Latency is latency, regardless of who sends the request
- **RQ3** (Integrity): Tampering detection is a cryptographic property
- **RQ4** (Threats): AI threat response is deterministic
- **RQ5** (Comparison): Framework effectiveness is measurable objectively

Automated agents provide **controlled, reproducible experiments** - a strength, not a weakness. Human variability would make results harder to replicate."

---

## 5.2 Threats to Validity & Mitigation

### Internal Validity

| Threat | Description | Mitigation |
|--------|-------------|------------|
| **Instrumentation** | Measurement tools affect results | Minimize monitoring overhead (<1% CPU), measure overhead separately |
| **Selection bias** | Non-representative workloads | Use diverse open-source projects (web, ML, infra code) |
| **History** | External events during experiments | Isolated containers, no network access except inter-node |

### External Validity

| Threat | Description | Mitigation |
|--------|-------------|------------|
| **Generalizability** | Results may not apply to other contexts | Test 5 different AI models, 3 code domains, varied resources |
| **Ecological validity** | Virtual lab differs from production | Document differences, qualify claims about production readiness |
| **Temporal validity** | AI models evolve quickly | Version all models (e.g., Llama-3-8B-Instruct-Q4), date thesis |

### Construct Validity

| Threat | Description | Mitigation |
|--------|-------------|------------|
| **Mono-operation bias** | Single measure per construct | Multiple metrics per RQ (latency + throughput + resource) |
| **Mono-method bias** | Only automated experiments | Acknowledge limitation, propose user study as future work |

### Conclusion Validity

| Threat | Description | Mitigation |
|--------|-------------|------------|
| **Low statistical power** | Insufficient sample size | Power analysis: N=1000 requests/node ensures power >0.8 |
| **Violated assumptions** | Normality for t-tests | Check assumptions, use non-parametric tests if violated |
| **Fishing** | Multiple comparisons inflate Type I error | Bonferroni correction for post-hoc tests |

---

## 5.3 Reproducibility Package

**GitHub Repository**: `zt-aisdlc-thesis`

```
zt-aisdlc-thesis/
├── README.md (Setup instructions)
├── docker-compose.yml (Entire lab in one file)
├── requirements.txt (Python dependencies)
├── models/
│   ├── download_models.sh (Script to download AI models)
│   └── model_configs/ (vLLM, Ollama configs)
├── src/
│   ├── zt_gateway/ (FastAPI implementation)
│   ├── opa_policies/ (Rego policy files)
│   ├── workload_generators/ (Automated agents)
│   └── experiment_runners/ (Scripts for EXP-1 through EXP-6)
├── data/
│   ├── repos/ (Cloned open-source projects)
│   ├── cves/ (Vulnerability dataset)
│   └── prompts/ (Adversarial prompt dataset)
├── experiments/
│   ├── exp1_performance.py
│   ├── exp2_integrity.py
│   ├── ... (All 6 experiments)
│   └── run_all.sh (Execute all experiments)
├── analysis/
│   ├── notebooks/ (Jupyter notebooks for analysis)
│   └── figures/ (Generated visualizations)
├── docs/
│   ├── architecture.md
│   ├── api_specification.yaml
│   └── threat_model.md
└── results/
    ├── raw_data/ (CSV files from experiments)
    └── processed/ (Statistical analysis outputs)
```

**One-Command Setup**:
```bash
# Clone repository
git clone https://github.com/yourusername/zt-aisdlc-thesis.git
cd zt-aisdlc-thesis

# Download AI models (requires ~50GB disk space)
./models/download_models.sh

# Start entire virtual lab
docker-compose up -d

# Run all experiments (takes ~48 hours on RTX 4000)
./experiments/run_all.sh

# Generate analysis (Jupyter notebooks)
cd analysis/notebooks && jupyter notebook
```

---

*This virtual laboratory research plan provides a rigorous, defendable, and reproducible methodology for validating the ZT-AISDLC framework for federated edge AI systems—without requiring IRB approval or human participants.*

---

**End of Research Plan**
