# charts/plot.py

from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd


def plot_normalized_price(merged_df: pd.DataFrame, title: str) -> None:
    if merged_df.empty:
        raise ValueError("merged_df 为空，无法画图。")

    plot_df = merged_df.copy()
    plot_df["commodity_norm"] = plot_df["commodity_close"] / plot_df["commodity_close"].iloc[0] * 100
    plot_df["stock_norm"] = plot_df["stock_close"] / plot_df["stock_close"].iloc[0] * 100

    plt.figure(figsize=(10, 6))
    plt.plot(plot_df["date"], plot_df["commodity_norm"], label="Commodity")
    plt.plot(plot_df["date"], plot_df["stock_norm"], label="Stock")
    plt.title(title)
    plt.xlabel("Date")
    plt.ylabel("Normalized Price (Base=100)")
    plt.legend()
    plt.tight_layout()
    plt.show()