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



def plot_price_and_profit(df: pd.DataFrame, title: str) -> None:

    plot_df = df.dropna(subset=["close", "net_profit"]).copy()

    fig, ax1 = plt.subplots(figsize=(10, 6))

    ax1.plot(plot_df["date"], plot_df["close"], label="Price")
    ax1.set_xlabel("Date")
    ax1.set_ylabel("Stock Price")

    ax2 = ax1.twinx()
    ax2.plot(plot_df["date"], plot_df["net_profit"], linestyle="--", label="Net Profit")
    ax2.set_ylabel("Net Profit")

    plt.title(title)
    plt.tight_layout()
    plt.show()



def plot_pe_band(df: pd.DataFrame, title: str) -> None:
    import matplotlib.pyplot as plt

    plot_df = df.dropna(subset=["date", "pe"]).copy()

    plt.figure(figsize=(10, 6))
    plt.plot(plot_df["date"], plot_df["pe"])
    plt.title(title)
    plt.xlabel("Date")
    plt.ylabel("PE")
    plt.tight_layout()
    plt.show()