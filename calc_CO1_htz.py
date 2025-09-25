import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)

    # 计算过去22个交易日的收盘价平均值
    daily_df['close_mean_22'] = daily_df.groupby('Code')['close'].transform(lambda x: x.rolling(window=22).mean())

    # 计算因子: (close/open - 1)
    daily_df['factor'] = (daily_df['close'] / daily_df['open']) - 1
    factor_df = daily_df[["Code", "factor", "Date"]].pivot(index="Date", columns="Code", values="factor")
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]