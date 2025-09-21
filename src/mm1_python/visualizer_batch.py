import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import streamlit as st 


class BatchVisualizer:
    @staticmethod
    def plot_metric_vs_arrival_rate(df: pd.DataFrame, metric: str, title=None):
        fig, ax = plt.subplots(figsize=(8, 4))
        sns.lineplot(data=df, x="arrival_rate", y=metric, estimator="mean", ci="sd", marker="o", ax=ax)
        ax.set_xlabel("Arrival Rate")
        ax.set_ylabel(metric.replace("_", " ").title())
        ax.set_title(title or f"{metric.replace('_', ' ').title()} vs Arrival Rate")
        ax.grid(True)
        st.pyplot(fig) 

    @staticmethod
    def plot_heatmap(df: pd.DataFrame, metric: str, title=None):
        pivot = df.pivot_table(index="arrival_rate", columns="service_rate", values=metric, aggfunc="mean")
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.heatmap(pivot, annot=True, fmt=".2f", cmap="viridis", ax=ax)
        ax.set_title(title or f"{metric.replace('_', ' ').title()} Heatmap")
        ax.set_xlabel("Service Rate")
        ax.set_ylabel("Arrival Rate")
        st.pyplot(fig)  
