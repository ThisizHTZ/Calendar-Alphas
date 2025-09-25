import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    # 获取交易日
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=22)[0])
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)
    daily_df = daily_df.sort_values(['Code', 'Date']).copy()

    # 确保 daily_df 包含 'money' 列
    if 'money' not in daily_df.columns:
        raise ValueError("DataFrame must contain 'money' column.")
    
    # 计算每日成交量相对于22日滚动均值的表现
    condition = (daily_df['money'] - daily_df['money'].rolling(22).mean() > 0).astype(int)

    # 计算条件的122日滚动均值
    df_factor = condition.rolling(122).mean().replace(np.inf, np.nan).fillna(0)

    # 创建因子 DataFrame
    factor_df = daily_df[['Code', 'Date']].copy()
    factor_df['factor'] = df_factor
    factor_df = factor_df[['Date', 'Code', 'factor']].pivot_table(index='Date', columns='Code', values='factor')

    # 返回指定日期范围内的因子
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]

