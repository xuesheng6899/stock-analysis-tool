# analysis/preprocess.py

from __future__ import annotations

import pandas as pd


def add_return_column(df: pd.DataFrame, price_col: str = "close", return_col: str = "return") -> pd.DataFrame:
    out = df.copy()
    out[return_col] = out[price_col].pct_change()
    out = out.dropna(subset=[return_col]).reset_index(drop=True)
    return out


def merge_on_date(
    commodity_df: pd.DataFrame,
    stock_df: pd.DataFrame,
) -> pd.DataFrame:
    """
    合并商品和股票数据，输出标准表
    """
    c = commodity_df.copy()
    s = stock_df.copy()

    c = c.rename(columns={"close": "commodity_close"})
    s = s.rename(columns={"close": "stock_close"})

    merged = pd.merge(c, s, on="date", how="inner")

    merged["commodity_return"] = merged["commodity_close"].pct_change()
    merged["stock_return"] = merged["stock_close"].pct_change()

    merged = merged.dropna(subset=["commodity_return", "stock_return"]).reset_index(drop=True)
    return merged


def merge_price_and_fundamental(
    price_df: pd.DataFrame,
    fundamental_df: pd.DataFrame,
) -> pd.DataFrame:
    """
    将日频股价和低频财务数据按日期对齐
    """
    p = price_df.copy().sort_values("date")
    f = fundamental_df.copy().sort_values("date")

    merged = pd.merge_asof(
        p,
        f,
        on="date",
        direction="backward"
    )

    return merged