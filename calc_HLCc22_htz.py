import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()
    
    # 计算高低价比
    daily_df['HL_temp'] = daily_df['high'] / daily_df['low']
    
    # 计算高低价比与收盘价的滚动相关性
    daily_df['correlation_factor'] = daily_df.groupby('Code').apply(
        lambda x: x['HL_temp'].rolling(window=22).corr(x['close'])
    ).reset_index(level=0, drop=True).fillna(0)

    factor_df = daily_df.pivot_table(index='Date', columns='Code', values='correlation_factor')
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]