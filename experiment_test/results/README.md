# Results Directory

This directory will contain experiment results after running:

```bash
python scripts/run_experiment.py
```

## Expected Output Files

After running the experiments, you'll find:

- `training_results.json` - Model training metrics
- `experiment_a_results.json` - Performance overhead results (RQ2)
- `experiment_a_results.csv` - Raw latency data
- `experiment_b_results.json` - Artifact integrity results (RQ3)
- `experiment_b_results.csv` - Raw integrity verification data
- `experiment_c_results.json` - Threat detection results (RQ4)
- `experiment_c_results.csv` - Raw threat detection data
- `summary_report.json` - Combined summary of all experiments

## Results Format

### JSON Format
Contains structured results with:
- Configuration used
- Framework statistics
- Comparative analysis
- Raw results array

### CSV Format
Contains raw results suitable for:
- Statistical analysis
- Visualization
- Further processing
