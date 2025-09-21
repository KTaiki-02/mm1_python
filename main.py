import os

import pandas as pd

from mm1_python.batch_runner import run_batch
from mm1_python.visualizer_batch import BatchVisualizer


def main():
    log_dir = ".log"
    os.makedirs(log_dir, exist_ok=True)

    arrival_rates = [0.5, 0.8, 1.0, 1.2, 1.5]
    service_rates = [1.0, 1.2, 1.5]
    all_results = []

    for s_rate in service_rates:
        df = run_batch(
            arrival_rates, service_rate=s_rate, max_customers=50, runs_per_rate=3
        )
        all_results.append(df)

    combined_df = pd.concat(all_results, ignore_index=True)

    # 折れ線グラフ
    BatchVisualizer.plot_metric_vs_arrival_rate(combined_df, metric="avg_wait")

    # ヒートマップ
    BatchVisualizer.plot_heatmap(combined_df, metric="utilization")

    combined_df.to_csv(os.path.join(log_dir, "batch_results.csv"))


if __name__ == "__main__":
    main()
