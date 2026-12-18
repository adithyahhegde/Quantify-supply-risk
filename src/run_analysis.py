"""B2B-Parts-Rec purchase-event risk profiling and Monte Carlo simulation.

This script analyses anonymised industrial procurement transactions.
It uses purchase-event frequency and inter-arrival gaps, not physical unit demand.

The dataset has no quantities, supplier IDs, lead times or inventory. Simulation
outputs are event-level exposure proxies, not stockout or physical-shortage estimates.

Run:
    python src/run_analysis.py --data-dir path/to/B2B-Parts-Rec/00-DATA/1_anonymous_dataset

The source dataset uses semicolon-separated yearly CSV files and Git LFS.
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
USECOLS = [
    "ORDER_ID", "CUSTOMER_ID", "REQUEST_DATE", "ITEM_ID",
    "LINE_ID", "MACHINE_ID", "PRODUCT_MODEL_ID", "LOCATION", "PRICE_EXACT",
]
ID_COLS = ["ORDER_ID", "CUSTOMER_ID", "ITEM_ID"]
SCENARIOS = {
    "routine_window": {"late_probability": 0.00, "extra_delay_days": 0},
    "reference_late_receipt": {"late_probability": 0.19, "extra_delay_days": 7},
    "moderate_stress": {"late_probability": 0.30, "extra_delay_days": 14},
    "severe_stress": {"late_probability": 0.40, "extra_delay_days": 30},
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_transactions(data_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame, dict[str, Any]]:
    files = sorted(data_dir.glob("*_full_anonymus_v2_final.csv"))
    if not files:
        raise FileNotFoundError(
            f"No yearly B2B-Parts-Rec CSV files found in {data_dir}. "
            "Clone the source repository with Git LFS and point --data-dir "
            "to 00-DATA/1_anonymous_dataset/."
        )

    frames = []
    file_audit = []
    for path in files:
        frame = pd.read_csv(
            path, sep=";", usecols=lambda col: col.strip() in USECOLS,
            dtype={col: "string" for col in ID_COLS}, low_memory=False,
        )
        frame.columns = frame.columns.str.strip()
        missing = sorted(set(USECOLS) - set(frame.columns))
        if missing:
            raise ValueError(f"{path.name} is missing required fields: {missing}")
        frame["REQUEST_DATE"] = pd.to_datetime(frame["REQUEST_DATE"], errors="coerce")
        frame["PRICE_EXACT"] = pd.to_numeric(frame["PRICE_EXACT"], errors="coerce")
        file_audit.append({
            "file": path.name,
            "bytes": path.stat().st_size,
            "sha256": sha256_file(path),
            "rows": int(len(frame)),
            "invalid_dates": int(frame["REQUEST_DATE"].isna().sum()),
        })
        frames.append(frame[USECOLS])

    raw = pd.concat(frames, ignore_index=True)
    for col in ID_COLS:
        raw[col] = raw[col].astype("string").str.strip()

    valid_mask = raw[ID_COLS].notna().all(axis=1) & raw["REQUEST_DATE"].notna()
    valid = raw.loc[valid_mask].copy()
    duplicate_rows = int(valid.duplicated().sum())
    valid = valid.drop_duplicates()

    event_key = ["ORDER_ID", "CUSTOMER_ID", "ITEM_ID"]
    duplicate_event_rows = int(valid.duplicated(event_key, keep=False).sum())
    events = valid.groupby(event_key, dropna=False).agg(
        REQUEST_DATE=("REQUEST_DATE", "min"),
        PRICE_EXACT=("PRICE_EXACT", "median"),
        rows_in_event=("ORDER_ID", "size"),
        LOCATION=("LOCATION", "first"),
    ).reset_index()

    # The use-breadth fields are aggregated from source rows at customer-item level.
    breadth = valid.groupby(["CUSTOMER_ID", "ITEM_ID"], dropna=False).agg(
        machine_breadth=("MACHINE_ID", "nunique"),
        line_breadth=("LINE_ID", "nunique"),
        model_breadth=("PRODUCT_MODEL_ID", "nunique"),
        location_breadth=("LOCATION", "nunique"),
    ).reset_index()
    events = events.merge(breadth, on=["CUSTOMER_ID", "ITEM_ID"], how="left")
    events = events.sort_values(
        ["CUSTOMER_ID", "ITEM_ID", "REQUEST_DATE"]
    ).reset_index(drop=True)

    audit = {
        "source_files": file_audit,
        "files_loaded": len(files),
        "raw_rows_loaded": int(len(raw)),
        "fully_duplicate_rows_removed": duplicate_rows,
        "rows_with_missing_ids_or_dates_excluded": int((~valid_mask).sum()),
        "duplicate_customer_item_order_rows_flagged": duplicate_event_rows,
        "unique_orders": int(valid["ORDER_ID"].nunique()),
        "unique_customers": int(valid["CUSTOMER_ID"].nunique()),
        "unique_items": int(valid["ITEM_ID"].nunique()),
        "unique_customer_item_order_events": int(len(events)),
        "request_date_min_shifted": str(events["REQUEST_DATE"].min().date()),
        "request_date_max_shifted": str(events["REQUEST_DATE"].max().date()),
        "price_missing_events": int(events["PRICE_EXACT"].isna().sum()),
        "note": "REQUEST_DATE is shifted by a fixed offset; only relative intervals are interpreted.",
    }
    return valid, events, audit


def build_profiles(
    raw: pd.DataFrame, events: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, dict[tuple[str, str], dict[str, np.ndarray]]]:
    series_rows = []
    demand_processes: dict[tuple[str, str], dict[str, np.ndarray]] = {}

    event_groups = events.groupby(["CUSTOMER_ID", "ITEM_ID"], sort=False)
    event_count = event_groups.size()
    price_summary = event_groups["PRICE_EXACT"].agg(["mean", "median"])
    breadth = raw.groupby(["CUSTOMER_ID", "ITEM_ID"], dropna=False).agg(
        machine_breadth=("MACHINE_ID", "nunique"),
        line_breadth=("LINE_ID", "nunique"),
        model_breadth=("PRODUCT_MODEL_ID", "nunique"),
        location_breadth=("LOCATION", "nunique"),
    )

    for key, group in event_groups:
        # Count distinct purchase-event rows per active request day. This keeps
        # multiple item orders on the same date visible in simulated demand volume.
        daily_counts = group.groupby(group["REQUEST_DATE"].dt.normalize()).size().sort_index()
        active_dates = daily_counts.index.to_numpy(dtype="datetime64[ns]")
        if len(active_dates) < 2:
            continue
        gaps = np.diff(active_dates).astype("timedelta64[D]").astype(float)
        gaps = gaps[gaps > 0]
        if len(gaps) == 0:
            continue
        daily_values = daily_counts.to_numpy(dtype=int)
        span = max(float((active_dates[-1] - active_dates[0]) / np.timedelta64(1, "D")), 1.0)
        p = price_summary.loc[key]
        b = breadth.loc[key]
        count = int(event_count.loc[key])
        series_rows.append({
            "customer_id": key[0],
            "item_id": key[1],
            "event_count": count,
            "active_request_dates": int(len(active_dates)),
            "observed_span_days": span,
            "events_per_365_days": count / span * 365.0,
            "mean_interarrival_days": float(np.mean(gaps)),
            "median_interarrival_days": float(np.median(gaps)),
            # One observed interval cannot establish timing variability.
            "sd_interarrival_days": float(np.std(gaps, ddof=1)) if len(gaps) > 1 else np.nan,
            "cv_interarrival": float(np.std(gaps, ddof=1) / np.mean(gaps)) if len(gaps) > 1 and np.mean(gaps) else np.nan,
            "mean_event_price": float(p["mean"]) if pd.notna(p["mean"]) else np.nan,
            "median_event_price": float(p["median"]) if pd.notna(p["median"]) else np.nan,
            "machine_breadth": int(b["machine_breadth"]),
            "line_breadth": int(b["line_breadth"]),
            "model_breadth": int(b["model_breadth"]),
            "location_breadth": int(b["location_breadth"]),
        })
        demand_processes[key] = {
            "gaps": gaps.astype(float),
            "daily_counts": daily_values.astype(int),
        }

    series = pd.DataFrame(series_rows)
    if series.empty:
        raise ValueError("No customer-item series with at least two active request dates were found.")

    frequency_cut = series["events_per_365_days"].quantile(0.67)
    valid_cv = series["cv_interarrival"].dropna()
    if valid_cv.empty:
        raise ValueError("Insufficient series with at least three active dates to estimate interval irregularity.")
    irregularity_cut = valid_cv.quantile(0.67)
    series["frequency_profile"] = np.where(
        series["events_per_365_days"] >= frequency_cut,
        "Higher frequency", "Lower frequency",
    )
    series["irregularity_profile"] = np.where(
        series["cv_interarrival"].isna(),
        "Insufficient gap history",
        np.where(series["cv_interarrival"] >= irregularity_cut,
                 "More irregular", "More regular"),
    )
    series["demand_profile"] = (
        series["frequency_profile"] + " / " + series["irregularity_profile"]
    )

    item_counts = events.groupby("ITEM_ID").agg(
        purchase_events=("ORDER_ID", "size"),
        customers=("CUSTOMER_ID", "nunique"),
        mean_recorded_price=("PRICE_EXACT", "mean"),
        median_recorded_price=("PRICE_EXACT", "median"),
    ).reset_index()
    item_breadth = raw.groupby("ITEM_ID").agg(
        machines=("MACHINE_ID", "nunique"),
        production_lines=("LINE_ID", "nunique"),
        product_models=("PRODUCT_MODEL_ID", "nunique"),
        locations=("LOCATION", "nunique"),
    ).reset_index()
    items = item_counts.merge(item_breadth, on="ITEM_ID", how="left")
    items["event_share"] = items["purchase_events"] / items["purchase_events"].sum()
    items = items.sort_values("purchase_events", ascending=False)

    cutoffs = pd.DataFrame({
        "measure": ["frequency_tercile_cutoff", "irregularity_tercile_cutoff"],
        "value": [float(frequency_cut), float(irregularity_cut)],
        "interpretation": [
            "Customer-item series at or above this annualised event rate are classed as higher frequency.",
            "Customer-item series at or above this gap coefficient of variation are classed as more irregular.",
        ],
    })
    return series, items, cutoffs, demand_processes


def simulate_event_counts_by_horizon(
    gaps: np.ndarray,
    daily_counts: np.ndarray,
    horizons: list[int],
    rng: np.random.Generator,
) -> dict[int, int]:
    """Bootstrap paired arrival gaps and counts for nested replenishment windows."""
    hs = sorted({int(h) for h in horizons})
    if not hs:
        return {}
    if len(gaps) == 0 or len(daily_counts) != len(gaps) + 1:
        return {h: 0 for h in hs}
    max_horizon = max(hs)
    elapsed = 0.0
    arrivals: list[tuple[float, int]] = []
    for _ in range(max(1000, max_horizon * 20)):
        idx = int(rng.integers(0, len(gaps)))
        elapsed += max(float(gaps[idx]), 1.0)
        if elapsed > max_horizon:
            break
        arrivals.append((elapsed, int(daily_counts[idx + 1])))
    return {
        h: int(sum(count for arrival_time, count in arrivals if arrival_time <= h))
        for h in hs
    }


def run_simulation(
    series: pd.DataFrame,
    demand_processes: dict[tuple[str, str], dict[str, np.ndarray]],
    out_dir: Path,
    n_sims: int = 1500,
    base_window_days: int = 14,
    seed: int = 42,
    max_series: int = 60,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    rng = np.random.default_rng(seed)
    eligible = series.loc[
        series.apply(
            lambda r: (r["customer_id"], r["item_id"]) in demand_processes
            and r["active_request_dates"] >= 5,
            axis=1,
        )
    ].copy()
    if eligible.empty:
        raise ValueError("No eligible series with at least five active request dates for simulation.")

    # Stratify the Monte Carlo sample across the four demand profiles.
    # A top-risk-only selection would bias the overall scenario estimates.
    selected_parts = []
    profile_groups = list(eligible.groupby("demand_profile", sort=True))
    per_group = max(1, max_series // max(1, len(profile_groups)))
    for _, group in profile_groups:
        n_take = min(per_group, len(group))
        if n_take:
            selected_parts.append(group.sample(n=n_take, random_state=seed))
    selected = pd.concat(selected_parts).drop_duplicates() if selected_parts else eligible.iloc[0:0].copy()
    if len(selected) < min(max_series, len(eligible)):
        remaining = eligible.drop(index=selected.index)
        extra_n = min(max_series - len(selected), len(remaining))
        if extra_n > 0:
            selected = pd.concat([selected, remaining.sample(n=extra_n, random_state=seed)])
    selected = selected.head(max_series).copy()

    buffers = [0, 1, 2, 3]
    run_rows = []
    for _, row in selected.iterrows():
        key = (row["customer_id"], row["item_id"])
        process = demand_processes[key]
        horizons = [base_window_days] + [
            base_window_days + cfg["extra_delay_days"] for cfg in SCENARIOS.values()
        ]
        for rep in range(n_sims):
            event_counts = simulate_event_counts_by_horizon(
                process["gaps"], process["daily_counts"], horizons, rng
            )
            late_uniform = rng.random()
            for scenario, cfg in SCENARIOS.items():
                late = bool(late_uniform < cfg["late_probability"])
                window = base_window_days + (cfg["extra_delay_days"] if late else 0)
                demand_events = event_counts[window]
                for reserve in buffers:
                    uncovered = max(demand_events - reserve, 0)
                    run_rows.append({
                        "demand_profile": row["demand_profile"],
                        "replication": rep,
                        "scenario": scenario,
                        "base_window_days_assumption": base_window_days,
                        "late_replenishment_event": late,
                        "late_probability_assumption": cfg["late_probability"],
                        "extra_delay_days_assumption": cfg["extra_delay_days"],
                        "window_days": window,
                        "demand_events": demand_events,
                        "reserve_event_equivalents": reserve,
                        "uncovered_demand_events": uncovered,
                        "any_uncovered_event": bool(uncovered > 0),
                    })

    runs = pd.DataFrame(run_rows)
    def summarise_simulation(frame: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
        out = frame.groupby(columns).agg(
            mean_demand_events=("demand_events", "mean"),
            mean_uncovered_events=("uncovered_demand_events", "mean"),
            median_uncovered_events=("uncovered_demand_events", "median"),
            p95_uncovered_events=("uncovered_demand_events", lambda x: x.quantile(0.95)),
            probability_any_uncovered=("any_uncovered_event", "mean"),
            simulation_rows=("replication", "size"),
        ).reset_index()
        n = out["simulation_rows"].astype(float)
        p = out["probability_any_uncovered"].astype(float)
        z = 1.96
        denom = 1.0 + (z * z / n)
        centre = (p + z * z / (2.0 * n)) / denom
        half = z * np.sqrt((p * (1.0 - p) / n) + (z * z / (4.0 * n * n))) / denom
        out["probability_any_uncovered_ci95_low"] = (centre - half).clip(0, 1)
        out["probability_any_uncovered_ci95_high"] = (centre + half).clip(0, 1)
        return out

    summary = summarise_simulation(runs, ["scenario", "reserve_event_equivalents"])
    profile_summary = summarise_simulation(
        runs, ["demand_profile", "scenario", "reserve_event_equivalents"]
    )

    tables_dir = out_dir / "tables"
    figures_dir = out_dir / "figures"
    tables_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)
    summary.to_csv(tables_dir / "monte_carlo_summary.csv", index=False)
    profile_summary.to_csv(tables_dir / "monte_carlo_by_profile.csv", index=False)
    # Replication-level rows are not exported; aggregate outputs are sufficient
    # and avoid exposing even anonymised source identifiers.

    sensitivity_rows = []
    sensitivity_series = selected.copy()
    late_probabilities = [0.10, 0.19, 0.30]
    extra_delays = [7, 14, 30]
    sensitivity_reps = max(500, n_sims)
    horizons = [base_window_days] + [base_window_days + d for d in extra_delays]
    for _, row in sensitivity_series.iterrows():
        key = (row["customer_id"], row["item_id"])
        process = demand_processes[key]
        for rep in range(sensitivity_reps):
            event_counts = simulate_event_counts_by_horizon(
                process["gaps"], process["daily_counts"], horizons, rng
            )
            late_uniform = rng.random()
            for late_probability in late_probabilities:
                for extra_days in extra_delays:
                    late = bool(late_uniform < late_probability)
                    window = base_window_days + (extra_days if late else 0)
                    demand_events = event_counts[window]
                    uncovered = max(demand_events - 1, 0)
                    sensitivity_rows.append({
                        "demand_profile": row["demand_profile"],
                        "late_probability_assumption": late_probability,
                        "extra_delay_days_assumption": extra_days,
                        "reserve_event_equivalents": 1,
                        "uncovered_demand_events": uncovered,
                        "any_uncovered_event": uncovered > 0,
                    })

    sensitivity_raw = pd.DataFrame(sensitivity_rows)
    sensitivity = sensitivity_raw.groupby(
        ["late_probability_assumption", "extra_delay_days_assumption"]
    ).agg(
        probability_any_uncovered=("any_uncovered_event", "mean"),
        mean_uncovered_events=("uncovered_demand_events", "mean"),
        simulation_rows=("any_uncovered_event", "size"),
    ).reset_index()
    sensitivity_by_profile = sensitivity_raw.groupby(
        ["demand_profile", "late_probability_assumption", "extra_delay_days_assumption"]
    ).agg(
        probability_any_uncovered=("any_uncovered_event", "mean"),
        mean_uncovered_events=("uncovered_demand_events", "mean"),
        simulation_rows=("any_uncovered_event", "size"),
    ).reset_index()
    sensitivity.to_csv(tables_dir / "simulation_sensitivity.csv", index=False)
    sensitivity_by_profile.to_csv(tables_dir / "simulation_sensitivity_by_profile.csv", index=False)

    assumptions = {
        "method": "Paired empirical inter-arrival gap and arrival-date event-count resampling",
        "replications_per_series_scenario": n_sims,
        "base_replenishment_window_days_assumption": base_window_days,
        "late_replenishment_scenarios": SCENARIOS,
        "reserve_event_equivalents": buffers,
        "simulation_series_selected": int(len(selected)),
        "selection_rule": "Eligible customer-item series with at least five active request dates; sampled across available frequency/irregularity profiles (approximately equal numbers per profile), capped at max-series. Overall Monte Carlo summary is an equally balanced sample-panel comparison, not a population-weighted estimate.",
        "sensitivity_late_probabilities": [0.10, 0.19, 0.30],
        "sensitivity_extra_delay_days": [7, 14, 30],
        "sensitivity_reserve_event_equivalents": 1,
        "critical_warning": "No physical quantities, supplier identifiers, actual lead times, inventory or stockout records are available. Reserve values are demand-event equivalents. Outputs are conditional demand-event exposure, not physical stockout probabilities. PRICE_EXACT is treated only as a descriptive unit-price field; no price-weighted loss is estimated.",
        "reference_note": "19% is the complement of APQC's 81% median on-time benchmark for a cross-company scenario anchor only; it is not measured for this dataset.",
    }
    (out_dir / "simulation_assumptions.json").write_text(
        json.dumps(assumptions, indent=2), encoding="utf-8"
    )

    # Figure 1: inter-arrival gaps across eligible profiles.
    gap_values = np.concatenate([p["gaps"] for p in demand_processes.values()])
    positive_gaps = gap_values[gap_values > 0]
    median_gap = float(np.median(positive_gaps))
    p90_gap = float(np.quantile(positive_gaps, 0.90))
    fig, ax = plt.subplots(figsize=(9, 5.2))
    ax.hist(positive_gaps, bins=np.logspace(0, np.log10(max(positive_gaps)), 45),
            edgecolor="white")
    ax.set_xscale("log")
    ax.axvline(median_gap, linestyle="--", linewidth=1.5,
               label=f"Median = {median_gap:.1f} days")
    ax.axvline(p90_gap, linestyle=":", linewidth=1.5,
               label=f"P90 = {p90_gap:.1f} days")
    ax.set(title="Observed request inter-arrival gaps (log scale)",
           xlabel="Days between distinct request dates (log scale)",
           ylabel="Customer–item active-day intervals")
    ax.legend()
    fig.tight_layout()
    fig.savefig(figures_dir / "01_interarrival_distribution.png", dpi=220)
    plt.close(fig)

    # Figure 2: frequency-irregularity matrix.
    plot_pool = series.dropna(subset=["cv_interarrival"])
    plot_df = plot_pool.sample(min(5000, len(plot_pool)), random_state=seed)
    fig, ax = plt.subplots(figsize=(9, 6))
    sc = ax.scatter(
        plot_df["events_per_365_days"], plot_df["cv_interarrival"],
        s=12 + 8 * np.sqrt(plot_df["machine_breadth"].clip(lower=1)),
        alpha=0.45, c=plot_df["line_breadth"], cmap="viridis",
    )
    ax.set_xscale("log")
    ax.set(title="Purchase-event frequency and timing irregularity",
           xlabel="Annualised purchase-event frequency (log scale)",
           ylabel="Coefficient of variation of inter-arrival gaps")
    fig.colorbar(sc, ax=ax, label="Distinct production lines observed")
    fig.tight_layout()
    fig.savefig(figures_dir / "02_frequency_irregularity_matrix.png", dpi=220)
    plt.close(fig)

    # Figure 3: top items by purchase-event count.
    item_table = pd.read_csv(tables_dir / "item_risk_profile.csv")
    top_items = item_table.head(15).copy()
    top_items["item_rank_label"] = [f"Rank {i}" for i in range(1, len(top_items) + 1)]
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(top_items["item_rank_label"][::-1], top_items["purchase_events"][::-1])
    ax.set(title="Highest-frequency item groups (ranked)",
           xlabel="Distinct purchase events", ylabel="Anonymised item rank")
    fig.tight_layout()
    fig.savefig(figures_dir / "03_top_item_events.png", dpi=220)
    plt.close(fig)

    # Figure 4: reserve coverage trade-off.
    fig, ax = plt.subplots(figsize=(9, 5.5))
    for scenario, group in summary.groupby("scenario"):
        group = group.sort_values("reserve_event_equivalents")
        ax.plot(group["reserve_event_equivalents"], group["probability_any_uncovered"],
                marker="o", linewidth=2, label=scenario.replace("_", " "))
    ax.set(title="Simulated probability of uncovered demand events",
           xlabel="Reserve cover (demand-event equivalents)",
           ylabel="Probability of at least one uncovered event",
           ylim=(0, 1))
    ax.legend()
    fig.tight_layout()
    fig.savefig(figures_dir / "04_reserve_coverage_tradeoff.png", dpi=220)
    plt.close(fig)

    # Figure 5: sensitivity heatmap.
    pivot = sensitivity.pivot(
        index="late_probability_assumption",
        columns="extra_delay_days_assumption",
        values="probability_any_uncovered",
    )
    fig, ax = plt.subplots(figsize=(8, 5.3))
    vmin, vmax = float(pivot.to_numpy().min()), float(pivot.to_numpy().max())
    if np.isclose(vmin, vmax):
        vmax = vmin + 0.01
    image = ax.imshow(pivot.to_numpy(), vmin=vmin, vmax=vmax, aspect="auto")
    ax.set_xticks(range(len(pivot.columns)), [str(x) for x in pivot.columns])
    ax.set_yticks(range(len(pivot.index)), [f"{x:.0%}" for x in pivot.index])
    ax.set_xlabel("Additional delay days when replenishment is late")
    ax.set_ylabel("Late-replenishment probability assumption")
    ax.set_title("Sensitivity of one-event reserve coverage")
    for i in range(pivot.shape[0]):
        for j in range(pivot.shape[1]):
            ax.text(j, i, f"{pivot.iloc[i, j]:.1%}", ha="center", va="center")
    fig.colorbar(image, ax=ax, label="Probability of any uncovered event")
    fig.tight_layout()
    fig.savefig(figures_dir / "05_disruption_sensitivity.png", dpi=220)
    plt.close(fig)

    reference_profile = profile_summary.loc[
        profile_summary["scenario"] == "reference_late_receipt"
    ]
    fig, ax = plt.subplots(figsize=(10, 6))
    for profile, group in reference_profile.groupby("demand_profile"):
        group = group.sort_values("reserve_event_equivalents")
        ax.plot(group["reserve_event_equivalents"], group["probability_any_uncovered"],
                marker="o", linewidth=2, label=profile)
    ax.set(title="Reserve protection by observed demand profile (reference scenario)",
           xlabel="Reserve cover (demand-event equivalents)",
           ylabel="Probability of any uncovered demand event",
           ylim=(0, 1))
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(figures_dir / "06_profile_reserve_comparison.png", dpi=220)
    plt.close(fig)

    return summary, sensitivity


def main() -> None:
    parser = argparse.ArgumentParser(
        description="B2B spare-parts purchase-event risk profiling and Monte Carlo simulation"
    )
    parser.add_argument("--data-dir", type=Path, required=True,
                        help="Folder containing six yearly B2B-Parts-Rec CSV files.")
    parser.add_argument("--out-dir", type=Path, default=ROOT / "results")
    parser.add_argument("--n-sims", type=int, default=1500)
    parser.add_argument("--base-window-days", type=int, default=14)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--max-series", type=int, default=60)
    args = parser.parse_args()

    raw, events, audit = load_transactions(args.data_dir)
    series, items, cutoffs, demand_processes = build_profiles(raw, events)
    tables_dir = args.out_dir / "tables"
    tables_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "figures").mkdir(parents=True, exist_ok=True)

    (args.out_dir / "data_quality_audit.json").write_text(
        json.dumps(audit, indent=2), encoding="utf-8"
    )
    items.to_csv(tables_dir / "item_risk_profile.csv", index=False)
    series.drop(columns=["customer_id", "item_id"]).to_csv(
        tables_dir / "customer_item_profile_aggregated.csv", index=False
    )
    cutoffs.to_csv(tables_dir / "profile_cutoffs.csv", index=False)

    # Associations are descriptive, not causal.
    tests = []
    for x, y in [
        ("events_per_365_days", "machine_breadth"),
        ("events_per_365_days", "line_breadth"),
        ("events_per_365_days", "median_event_price"),
        ("cv_interarrival", "machine_breadth"),
    ]:
        pair = series[[x, y]].dropna()
        if len(pair) >= 10 and pair[x].nunique() > 1 and pair[y].nunique() > 1:
            rho, p_value = stats.spearmanr(pair[x], pair[y])
            tests.append({
                "measure_x": x, "measure_y": y,
                "n_customer_item_series": int(len(pair)),
                "spearman_rho": float(rho), "p_value": float(p_value),
            })
    pd.DataFrame(tests).to_csv(tables_dir / "spearman_associations.csv", index=False)
    series.groupby("demand_profile", dropna=False).agg(
        customer_item_series=("event_count", "size"),
        mean_events_per_365_days=("events_per_365_days", "mean"),
        median_gap_cv=("cv_interarrival", "median"),
        mean_machine_breadth=("machine_breadth", "mean"),
        mean_line_breadth=("line_breadth", "mean"),
    ).reset_index().to_csv(tables_dir / "demand_profile_summary.csv", index=False)

    run_simulation(
        series, demand_processes, args.out_dir,
        n_sims=args.n_sims, base_window_days=args.base_window_days,
        seed=args.seed, max_series=args.max_series,
    )
    print(f"Loaded {len(raw):,} analytical source rows and {len(events):,} distinct purchase events.")
    print(f"Built {len(series):,} customer-item demand profiles.")
    print(f"Results saved under {args.out_dir.resolve()}")
    print("Review data_quality_audit.json and simulation_assumptions.json before interpretation.")


if __name__ == "__main__":
    main()
