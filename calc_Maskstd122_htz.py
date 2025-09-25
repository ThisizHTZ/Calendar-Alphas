import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    # 获取过去122个交易日的起始日期
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])
    
    # 读取并排序数据
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()

    # 计算因子1：判断当前收盘价是否大于前一天的收盘价
    daily_df['d_masks'] = daily_df.groupby('Code')['close'].transform(lambda x: (x > x.shift(1)).astype(int)).replace(np.inf, np.nan).fillna(0)
    
    # 计算因子2：122天的收益率标准差
    daily_df['cstd'] = daily_df.groupby('Code')['close'].transform(lambda x: x.pct_change().rolling(window=122).std()).replace(np.inf, np.nan).fillna(0)
    
    # 综合因子：因子1与因子2的乘积
    daily_df['factor'] = (daily_df['d_masks'] * daily_df['cstd']).replace(np.inf, np.nan).fillna(0)
    
    # 选择需要的列
    factor_df = daily_df[['Date', 'Code', 'factor']].pivot_table(index='Date', columns='Code', values='factor')

    # 返回指定日期范围内的因子
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]