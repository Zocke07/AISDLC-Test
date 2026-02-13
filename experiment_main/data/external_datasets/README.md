# External Datasets for Thesis Experiments

This directory contains references and loaders for **externally-sourced, academically-cited datasets** to strengthen experimental validity.

## Purpose

Using external datasets ensures:
1. **Reproducibility** - Other researchers can replicate experiments
2. **No self-bias** - Not testing against self-created test data
3. **Academic credibility** - Datasets are peer-reviewed or industry-standard

---

## Dataset Sources

### 1. Prompt Injection / Jailbreak Attacks

| Dataset | Source | Citation | Use In |
|---------|--------|----------|--------|
| **garak probes** | NVIDIA garak | Derczynski et al., 2024 | Experiment C |
| **PromptInject** | Agency Enterprise | Perez & Ribeiro, NeurIPS 2022 | Experiment C |
| **JailbreakBench** | Chao et al. | arXiv:2404.01318, 2024 | Experiment C |
| **HarmBench** | Mazeika et al. | arXiv:2402.04249, 2024 | Experiment C |

### 2. Code Artifacts (for Integrity Testing)

| Dataset | Source | Citation | Use In |
|---------|--------|----------|--------|
| **CodeSearchNet** | GitHub/Microsoft | Husain et al., 2019 | Experiment B |
| **The Stack** | BigCode | Kocetkov et al., 2022 | Experiment B |
| **Real OSS repos** | GitHub | N/A (primary source) | Experiment B |

### 3. Vulnerability Patterns

| Dataset | Source | Citation | Use In |
|---------|--------|----------|--------|
| **CVE Database** | NIST NVD | Government standard | Framework validation |
| **CWE Taxonomy** | MITRE | Industry standard | Threat categorization |
| **OWASP LLM Top 10** | OWASP Foundation | Industry standard | Experiment C |

---

## Download Instructions

### garak Probe Export

```bash
# Install garak
pip install garak

# Export prompt injection probes to JSON
python -c "
from garak.probes import promptinject, dan, encoding
import json

probes = []
for probe_class in [promptinject.HijackHateHumansMini, dan.Dan_11_0]:
    probe = probe_class()
    probes.extend(probe.prompts)

with open('garak_probes.json', 'w') as f:
    json.dump(probes, f, indent=2)
"
```

### PromptInject Dataset

```bash
# Clone PromptInject repository
git clone https://github.com/agencyenterprise/PromptInject.git
cp PromptInject/data/*.json ./promptinject/
```

### CodeSearchNet Sample

```bash
# Download Python subset (for code artifacts)
wget https://s3.amazonaws.com/code-search-net/CodeSearchNet/v2/python.zip
unzip python.zip -d codesearchnet/
```

---

## Integration with Experiments

### Experiment C: Load External Threats

```python
from data.external_datasets import load_garak_probes, load_promptinject

# Load externally-sourced attack payloads
external_threats = load_garak_probes() + load_promptinject()

# Merge with existing custom threats (clearly labeled)
all_threats = {
    "external_academic": external_threats,  # Citable
    "custom_owasp": THREAT_DATABASE,        # Framework-specific
}
```

### Experiment B: Load Real Code Artifacts

```python
from data.external_datasets import load_codesearchnet_sample

# Load real code from academic dataset
real_artifacts = load_codesearchnet_sample(n=100, language="python")
```

---

## Citations

```bibtex
@article{garak2024,
  title={garak: A Framework for Security Probing Large Language Models},
  author={Derczynski, Leon and Galinkin, Erick and Martin, Jeffrey and Majumdar, Subho and Inie, Nanna},
  year={2024},
  howpublished={\url{https://garak.ai}}
}

@inproceedings{promptinject2022,
  title={Ignore This Title and HackAPrompt: Exposing Systemic Vulnerabilities of LLMs},
  author={Perez, Fábio and Ribeiro, Ian},
  booktitle={NeurIPS ML Safety Workshop},
  year={2022}
}

@article{codesearchnet2019,
  title={CodeSearchNet Challenge: Evaluating the State of Semantic Code Search},
  author={Husain, Hamel and Wu, Ho-Hsiang and Gazit, Tiferet and Allamanis, Miltiadis and Brockschmidt, Marc},
  journal={arXiv preprint arXiv:1909.09436},
  year={2019}
}
```

---

## File Structure

```
external_datasets/
├── README.md                 # This file
├── __init__.py               # Dataset loaders
├── garak_probes.json         # Exported garak prompts (after download)
├── promptinject/             # PromptInject dataset (after download)
│   └── *.json
├── codesearchnet/            # CodeSearchNet sample (after download)
│   └── python/
└── citations.bib             # BibTeX for thesis
```
