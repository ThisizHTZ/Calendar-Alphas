from GetBSEData import getBSEData
import pandas as pd
import numpy as np
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    pre_date = dw.get_tradeday(end_date=date_s, count=40)[0]
    getBSEData.read_bse_daily_data(pre_date, end_date)
    daily_df = daily_df.sort_values(['code', 'date'])
    daily_df['pct_chg'] = daily_df.groupby('code')['close'].pct_change()
    
    # 计算成交量异常指标（20日Z-score）
    daily_df['vol_zscore'] = daily_df.groupby('code')['volume'].transform(
        lambda x: (x - x.rolling(20).mean()) / x.rolling(20).std()
    )
    
    # 简化版全潮汐因子计算（日频替代方案）
    daily_df['full_tide'] = daily_df.apply(
        lambda x: x['pct_chg'] if x['vol_zscore'] > 1 else 0,  # 成交量突增时的价格变动
    axis=1)
    
    daily_df['full_tide_factor'] = daily_df.groupby('code')['full_tide'].transform(lambda x: x.rolling(20, min_periods=10).mean())
    factor_df = daily_df.pivot(index='date', columns='code', values='full_tide_factor')
    return factor_df[factor_df.index >= date_s]