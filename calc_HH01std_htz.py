import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    # 获取交易日
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    
    # 读取数据
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()
    
    # 计算每日收益率
    daily_df['returns'] = daily_df.groupby('Code')['high'].pct_change()

    # 计算滚动标准差
    daily_df['factor'] = daily_df.groupby('Code')['returns'].transform(lambda x: x.rolling(window=22).std().fillna(0))

    # 使用 pivot_table 生成因子 DataFrame
    factor_df = daily_df[['Code', 'factor', 'Date']].pivot_table(index='Date', columns='Code', values='factor')

    # 返回指定日期范围内的因子
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]