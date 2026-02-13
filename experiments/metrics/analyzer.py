"""
Metrics Analyzer for ZT-AI-SDLC Experiments.

Statistical analysis suite:
  - Welch's t-test (parametric)
  - Mann-Whitney U test (non-parametric robustness check)
  - Cohen's d effect size
  - 95% confidence intervals (bootstrap)
  - Statistical power estimation
"""

import json
import math
import os
from typing import Any, Dict, List, Optional, Tuple
from dataclasses import dataclass

from scipy import stats as sp_stats
import numpy as np


@dataclass
class ComparisonResult:
    """Result of comparing ZT vs Baseline on a single metric."""
    metric_name: str
    zt_mean: float
    zt_std: float
    zt_ci_lower: float
    zt_ci_upper: float
    baseline_mean: float
    baseline_std: float
    baseline_ci_lower: float
    baseline_ci_upper: float
    difference: float
    percent_change: float
    zt_better: bool
    # Welch's t-test
    welch_significant: bool = False
    welch_p_value: Optional[float] = None
    # Mann-Whitney U
    mannwhitney_significant: bool = False
    mannwhitney_p_value: Optional[float] = None
    # Effect size
    cohens_d: Optional[float] = None
    # Power
    statistical_power: Optional[float] = None


class MetricsAnalyzer:
    """
    Statistically rigorous comparison of ZT vs baseline results.
    R≥30 repetitions, dual hypothesis tests, confidence intervals.
    """

    def __init__(self, zt_results_dir: str, baseline_results_dir: str):
        self.zt_dir = zt_results_dir
        self.baseline_dir = baseline_results_dir

    def load_results(self, results_dir: str) -> Dict[str, Any]:
        results = {}
        for filename in ["summary.json", "round_metrics.json", "trust_history.json"]:
            path = os.path.join(results_dir, filename)
            if os.path.exists(path):
                with open(path) as f:
                    results[filename.replace(".json", "")] = json.load(f)
        return results

    # ── Comparison methods ─────────────────────────────────────

    def compare_metric(
        self,
        metric_name: str,
        zt_values: List[float],
        baseline_values: List[float],
        higher_is_better: bool = True,
        alpha: float = 0.05,
    ) -> ComparisonResult:
        """Full statistical comparison for a single metric."""
        zt = np.array(zt_values, dtype=np.float64)
        bl = np.array(baseline_values, dtype=np.float64)

        zt_mean, zt_std = float(np.mean(zt)), float(np.std(zt, ddof=1))
        bl_mean, bl_std = float(np.mean(bl)), float(np.std(bl, ddof=1))

        diff = zt_mean - bl_mean
        pct = (diff / bl_mean * 100) if bl_mean != 0 else 0.0

        # 95% CIs (bootstrap)
        zt_lo, zt_hi = self._bootstrap_ci(zt)
        bl_lo, bl_hi = self._bootstrap_ci(bl)

        # Welch's t-test
        welch_sig, welch_p = False, 1.0
        if len(zt) >= 2 and len(bl) >= 2:
            t_stat, welch_p = sp_stats.ttest_ind(zt, bl, equal_var=False)
            welch_sig = welch_p < alpha

        # Mann-Whitney U
        mw_sig, mw_p = False, 1.0
        if len(zt) >= 2 and len(bl) >= 2:
            try:
                _, mw_p = sp_stats.mannwhitneyu(zt, bl, alternative="two-sided")
                mw_sig = mw_p < alpha
            except ValueError:
                pass

        # Cohen's d
        d = self._cohens_d(zt, bl)

        # Statistical power (post-hoc)
        power = self._compute_power(zt, bl, alpha)

        return ComparisonResult(
            metric_name=metric_name,
            zt_mean=zt_mean,
            zt_std=zt_std,
            zt_ci_lower=zt_lo,
            zt_ci_upper=zt_hi,
            baseline_mean=bl_mean,
            baseline_std=bl_std,
            baseline_ci_lower=bl_lo,
            baseline_ci_upper=bl_hi,
            difference=diff,
            percent_change=pct,
            zt_better=(diff > 0) if higher_is_better else (diff < 0),
            welch_significant=welch_sig,
            welch_p_value=float(welch_p),
            mannwhitney_significant=mw_sig,
            mannwhitney_p_value=float(mw_p),
            cohens_d=d,
            statistical_power=power,
        )

    def compare_accuracy(self, zt_runs, baseline_runs) -> ComparisonResult:
        zt_acc = [r["accuracy"]["final"] for r in zt_runs]
        bl_acc = [r["accuracy"]["final"] for r in baseline_runs]
        return self.compare_metric("Final Accuracy", zt_acc, bl_acc, higher_is_better=True)

    def compare_accuracy_under_attack(
        self, zt_runs, baseline_runs, attack_start_round: int = 10
    ) -> ComparisonResult:
        def post_attack_mean(runs, start):
            accs = []
            for r in runs:
                traj = r["accuracy"]["trajectory"]
                if len(traj) > start:
                    accs.append(float(np.mean(traj[start:])))
            return accs
        zt_post = post_attack_mean(zt_runs, attack_start_round)
        bl_post = post_attack_mean(baseline_runs, attack_start_round)
        return self.compare_metric("Post-Attack Accuracy", zt_post, bl_post, higher_is_better=True)

    def compare_latency(self, zt_runs, baseline_runs) -> ComparisonResult:
        zt_lat = [r["latency"]["mean_ms"] for r in zt_runs]
        bl_lat = [r["latency"]["mean_ms"] for r in baseline_runs]
        return self.compare_metric("Mean Round Latency (ms)", zt_lat, bl_lat, higher_is_better=False)

    def compute_detection_metrics(self, zt_runs: List[Dict]) -> Dict[str, float]:
        results: Dict[str, list] = {}
        for run in zt_runs:
            sec = run.get("security", {})
            if sec:
                for key in ["mean_detection_rate", "final_detection_rate"]:
                    results.setdefault(key, []).append(sec.get(key, 0))
        return {k: float(np.mean(v)) if v else 0 for k, v in results.items()}

    # ── Reporting ──────────────────────────────────────────────

    def generate_comparison_table(self, comparisons: List[ComparisonResult]) -> str:
        header = (
            "| Metric | ZT (μ±σ) | 95% CI | BL (μ±σ) | 95% CI "
            "| Δ% | Welch p | MW p | d | Power |"
        )
        sep = "|" + "|".join(["--------"] * 10) + "|"
        lines = [header, sep]
        for c in comparisons:
            lines.append(
                f"| {c.metric_name} "
                f"| {c.zt_mean:.4f}±{c.zt_std:.4f} "
                f"| [{c.zt_ci_lower:.4f}, {c.zt_ci_upper:.4f}] "
                f"| {c.baseline_mean:.4f}±{c.baseline_std:.4f} "
                f"| [{c.baseline_ci_lower:.4f}, {c.baseline_ci_upper:.4f}] "
                f"| {c.percent_change:+.1f}% "
                f"| {c.welch_p_value:.4f} "
                f"| {c.mannwhitney_p_value:.4f} "
                f"| {c.cohens_d:.3f} "
                f"| {c.statistical_power:.2f} |"
            )
        return "\n".join(lines)

    def generate_full_report(
        self, zt_runs, baseline_runs, output_path: str
    ) -> str:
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

