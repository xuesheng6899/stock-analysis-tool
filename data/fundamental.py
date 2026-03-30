from __future__ import annotations
import pandas as pd

def get_company_fundamentals(ts_code: str) -> pd.DataFrame:
    """
    返回公司财务数据，先统一成：
    columns = ['date', 'revenue', 'net_profit', 'pe']
    """
    # 第一版先手工造样例 / 或者后续接 Tushare
    data = [
        ["2021-12-31", 1000, 120, 25],
        ["2022-12-31", 1180, 150, 28],
        ["2023-12-31", 1360, 185, 30],
        ["2024-12-31", 1550, 220, 27],
        ["2025-12-31", 1700, 260, 29],
    ]

    df = pd.DataFrame(data, columns=["date", "revenue", "net_profit", "pe"])
    df["date"] = pd.to_datetime(df["date"])
    return df