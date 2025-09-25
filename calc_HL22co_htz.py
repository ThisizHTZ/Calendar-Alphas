import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()

    # 计算滚动相关性
    daily_df['factor'] = daily_df.groupby('Code').apply(
        lambda x: x['high'].rolling(window=22).corr(x['low'])
    ).reset_index(level=0, drop=True).fillna(0)

    # 将因子数据框向下移动一行以避免未来数据泄露
    daily_df['factor'] = daily_df['factor']

    # 使用 pivot_table 生成因子 DataFrame
    factor_df = daily_df[['Code', 'factor', 'Date']].pivot_table(index='Date', columns='Code', values='factor')
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]