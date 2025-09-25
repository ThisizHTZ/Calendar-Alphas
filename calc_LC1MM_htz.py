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

    # 确保 daily_data_high 和 daily_data_low 存在
    if 'close' not in daily_df.columns or 'open' not in daily_df.columns:
        raise ValueError("DataFrame must contain 'close' and 'open' columns.")
        
    # 计算高低价比变化率
    daily_df['factor'] = ((daily_df['close'] / daily_df['open'] - 1) *daily_df['money'] / 1e8).replace(np.inf, np.nan).fillna(0)

    # 使用 pivot_table 生成因子 DataFrame
    factor_df = daily_df[['Code', 'factor', 'Date']].pivot_table(index='Date', columns='Code', values='factor')

    # 返回指定日期范围内的因子
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]