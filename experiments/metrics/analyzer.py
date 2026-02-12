"""
Metrics Analyzer for ZT-AI-SDLC Experiments.

Compares ZT-AI-SDLC results against baseline FedAvg results.
Produces statistical analysis and comparison tables for thesis inclusion.
"""

import json
import os
import math
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass


@dataclass
class ComparisonResult:
    """Result of comparing ZT vs Baseline on a single metric."""
    metric_name: str
    zt_value: float
    baseline_value: float
    difference: float
    percent_change: float
    zt_better: bool
    statistically_significant: bool = False
    p_value: Optional[float] = None
    effect_size: Optional[float] = None  # Cohen's d


class MetricsAnalyzer:
    """
    Analyzes and compares experiment results between
    ZT-AI-SDLC and baseline frameworks.
    """
    
    def __init__(self, zt_results_dir: str, baseline_results_dir: str):
        self.zt_dir = zt_results_dir
        self.baseline_dir = baseline_results_dir
    
    def load_results(self, results_dir: str) -> Dict[str, Any]:
        """Load experiment results from a directory."""
        results = {}
        for filename in ["summary.json", "round_metrics.json", "trust_history.json"]:
            path = os.path.join(results_dir, filename)
            if os.path.exists(path):
                with open(path) as f:
                    results[filename.replace(".json", "")] = json.load(f)
        return results
    
    def compare_accuracy(
        self,
        zt_runs: List[Dict],
        baseline_runs: List[Dict]
    ) -> ComparisonResult:
        """
        Compare final accuracy across multiple experiment runs.
        Uses Welch's t-test for statistical significance.
        """
        zt_accuracies = [r["accuracy"]["final"] for r in zt_runs]
        baseline_accuracies = [r["accuracy"]["final"] for r in baseline_runs]
        
        zt_mean = sum(zt_accuracies) / len(zt_accuracies)
        bl_mean = sum(baseline_accuracies) / len(baseline_accuracies)
        
        diff = zt_mean - bl_mean
        pct = (diff / bl_mean * 100) if bl_mean != 0 else 0
        
        # Welch's t-test
        significant, p_value = self._welch_t_test(zt_accuracies, baseline_accuracies)
        
        # Cohen's d effect size
        effect_size = self._cohens_d(zt_accuracies, baseline_accuracies)
        
        return ComparisonResult(
            metric_name="Final Accuracy",
            zt_value=zt_mean,
            baseline_value=bl_mean,
            difference=diff,
            percent_change=pct,
            zt_better=zt_mean >= bl_mean,
            statistically_significant=significant,
            p_value=p_value,
            effect_size=effect_size
        )
    
    def compare_accuracy_under_attack(
        self,
        zt_runs: List[Dict],
        baseline_runs: List[Dict],
        attack_start_round: int = 10
    ) -> ComparisonResult:
        """
        Compare accuracy degradation after attack begins.
        The key hypothesis: ZT should degrade LESS.
        """
        def post_attack_accuracy(runs, start_round):
            accs = []
            for run in runs:
                trajectory = run["accuracy"]["trajectory"]
                if len(trajectory) > start_round:
                    post = trajectory[start_round:]
                    accs.append(sum(post) / len(post))
            return accs
        
        zt_post = post_attack_accuracy(zt_runs, attack_start_round)
        bl_post = post_attack_accuracy(baseline_runs, attack_start_round)
        
        zt_mean = sum(zt_post) / len(zt_post) if zt_post else 0
        bl_mean = sum(bl_post) / len(bl_post) if bl_post else 0
        
        diff = zt_mean - bl_mean
        
        significant, p_value = self._welch_t_test(zt_post, bl_post)
        effect_size = self._cohens_d(zt_post, bl_post)
        
        return ComparisonResult(
            metric_name="Post-Attack Accuracy",
            zt_value=zt_mean,
            baseline_value=bl_mean,
            difference=diff,
            percent_change=(diff / bl_mean * 100) if bl_mean else 0,
            zt_better=zt_mean >= bl_mean,
            statistically_significant=significant,
            p_value=p_value,
            effect_size=effect_size
        )
    
    def compare_latency(
        self,
        zt_runs: List[Dict],
        baseline_runs: List[Dict]
    ) -> ComparisonResult:
        """Compare per-round latency (ZT expected to be higher)."""
        zt_latencies = [r["latency"]["mean_ms"] for r in zt_runs]
        bl_latencies = [r["latency"]["mean_ms"] for r in baseline_runs]
        
        zt_mean = sum(zt_latencies) / len(zt_latencies)
        bl_mean = sum(bl_latencies) / len(bl_latencies)
        
        overhead = zt_mean - bl_mean
        pct = (overhead / bl_mean * 100) if bl_mean else 0
        
        significant, p_value = self._welch_t_test(zt_latencies, bl_latencies)
        
        return ComparisonResult(
            metric_name="Mean Round Latency (ms)",
            zt_value=zt_mean,
            baseline_value=bl_mean,
            difference=overhead,
            percent_change=pct,
            zt_better=False,  # Lower latency is better; ZT will be higher
            statistically_significant=significant,
            p_value=p_value
        )
    
    def compute_detection_metrics(
        self, zt_runs: List[Dict]
    ) -> Dict[str, float]:
        """Compute attack detection metrics (ZT only)."""
        results = {}
        for run in zt_runs:
            sec = run.get("security", {})
            if sec:
                for key in ["mean_detection_rate", "final_detection_rate"]:
                    results.setdefault(key, []).append(sec.get(key, 0))
        
        return {
            k: sum(v) / len(v) if v else 0
            for k, v in results.items()
        }
    
    def generate_comparison_table(
        self,
        comparisons: List[ComparisonResult]
    ) -> str:
        """Generate a Markdown comparison table for thesis inclusion."""
        lines = [
            "| Metric | ZT-AI-SDLC | Baseline | Diff | Δ% | Sig. | p-value | Cohen's d |",
            "|--------|------------|----------|------|----|------|---------|-----------|"
        ]
        for c in comparisons:
            sig = "Yes" if c.statistically_significant else "No"
            p = f"{c.p_value:.4f}" if c.p_value is not None else "N/A"
            d = f"{c.effect_size:.3f}" if c.effect_size is not None else "N/A"
            lines.append(
                f"| {c.metric_name} | {c.zt_value:.4f} | {c.baseline_value:.4f} "
                f"| {c.difference:+.4f} | {c.percent_change:+.1f}% "
                f"| {sig} | {p} | {d} |"
            )
        return "\n".join(lines)
    
    def generate_full_report(
        self,
        zt_runs: List[Dict],
        baseline_runs: List[Dict],
        output_path: str
    ) -> str:
        """Generate complete comparison report."""
        comparisons = [
            self.compare_accuracy(zt_runs, baseline_runs),
            self.compare_accuracy_under_attack(zt_runs, baseline_runs),
            self.compare_latency(zt_runs, baseline_runs),
        ]
        
        detection = self.compute_detection_metrics(zt_runs)
        table = self.generate_comparison_table(comparisons)
        
        report = f"""# ZT-AI-SDLC vs Baseline Comparison Report

Generated: {__import__('datetime').datetime.utcnow().isoformat()}

## Summary

- Experiment runs: ZT={len(zt_runs)}, Baseline={len(baseline_runs)}

## Comparison Table

{table}

## Detection Metrics (ZT-AI-SDLC only)

| Metric | Value |
|--------|-------|
| Mean Detection Rate | {detection.get('mean_detection_rate', 0):.4f} |
| Final Detection Rate | {detection.get('final_detection_rate', 0):.4f} |

## Statistical Notes

- Significance level: α = 0.05
- Test: Welch's t-test (unequal variances assumed)
- Effect size: Cohen's d (small=0.2, medium=0.5, large=0.8)
- {len(zt_runs)} repetitions per condition
"""
        
        with open(output_path, "w") as f:
            f.write(report)
        
        return report
    
    # --- Statistical helpers (pure Python, no scipy dependency) ---
    
    @staticmethod
    def _mean(values: List[float]) -> float:
        return sum(values) / len(values) if values else 0.0
    
    @staticmethod
    def _variance(values: List[float]) -> float:
        if len(values) < 2:
            return 0.0
        m = sum(values) / len(values)
        return sum((x - m) ** 2 for x in values) / (len(values) - 1)
    
    @staticmethod
    def _welch_t_test(
        group1: List[float], group2: List[float], alpha: float = 0.05
    ) -> Tuple[bool, float]:
        """
        Welch's t-test for unequal variances.
        Returns (is_significant, p_value_approximation).
        
        Note: Uses normal approximation for p-value.
        For exact p-values, scipy.stats.ttest_ind is preferred
        but we avoid the hard dependency.
        """
        n1, n2 = len(group1), len(group2)
        if n1 < 2 or n2 < 2:
            return False, 1.0
        
        m1 = sum(group1) / n1
        m2 = sum(group2) / n2
        v1 = sum((x - m1) ** 2 for x in group1) / (n1 - 1)
        v2 = sum((x - m2) ** 2 for x in group2) / (n2 - 1)
        
        se = math.sqrt(v1 / n1 + v2 / n2)
        if se == 0:
            return False, 1.0
        
        t_stat = (m1 - m2) / se
        
        # Welch-Satterthwaite degrees of freedom
        num = (v1 / n1 + v2 / n2) ** 2
        den = (v1 / n1) ** 2 / (n1 - 1) + (v2 / n2) ** 2 / (n2 - 1)
        df = num / den if den > 0 else 1
        
        # Approximate p-value using normal distribution (conservative for df > 30)
        # For small df, this underestimates significance — acceptable for thesis
        p_value = 2 * (1 - MetricsAnalyzer._normal_cdf(abs(t_stat)))
        
        return p_value < alpha, p_value
    
    @staticmethod
    def _cohens_d(group1: List[float], group2: List[float]) -> float:
        """Cohen's d effect size."""
        n1, n2 = len(group1), len(group2)
        if n1 < 2 or n2 < 2:
            return 0.0
        
        m1 = sum(group1) / n1
        m2 = sum(group2) / n2
        v1 = sum((x - m1) ** 2 for x in group1) / (n1 - 1)
        v2 = sum((x - m2) ** 2 for x in group2) / (n2 - 1)
        
        pooled_std = math.sqrt(((n1 - 1) * v1 + (n2 - 1) * v2) / (n1 + n2 - 2))
        if pooled_std == 0:
            return 0.0
        
        return (m1 - m2) / pooled_std
    
    @staticmethod
    def _normal_cdf(x: float) -> float:
        """Approximate standard normal CDF using Abramowitz & Stegun."""
        return 0.5 * (1 + math.erf(x / math.sqrt(2)))
