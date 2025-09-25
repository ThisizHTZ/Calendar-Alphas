import pandas as pd
import numpy as np
from GetBSEData import getBSEData
from dw_data.dw_gatha import dw

def calc_factor(date_s, date_e):
    # 获取交易日
    use_date_s = str(dw.get_tradeday(end_date=date_s, count=122)[0])  # 确保窗口期足够
    daily_df = getBSEData.read_bse_daily_data(use_date_s, date_e)

    if daily_df is None or daily_df.empty:
        raise ValueError("读取的数据为空，请检查日期范围或者数据源")

    # 确保数据中包含必要的列
    required_columns = ['close', 'high', 'Code', 'Date']
    if not all(col in daily_df.columns for col in required_columns):
        raise ValueError("数据框中缺少必要的列，请检查数据源")

    # 计算过去 122 天的最高价
    rolling_max_high = daily_df.groupby('Code')['high'].transform(lambda x: x.rolling(122).max())
    
    # 计算因子：close比max high
    daily_df['factor'] = (daily_df['close'] / rolling_max_high - 1).fillna(0)

    # 创建因子数据框
    factor_df = daily_df[["Code", "factor", "Date"]].pivot(index="Date", columns="Code", values="factor")

    # 返回指定日期范围内的因子
    return factor_df[factor_df.index >= date_s]