- Experiment repetitions: ZT={len(zt_runs)}, Baseline={len(baseline_runs)}

## Comparison Table

{table}

## Detection Metrics (ZT-AI-SDLC only)

| Metric | Value |
|--------|-------|
| Mean Detection Rate | {detection.get('mean_detection_rate', 0):.4f} |
| Final Detection Rate | {detection.get('final_detection_rate', 0):.4f} |

## Statistical Notes

- Significance level: α = 0.05
- Parametric test: Welch's t-test (unequal variances)
- Non-parametric test: Mann-Whitney U (distribution-free robustness check)
- Effect size: Cohen's d (small=0.2, medium=0.5, large=0.8)
- Confidence intervals: 95% bootstrap (10 000 resamples)
- Power: Post-hoc estimated via non-central t approximation
- {len(zt_runs)} repetitions per condition (R≥30 recommended)
"""
        with open(output_path, "w") as f:
            f.write(report)
        return report

    # ── Statistical helpers ────────────────────────────────────

    @staticmethod
    def _bootstrap_ci(
        data: np.ndarray, n_boot: int = 10_000, ci: float = 0.95
    ) -> Tuple[float, float]:
        if len(data) < 2:
            m = float(np.mean(data))
            return m, m
        rng = np.random.default_rng(42)
        means = np.array([
            np.mean(rng.choice(data, size=len(data), replace=True))
            for _ in range(n_boot)
        ])
        lo = float(np.percentile(means, (1 - ci) / 2 * 100))
        hi = float(np.percentile(means, (1 + ci) / 2 * 100))
        return lo, hi

    @staticmethod
    def _cohens_d(g1: np.ndarray, g2: np.ndarray) -> float:
        n1, n2 = len(g1), len(g2)
        if n1 < 2 or n2 < 2:
            return 0.0
        v1, v2 = float(np.var(g1, ddof=1)), float(np.var(g2, ddof=1))
        pooled = math.sqrt(((n1 - 1) * v1 + (n2 - 1) * v2) / (n1 + n2 - 2))
        if pooled == 0:
            return 0.0
        return float((np.mean(g1) - np.mean(g2)) / pooled)

    @staticmethod
    def _compute_power(
        g1: np.ndarray, g2: np.ndarray, alpha: float = 0.05
    ) -> float:
        """Post-hoc power via non-central t distribution."""
        n1, n2 = len(g1), len(g2)
        if n1 < 2 or n2 < 2:
            return 0.0
        d = MetricsAnalyzer._cohens_d(g1, g2)
        if d == 0:
            return alpha  # power = alpha when d=0
        # Non-centrality parameter
        ncp = abs(d) * math.sqrt(n1 * n2 / (n1 + n2))
        df_num = (np.var(g1, ddof=1) / n1 + np.var(g2, ddof=1) / n2) ** 2
        df_den = (
            (np.var(g1, ddof=1) / n1) ** 2 / (n1 - 1)
            + (np.var(g2, ddof=1) / n2) ** 2 / (n2 - 1)
        )
        df = df_num / df_den if df_den > 0 else 1
        crit = sp_stats.t.ppf(1 - alpha / 2, df)
        power = 1 - sp_stats.nct.cdf(crit, df, ncp) + sp_stats.nct.cdf(-crit, df, ncp)
        return float(max(0, min(1, power)))
