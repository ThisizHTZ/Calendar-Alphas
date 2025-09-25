import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()
        
    # 计算 HL_temp
    daily_df['HL_temp'] = daily_df['high'] / daily_df['low']
    
    # 计算滚动标准差
    rolling_std = daily_df.groupby('Code')['HL_temp'].rolling(window=22).std().reset_index(level=0, drop=True)
    
    # 计算滚动均值
    rolling_mean_std = rolling_std.rolling(window=22).mean()
    
    # 比较并计算最终因子
    daily_df['factor'] = ((rolling_std - rolling_mean_std > 0) * 1).rolling(window=22).mean().fillna(0)

    # 使用 pivot_table 生成因子 DataFrame
    factor_df = daily_df.pivot_table(index='Date', columns='Code', values='factor')
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]