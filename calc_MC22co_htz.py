import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    
    # 读取并排序数据
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()
    
    # 计算因子3：资金流入与收盘价的22天相关性
    df_factor = daily_df['money'].rolling(window=22).corr(daily_df['close']).replace(np.inf, np.nan).fillna(0)

    # 将因子数据框与日期和代码合并
    daily_df['factor'] = df_factor
    factor_df = daily_df[['Date', 'Code', 'factor']].pivot_table(index='Date', columns='Code', values='factor')

    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]