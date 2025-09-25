import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    # 获取交易日
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    # 读取数据
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    
    # 按时间排序
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()

    # 收益率
    daily_df['r'] = daily_df.groupby('Code')['close'].pct_change()
    daily_df['rM'] = daily_df['r'] * daily_df['money']

    # 计算22日滚动均值
    daily_df['factor'] = (
        daily_df.groupby('Code')['rM']
        .rolling(22)
        .mean()
        .reset_index(level=0, drop=True)
    )

    # pivot成 (Date x Code)
    factor_df = daily_df.pivot(index='Date', columns='Code', values='factor')

    # 返回
    return factor_df.loc[factor_df.index >= date_s]
