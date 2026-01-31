# Thesis Data Preparation Guide

## Quick Start

```bash
# 1. Run experiments (70-110 min)
cd experiment_main
python scripts/run_real_experiment.py --all --iterations 200 --artifacts 500 --samples 500

# 2. Process results (<10 sec)
python scripts/process_thesis_results.py --results-file results/thesis_experiment_complete_TIMESTAMP.json
```

**Output files** (in `results/thesis_ready/`):
- `thesis_tables.tex` → Copy into thesis
- `experiment_a/b/c_data.csv` → For visualizations
- `THESIS_RESULTS_SUMMARY.md` → Writing reference

---

## Metrics Reference

| Experiment | Key Metric | Target | Meaning |
|------------|-----------|--------|---------|
| A (Performance) | Overhead % | <20% | ZT latency vs baseline |
| B (Integrity) | Recall | >95% | Tampering detection rate |
| C (Threats) | Recall | >80% | OWASP threat detection |

---

## Creating Visualizations

**Python:**
```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('results/thesis_ready/experiment_a_data.csv')
df.plot(x='Framework', y='Mean_Latency_ms', kind='bar', yerr='Std_Latency_ms')
plt.savefig('figures/exp_a.pdf', dpi=300)
```

**Excel:** Open CSV → Insert Chart → Export as PNG (300 DPI)

---

## LaTeX Integration

```latex
\section{Results}
\input{results/thesis_ready/thesis_tables.tex}

\begin{figure}[h]
  \includegraphics[width=0.8\textwidth]{figures/exp_a.pdf}
  \caption{Performance overhead comparison}
\end{figure}
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| File not found | Use full path: `--results-file D:\full\path\file.json` |
| No thesis_ready folder | Run `process_thesis_results.py` first |
| JSON error | Verify experiment completed (exit code 0) |
