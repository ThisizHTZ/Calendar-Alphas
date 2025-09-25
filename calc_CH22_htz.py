import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])  # 确保窗口期足够
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)

    # 计算过去 22 天的最高价
    rolling_max_high = daily_df.groupby('Code')['high'].transform(lambda x: x.rolling(22).max())

    # 计算因子：close比max high，避免除零错误
    daily_df['factor'] = (daily_df['close'] / rolling_max_high.replace(0, np.nan) - 1).fillna(0)

    factor_df = daily_df[["Code", "factor", "Date"]].pivot(index="Date", columns="Code", values="factor")
    return factor_df[factor_df.index >= date_s]