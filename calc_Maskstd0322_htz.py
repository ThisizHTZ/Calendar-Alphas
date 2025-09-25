import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()

    # 计算因子1：判断当前收盘价是否小于等于前一天的收盘价
    d_masks = (daily_df['close'].pct_change() <= 0).astype(int)
    
    # 计算因子2：22天的收益率标准差
    cstd = daily_df['close'].pct_change().rolling(window=22).std()
    
    # 综合因子：因子1与因子2的乘积的滑动平均22天
    df_factor = (d_masks * cstd).rolling(window=22).mean()
    
    # 将因子数据框与日期和代码合并
    daily_df['factor'] = df_factor.replace(np.inf, np.nan).fillna(0)
    factor_df = daily_df[['Date', 'Code', 'factor']].pivot_table(index='Date', columns='Code', values='factor')

    # 返回指定日期范围内的因子
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]