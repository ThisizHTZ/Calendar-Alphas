import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()
    daily_df['HL_temp'] = daily_df['high'] / daily_df['low']
    daily_df['hl_std_temp'] = daily_df.groupby('Code')['HL_temp'].rolling(window=122).std().reset_index(level=0, drop=True)
    daily_df['close_std_temp'] = daily_df.groupby('Code')['close'].rolling(window=122).std().reset_index(level=0, drop=True)
    
    # 计算高低价比标准差与收盘价标准差的滚动相关性
    daily_df['factor'] = daily_df.groupby('Code').apply(
        lambda x: x['hl_std_temp'].rolling(window=22).corr(x['close_std_temp'])
    ).reset_index(level=0, drop=True).fillna(0)

    factor_df = daily_df.pivot_table(index='Date', columns='Code', values='factor', aggfunc='first')
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]