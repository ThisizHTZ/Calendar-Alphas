import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()

    # 确保 daily_data_high、daily_data_low 存在
    if 'high' not in daily_df.columns or 'low' not in daily_df.columns:
        raise ValueError("DataFrame must contain 'high' and 'low' columns.")
    
    if (daily_df['high'] <= 0).any() or (daily_df['low'] <= 0).any():
        raise ValueError("Columns 'high' and 'low' must contain positive values.")
    
    # 计算高低价比
    daily_df['HL_temp'] = daily_df['high'] / daily_df['low']
    daily_df['HL_temp_change'] = daily_df.groupby('Code')['HL_temp'].pct_change()
    daily_df['factor'] = daily_df.groupby('Code')['HL_temp_change'].transform(lambda x: x.rolling(window=22).std().fillna(0))
    daily_df = daily_df.drop_duplicates(subset=['Date', 'Code'], keep='last')
    factor_df = daily_df[['Code', 'factor', 'Date']].pivot_table(index='Date', columns='Code', values='factor', aggfunc='last')
    factor_df = factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]
    return factor_df