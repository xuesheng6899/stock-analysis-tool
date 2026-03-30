from __future__ import annotations
import pandas as pd

def add_growth_metrics(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()

    # 找到财报更新点
    out["is_new_report"] = out["revenue"] != out["revenue"].shift(1)

    # 只在新财报时计算
    out.loc[out["is_new_report"], "revenue_yoy"] = (
        out["revenue"] / out["revenue"].shift(1) - 1
    )

    out.loc[out["is_new_report"], "profit_yoy"] = (
        out["net_profit"] / out["net_profit"].shift(1) - 1
    )

    out["net_margin"] = out["net_profit"] / out["revenue"]

    return out