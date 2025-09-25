import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])  # 确保窗口期足够
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)

    def calculate_rolling_correlation(group):
        # 计算每日收益率
        daily_return = group.pct_change()
        # 计算过去 122 天的滚动相关性
        rolling_corr = daily_return.rolling(122).corr(daily_return.pct_change())
        return rolling_corr.fillna(0)

    # 使用 groupby 按 Code 分组并计算因子
    daily_df['factor'] = daily_df.groupby('Code')['close'].transform(calculate_rolling_correlation)
    factor_df = daily_df[["Code", "factor", "Date"]].pivot(index="Date", columns="Code", values="factor")
    return factor_df[factor_df.index >= date_s]