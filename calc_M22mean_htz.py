import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()

    # 确保 daily_df 包含 'close' 列
    if 'close' not in daily_df.columns:
        raise ValueError("DataFrame must contain 'close' column.")
    
    # 计算收盘价的滚动标准差
    rolling_std = daily_df['close'].rolling(22).std()

    # 计算滚动标准差的滚动均值
    rolling_mean_std = rolling_std.rolling(22).mean()

    # 判断滚动标准差是否大于滚动均值，返回布尔值 (True/False)
    condition = (rolling_std - rolling_mean_std > 0).astype(int)

    # 计算布尔值的滚动均值
    df_factor = condition.rolling(22).mean().fillna(0)

    # 创建因子 DataFrame
    factor_df = daily_df[['Code', 'Date']].copy()
    factor_df['factor'] = df_factor
    factor_df = factor_df[['Date', 'Code', 'factor']].pivot_table(index='Date', columns='Code', values='factor')

    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]