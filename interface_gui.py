import os

import streamlit as st

from mm1_python.batch_runner import run_batch
from mm1_python.visualizer_batch import BatchVisualizer

st.title("MM1 Batch Simulator")

# パラメータ入力
arrival_min = st.slider("Arrival Rate Min", 0.1, 3.0, 0.5, 0.1)
arrival_max = st.slider("Arrival Rate Max", arrival_min, 3.0, 1.5, 0.1)
arrival_step = st.slider("Arrival Rate Step", 0.1, 1.0, 0.2, 0.1)
service_rate = st.slider("Service Rate", 0.5, 3.0, 1.5, 0.1)
max_customers = st.number_input(
    "Max Customers per Run", min_value=10, max_value=500, value=50, step=10
)
runs_per_rate = st.number_input(
    "Runs per Arrival Rate", min_value=1, max_value=20, value=5
)

if st.button("Run Batch Simulation"):
    arrival_rates = [
        round(arrival_min + i * arrival_step, 2)
        for i in range(int((arrival_max - arrival_min) / arrival_step) + 1)
    ]

    df = run_batch(arrival_rates, service_rate, max_customers, runs_per_rate)

    # 保存
    os.makedirs(".log/gui", exist_ok=True)
    df.to_csv(".log/gui/gui_batch_results.csv", index=False)

    st.success("Simulation completed and saved to .log/gui/gui_batch_results.csv")

    # 表示
    st.subheader("Average Wait Time vs Arrival Rate")
    BatchVisualizer.plot_metric_vs_arrival_rate(df, metric="avg_wait")

    st.subheader("Utilization Heatmap")
    df["service_rate"] = service_rate
    BatchVisualizer.plot_heatmap(df, metric="utilization")
