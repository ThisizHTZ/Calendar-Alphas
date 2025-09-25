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

    # 确保 daily_data_high、daily_data_low 和 daily_data_money 存在
    if 'high' not in daily_df.columns or 'low' not in daily_df.columns or 'money' not in daily_df.columns:
        raise ValueError("DataFrame must contain 'high', 'low', and 'money' columns.")
        
    # 计算高低价比
    daily_df['HL_temp'] = daily_df['high'] / daily_df['low']
    
    # 计算高低价比的滚动标准差
    daily_df['hl_std_temp'] = daily_df.groupby('Code')['HL_temp'].rolling(window=122).std().reset_index(level=0, drop=True)
    
    # 计算资金的滚动标准差
    daily_df['money_std_temp'] = daily_df.groupby('Code')['money'].rolling(window=122).std().reset_index(level=0, drop=True)
    
    # 计算高低价比标准差与资金标准差的滚动相关性
    daily_df['factor'] = daily_df.groupby('Code').apply(
        lambda x: x['hl_std_temp'].rolling(window=22).corr(x['money_std_temp'])
    ).reset_index(level=0, drop=True).fillna(0)

    # 使用 pivot_table 生成因子 DataFrame
    factor_df = daily_df[['Code', 'factor', 'Date']].pivot_table(index='Date', columns='Code', values='factor')
    # 返回指定日期范围内的因子
    return factor_df[(factor_df.index >= date_s) & (factor_df.index <= date_e)]