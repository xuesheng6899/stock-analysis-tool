# analysis/correlation.py

from __future__ import annotations

import pandas as pd


def calculate_correlation(merged_df: pd.DataFrame) -> float:
    if merged_df.empty:
        raise ValueError("merged_df 为空，无法计算相关性。")

    corr = merged_df["commodity_return"].corr(merged_df["stock_return"])
    return float(corr)


def rank_stocks_by_correlation(results: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(results)
    if df.empty:
        return df

    df = df.sort_values("correlation", ascending=False).reset_index(drop=True)
    return df