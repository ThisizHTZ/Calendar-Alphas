import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()

    # 计算高低价比
    daily_df['HL_temp'] = daily_df['high'] / daily_df['low']
    
    # 计算滚动标准差和均值
    daily_df['rolling_std_44'] = daily_df.groupby('Code')['HL_temp'].rolling(window=44).std().reset_index(level=0, drop=True)
    daily_df['rolling_std_22_mean'] = daily_df.groupby('Code')['rolling_std_44'].rolling(window=22).mean().reset_index(level=0, drop=True)

    # 计算因子
    daily_df['factor'] = ((daily_df['rolling_std_44'] - daily_df['rolling_std_22_mean'] > 0) * 1).rolling(window=122).mean().fillna(0)

    factor_df = daily_df.pivot_table(index='Date', columns='Code', values='factor')
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]