import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


class BatchVisualizer:
    @staticmethod
    def plot_metric_vs_arrival_rate(df: pd.DataFrame, metric: str, title=None):
        plt.figure(figsize=(8, 4))
        sns.lineplot(data=df, x="arrival_rate", y=metric, estimator="mean", ci="sd", marker="o")
        plt.xlabel("Arrival Rate")
        plt.ylabel(metric.replace("_", " ").title())
        plt.title(title or f"{metric.replace('_', ' ').title()} vs Arrival Rate")
        plt.grid(True)
        plt.tight_layout()
        plt.show()

    @staticmethod
    def plot_heatmap(df: pd.DataFrame, metric: str, title=None):
        pivot = df.pivot_table(index="arrival_rate", columns="service_rate", values=metric, aggfunc="mean")
        plt.figure(figsize=(8, 6))
        sns.heatmap(pivot, annot=True, fmt=".2f", cmap="viridis")
        plt.title(title or f"{metric.replace('_', ' ').title()} Heatmap")
        plt.xlabel("Service Rate")
        plt.ylabel("Arrival Rate")
        plt.tight_layout()
        plt.show()
