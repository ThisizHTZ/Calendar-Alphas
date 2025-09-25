import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    # 获取交易日
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])
    
    # 读取数据
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()

    # 确保 daily_df 包含 'high', 'low', 'close' 列
    if 'high' not in daily_df.columns or 'low' not in daily_df.columns or 'close' not in daily_df.columns:
        raise ValueError("DataFrame must contain 'high', 'low', and 'close' columns.")
    
    # 计算低价收益率，使用 pct_change()
    daily_df['low_return'] = daily_df['low'].pct_change()
    
    # 计算低价收益率的滚动标准差
    rolling_std = daily_df['low_return'].rolling(window=122).std().fillna(0)

    # 创建因子 DataFrame
    factor_df = daily_df[['Code', 'Date']].copy()
    factor_df['factor'] = rolling_std
    factor_df = factor_df[['Date', 'Code', 'factor']].pivot_table(index='Date', columns='Code', values='factor')

    # 返回指定日期范围内的因子
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]
