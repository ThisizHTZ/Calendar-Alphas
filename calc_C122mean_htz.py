import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)

    if daily_df is None or daily_df.empty:
        raise ValueError("读取的数据为空，请检查日期范围或者数据源")

    # 计算过去122天的收盘价均值
    daily_df['close_mean_122'] = daily_df.groupby('Code')['close'].transform(lambda x: x.rolling(window=122).mean())

    # 计算因子，保留NaN值
    daily_df['factor'] = daily_df['close'] / daily_df['close_mean_122'] - 1
    factor_df = daily_df[["Code", "factor", "Date"]].pivot(index="Date", columns="Code", values="factor")
    return factor_df[factor_df.index >= date_s]