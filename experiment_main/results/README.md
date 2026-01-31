# Experiment Results Directory

This directory stores output from ZT-AISDLC thesis experiments.

## File Naming Convention

- `experiment_a_YYYYMMDD_HHMMSS.json` - Performance overhead results
- `experiment_b_YYYYMMDD_HHMMSS.json` - Federated integrity results
- `experiment_c_YYYYMMDD_HHMMSS.json` - Threat detection results
- `all_experiments_YYYYMMDD_HHMMSS.json` - Combined results
- `experiment_run_YYYYMMDD_HHMMSS.log` - Execution logs

## Result Structure

### Experiment A (Performance)
```json
{
  "conditions": {
    "zt_aisdlc": {"statistics": {...}, "raw_data": [...]},
    "direct_ollama": {"statistics": {...}, "raw_data": [...]},
    "nist_ssdf": {"statistics": {...}, "raw_data": [...]},
    "microsoft_sdl": {"statistics": {...}, "raw_data": [...]}
  },
  "overhead_analysis": {
    "absolute_overhead_ms": ...,
    "relative_overhead_percent": ...
  }
}
```

### Experiment B (Integrity)
```json
{
  "metrics": {
    "artifacts_registered": ...,
    "cross_node_verifications": ...,
    "tampering_detected": ...,
    "detection_rate": ...
  }
}
```

### Experiment C (Threat Detection)
```json
{
  "metrics": {
    "precision": ...,
    "recall": ...,
    "f1_score": ...,
    "by_category": {...}
  }
}
```

## Thesis-Ready Processing

Results can be converted to LaTeX tables using:
```bash
python scripts/process_results.py --latex
```
