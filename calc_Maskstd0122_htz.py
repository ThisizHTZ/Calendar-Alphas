import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    
    # 读取并排序数据
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()

    # 计算因子1：当前收盘价与前一天收盘价的百分比变化
    daily_df['d_masks'] = daily_df.groupby('Code')['close'].transform(lambda x: (x.pct_change() <= 0).astype(int))
    
    # 计算因子2：22天的收益率标准差
    daily_df['cstd'] = daily_df.groupby('Code')['close'].transform(lambda x: x.pct_change().rolling(window=22).std().replace(np.inf, np.nan).fillna(0))
    
    # 综合因子：因子1与因子2的乘积
    daily_df['raw_factor'] = daily_df['d_masks'] * daily_df['cstd']
    
    # 计算综合因子的22天滑动平均
    daily_df['factor'] = daily_df.groupby('Code')['raw_factor'].transform(lambda x: x.rolling(window=22).mean().replace(np.inf, np.nan).fillna(0))
    
    # 选择需要的列
    factor_df = daily_df[['Date', 'Code', 'factor']].pivot_table(index='Date', columns='Code', values='factor')
    
    # 返回指定日期范围内的因子
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]