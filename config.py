# config.py

COMMODITY_NAME = "silver"

START_DATE = "2026-01-01"
END_DATE = "2026-03-18"

# 第一版先手动放几个股票
STOCK_POOL = {
    "000603.SZ": "盛达资源",
    "601899.SH": "紫金矿业",
    "601168.SH": "西部矿业",
    "000960.SZ": "锡业股份",
    "600547.SH": "山东黄金",
    "000426.SZ": "兴业银锡"
}

# 先选一只股票做单股测试
TEST_STOCK = "600547.SH"

TOP_N_PLOTS = 3
OUTPUT_DIR = "output"
MIN_OVERLAP_DAYS = 30