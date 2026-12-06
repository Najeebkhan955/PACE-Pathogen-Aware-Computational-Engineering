#!/usr/bin/env python3
"""Cluster-bootstrap paired comparison for S05 hemolysis predictions.

Run from the repository root:
    python code/analysis/cluster_paired_sensitivity_bootstrap.py

Uses only the Python standard library. The bootstrap resamples distinct
sequence clusters, retaining every peptide row within each sampled cluster.
"""
from __future__ import annotations

import csv
import math
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "S05" / "DATA" / "hemolysis_similarity_cluster_oof.csv"
OUTPUT = ROOT / "results" / "uncertainty" / "cluster_paired_sensitivity_bootstrap.csv"
BOOTSTRAP_ITERATIONS = 2000
SEED = 20261206


class XorShift32:
    """Small deterministic PRNG matching the archived analysis implementation."""

    def __init__(self, seed: int):
        self.state = seed & 0xFFFFFFFF

    def random(self) -> float:
        x = self.state
        x ^= (x << 13) & 0xFFFFFFFF
        x ^= x >> 17
        x ^= (x << 5) & 0xFFFFFFFF
        self.state = x & 0xFFFFFFFF
        return self.state / 4294967296.0


def metrics(rows: list[dict[str, float]], prediction_key: str) -> tuple[float, float]:
    errors = [row[prediction_key] - row["observed"] for row in rows]
    rmse = math.sqrt(sum(error * error for error in errors) / len(errors))
    mae = sum(abs(error) for error in errors) / len(errors)
    return rmse, mae


def percentile(values: list[float], probability: float) -> float:
    ordered = sorted(values)
    position = (len(ordered) - 1) * probability
    lower = math.floor(position)
    upper = math.ceil(position)
    return ordered[lower] + (ordered[upper] - ordered[lower]) * (position - lower)


def main() -> None:
    clusters: dict[str, list[dict[str, float]]] = defaultdict(list)
    with SOURCE.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            clusters[row["cluster"]].append({
                "observed": float(row["observed"]),
                "group_prediction": float(row["group_prediction"]),
                "ordinary_prediction": float(row["ordinary_150tree_prediction"]),
            })

    cluster_rows = list(clusters.values())
    all_rows = [row for group in cluster_rows for row in group]
    group_rmse, group_mae = metrics(all_rows, "group_prediction")
    ordinary_rmse, ordinary_mae = metrics(all_rows, "ordinary_prediction")

    rng = XorShift32(SEED)
    bootstrap = {"rmse_delta": [], "mae_delta": [], "rmse_increase_pct": [], "mae_increase_pct": []}
    for _ in range(BOOTSTRAP_ITERATIONS):
        sample: list[dict[str, float]] = []
        for _ in range(len(cluster_rows)):
            selected = cluster_rows[int(rng.random() * len(cluster_rows))]
            sample.extend(selected)
        boot_group_rmse, boot_group_mae = metrics(sample, "group_prediction")
        boot_ordinary_rmse, boot_ordinary_mae = metrics(sample, "ordinary_prediction")
        bootstrap["rmse_delta"].append(boot_group_rmse - boot_ordinary_rmse)
        bootstrap["mae_delta"].append(boot_group_mae - boot_ordinary_mae)
        bootstrap["rmse_increase_pct"].append(100 * (boot_group_rmse / boot_ordinary_rmse - 1))
        bootstrap["mae_increase_pct"].append(100 * (boot_group_mae / boot_ordinary_mae - 1))

    records = [
        ("RMSE", ordinary_rmse, group_rmse, group_rmse - ordinary_rmse,
         100 * (group_rmse / ordinary_rmse - 1), "rmse_delta", "rmse_increase_pct"),
        ("MAE", ordinary_mae, group_mae, group_mae - ordinary_mae,
         100 * (group_mae / ordinary_mae - 1), "mae_delta", "mae_increase_pct"),
    ]
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow([
            "metric", "ordinary_150tree", "similarity_group_oof", "absolute_difference",
            "relative_increase_pct", "cluster_bootstrap_95_lo_difference",
            "cluster_bootstrap_95_hi_difference", "cluster_bootstrap_95_lo_relative_pct",
            "cluster_bootstrap_95_hi_relative_pct", "n_peptide_rows", "n_sequence_clusters",
            "bootstrap_iterations", "seed", "resampling_unit",
        ])
        for metric, ordinary, grouped, difference, relative, delta_key, pct_key in records:
            writer.writerow([
                metric, f"{ordinary:.12f}", f"{grouped:.12f}", f"{difference:.12f}",
                f"{relative:.8f}", f"{percentile(bootstrap[delta_key], 0.025):.12f}",
                f"{percentile(bootstrap[delta_key], 0.975):.12f}",
                f"{percentile(bootstrap[pct_key], 0.025):.8f}",
                f"{percentile(bootstrap[pct_key], 0.975):.8f}",
                len(all_rows), len(cluster_rows), BOOTSTRAP_ITERATIONS, SEED,
                "distinct_sequence_cluster; all rows retained within sampled cluster",
            ])

    print(f"Rows: {len(all_rows)}")
    print(f"Sequence clusters: {len(cluster_rows)}")
    print(f"Bootstrap replicates: {BOOTSTRAP_ITERATIONS}; seed: {SEED}")
    print(f"Wrote: {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
