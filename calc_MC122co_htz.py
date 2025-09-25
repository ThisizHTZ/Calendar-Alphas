import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    # 定义计算相关性的函数
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=1)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s , date_e)
    
    def compute_corr(group):
        return group['money'].rolling(window=122).corr(group['close']).fillna(0)

    # 按股票代码分组并计算因子
    daily_df['factor'] = daily_df.groupby('Code').apply(compute_corr).reset_index(drop=True).replace(np.inf, np.nan).fillna(0)

    # 将因子数据框与日期和代码合并
    factor_df = daily_df[['Date', 'Code', 'factor']].pivot_table(index='Date', columns='Code', values='factor')

    # 返回指定日期范围内的因子
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]