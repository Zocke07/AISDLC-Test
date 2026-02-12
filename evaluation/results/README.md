# Evaluation Results Directory

This directory stores experiment results organized by run.

## Structure

```
results/
├── run_YYYYMMDD_HHMMSS/
│   ├── run.log
│   ├── traditional/
│   │   ├── deploy.log
│   │   ├── training.log
│   │   ├── inference.log
│   │   ├── loadtest.log
│   │   ├── attack-01-compromised-ci.log
│   │   ├── ...
│   │   ├── security-metrics-traditional.json
│   │   ├── performance-metrics-traditional.json
│   │   └── trust-metrics-traditional.json
│   ├── devsecops/
│   │   └── ...
│   ├── ztea/
│   │   └── ...
│   └── final/
│       ├── all-security-metrics.json
│       ├── all-performance-metrics.json
│       ├── all-trust-metrics.json
│       └── summary.csv
```

## Analysis

Statistical analysis scripts (Python) should be added to `evaluation/analysis/` for processing these results.
