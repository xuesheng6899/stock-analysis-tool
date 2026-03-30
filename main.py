# main.py

from __future__ import annotations

import os
import pandas as pd

from config import (
    START_DATE,
    END_DATE,
    STOCK_POOL,
    TOP_N_PLOTS,
    OUTPUT_DIR,
    MIN_OVERLAP_DAYS,
)
from data.commodity import get_silver_price
from data.stock import get_stock_price
from analysis.preprocess import merge_on_date
from analysis.correlation import calculate_correlation, rank_stocks_by_correlation
from analysis.growth import add_growth_metrics
from analysis.preprocess import merge_price_and_fundamental
from data.fundamental import get_company_fundamentals
from charts.plot import plot_normalized_price
from charts.plot import plot_price_and_profit
from charts.plot import plot_pe_band

def ensure_output_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def analyze_stock_pool() -> pd.DataFrame:
    print("开始获取白银数据...")
    commodity_df = get_silver_price(start_date=START_DATE, end_date=END_DATE)

    if commodity_df.empty:
        raise ValueError("白银数据为空，无法继续分析。")

    results: list[dict] = []
    merged_data_map: dict[str, pd.DataFrame] = {}

    for ts_code, stock_name in STOCK_POOL.items():
        print(f"\n正在分析: {ts_code} {stock_name}")

        try:
            stock_df = get_stock_price(
                ts_code=ts_code,
                start_date=START_DATE,
                end_date=END_DATE,
            )

            if stock_df.empty:
                print(f"跳过 {ts_code}：股票数据为空。")
                continue

            merged_df = merge_on_date(commodity_df, stock_df)

            if merged_df.empty:
                print(f"跳过 {ts_code}：合并后数据为空。")
                continue

            overlap_days = len(merged_df)
            if overlap_days < MIN_OVERLAP_DAYS:
                print(f"跳过 {ts_code}：重叠交易日不足 {MIN_OVERLAP_DAYS} 天。")
                continue

            corr = calculate_correlation(merged_df)

            results.append(
                {
                    "ts_code": ts_code,
                    "stock_name": stock_name,
                    "correlation": corr,
                    "overlap_days": overlap_days,
                }
            )

            merged_data_map[ts_code] = merged_df

            print(f"完成 {ts_code}，相关系数: {corr:.4f}，重叠天数: {overlap_days}")

        except Exception as e:
            print(f"分析 {ts_code} 失败: {e}")

    ranked_df = rank_stocks_by_correlation(results)

    if ranked_df.empty:
        print("没有可用的分析结果。")
        return ranked_df

    ensure_output_dir(OUTPUT_DIR)

    csv_path = os.path.join(OUTPUT_DIR, "correlation_ranking.csv")
    ranked_df.to_csv(csv_path, index=False, encoding="utf-8-sig")
    print(f"\n相关性排名已保存到: {csv_path}")

    print("\n=== 白银相关性排名 ===")
    print(ranked_df)

    top_n = min(TOP_N_PLOTS, len(ranked_df))
    for i in range(top_n):
        ts_code = ranked_df.iloc[i]["ts_code"]
        stock_name = ranked_df.iloc[i]["stock_name"]
        merged_df = merged_data_map[ts_code]

        print(f"\n正在绘制 Top {i + 1}: {ts_code} {stock_name}")
        plot_normalized_price(
            merged_df,
            title=f"Silver vs {ts_code} ({stock_name})",
        )

    return ranked_df


def plot_selected_stocks(ts_codes: list[str]) -> None:
    commodity_df = get_silver_price(start_date=START_DATE, end_date=END_DATE)

    for ts_code in ts_codes:
        stock_name = STOCK_POOL.get(ts_code, "Unknown")

        try:
            stock_df = get_stock_price(
                ts_code=ts_code,
                start_date=START_DATE,
                end_date=END_DATE,
            )

            merged_df = merge_on_date(commodity_df, stock_df)

            if merged_df.empty:
                print(f"{ts_code} 无数据")
                continue

            plot_normalized_price(
                merged_df,
                title=f"Silver vs {ts_code} ({stock_name})",
            )

        except Exception as e:
            print(f"{ts_code} 出错: {e}")



def analyze_company_growth(ts_code: str, company_name: str) -> pd.DataFrame:
    print(f"开始分析公司成长：{ts_code} {company_name}")

    price_df = get_stock_price(
        ts_code=ts_code,
        start_date=START_DATE,
        end_date=END_DATE,
    )
    if price_df.empty:
        raise ValueError(f"{ts_code} 股价数据为空。")

    fundamental_df = get_company_fundamentals(ts_code)
    if fundamental_df.empty:
        raise ValueError(f"{ts_code} 财务数据为空。")

    merged_df = merge_price_and_fundamental(price_df, fundamental_df)
    if merged_df.empty:
        raise ValueError(f"{ts_code} 合并后数据为空。")

    merged_df = add_growth_metrics(merged_df)

    print("\n=== 最近数据 ===")
    print(merged_df.tail())

    print("\n=== 财报更新节点 ===")
    print(
        merged_df[
            (merged_df["is_new_report"] == True) &
            (merged_df["revenue"].notna())
        ][
            ["date", "revenue", "net_profit", "pe", "revenue_yoy", "profit_yoy", "net_margin"]
        ]
    )

    ensure_output_dir(OUTPUT_DIR)
    csv_path = os.path.join(OUTPUT_DIR, f"company_growth_{ts_code}.csv")
    merged_df.to_csv(csv_path, index=False, encoding="utf-8-sig")
    print(f"\n成长分析结果已保存到: {csv_path}")

    plot_price_and_profit(
        merged_df,
        title=f"{company_name} Price vs Net Profit"
    )

    plot_pe_band(
        merged_df,
        title=f"{company_name} PE History"
    )

    return merged_df



def main() -> None:
    analyze_company_growth("600547.SH", "山东黄金")
    # ranked_df = analyze_stock_pool()
    
    # if not ranked_df.empty:
    #     best = ranked_df.iloc[0]
    #     print("\n=== 最高相关股票 ===")
    #     print(
    #         f"{best['ts_code']} {best['stock_name']} | "
    #         f"correlation={best['correlation']:.4f} | "
    #         f"overlap_days={best['overlap_days']}"
    #     )

    


if __name__ == "__main__":
    main()

    #export TUSHARE_TOKEN="72917667c31de5e4bb5aa76c90c7b21ba22860c61f4edf889e6c032b"
    #source .venv/bin/activate