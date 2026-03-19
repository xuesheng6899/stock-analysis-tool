# data/stock.py

from __future__ import annotations

import os
import pandas as pd
import tushare as ts


def get_tushare_pro() -> ts.pro_api:
    token = os.getenv("TUSHARE_TOKEN")
    if not token:
        raise ValueError("未检测到 TUSHARE_TOKEN 环境变量，请先设置后再运行。")
    ts.set_token(token)
    return ts.pro_api()


def get_stock_price(ts_code: str, start_date: str, end_date: str) -> pd.DataFrame:
    """
    获取A股历史日线数据
    输出:
    columns = ['date', 'close']
    """
    pro = get_tushare_pro()

    raw = pro.daily(
        ts_code=ts_code,
        start_date=start_date.replace("-", ""),
        end_date=end_date.replace("-", ""),
    )

    if raw is None or raw.empty:
        raise ValueError(f"股票 {ts_code} 未获取到数据。")

    out = raw[["trade_date", "close"]].copy()
    out.columns = ["date", "close"]
    out["date"] = pd.to_datetime(out["date"], format="%Y%m%d")
    out["close"] = pd.to_numeric(out["close"], errors="coerce")
    out = out.dropna(subset=["date", "close"]).sort_values("date").reset_index(drop=True)
    return out