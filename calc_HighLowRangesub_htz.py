import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    # 获取交易日
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])
    
    # 读取数据
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()
    
    # 计算因子
    daily_df['factor'] = (daily_df['high'] / daily_df['close'] - 1) - (daily_df['close'] / daily_df['low'] - 1)

    # 将因子数据框向下移动一行以避免未来数据泄露
    daily_df['factor'] = daily_df['factor'].pct_change()
    # 使用 pivot_table 生成因子 DataFrame
    factor_df = daily_df[['Code', 'factor', 'Date']].pivot_table(index='Date', columns='Code', values='factor')

    # 返回指定日期范围内的因子
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]