import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    # 获取交易日
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
        
    # 计算因子
    daily_df['factor'] = ((daily_df['high'] / daily_df['low'] - 1) * (daily_df['money'] / 1e8)).replace(np.inf, np.nan).fillna(0)

    # 计算每只股票的因子的滚动均值
    daily_df['factor_mean'] = daily_df.groupby('Code')['factor'].transform(lambda x: x.rolling(window=22).mean())).replace(np.inf, np.nan).fillna(0)

    # 使用 pivot_table 生成因子 DataFrame
    factor_df = daily_df[['Code', 'factor_mean', 'Date']].pivot_table(
        index='Date', columns='Code', values='factor_mean')

    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]