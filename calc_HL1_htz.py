import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()
    required_columns = ['high', 'low']
    if not all(col in daily_df.columns for col in required_columns):
        raise ValueError("DataFrame must contain 'high' and 'low' columns.")
        
    # 计算高低价比
    daily_df['high_low_ratio'] = daily_df['high'] / daily_df['low']
    
    # 计算每只股票的高低价比的滚动标准差
    daily_df['high_low_std'] = daily_df.groupby('Code')['high_low_ratio'].transform(lambda x: x.rolling(window=22).std())

    # 计算高低价比变化率
    daily_df['high_low_ratio_change'] = (daily_df['high'] / daily_df['low'] - 1)

    # 使用 pivot_table 生成因子 DataFrame
    factor_df = daily_df[['Code', 'high_low_ratio_change', 'high_low_std', 'Date']].pivot_table(
        index='Date', columns='Code', values='high_low_ratio_change', aggfunc='first'
    )

    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]
