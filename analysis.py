"""
Core process-analytics logic: turns a raw event log (case_id, stage, timestamp)
into stage-level cycle time statistics and flags the bottleneck stage.

This is the kind of analysis real Business/Process Analysts do manually in
Excel with pivot tables — here it's automated and reusable on any event log
with the same shape.
"""
import pandas as pd


def compute_stage_durations(df: pd.DataFrame) -> pd.DataFrame:
    """
    For each case, computes how long was spent *in* each stage
    (time until the next stage starts for that case).

    Returns a long-format dataframe: case_id, stage, duration_hours
    """
    df = df.sort_values(["case_id", "timestamp"]).copy()
    df["next_timestamp"] = df.groupby("case_id")["timestamp"].shift(-1)
    df["duration_hours"] = (
        (df["next_timestamp"] - df["timestamp"]).dt.total_seconds() / 3600
    )
    # Last stage per case (e.g. "Resolved") has no next step -> drop it, it's an endpoint
    return df.dropna(subset=["duration_hours"])[["case_id", "stage", "duration_hours"]]


def stage_summary(durations: pd.DataFrame) -> pd.DataFrame:
    """Aggregates average/median/max duration per stage, sorted slowest-first."""
    summary = (
        durations.groupby("stage")["duration_hours"]
        .agg(avg_hours="mean", median_hours="median", max_hours="max", count="count")
        .reset_index()
        .sort_values("avg_hours", ascending=False)
    )
    return summary


def identify_bottleneck(summary: pd.DataFrame) -> dict:
    """Returns the slowest stage on average, with a plain-language insight."""
    top = summary.iloc[0]
    return {
        "stage": top["stage"],
        "avg_hours": round(top["avg_hours"], 1),
        "insight": (
            f"'{top['stage']}' is the slowest stage on average, taking "
            f"{top['avg_hours']:.1f} hours per case — investigate this step first "
            f"to reduce overall cycle time."
        ),
    }


def total_cycle_time_per_case(df: pd.DataFrame) -> pd.DataFrame:
    """Total time from first to last event, per case."""
    grouped = df.groupby("case_id")["timestamp"].agg(["min", "max"])
    grouped["total_hours"] = (grouped["max"] - grouped["min"]).dt.total_seconds() / 3600
    return grouped.reset_index()[["case_id", "total_hours"]]
