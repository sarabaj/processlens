"""
Generates a synthetic dataset simulating a real business process (e.g. a
support ticket, or an order fulfillment pipeline) moving through sequential
stages, each with a timestamp. This mirrors event logs used in real process
mining / operations analytics work.

Run this once to produce data/process_events.csv for the dashboard to use.
"""
import random
from datetime import datetime, timedelta
import pandas as pd

STAGES = ["Received", "Triaged", "In Progress", "Review", "Resolved"]

# Each stage has a realistic *typical* duration range (hours).
# "Review" is deliberately given a wide, slow range to simulate a real bottleneck.
STAGE_DURATION_HOURS = {
    "Received": (0.1, 1),
    "Triaged": (0.5, 4),
    "In Progress": (2, 12),
    "Review": (6, 48),      # <- intentional bottleneck stage
    "Resolved": (0, 0),
}


def generate_case(case_id: int, start_time: datetime) -> list[dict]:
    events = []
    current_time = start_time
    for stage in STAGES:
        events.append({
            "case_id": case_id,
            "stage": stage,
            "timestamp": current_time,
        })
        low, high = STAGE_DURATION_HOURS[stage]
        if high > 0:
            current_time += timedelta(hours=random.uniform(low, high))
    return events


def generate_dataset(n_cases: int = 300, seed: int = 42) -> pd.DataFrame:
    random.seed(seed)
    all_events = []
    base_time = datetime(2026, 1, 1)

    for case_id in range(1, n_cases + 1):
        start = base_time + timedelta(hours=random.uniform(0, 24 * 60))
        all_events.extend(generate_case(case_id, start))

    df = pd.DataFrame(all_events)
    df.sort_values(["case_id", "timestamp"], inplace=True)
    return df


if __name__ == "__main__":
    df = generate_dataset()
    df.to_csv("data/process_events.csv", index=False)
    print(f"Generated {len(df)} events across {df['case_id'].nunique()} cases -> data/process_events.csv")
