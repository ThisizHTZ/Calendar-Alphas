from GetBSEData import getBSEData
import pandas as pd
import numpy as np
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=5)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    code_list = sorted(daily_df['Code'].unique())
    minute_data = getBSEData.read_bse_1min_data(start_date=use_date_s, end_date=date_e,)
    minute_data = minute_data.sort_values(['Code', 'Date'])
    minute_data['ret'] = minute_data.groupby('Code')['close'].pct_change()
    
    # 标记“成交量激增”时刻
    minute_data['volume_diff'] = minute_data.groupby(['Code', 'Date'])['volume'].diff()
    daily_stats = (
        minute_data
        .groupby(['Code', 'Date'])['volume_diff']
        .agg(mean_diff='mean', std_diff='std')
        .reset_index()
    )
    merged = pd.merge(minute_data, daily_stats, on=['Code', 'Date'], how='left')
    merged['is_surge'] = (
        (merged['volume_diff'] > merged['mean_diff'] + merged['std_diff'])
        & (~merged['volume_diff'].isna())
    )
    
    # 计算“耀眼收益率”——激增时刻的平均分钟收益
    surge_ret = (
        merged[merged['is_surge']]
        .groupby(['Code', 'Date'])['ret']
        .mean()
        .reset_index()
        .rename(columns={'ret': 'factor'})
    )

    factor_df = surge_ret.pivot(index='Date', columns='Code', values='factor')
    return factor_df.loc[factor_df.index >= date_s]