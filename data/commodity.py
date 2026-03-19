# data/commodity.py

from __future__ import annotations

import pandas as pd
import akshare as ak


def get_silver_price(start_date: str, end_date: str) -> pd.DataFrame:
    """
    获取白银历史价格，并统一输出为:
    columns = ['date', 'close']
    """
    # 先尝试用现货/期货相关接口，后续可以按实际可用性调整
    # 不同 akshare 版本接口可能略有差异，所以这里尽量做兼容处理

    df = None

    # 方案1：尝试获取上海黄金交易所白银或相关现货数据
    try:
        # 有些环境下可用 spot_hist_sge
        raw = ak.spot_hist_sge(symbol="Ag99.99")
        if raw is not None and not raw.empty:
            df = raw.copy()
    except Exception:
        df = None

    # 如果上面拿不到，抛出更明确的错误
    if df is None or df.empty:
        raise ValueError("暂时未成功获取白银数据，请检查 AkShare 版本或改用其他白银数据接口。")

    # 常见字段兼容
    date_col = None
    close_col = None

    for col in df.columns:
        col_lower = str(col).lower()
        if col_lower in ["date", "日期", "交易日期"]:
            date_col = col
        if col_lower in ["close", "收盘价", "收盘"]:
            close_col = col

    if date_col is None:
        date_col = df.columns[0]
    if close_col is None:
        # 尝试猜测最后一列为价格列
        close_col = df.columns[-1]

    out = df[[date_col, close_col]].copy()
    out.columns = ["date", "close"]

    out["date"] = pd.to_datetime(out["date"])
    out["close"] = pd.to_numeric(out["close"], errors="coerce")
    out = out.dropna(subset=["date", "close"]).sort_values("date")

    start = pd.to_datetime(start_date)
    end = pd.to_datetime(end_date)

    out = out[(out["date"] >= start) & (out["date"] <= end)].reset_index(drop=True)
    return out