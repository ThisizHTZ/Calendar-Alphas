import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calculate_factor(daily_data_close, window=22):
    daily_returns = daily_data_close.pct_change()
    # 计算每只股票的过去 `window` 天的标准差
    cstd = daily_returns.rolling(window).std()
    # 计算过去 `window` 天标准差的均值
    cstd_m = cstd.mean(axis=1)
    df_factor = cstd.rolling(window).corr(cstd_m).fillna(0)
    return df_factor

def calc_factor(date_s, date_e, window=22):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=window)[0])  # 确保窗口期足够
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_data_close = daily_df.pivot(index='Date', columns='Code', values='close')  # 使用收盘价数据
    factor_df = calculate_factor(daily_data_close, window)
    return factor_df[factor_df.index >= date_s]