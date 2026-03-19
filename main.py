# main.py

from __future__ import annotations

from config import START_DATE, END_DATE, TEST_STOCK
from data.commodity import get_silver_price
from data.stock import get_stock_price
from analysis.preprocess import merge_on_date
from analysis.correlation import calculate_correlation
from charts.plot import plot_normalized_price


def main() -> None:
    print("开始获取白银数据...")
    commodity_df = get_silver_price(start_date=START_DATE, end_date=END_DATE)
    print(commodity_df.head())

    print(f"\n开始获取股票数据: {TEST_STOCK}")
    stock_df = get_stock_price(ts_code=TEST_STOCK, start_date=START_DATE, end_date=END_DATE)
    print(stock_df.head())

    print("\n开始合并数据...")
    merged_df = merge_on_date(commodity_df, stock_df)
    print(merged_df.head())

    print("\n开始计算相关性...")
    corr = calculate_correlation(merged_df)
    print(f"{TEST_STOCK} 与白银收益率相关系数: {corr:.4f}")

    print("\n开始画图...")
    plot_normalized_price(merged_df, title=f"Silver vs {TEST_STOCK}")


if __name__ == "__main__":
    main()