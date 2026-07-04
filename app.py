"""
ProcessLens — Process Bottleneck & Cycle Time Dashboard

Upload any event log with columns [case_id, stage, timestamp] and this
dashboard automatically identifies which stage of your process is slowing
everything down, and shows the overall cycle time distribution.

Run with: streamlit run app.py
"""
import pandas as pd
import plotly.express as px
import streamlit as st

from analysis import compute_stage_durations, stage_summary, identify_bottleneck, total_cycle_time_per_case

st.set_page_config(page_title="ProcessLens", page_icon="🔍", layout="wide")

st.title("🔍 ProcessLens")
st.caption("Find out exactly which step in your process is slowing everything down.")

# ---------- Data loading ----------
uploaded = st.sidebar.file_uploader("Upload event log CSV (case_id, stage, timestamp)", type="csv")

if uploaded:
    df = pd.read_csv(uploaded, parse_dates=["timestamp"])
else:
    st.sidebar.info("No file uploaded — showing sample data (300 simulated support tickets).")
    df = pd.read_csv("data/process_events.csv", parse_dates=["timestamp"])

# ---------- Analysis ----------
durations = compute_stage_durations(df)
summary = stage_summary(durations)
bottleneck = identify_bottleneck(summary)
cycle_times = total_cycle_time_per_case(df)

# ---------- KPI row ----------
col1, col2, col3 = st.columns(3)
col1.metric("Total cases", df["case_id"].nunique())
col2.metric("Avg. total cycle time", f"{cycle_times['total_hours'].mean():.1f} hrs")
col3.metric("Bottleneck stage", bottleneck["stage"], f"{bottleneck['avg_hours']} hrs avg")

st.warning(f"💡 **Insight:** {bottleneck['insight']}")

# ---------- Charts ----------
c1, c2 = st.columns(2)

with c1:
    st.subheader("Average time spent per stage")
    fig = px.bar(
        summary, x="stage", y="avg_hours",
        color="avg_hours", color_continuous_scale="Reds",
        labels={"avg_hours": "Avg hours", "stage": "Stage"},
    )
    st.plotly_chart(fig, use_container_width=True)

with c2:
    st.subheader("Total cycle time distribution")
    fig2 = px.histogram(cycle_times, x="total_hours", nbins=30,
                         labels={"total_hours": "Total hours per case"})
    st.plotly_chart(fig2, use_container_width=True)

st.subheader("Stage-level detail")
st.dataframe(summary.style.format({"avg_hours": "{:.1f}", "median_hours": "{:.1f}", "max_hours": "{:.1f}"}),
             use_container_width=True)
