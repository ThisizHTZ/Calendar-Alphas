import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    
    # 获取交易日
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])  # 确保窗口期足够
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)

    # 确保包含 'close' 列
    if 'close' not in daily_df.columns:
        raise ValueError("DataFrame must contain 'close' column.")

    # 计算因子
    def calculate_rolling_correlation(group):
        rolling_corr = group.rolling(22).corr(group.pct_change())
        return rolling_corr.fillna(0)

    # 使用 groupby 按 Code 分组并计算因子
    daily_df['factor'] = daily_df.groupby('Code')['close'].transform(calculate_rolling_correlation)

    # 创建因子数据框
    factor_df = daily_df[["Code", "factor", "Date"]].pivot(index="Date", columns="Code", values="factor")
    
    # 返回指定日期范围内的因子
    return factor_df[factor_df.index >= date_s]