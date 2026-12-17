"""Reproducible DataCo fulfilment-risk analysis.

Loads only analytical fields (no customer names, addresses, emails or identifiers),
aggregates order-item rows to unique orders, produces descriptive statistics,
statistical tests, figures and a moderate-complexity Monte Carlo scenario analysis.

Run:
    python src/run_analysis.py --data data/raw/DataCoSupplyChainDataset.csv

All disruption/recovery parameters are illustrative scenario assumptions.
They are not observations of supplier failures.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats


ROOT = Path(__file__).resolve().parents[1]
RAW_COLUMNS = {
    "Order Id", "Days for shipping (real)", "Days for shipment (scheduled)",
    "Shipping Mode", "Market", "Order Region", "Order Item Quantity",
    "Order Item Total", "Order Item Profit Ratio", "order date (DateOrders)",
    "Delivery Status", "Late_delivery_risk", "Order Status",
}
RENAME = {
    "Order Id": "order_id",
    "Days for shipping (real)": "actual_days",
    "Days for shipment (scheduled)": "scheduled_days",
    "Shipping Mode": "shipping_mode",
    "Market": "market",
    "Order Region": "order_region",
    "Order Item Quantity": "line_quantity",
    "Order Item Total": "line_value",
    "Order Item Profit Ratio": "profit_ratio",
    "order date (DateOrders)": "order_date",
    "Delivery Status": "delivery_status",
    "Late_delivery_risk": "source_late_label",
    "Order Status": "order_status",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def wilson_interval(successes: int, total: int, z: float = 1.96) -> tuple[float, float]:
    if total <= 0:
        return (float("nan"), float("nan"))
    p = successes / total
    denom = 1 + z * z / total
    centre = (p + z * z / (2 * total)) / denom
    half = z * np.sqrt((p * (1 - p) / total) + (z * z / (4 * total * total))) / denom
    return max(0.0, centre - half), min(1.0, centre + half)


def load_and_aggregate(path: Path) -> tuple[pd.DataFrame, dict[str, Any]]:
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}. Download DataCoSupplyChainDataset.csv "
            "from the Mendeley Data Version 5 page and place it in data/raw/."
        )

    # usecols prevents customer PII fields from entering the analytical dataframe.
    raw = pd.read_csv(
        path,
        encoding="ISO-8859-1",
        low_memory=False,
        usecols=lambda name: name.strip() in RAW_COLUMNS,
    )
    raw.columns = raw.columns.str.strip()
    required = {
        "Order Id", "Days for shipping (real)", "Days for shipment (scheduled)",
        "Shipping Mode", "Market", "Order Item Quantity", "Order Item Total",
    }
    missing = sorted(required - set(raw.columns))
    if missing:
        raise ValueError(f"Required columns missing from source file: {missing}")

    raw = raw.rename(columns=RENAME)
    for col in ["actual_days", "scheduled_days", "line_quantity", "line_value", "profit_ratio"]:
        if col in raw:
            raw[col] = pd.to_numeric(raw[col], errors="coerce")
    raw["order_date"] = (
        pd.to_datetime(raw["order_date"], errors="coerce")
        if "order_date" in raw else pd.NaT
    )
    raw["line_profit_proxy"] = (
        raw["line_value"] * raw["profit_ratio"]
        if "profit_ratio" in raw else np.nan
    )
    raw["order_id"] = raw["order_id"].astype("string")
    raw = raw.loc[raw["order_id"].notna()].copy()
    grouped = raw.groupby("order_id", sort=False, dropna=True)

    agg_spec: dict[str, tuple[str, Any]] = {
        "actual_days": ("actual_days", "first"),
        "scheduled_days": ("scheduled_days", "first"),
        "shipping_mode": ("shipping_mode", "first"),
        "market": ("market", "first"),
        "order_region": ("order_region", "first") if "order_region" in raw else ("market", "first"),
        "order_date": ("order_date", "first"),
        "order_units": ("line_quantity", "sum"),
        "order_value": ("line_value", "sum"),
        "profit_proxy": ("line_profit_proxy", lambda x: x.sum(min_count=1)),
        "line_count": ("order_id", "size"),
    }
    for optional in ["delivery_status", "order_status", "source_late_label"]:
        if optional in raw:
            agg_spec[optional] = (optional, "first")
    orders = grouped.agg(**agg_spec)

    conflict_fields = [
        c for c in ["actual_days", "scheduled_days", "shipping_mode",
                    "market", "order_region", "order_date"] if c in raw
    ]
    conflict = grouped[conflict_fields].nunique(dropna=True).gt(1).any(axis=1)
    orders["metadata_conflict"] = conflict.reindex(orders.index).fillna(False)
    orders = orders.reset_index()

    cancelled = pd.Series(False, index=orders.index)
    if "delivery_status" in orders:
        cancelled |= orders["delivery_status"].astype("string").str.contains(
            "cancel", case=False, na=False
        )
    if "order_status" in orders:
        cancelled |= orders["order_status"].astype("string").str.contains(
            "cancel", case=False, na=False
        )
    invalid_days = (
        orders["actual_days"].isna() | orders["scheduled_days"].isna()
        | orders["actual_days"].lt(0) | orders["scheduled_days"].lt(0)
    )
    invalid_date = orders["order_date"].isna()
    excluded = orders["metadata_conflict"] | cancelled | invalid_days | invalid_date
    clean = orders.loc[~excluded].copy()
    clean["delay_days"] = clean["actual_days"] - clean["scheduled_days"]
    clean["is_late"] = clean["delay_days"].gt(0)
    clean["delay_severity"] = clean["delay_days"].clip(lower=0)
    clean["order_month"] = clean["order_date"].dt.to_period("M").astype(str)
    clean["order_day"] = clean["order_date"].dt.normalize()

    label_match = None
    if "source_late_label" in clean:
        label = pd.to_numeric(clean["source_late_label"], errors="coerce")
        valid = label.notna()
        if valid.any():
            label_match = float(
                (label.loc[valid].astype(int).to_numpy()
                 == clean.loc[valid, "is_late"].astype(int).to_numpy()).mean()
            )

    quality = {
        "source_file": path.name,
        "source_bytes": path.stat().st_size,
        "sha256": sha256_file(path),
        "analytical_order_item_rows_loaded": int(len(raw)),
        "unique_order_ids": int(raw["order_id"].nunique()),
        "extra_item_lines_beyond_first_order_line": int(len(raw) - raw["order_id"].nunique()),
        "unique_orders_aggregated": int(len(orders)),
        "orders_with_conflicting_shipment_metadata": int(orders["metadata_conflict"].sum()),
        "cancelled_orders_excluded": int(cancelled.sum()),
        "orders_with_invalid_shipping_days_excluded": int(invalid_days.sum()),
        "orders_with_invalid_order_date_excluded": int(invalid_date.sum()),
        "orders_excluded_total": int(excluded.sum()),
        "clean_unique_orders": int(len(clean)),
        "source_late_label_agreement_with_derived_late_flag": label_match,
        "note": "Label agreement is a diagnostic only; derived delay_days is the analytical basis.",
    }
    return clean, quality


def save_descriptive_outputs(orders: pd.DataFrame, quality: dict[str, Any], out: Path) -> None:
    tables, figures = out / "tables", out / "figures"
    tables.mkdir(parents=True, exist_ok=True)
    figures.mkdir(parents=True, exist_ok=True)
    (out / "data_quality_audit.json").write_text(
        json.dumps(quality, indent=2), encoding="utf-8"
    )

    late = orders["is_late"]
    summary = {
        "unique_orders": int(len(orders)),
        "late_orders": int(late.sum()),
        "late_rate": float(late.mean()),
        "mean_actual_shipping_days": float(orders["actual_days"].mean()),
        "median_actual_shipping_days": float(orders["actual_days"].median()),
        "mean_scheduled_shipping_days": float(orders["scheduled_days"].mean()),
        "mean_signed_delay_days": float(orders["delay_days"].mean()),
        "median_delay_severity_when_late": float(orders.loc[late, "delay_severity"].median()) if late.any() else 0.0,
        "p90_delay_severity_when_late": float(orders.loc[late, "delay_severity"].quantile(0.90)) if late.any() else 0.0,
        "p95_delay_severity_when_late": float(orders.loc[late, "delay_severity"].quantile(0.95)) if late.any() else 0.0,
        "order_units_on_late_shipments": float(orders.loc[late, "order_units"].sum()),
        "order_value_exposed_to_delay": float(orders.loc[late, "order_value"].sum()),
        "profit_proxy_exposed_to_delay": float(orders.loc[late, "profit_proxy"].sum()) if orders["profit_proxy"].notna().any() else None,
    }
    pd.DataFrame([summary]).to_csv(tables / "overall_delivery_profile.csv", index=False)

    def grouped_stats(column: str) -> pd.DataFrame:
        rows = []
        for name, group in orders.groupby(column, dropna=False):
            n = len(group)
            late_n = int(group["is_late"].sum())
            low, high = wilson_interval(late_n, n)
            late_group = group.loc[group["is_late"]]
            rows.append({
                column: str(name), "orders": n, "late_orders": late_n,
                "late_rate": late_n / n if n else np.nan,
                "late_rate_wilson_95_low": low, "late_rate_wilson_95_high": high,
                "mean_actual_days": group["actual_days"].mean(),
                "median_actual_days": group["actual_days"].median(),
                "mean_signed_delay_days": group["delay_days"].mean(),
                "median_late_severity_days": late_group["delay_severity"].median(),
                "p90_late_severity_days": late_group["delay_severity"].quantile(0.90),
                "order_value_exposed": late_group["order_value"].sum(),
                "units_on_late_orders": late_group["order_units"].sum(),
                "profit_proxy_exposed": late_group["profit_proxy"].sum(min_count=1),
            })
        return pd.DataFrame(rows).sort_values(["late_orders", "orders"], ascending=False)

    for col in ["shipping_mode", "market", "order_region"]:
        if col in orders and orders[col].nunique(dropna=True) > 1:
            grouped_stats(col).to_csv(tables / f"delivery_profile_by_{col}.csv", index=False)

    seg = orders.groupby(["market", "shipping_mode"], dropna=False).agg(
        orders=("order_id", "size"),
        late_orders=("is_late", "sum"),
        late_rate=("is_late", "mean"),
        mean_delay_days=("delay_days", "mean"),
        p90_late_severity_days=("delay_severity", lambda x: x[x > 0].quantile(0.90)),
        total_order_value=("order_value", "sum"),
        order_value_exposed=("order_value", lambda x: x[orders.loc[x.index, "is_late"]].sum()),
        units_on_late_orders=("order_units", lambda x: x[orders.loc[x.index, "is_late"]].sum()),
    ).reset_index()
    seg["value_exposure_rate"] = (
        seg["order_value_exposed"] / seg["total_order_value"].replace(0, np.nan)
    )
    seg = seg.loc[seg["orders"] >= 30].sort_values(
        ["order_value_exposed", "late_orders"], ascending=False
    )
    seg.to_csv(tables / "risk_segments_market_shipping_mode.csv", index=False)

    # Pre-specify recovery targets: top quartile of delayed-order value exposure
    # share among market x shipping-mode segments with at least 100 orders.
    eligible = seg.loc[seg["orders"] >= 100].copy()
    if not eligible.empty:
        target_cutoff = eligible["value_exposure_rate"].quantile(0.75)
        target_segments = eligible.loc[
            eligible["value_exposure_rate"] >= target_cutoff,
            ["market", "shipping_mode", "orders", "late_rate", "value_exposure_rate"]
        ]
    else:
        target_segments = eligible[["market", "shipping_mode", "orders", "late_rate", "value_exposure_rate"]]
    target_segments.to_csv(tables / "targeted_recovery_segments.csv", index=False)

    monthly = orders.groupby("order_month").agg(
        orders=("order_id", "size"),
        late_orders=("is_late", "sum"),
        late_rate=("is_late", "mean"),
        median_delay_days=("delay_severity", "median"),
        order_value_exposed=("order_value", lambda x: x[orders.loc[x.index, "is_late"]].sum()),
    ).reset_index()
    monthly.to_csv(tables / "monthly_delivery_profile.csv", index=False)

    tests = []
    if orders["shipping_mode"].nunique() > 1:
        contingency = pd.crosstab(orders["shipping_mode"], orders["is_late"])
        if contingency.shape[0] > 1 and contingency.shape[1] > 1:
            chi2, p, dof, _ = stats.chi2_contingency(contingency)
            n = contingency.to_numpy().sum()
            denom = n * min(contingency.shape[0] - 1, contingency.shape[1] - 1)
            tests.append({
                "test": "Chi-square: shipping mode vs late flag",
                "statistic": float(chi2), "degrees_freedom": int(dof),
                "p_value": float(p),
                "effect_size": float(np.sqrt(chi2 / denom)) if denom else np.nan,
                "effect_size_name": "Cramer's V", "n_orders": int(n),
            })
        samples = [
            group["delay_severity"].to_numpy()
            for _, group in orders.groupby("shipping_mode")
            if len(group) >= 20
        ]
        if len(samples) >= 2:
            h, p = stats.kruskal(*samples)
            n, k = sum(len(x) for x in samples), len(samples)
            eps2 = max(0.0, (h - k + 1) / (n - k)) if n > k else np.nan
            tests.append({
                "test": "Kruskal-Wallis: delay severity by shipping mode",
                "statistic": float(h), "degrees_freedom": int(k - 1),
                "p_value": float(p), "effect_size": float(eps2),
                "effect_size_name": "Epsilon-squared estimate", "n_orders": int(n),
            })
    pd.DataFrame(tests).to_csv(tables / "statistical_tests.csv", index=False)

    fig, ax = plt.subplots(figsize=(9, 5.2))
    bins = np.arange(
        np.floor(orders["delay_days"].min()) - 0.5,
        np.ceil(orders["delay_days"].max()) + 1.5, 1,
    )
    ax.hist(orders["delay_days"], bins=bins, edgecolor="white")
    ax.axvline(0, linestyle="--", linewidth=1.4, label="Scheduled time met")
    ax.set(title="Distribution of shipping-time overrun",
           xlabel="Actual minus scheduled shipping days",
           ylabel="Number of unique orders")
    ax.legend()
    fig.tight_layout()
    fig.savefig(figures / "01_delay_overrun_distribution.png", dpi=220)
    plt.close(fig)

    pivot_rate = orders.pivot_table(
        index="market", columns="shipping_mode", values="is_late", aggfunc="mean"
    )
    pivot_n = orders.pivot_table(
        index="market", columns="shipping_mode", values="order_id", aggfunc="count"
    )
    fig, ax = plt.subplots(figsize=(10, max(4.5, 0.55 * len(pivot_rate))))
    image = ax.imshow(pivot_rate.to_numpy(), aspect="auto", vmin=0, vmax=1)
    ax.set_xticks(range(len(pivot_rate.columns)), pivot_rate.columns, rotation=25, ha="right")
    ax.set_yticks(range(len(pivot_rate.index)), pivot_rate.index)
    for i in range(len(pivot_rate.index)):
        for j in range(len(pivot_rate.columns)):
            value, count = pivot_rate.iloc[i, j], pivot_n.iloc[i, j]
            if pd.notna(value):
                ax.text(j, i, f"{value:.0%}\\nn={count:.0f}",
                        ha="center", va="center", fontsize=7)
    ax.set_title("Late-delivery rate by market and shipping mode")
    ax.set_xlabel("Shipping mode")
    ax.set_ylabel("Market")
    fig.colorbar(image, ax=ax, label="Late-delivery proportion")
    fig.tight_layout()
    fig.savefig(figures / "02_market_mode_late_rate_heatmap.png", dpi=220)
    plt.close(fig)

    fig, axes = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
    axes[0].plot(monthly["order_month"], monthly["late_rate"], marker="o")
    axes[0].set_ylabel("Late-order proportion")
    axes[0].set_title("Monthly fulfilment performance")
    axes[1].bar(monthly["order_month"], monthly["orders"])
    axes[1].set_ylabel("Unique orders")
    axes[1].set_xlabel("Order month")
    for ax in axes:
        ax.tick_params(axis="x", rotation=70)
        ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(figures / "03_monthly_delivery_trend.png", dpi=220)
    plt.close(fig)

    top = seg.head(12).copy()
    if not top.empty:
        top["segment"] = top["market"].astype(str) + " | " + top["shipping_mode"].astype(str)
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.barh(top["segment"][::-1], top["late_orders"][::-1])
        ax.set(title="Segments contributing the most delayed orders",
               xlabel="Number of late unique orders", ylabel="Market | shipping mode")
        fig.tight_layout()
        fig.savefig(figures / "04_top_late_order_segments.png", dpi=220)
        plt.close(fig)


def run_monte_carlo(
    orders: pd.DataFrame, out: Path, n_sims: int = 2000,
    horizon_days: int = 30, seed: int = 42,
) -> None:
    """Bootstrap historical days, then apply explicit transport stress scenarios."""
    tables, figures = out / "tables", out / "figures"
    day_groups = {
        day: group.index.to_numpy()
        for day, group in orders.groupby("order_day", sort=True)
    }
    if len(day_groups) < 30:
        raise ValueError("At least 30 distinct valid order dates are needed for simulation.")

    rng = np.random.default_rng(seed)
    days = list(day_groups)
    scenario_rows, sensitivity_rows = [], []

    # Define targeted-recovery candidates from the full observed dataset.
    # The target is the top quartile of value-exposure share among segments
    # supported by at least 100 unique orders.
    seg = orders.groupby(["market", "shipping_mode"], dropna=False).agg(
        orders=("order_id", "size"),
        total_order_value=("order_value", "sum"),
        late_order_value=("order_value", lambda x: x[orders.loc[x.index, "is_late"]].sum()),
    ).reset_index()
    seg["value_exposure_rate"] = (
        seg["late_order_value"] / seg["total_order_value"].replace(0, np.nan)
    )
    supported = seg.loc[seg["orders"] >= 100].dropna(subset=["value_exposure_rate"])
    if not supported.empty:
        cut = supported["value_exposure_rate"].quantile(0.75)
        target_segments = set(
            zip(supported.loc[supported["value_exposure_rate"] >= cut, "market"],
                supported.loc[supported["value_exposure_rate"] >= cut, "shipping_mode"])
        )
    else:
        target_segments = set()

    scenarios = {
        "historical_baseline": {"shock_p": 0.00, "shock_days": 0, "recovery_coverage": 0.0, "recovery_days": 0},
        "moderate_stress": {"shock_p": 0.10, "shock_days": 1, "recovery_coverage": 0.0, "recovery_days": 0},
        "severe_stress": {"shock_p": 0.20, "shock_days": 2, "recovery_coverage": 0.0, "recovery_days": 0},
        "targeted_recovery": {"shock_p": 0.20, "shock_days": 2, "recovery_coverage": 0.50, "recovery_days": 1},
    }
    sensitivity_grid = [(p, d) for p in (0.05, 0.10, 0.20, 0.30) for d in (1, 2, 3)]

    for rep in range(n_sims):
        selected_days = rng.choice(days, size=horizon_days, replace=True)
        sampled_idx = np.concatenate([day_groups[day] for day in selected_days])
        sample = orders.loc[sampled_idx]
        actual = sample["actual_days"].to_numpy(dtype=float)
        scheduled = sample["scheduled_days"].to_numpy(dtype=float)
        order_value = sample["order_value"].fillna(0).to_numpy(dtype=float)
        order_units = sample["order_units"].fillna(0).to_numpy(dtype=float)
        profit = sample["profit_proxy"].fillna(0).to_numpy(dtype=float)
        shock_uniform, recovery_uniform = rng.random(len(sample)), rng.random(len(sample))
        high_risk_mask = np.array([
            (market, mode) in target_segments
            for market, mode in zip(sample["market"], sample["shipping_mode"])
        ], dtype=bool)

        def score(extra_days: np.ndarray, scenario_name: str, treated: int = 0) -> dict[str, Any]:
            delay = actual + extra_days - scheduled
            late_mask = delay > 0
            severity = np.maximum(delay, 0)
            return {
                "replication": rep, "scenario": scenario_name,
                "orders": int(len(sample)), "late_orders": int(late_mask.sum()),
                "late_rate": float(late_mask.mean()) if len(sample) else np.nan,
                "mean_delay_severity_days": float(severity.mean()) if len(sample) else np.nan,
                "p95_delay_severity_days": float(np.quantile(severity, 0.95)) if len(sample) else np.nan,
                "units_on_late_orders": float(order_units[late_mask].sum()),
                "order_value_exposed": float(order_value[late_mask].sum()),
                "profit_proxy_exposed": float(profit[late_mask].sum()),
                "treated_orders": int(treated),
            }

        for name, cfg in scenarios.items():
            shocked = shock_uniform < cfg["shock_p"]
            extra = shocked.astype(float) * cfg["shock_days"]
            # Recovery is restricted to the empirically identified high-exposure
            # market-mode segments; its effectiveness remains an assumption.
            treated_mask = shocked & high_risk_mask & (recovery_uniform < cfg["recovery_coverage"])
            if cfg["recovery_days"]:
                extra = np.maximum(0, extra - treated_mask.astype(float) * cfg["recovery_days"])
            scenario_rows.append(score(extra, name, int(treated_mask.sum())))

        for shock_p, shock_days in sensitivity_grid:
            extra = (shock_uniform < shock_p).astype(float) * shock_days
            sensitivity_rows.append(score(extra, f"p={shock_p:.2f};days={shock_days}") | {
                "shock_probability_assumption": shock_p,
                "added_delay_days_assumption": shock_days,
            })

    sim = pd.DataFrame(scenario_rows)
    sim.to_csv(tables / "monte_carlo_replications.csv", index=False)
    summary = sim.groupby("scenario").agg(
        mean_late_orders=("late_orders", "mean"),
        median_late_orders=("late_orders", "median"),
        p05_late_orders=("late_orders", lambda x: x.quantile(0.05)),
        p95_late_orders=("late_orders", lambda x: x.quantile(0.95)),
        mean_late_rate=("late_rate", "mean"),
        p05_late_rate=("late_rate", lambda x: x.quantile(0.05)),
        p95_late_rate=("late_rate", lambda x: x.quantile(0.95)),
        mean_delay_severity=("mean_delay_severity_days", "mean"),
        mean_order_value_exposed=("order_value_exposed", "mean"),
        mean_profit_proxy_exposed=("profit_proxy_exposed", "mean"),
        mean_treated_orders=("treated_orders", "mean"),
    ).reset_index()
    summary.to_csv(tables / "monte_carlo_scenario_summary.csv", index=False)

    # Convergence diagnostic: compare cumulative means at increasing run counts.
    checkpoints = sorted(set(
        min(n_sims, x) for x in [100, 250, 500, 1000, 1500, 2000, n_sims]
        if x <= n_sims
    ))
    convergence_rows = []
    for name, group in sim.groupby("scenario"):
        group = group.sort_values("replication")
        for checkpoint in checkpoints:
            partial = group.head(checkpoint)
            convergence_rows.append({
                "scenario": name,
                "replications": checkpoint,
                "mean_late_orders": partial["late_orders"].mean(),
                "mean_late_rate": partial["late_rate"].mean(),
            })
    pd.DataFrame(convergence_rows).to_csv(tables / "simulation_convergence.csv", index=False)

    sens = pd.DataFrame(sensitivity_rows)
    sens_summary = sens.groupby(
        ["shock_probability_assumption", "added_delay_days_assumption"]
    ).agg(
        mean_late_orders=("late_orders", "mean"),
        p05_late_orders=("late_orders", lambda x: x.quantile(0.05)),
        p95_late_orders=("late_orders", lambda x: x.quantile(0.95)),
        mean_late_rate=("late_rate", "mean"),
        mean_order_value_exposed=("order_value_exposed", "mean"),
    ).reset_index()
    sens_summary.to_csv(tables / "monte_carlo_sensitivity.csv", index=False)

    severe = sim.loc[sim["scenario"] == "severe_stress"].set_index("replication")
    recovery = sim.loc[sim["scenario"] == "targeted_recovery"].set_index("replication")
    avoided = (severe["late_orders"] - recovery["late_orders"]).clip(lower=0)
    treated = recovery["treated_orders"].replace(0, np.nan)
    breakeven = pd.DataFrame({
        "assumed_penalty_per_late_order": [5, 10, 25, 50],
        "mean_late_orders_avoided_per_horizon": [avoided.mean()] * 4,
        "mean_orders_treated_per_horizon": [treated.mean()] * 4,
    })
    breakeven["break_even_spend_per_treated_order"] = (
        breakeven["mean_late_orders_avoided_per_horizon"]
        * breakeven["assumed_penalty_per_late_order"]
        / breakeven["mean_orders_treated_per_horizon"]
    )
    breakeven.to_csv(tables / "break_even_recovery_spend_sensitivity.csv", index=False)

    assumptions = {
        "method": "daily-cohort bootstrap with replacement",
        "replications": n_sims, "horizon_days": horizon_days, "random_seed": seed,
        "scenarios": scenarios, "sensitivity_grid": sensitivity_grid,
        "target_segment_rule": "Top quartile of late-order value exposure share among market x shipping-mode groups with at least 100 orders.",
        "target_segments": [list(x) for x in sorted(target_segments)],
        "warning": "Disruption and recovery values are illustrative assumptions, not observed failure probabilities or measured policy effects.",
    }
    (out / "simulation_assumptions.json").write_text(
        json.dumps(assumptions, indent=2), encoding="utf-8"
    )

    fig, ax = plt.subplots(figsize=(10, 5.8))
    for name, group in sim.groupby("scenario"):
        ax.hist(group["late_orders"], bins=35, alpha=0.42, label=name)
    ax.set(title=f"Monte Carlo distribution of late orders over {horizon_days} days",
           xlabel="Late unique orders per simulated horizon",
           ylabel="Number of replications")
    ax.legend()
    fig.tight_layout()
    fig.savefig(figures / "05_monte_carlo_late_orders.png", dpi=220)
    plt.close(fig)

    pivot = sens_summary.pivot(
        index="shock_probability_assumption",
        columns="added_delay_days_assumption", values="mean_late_rate"
    )
    fig, ax = plt.subplots(figsize=(8.5, 5.5))
    image = ax.imshow(pivot.to_numpy(), aspect="auto", vmin=0, vmax=1)
    ax.set_xticks(range(len(pivot.columns)), [str(x) for x in pivot.columns])
    ax.set_yticks(range(len(pivot.index)), [f"{x:.0%}" for x in pivot.index])
    ax.set_xlabel("Additional shipping days when disruption occurs")
    ax.set_ylabel("Disruption probability assumption")
    ax.set_title("Sensitivity of simulated late-order rate")
    for i in range(pivot.shape[0]):
        for j in range(pivot.shape[1]):
            ax.text(j, i, f"{pivot.iloc[i, j]:.1%}", ha="center", va="center")
    fig.colorbar(image, ax=ax, label="Mean simulated late-order rate")
    fig.tight_layout()
    fig.savefig(figures / "06_disruption_sensitivity_heatmap.png", dpi=220)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="DataCo delivery-risk analysis and Monte Carlo simulation")
    parser.add_argument("--data", type=Path, default=ROOT / "data/raw/DataCoSupplyChainDataset.csv")
    parser.add_argument("--out", type=Path, default=ROOT / "results")
    parser.add_argument("--n-sim", type=int, default=2000)
    parser.add_argument("--horizon-days", type=int, default=30)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    orders, quality = load_and_aggregate(args.data)
    args.out.mkdir(parents=True, exist_ok=True)
    safe_cols = [
        "order_date", "actual_days", "scheduled_days", "delay_days",
        "delay_severity", "is_late", "shipping_mode", "market", "order_region",
        "order_units", "order_value", "profit_proxy", "order_month", "order_day",
    ]
    orders[safe_cols].to_csv(args.out / "order_level_deidentified.csv", index=False)
    save_descriptive_outputs(orders, quality, args.out)
    run_monte_carlo(orders, args.out, args.n_sim, args.horizon_days, args.seed)
    print(f"Completed. Outputs saved under: {args.out.resolve()}")
    print(f"Analysed {len(orders):,} unique orders after documented exclusions.")
    print("Review data_quality_audit.json and simulation_assumptions.json before interpretation.")


if __name__ == "__main__":
    main()
