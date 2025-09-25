import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    # 获取交易日
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    # 读取数据
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    
    # 收益率
    daily_df['pctx'] = daily_df.groupby('Code')['close'].pct_change().replace(np.inf, np.nan).fillna(0)

    # 计算22日滚动均值
    daily_df['factor'] = daily_df['pctx'] *daily_df['money'].replace(np.inf, np.nan).fillna(0)
    factor_df = daily_df[['Code', 'factor', 'Date']].pivot_table(index='Date', columns='Code', values='factor')

    # 返回指定日期范围内的因子
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]